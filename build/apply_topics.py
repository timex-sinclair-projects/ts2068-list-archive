#!/usr/bin/env python3
"""Layer 2 (part 2): turn the AI workflow output into final topic pages.

Reads:
  data/cls/out_*.json     per-batch classifications {results:[{tid,topics,interest,blurb}]}
  data/sum/<slug>.json    per-topic syntheses {summary_md, key_threads:[{num,title,why}]}
  data/topics_def.json    taxonomy (slug, section, title, def)
  data/threads.json

Writes:
  docs/topics/<slug>.md   prose synthesis + key threads + full (accurate) thread table
  docs/topics/index.md    sectioned directory with counts
  docs/highlights.md      every high-interest (score 2) thread, grouped by topic
  patches mkdocs.yml nav to include Highlights
"""
import os, json, re, glob
from collections import defaultdict
from mask import mask_text, mask_name

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
DOCS = os.path.join(ROOT, "docs")
TDIR = os.path.join(DOCS, "topics")
os.makedirs(TDIR, exist_ok=True)

# Yahoo-era threads (first_num >= YAHOO_BASE) have no live per-message URL; provenance
# is the archive.org item and the text lives on the in-wiki thread page.
YAHOO_BASE = 1_000_000
YAHOO_ITEM_URL = "https://archive.org/details/ts2068messages"
def is_yahoo(num):
    return isinstance(num, int) and num >= YAHOO_BASE
def msg_url(num):
    return YAHOO_ITEM_URL if is_yahoo(num) else f"https://ts2068.groups.io/g/main/message/{num}"

defs = json.load(open(os.path.join(DATA, "topics_def.json")))
meta = {d["slug"]: d for d in defs}
order = [d["slug"] for d in defs]

threads = json.load(open(os.path.join(DATA, "threads.json")))
def slugify(s, n):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s.lower()).strip("-")[:60]
    return f"{s or 'thread'}-{n}"
for t in threads:
    t["slug"] = slugify(t["title"], t["first_num"])
    t["title"] = mask_text(t["title"])
    t["participants"] = [mask_name(p) for p in t["participants"]]
num2thread = {t["first_num"]: t for t in threads}

# ---- aggregate classifications from the stable meta index (keyed by first_num) ----
# topic_index.json is the authoritative AI state; it survives thread re-ordering
# because it keys on first_num, not positional tid. Threads not in it are net-new.
idx = json.load(open(os.path.join(DATA, "topic_index.json")))["threads"]
fn2tid = {t["first_num"]: i for i, t in enumerate(threads)}

slug_tids = defaultdict(set)
interest = {}
blurb = {}
anchors = defaultdict(dict)        # tid -> {slug: msg_num where that topic starts}
indexed = 0
for fn_str, rec in idx.items():
    tid = fn2tid.get(int(fn_str))
    if tid is None:                # thread no longer present (deleted upstream)
        continue
    indexed += 1
    interest[tid] = int(rec.get("interest", 0) or 0)
    if rec.get("blurb"):
        blurb[tid] = rec["blurb"]
    for s in rec.get("topics", []) or []:
        if s in meta:
            slug_tids[s].add(tid)
    for s, num in (rec.get("anchors") or {}).items():
        if s in meta and isinstance(num, int):
            anchors[tid][s] = num
nfiles = indexed

def md_esc(s):
    return s.replace("|", "\\|").replace("\n", " ").strip()

def has_page(t):
    return t["count"] >= 2 or t["attachment_count"] > 0 or t.get("source") == "yahoo"

def thread_cell(t):
    title = md_esc(t["title"])[:80]
    return (f"[{title}](../threads/t/{t['slug']}.md)"
            if has_page(t) else title)

# ---- per-topic pages ----
written = []
for slug in order:
    tids = sorted(slug_tids.get(slug, []),
                  key=lambda i: (-interest.get(i, 0), -threads[i]["count"]))
    if not tids:
        continue
    d = meta[slug]
    sumfp = os.path.join(DATA, "sum", f"{slug}.json")
    summary_md, key_threads = "", []
    if os.path.exists(sumfp):
        try:
            sj = json.load(open(sumfp))
            summary_md = mask_text((sj.get("summary_md") or "").strip())
            key_threads = sj.get("key_threads") or []
        except Exception:
            pass
    msgs = sum(threads[i]["count"] for i in tids)
    dates = sorted(threads[i]["end"][:10] for i in tids if threads[i]["end"])
    lines = [f"# {d['title']}", ""]
    lines.append(f"*{d['def']}*")
    lines.append("")
    lines.append(f"**{len(tids)} threads · {msgs} messages"
                 + (f" · {dates[0]} → {dates[-1]}**" if dates else "**"))
    lines.append("")
    if summary_md:
        lines.append(summary_md)
        lines.append("")
    if key_threads:
        lines.append("## Key threads")
        lines.append("")
        for k in key_threads:
            num = k.get("num")
            t = num2thread.get(num)
            url = msg_url(num)
            title = md_esc(mask_text(k.get("title", t["title"] if t else str(num))))
            if t and has_page(t):
                link = f"[{title}](../threads/t/{t['slug']}.md)"
            else:
                link = f"[{title}]({url})"
            ext = f"[archive.org]({url})" if is_yahoo(num) else f"[#{num} on groups.io]({url})"
            lines.append(f"- {link} ({ext}) — {md_esc(mask_text(k.get('why','')))}")
        lines.append("")
    lines.append(f"## All threads ({len(tids)})")
    lines.append("")
    lines.append("↳ marks a thread where this topic begins mid-conversation — the link jumps "
                 "to the message where it starts.")
    lines.append("")
    lines.append("| Thread | Msgs | Activity | Started by |")
    lines.append("|--------|------|----------|-----------|")
    for i in tids:
        t = threads[i]
        star = "⭐ " if interest.get(i, 0) == 2 else ""
        att = " 📎" if t["attachment_count"] else ""
        cnt = f"[{t['count']} 💬]({t['first_url']})"
        anc = anchors.get(i, {}).get(slug)
        # groups.io anchors deep-link to the message; Yahoo text is on the thread page,
        # so jump to it instead (no live per-message URL exists).
        if anc and anc != t["first_num"]:
            jump = (f" [↳](../threads/t/{t['slug']}.md)" if is_yahoo(anc)
                    else f" [↳ #{anc}](https://ts2068.groups.io/g/main/message/{anc})")
        else:
            jump = ""
        starter = md_esc(t["participants"][0])[:24] if t["participants"] else ""
        lines.append(f"| {star}{thread_cell(t)}{jump}{att} | {cnt} | {t['end'][:10]} | {starter} |")
    with open(os.path.join(TDIR, f"{slug}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    written.append((slug, len(tids)))

# ---- "Topics" footer appended to each thread detail page ----
for i, t in enumerate(threads):
    if not has_page(t):
        continue
    my = [s for s in order if i in slug_tids.get(s, ())]
    if not my:
        continue
    fp = os.path.join(DOCS, "threads", "t", t["slug"] + ".md")
    if not os.path.exists(fp):
        continue
    parts = []
    for s in my:
        anc = anchors.get(i, {}).get(s)
        link = f"[{meta[s]['title']}](../../topics/{s}.md)"
        if anc and anc != t["first_num"] and not is_yahoo(anc):
            link += f" ([↳ #{anc}](https://ts2068.groups.io/g/main/message/{anc}))"
        parts.append(link)
    with open(fp, "a", encoding="utf-8") as fh:
        fh.write("\n\n## Indexed under\n\n" + " · ".join(parts) + "\n")

# ---- topics index ----
sections = []
for d in defs:
    if d["section"] not in sections:
        sections.append(d["section"])
counts = {s: n for s, n in written}
idx = ["# Topics", "",
       "Curated entry points into the archive. Each page synthesizes what the group "
       "has discussed and links to the relevant threads. Threads can appear under more "
       "than one topic. ⭐ marks threads of high long-term reference value — see also the "
       "**[Highlights](../highlights.md)** page.", ""]
for sec in sections:
    rows = [(d["slug"], d["title"]) for d in defs
            if d["section"] == sec and d["slug"] in counts]
    if not rows:
        continue
    idx.append(f"## {sec}")
    idx.append("")
    for slug, title in rows:
        idx.append(f"- [{title}]({slug}.md) — {counts[slug]} threads")
    idx.append("")
with open(os.path.join(TDIR, "index.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(idx))

# ---- highlights page ----
hl = ["# Highlights", "",
      "Threads flagged as having high long-term reference value — the technical "
      "solutions, how-tos, project results and definitive answers worth finding again. "
      "Grouped by topic.", ""]
for sec in sections:
    sec_written = False
    for d in defs:
        if d["section"] != sec:
            continue
        slug = d["slug"]
        tids = [i for i in slug_tids.get(slug, []) if interest.get(i, 0) == 2]
        if not tids:
            continue
        if not sec_written:
            hl.append(f"## {sec}"); hl.append(""); sec_written = True
        hl.append(f"### [{d['title']}](topics/{slug}.md)")
        hl.append("")
        for i in sorted(tids, key=lambda i: -threads[i]["count"]):
            t = threads[i]
            b = (" — " + md_esc(mask_text(blurb[i]))) if i in blurb else ""
            link = (f"[{md_esc(t['title'])[:80]}](threads/t/{t['slug']}.md)"
                    if has_page(t) else md_esc(t["title"])[:80])
            hl.append(f"- {link} ([#{t['first_num']}]({t['first_url']})){b}")
        hl.append("")
with open(os.path.join(DOCS, "highlights.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(hl))

# ---- patch mkdocs.yml nav (add Highlights after Home) ----
mk = os.path.join(ROOT, "mkdocs.yml")
txt = open(mk).read()
if "highlights.md" not in txt:
    txt = txt.replace("  - Home: index.md\n",
                      "  - Home: index.md\n  - Highlights: highlights.md\n")
    open(mk, "w").write(txt)

n2 = sum(1 for i in range(len(threads)) if interest.get(i, 0) == 2)
print(f"classification files read: {nfiles}")
print(f"topic pages written: {len(written)}")
print(f"summaries found: {len(glob.glob(os.path.join(DATA,'sum','*.json')))}")
print(f"high-interest (score 2) threads: {n2}")
print(f"uncategorized threads: {sum(1 for i in range(len(threads)) if i not in {t for s in slug_tids.values() for t in s})}")
