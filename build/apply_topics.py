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

# ---- aggregate classifications (base cls/, overridden per-thread by drift cls2/) ----
def load_recs(subdir):
    recs = {}
    for fp in sorted(glob.glob(os.path.join(DATA, subdir, "out_*.json"))):
        try:
            obj = json.load(open(fp))
        except Exception:
            continue
        for row in obj.get("results", []):
            tid = row.get("tid")
            if isinstance(tid, int) and 0 <= tid < len(threads):
                recs[tid] = row
    return recs

base = load_recs("cls")
drift = load_recs("cls2")          # full-thread re-classification of >=6-msg threads
merged = {**base, **drift}         # drift wins where present
nfiles = len(base) + len(drift)

slug_tids = defaultdict(set)
interest = {}
blurb = {}
anchors = defaultdict(dict)        # tid -> {slug: msg_num where that topic starts}
for tid, row in merged.items():
    interest[tid] = int(row.get("interest", 0) or 0)
    if row.get("blurb"):
        blurb[tid] = row["blurb"]
    for s in row.get("topics", []) or []:
        if s in meta:
            slug_tids[s].add(tid)
    for a in row.get("anchors", []) or []:
        s, num = a.get("topic"), a.get("num")
        if s in meta and isinstance(num, int):
            anchors[tid][s] = num

def md_esc(s):
    return s.replace("|", "\\|").replace("\n", " ").strip()

def has_page(t):
    return t["count"] >= 2 or t["attachment_count"] > 0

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
            url = f"https://ts2068.groups.io/g/main/message/{num}"
            title = md_esc(mask_text(k.get("title", t["title"] if t else str(num))))
            if t and has_page(t):
                link = f"[{title}](../threads/t/{t['slug']}.md)"
            else:
                link = f"[{title}]({url})"
            lines.append(f"- {link} ([#{num} on groups.io]({url})) — {md_esc(mask_text(k.get('why','')))}")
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
        jump = (f" [↳ #{anc}](https://ts2068.groups.io/g/main/message/{anc})"
                if anc and anc != t["first_num"] else "")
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
        if anc and anc != t["first_num"]:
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
