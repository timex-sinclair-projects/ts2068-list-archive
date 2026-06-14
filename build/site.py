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

# Yahoo era: pre-groups.io messages (num >= YAHOO_BASE) whose text we render in-wiki,
# since the Yahoo Group is dead and has no live per-message URL.
YAHOO_BASE = 1_000_000
YAHOO_ITEM_URL = "https://archive.org/details/ts2068messages"

with open(os.path.join(DATA, "threads.json"), encoding="utf-8") as f:
    threads = json.load(f)

def has_page(t):
    # Yahoo threads always get a page (singletons included) so their text is readable.
    return t["count"] >= 2 or t["attachment_count"] > 0 or t.get("source") == "yahoo"

def code_block(text):
    """Fence verbatim message text, picking a backtick run longer than any inside."""
    n = 3
    while "`" * n in (text or ""):
        n += 1
    fence = "`" * n
    return f"{fence}text\n{text}\n{fence}"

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
        if "body" in m:                     # Yahoo messages rendered in-wiki — mask emails
            m["body"] = mask_text(m["body"])

# ---- per-thread detail pages (multi-message, anything with attachments, all Yahoo) ----
def render_groupsio_page(t):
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
        lines.append("View/download on the original groups.io message "
                     "(group membership required).")
        lines.append("")
        for m in t["messages"]:
            for a in m["attachments"]:
                kb = a["size"] // 1024
                name = md_escape(a["filename"])[:70]
                lines.append(f"- [{name}]({m['url']}) — {a['content_type']}, "
                             f"{kb} KB (groups.io #{m['num']})")
        lines.append("")
    lines.append("> ⚠️ = groups.io message number interpolated near a deleted "
                 "message; may be off by 1–2. All others are exact.")
    return lines

def render_yahoo_page(t):
    # Yahoo Group is offline — reproduce the message text in-wiki, with a provenance
    # link to the archive.org item. (Numbers are archive positions, not live URLs.)
    lines = [f"# {t['title']}", ""]
    span = f"{t['start'][:10]} → {t['end'][:10]}" if t["start"] else ""
    lines.append(f"**{t['count']} message{'s' if t['count'] != 1 else ''}** · {span} · "
                 f"Yahoo Group era · [View archive on archive.org]({t['first_url']})")
    lines.append("")
    if t["participants"]:
        lines.append("**Participants:** " + ", ".join(t["participants"][:25]) +
                     (" …" if len(t["participants"]) > 25 else ""))
        lines.append("")
    if t["attachment_count"]:
        lines.append(f"**Attachments in thread:** {t['attachment_count']} "
                     f"(see the [archive.org item]({YAHOO_ITEM_URL}))")
        lines.append("")
    lines.append("> Preserved from the Timex/Sinclair 2068 **Yahoo Group** (2001–2019), "
                 "which is no longer online. Text reproduced from the "
                 f"[archive.org archive]({YAHOO_ITEM_URL}); email addresses masked.")
    lines.append("")
    lines.append("## Messages")
    lines.append("")
    for i, m in enumerate(t["messages"], start=1):
        subj = md_escape(m["subject"]) or "(no subject)"
        lines.append(f"### {i}. {subj}")
        lines.append("")
        meta = f"*{md_escape(m['from'])} · {m['date'][:22]}*"
        if m["attachments"]:
            names = ", ".join(md_escape(a["filename"])[:50] for a in m["attachments"])
            meta += f" · 📎 {len(m['attachments'])}: {names}"
        lines.append(meta)
        lines.append("")
        body = (m.get("body") or "").strip()
        lines.append(code_block(body) if body else "*(no text — see archive.org)*")
        lines.append("")
    return lines

for t in threads:
    if not has_page(t):
        continue
    p = os.path.join(DOCS, "threads", "t", t["slug"] + ".md")
    lines = render_yahoo_page(t) if t.get("source") == "yahoo" else render_groupsio_page(t)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

# ---- per-year index tables ----
by_year = defaultdict(list)
for t in threads:
    by_year[year_of(t["end"])].append(t)

years = sorted((y for y in by_year if y != "undated"), reverse=True)
for y in years:
    ts = sorted(by_year[y], key=lambda t: t["end"], reverse=True)
    yahoo_year = y.isdigit() and int(y) < 2020
    badge = " · Yahoo Group era" if yahoo_year else ""
    intro = (f"{len(ts)} threads with activity in {y}. "
             + ("Click a title to read the messages (preserved here from the Yahoo Group)."
                if yahoo_year else
                "Click a title for the full message list, or the 💬 count to open it on groups.io."))
    lines = [f"# Threads — {y}{badge}", "", intro,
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
gio_years = [y for y in years if not (y.isdigit() and int(y) < 2020)]
yah_years = [y for y in years if y.isdigit() and int(y) < 2020]
ov = ["# Thread Index", "",
      f"Every conversation across both eras of the list — **{len(threads):,} threads / "
      f"{total_msgs:,} messages**. Use the search box (top right) to check whether "
      "a subject has come up before. Browse by year below.", ""]
ov += ["## groups.io era (2020 → present)", "",
       "Links open the original message on [ts2068.groups.io](https://ts2068.groups.io/g/main).",
       "", "| Year | Threads |", "|------|---------|"]
for y in gio_years:
    ov.append(f"| [{y}]({y}.md) | {len(by_year[y])} |")
if yah_years:
    ov += ["", "## Yahoo Group era (2001 → 2019)", "",
           "The earlier Yahoo Group is offline; its messages are reproduced here, "
           "preserved from the [archive.org archive](" + YAHOO_ITEM_URL + ").",
           "", "| Year | Threads |", "|------|---------|"]
    for y in yah_years:
        ov.append(f"| [{y}]({y}.md) | {len(by_year[y])} |")
with open(os.path.join(DOCS, "threads", "index.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(ov))

# ---- landing page ----
dts = [t["end"][:10] for t in threads if t["end"]]
att_total = sum(t["attachment_count"] for t in threads)
n_yahoo = sum(1 for t in threads if t.get("source") == "yahoo")
# meeting recaps published (public + has an AI summary) — generated by build/meetings.py
n_meetings = 0
_mc = os.path.join(DATA, "meetings.json")
if os.path.exists(_mc):
    _pub = {e["base"] for e in json.load(open(_mc)) if e.get("public", True)}
    n_meetings = sum(1 for b in _pub
                     if os.path.exists(os.path.join(DATA, "meetings", b + ".summary.json")))
biggest = sorted(threads, key=lambda t: -t["count"])[:12]
home = [
    "# Timex/Sinclair 2068 List Archive", "",
    "A searchable archive of the Timex/Sinclair 2068 community across both eras of the "
    "mailing list — the current [groups.io list](https://ts2068.groups.io/g/main) "
    "(2020→present) and the earlier [Yahoo Group](" + YAHOO_ITEM_URL + ") (2001–2019) — "
    "**plus recaps of the monthly online user-group meetings**. Quickly find out whether a "
    "topic has come up before, read the highlights, and jump to the original messages or "
    "the meeting videos.", "",
    "<div class=\"grid cards\" markdown>", "",
    f"- :material-forum: **{total_msgs:,}** messages",
    f"- :material-comment-multiple: **{len(threads):,}** threads"]
if n_meetings:
    home.append(f"- :material-video: **{n_meetings}** meeting recaps")
home += [
    f"- :material-calendar: **{min(dts)} → {max(dts)}**",
    f"- :material-history: **{n_yahoo:,}** Yahoo-era threads preserved", "",
    "</div>", "",
    "## Start here", "",
    "- **[Browse topics](topics/index.md)** — curated summaries of what the group has "
    "figured out, grouped by subject.",
    "- **[Community projects](projects/index.md)** — the hardware builds, software tools, "
    "and preservation efforts, each tied to its discussions and meetings.",
    "- **[Meeting recaps](meetings/index.md)** — summaries of the monthly online user-group "
    "(Zoom) meetings, with links to the videos.",
    "- **[Thread index](threads/index.md)** — every conversation, by year and era.",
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
# Years grouped by era so the nav distinguishes groups.io from the preserved Yahoo Group.
# Lines carry full indentation; they sit under "  - Thread index:" alongside Overview.
nav_lines = []
if yah_years:
    nav_lines.append("      - 'groups.io era (2020 → present)':")
    nav_lines += [f"          - '{y}': threads/{y}.md" for y in gio_years]
    nav_lines.append("      - 'Yahoo Group era (2001 → 2019)':")
    nav_lines += [f"          - '{y}': threads/{y}.md" for y in yah_years]
else:
    nav_lines += [f"      - '{y}': threads/{y}.md" for y in years]
nav_years = "\n".join(nav_lines)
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
  - admonition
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
