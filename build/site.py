#!/usr/bin/env python3
"""
Generate the MkDocs (Material) wiki — Layer 1: complete searchable thread index.

  docs/index.md                landing page + stats
  docs/threads/index.md        thread overview, links to per-year listings
  docs/threads/YYYY.md         all threads with last-activity in that year (table)
  docs/threads/t/<slug>.md     detail page per multi-message thread
  mkdocs.yml                   site config (Material theme + search)

Topic pages (Layer 2, curated) are generated separately by build/topics.py.
"""
import os, json, re, html
from collections import defaultdict, Counter
from datetime import datetime
from mask import mask_text, mask_name

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
DOCS = os.path.join(ROOT, "docs")
os.makedirs(os.path.join(DOCS, "threads", "t"), exist_ok=True)

with open(os.path.join(DATA, "threads.json"), encoding="utf-8") as f:
    threads = json.load(f)

# attachment hosting config + sha1->path map (for archive.org links)
cfg_path = os.path.join(DATA, "config.json")
ATT_BASE = ""
if os.path.exists(cfg_path):
    ATT_BASE = json.load(open(cfg_path)).get("attachment_base_url", "")
sha1_path = {}
man_path = os.path.join(ROOT, "attachments", "manifest.json")
if os.path.exists(man_path):
    for sha1, meta in json.load(open(man_path)).items():
        sha1_path[sha1] = meta["path"].split("attachments/", 1)[-1]

def att_url(sha1):
    return (ATT_BASE + sha1_path[sha1]) if (ATT_BASE and sha1 in sha1_path) else None

def has_page(t):
    return t["count"] >= 2 or t["attachment_count"] > 0

def slugify(s, n):
    s = re.sub(r'[^A-Za-z0-9]+', '-', s.lower()).strip('-')[:60]
    return f"{s or 'thread'}-{n}"

def md_escape(s):
    return s.replace("|", "\\|").replace("\n", " ").strip()

def year_of(iso):
    return iso[:4] if iso else "undated"

# assign slugs (from original title) then mask all rendered text fields
for t in threads:
    t["slug"] = slugify(t["title"], t["first_num"])
    t["title"] = mask_text(t["title"])
    t["participants"] = [mask_name(p) for p in t["participants"]]
    for m in t["messages"]:
        m["from"] = mask_name(m["from"])
        m["subject"] = mask_text(m["subject"])

# ---- per-thread detail pages (multi-message, or any with attachments) ----
for t in threads:
    if not has_page(t):
        continue
    p = os.path.join(DOCS, "threads", "t", t["slug"] + ".md")
    lines = [f"# {t['title']}", ""]
    span = f"{t['start'][:10]} → {t['end'][:10]}" if t["start"] else ""
    lines.append(f"**{t['count']} messages** · {span} · "
                 f"[Open thread on groups.io]({t['first_url']})")
    lines.append("")
    if t["participants"]:
        lines.append("**Participants:** " + ", ".join(t["participants"][:25]) +
                     (" …" if len(t["participants"]) > 25 else ""))
        lines.append("")
    if t["attachment_count"]:
        lines.append(f"**Attachments in thread:** {t['attachment_count']}")
        lines.append("")
    lines.append("## Messages")
    lines.append("")
    lines.append("| # | Date | From | Subject |")
    lines.append("|---|------|------|---------|")
    for m in t["messages"]:
        flag = "" if m["confident"] else " ⚠️"
        att = f" 📎{len(m['attachments'])}" if m["attachments"] else ""
        subj = md_escape(m["subject"])[:90]
        lines.append(f"| [{m['num']}]({m['url']}){flag} | {m['date'][:16]} | "
                     f"{md_escape(m['from'])[:28]} | {subj}{att} |")
    lines.append("")
    if t["attachment_count"]:
        lines.append("## Attachments")
        lines.append("")
        for m in t["messages"]:
            for a in m["attachments"]:
                kb = a["size"] // 1024
                u = att_url(a["sha1"])
                name = md_escape(a["filename"])[:70]
                label = f"[{name}]({u})" if u else name
                lines.append(f"- {label} — {a['content_type']}, {kb} KB "
                             f"(msg [{m['num']}]({m['url']}))")
        if not ATT_BASE:
            lines.append("")
            lines.append("> Attachment files are archived; links activate once the "
                         "attachment set is hosted.")
        lines.append("")
    lines.append("> ⚠️ = groups.io message number interpolated near a deleted "
                 "message; may be off by 1–2. All others are exact.")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

# ---- per-year index tables ----
by_year = defaultdict(list)
for t in threads:
    by_year[year_of(t["end"])].append(t)

years = sorted((y for y in by_year if y != "undated"), reverse=True)
for y in years:
    ts = sorted(by_year[y], key=lambda t: t["end"], reverse=True)
    lines = [f"# Threads — {y}", "",
             f"{len(ts)} threads with activity in {y}. "
             f"Click a title for the full message list, or the 💬 count to open it on groups.io.",
             "", "| Thread | Msgs | Activity | Started by |",
             "|--------|------|----------|-----------|"]
    for t in ts:
        title = md_escape(t["title"])[:80]
        if has_page(t):
            titlecell = f"[{title}](t/{t['slug']}.md)"
        else:
            titlecell = f"{title}"
        cnt = f"[{t['count']} 💬]({t['first_url']})"
        span = t["end"][:10]
        starter = md_escape(t["participants"][0])[:24] if t["participants"] else ""
        att = " 📎" if t["attachment_count"] else ""
        lines.append(f"| {titlecell}{att} | {cnt} | {span} | {starter} |")
    with open(os.path.join(DOCS, "threads", f"{y}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

# ---- threads overview ----
total_msgs = sum(t["count"] for t in threads)
ov = ["# Thread Index", "",
      f"Every conversation on the list — **{len(threads):,} threads / "
      f"{total_msgs:,} messages**. Use the search box (top right) to check whether "
      "a subject has come up before. Browse by year below.", "",
      "| Year | Threads |", "|------|---------|"]
for y in years:
    ov.append(f"| [{y}]({y}.md) | {len(by_year[y])} |")
with open(os.path.join(DOCS, "threads", "index.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(ov))

# ---- landing page ----
dts = [t["end"][:10] for t in threads if t["end"]]
biggest = sorted(threads, key=lambda t: -t["count"])[:12]
home = [
    "# Timex/Sinclair 2068 List Archive", "",
    "A searchable archive of the "
    "[TS2068 groups.io list](https://ts2068.groups.io/g/main) — so you can quickly "
    "find out whether a topic has been discussed before, read the highlights, and "
    "jump straight to the original messages.", "",
    "<div class=\"grid cards\" markdown>", "",
    f"- :material-forum: **{total_msgs:,}** messages",
    f"- :material-comment-multiple: **{len(threads):,}** threads",
    f"- :material-calendar: **{min(dts)} → {max(dts)}**",
    f"- :material-paperclip: **2,758** attachments archived", "",
    "</div>", "",
    "## Start here", "",
    "- **[Browse topics](topics/index.md)** — curated summaries of what the group has "
    "figured out, grouped by subject.",
    "- **[Thread index](threads/index.md)** — every conversation, by year.",
    "- **Search** (top-right box) — the fastest way to check \"have we covered this?\"", "",
    "## Most active threads of all time", "",
    "| Thread | Messages |", "|--------|----------|"]
for t in biggest:
    cell = (f"[{md_escape(t['title'])[:70]}](threads/t/{t['slug']}.md)"
            if has_page(t) else md_escape(t["title"])[:70])
    home.append(f"| {cell} | {t['count']} |")
with open(os.path.join(DOCS, "index.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(home))

# ---- mkdocs.yml ----
nav_years = "\n".join(f"      - '{y}': threads/{y}.md" for y in years)
mkdocs = f"""site_name: Timex/Sinclair 2068 List Archive
site_description: Searchable archive of the TS2068 groups.io community list
site_url: https://timex-sinclair-projects.github.io/ts2068-list-archive/
theme:
  name: material
  features:
    - search.suggest
    - search.highlight
    - navigation.instant
    - navigation.top
    - content.code.copy
  palette:
    - scheme: default
      primary: indigo
      toggle: {{icon: material/weather-night, name: Dark mode}}
    - scheme: slate
      primary: indigo
      toggle: {{icon: material/weather-sunny, name: Light mode}}
plugins:
  - search
markdown_extensions:
  - tables
  - attr_list
  - md_in_html
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg
nav:
  - Home: index.md
  - Topics: topics/index.md
  - Thread index:
      - Overview: threads/index.md
{nav_years}
"""
with open(os.path.join(ROOT, "mkdocs.yml"), "w", encoding="utf-8") as fh:
    fh.write(mkdocs)

# placeholder topics index so nav resolves before Layer 2 runs
tdir = os.path.join(DOCS, "topics")
os.makedirs(tdir, exist_ok=True)
ti = os.path.join(tdir, "index.md")
if not os.path.exists(ti):
    with open(ti, "w", encoding="utf-8") as fh:
        fh.write("# Topics\n\n*Curated topic summaries are being generated.*\n")

print(f"generated site: {len(threads)} threads, "
      f"{sum(1 for t in threads if t['count']>=2)} detail pages, {len(years)} year pages")
print("years:", ", ".join(years))
