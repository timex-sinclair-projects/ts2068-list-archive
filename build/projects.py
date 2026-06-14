#!/usr/bin/env python3
"""Layer 3 (curated): the Community Projects tracker.

Reads data/projects.json (hand-maintained) + data/threads.json, and writes:
  docs/projects/index.md     the tracker — a "featured / recently active" band then A–Z
  docs/projects/<slug>.md     one page per project (links, about, related discussions,
                              meetings, topics)
and patches mkdocs.yml nav to include "Projects" (after Highlights / Home).

Sorting honours the design: a handful of active/recent projects sit at the top; the rest
are alphabetical. Status and recency are SEPARATE axes — an "evergreen" project is complete
and still valuable even with no recent activity, and reads that way (not "abandoned").

Run after site.py + apply_topics.py (site.py rewrites mkdocs.yml each build, so the nav
patch must run every time). Idempotent.
"""
import os, json, re, glob
from collections import defaultdict
from datetime import date
from mask import mask_text

_MONTHS = ["", "January", "February", "March", "April", "May", "June",
           "July", "August", "September", "October", "November", "December"]
def pretty_date(iso):
    try:
        y, m, d = (int(x) for x in iso.split("-"))
        return f"{_MONTHS[m]} {d}, {y}"
    except Exception:
        return iso

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
DOCS = os.path.join(ROOT, "docs")
PDIR = os.path.join(DOCS, "projects")
os.makedirs(PDIR, exist_ok=True)

YAHOO_BASE = 1_000_000
YAHOO_ITEM_URL = "https://archive.org/details/ts2068messages"

# status -> (badge, label, meaning)
STATUS = {
    "active":       ("🟢", "Active", "active development or recent activity"),
    "evergreen":    ("🌲", "Evergreen", "complete and stable — a long-term reference, by design not frequently updated"),
    "experimental": ("🧪", "Experimental", "early-stage / work in progress"),
    "dormant":      ("💤", "Dormant", "no recent activity; may be revived"),
}
RECENT_YEARS = 1   # "recent" = last_activity within this many years of today

# kind -> (emoji, section title) — projects are builds/tools; reference is evergreen
# knowledge/findings; preservation is the community's archival work.
KINDS = [
    ("project",      "🔧", "Projects"),
    ("reference",    "📚", "Reference & findings"),
    ("preservation", "🗄️", "Preservation"),
]
KIND_LABEL = {"project": "🔧 Project", "reference": "📚 Reference", "preservation": "🗄️ Preservation"}

doc = json.load(open(os.path.join(DATA, "projects.json")))
projects = doc.get("projects", [])
threads = json.load(open(os.path.join(DATA, "threads.json")))

# topic titles for nice labels (slug -> title)
topic_title = {}
for d in json.load(open(os.path.join(DATA, "topics_def.json"))):
    topic_title[d["slug"]] = d["title"]


def slugify(s, n):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s.lower()).strip("-")[:60]
    return f"{s or 'thread'}-{n}"

def has_page(t):
    return t["count"] >= 2 or t["attachment_count"] > 0 or t.get("source") == "yahoo"

num2thread = {t["first_num"]: t for t in threads}

# meetings that discussed each project (from the AI meeting summaries; transcripts stay private)
# honour the same public/hidden curation as build/meetings.py (data/meetings.json)
_pub = None
_cur = os.path.join(DATA, "meetings.json")
if os.path.exists(_cur):
    _pub = {e["base"] for e in json.load(open(_cur)) if e.get("public", True)}
proj_meetings = defaultdict(list)
for sfp in glob.glob(os.path.join(DATA, "meetings", "*.summary.json")):
    b = os.path.basename(sfp)[:-len(".summary.json")]
    if _pub is not None and b not in _pub:
        continue
    mfp = os.path.join(DATA, "meetings", b + ".meta.json")
    if not os.path.exists(mfp):
        continue
    try:
        s = json.load(open(sfp)); meta = json.load(open(mfp))
    except Exception:
        continue
    for ps in (s.get("projects") or []):
        proj_meetings[ps].append({"base": b, "date": meta.get("date", ""),
                                  "title": (meta.get("title") or "Meeting").strip()})
for v in proj_meetings.values():
    v.sort(key=lambda x: x["date"], reverse=True)

def md_esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()

def status_badge(st):
    b, label, _ = STATUS.get(st, ("•", st or "—", ""))
    return f"{b} {label}"

THIS_YEAR = date.today().year
def year_of(s):
    return int(s[:4]) if s and s[:4].isdigit() else 0

def is_featured(p):
    return p.get("status") == "active" or year_of(p.get("last_activity", "")) >= THIS_YEAR - RECENT_YEARS

def span(p):
    a, b = p.get("started", ""), p.get("last_activity", "")
    if a and b and a != b:
        return f"{a} → {b}"
    return a or b or ""

def thread_link(fn):
    """era-aware link to a related thread (in-wiki page if it has one, else external)."""
    t = num2thread.get(fn)
    if not t:
        return None
    title = md_esc(mask_text(t["title"]))[:70]
    if has_page(t):
        href = f"../threads/t/{slugify(t['title'], t['first_num'])}.md"
    else:
        href = t["first_url"]
    era = "Yahoo era" if t.get("source") == "yahoo" else "groups.io"
    return f"[{title}]({href}) — {t['count']} msg · {t['end'][:10]} · {era}"

# ---- per-project pages ----
written = []
for p in projects:
    slug = p["slug"]
    lines = [f"# {p['name']}", ""]
    meta = KIND_LABEL.get(p.get("kind", "project"), "") + " · " + status_badge(p.get("status", ""))
    if p.get("owners"):
        meta += " · **" + ("Owners" if len(p["owners"]) > 1 else "Owner") + ":** " + ", ".join(p["owners"])
    if span(p):
        meta += f" · {span(p)}"
    lines += [meta, ""]
    if p.get("summary"):
        lines += [f"*{p['summary']}*", ""]
    if p.get("review"):
        lines += ['!!! note "Needs confirmation"', f"    {p['review']}", ""]

    # links
    lines += ["## Links", ""]
    any_link = False
    for l in p.get("links", []):
        if l.get("url"):
            lines.append(f"- [{l.get('label','link')}]({l['url']})")
            any_link = True
        elif l.get("note"):
            lines.append(f"- _{l.get('label','link')} — link coming ({l['note']})_")
    if not any_link and not p.get("links"):
        lines.append("- _No external links yet._")
    lines.append("")

    if p.get("description"):
        lines += ["## About", "", p["description"], ""]

    # related discussions
    rels = [thread_link(fn) for fn in p.get("threads", [])]
    rels = [r for r in rels if r]
    if rels:
        lines += ["## Related discussions", ""]
        lines += [f"- {r}" for r in rels]
        lines.append("")

    # meetings (from AI meeting summaries that tagged this project)
    lines += ["## In the meetings", ""]
    mtgs = proj_meetings.get(slug, [])
    if mtgs:
        lines.append(f"Discussed in {len(mtgs)} meeting recap"
                     + ("s" if len(mtgs) != 1 else "") + ":")
        lines.append("")
        for mm in mtgs[:25]:
            lines.append(f"- [{pretty_date(mm['date'])} — {mm['title']}]"
                         f"(../meetings/{mm['base']}.md)")
        if len(mtgs) > 25:
            lines.append(f"- …and {len(mtgs) - 25} more")
    else:
        lines.append("_Not yet flagged in a meeting recap — the "
                     "[meeting recaps](../meetings/index.md) are searchable for mentions._")
    lines.append("")

    # topics
    tops = [f"[{topic_title.get(s, s)}](../topics/{s}.md)" for s in p.get("topics", []) if s in topic_title]
    if tops:
        lines += ["---", "", "**Topics:** " + " · ".join(tops), ""]

    with open(os.path.join(PDIR, f"{slug}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    written.append(p)

# ---- index page ----
def row(p):
    owners = (" — " + ", ".join(p["owners"])) if p.get("owners") else ""
    extra = f" · _{span(p)}_" if span(p) else ""
    return (f"- **[{p['name']}]({p['slug']}.md)** {status_badge(p.get('status',''))}{owners}  \n"
            f"  {p.get('summary','')}{extra}")

idx = ["# Community Projects", "",
       "A curated tracker of the hardware builds, software tools, reference knowledge, and "
       "preservation efforts the Timex/Sinclair community has produced — a starting point "
       "for newcomers and a lasting reference for everyone. Each entry links to the "
       "discussions behind it (and, soon, the meetings where much of the work is reported).", "",
       "**Status key:** " + " · ".join(f"{b} {label}" for b, label, _ in STATUS.values()), ""]

# a quick "what's hot" pointer across all kinds (names only, newest first)
active_now = sorted([p for p in written if is_featured(p)],
                    key=lambda p: p.get("last_activity", ""), reverse=True)
if active_now:
    idx += ["**🚀 Active right now:** "
            + " · ".join(f"[{p['name']}]({p['slug']}.md)" for p in active_now), ""]

# sections by kind; within a section, active/recent first then A–Z
for kind, emoji, label in KINDS:
    grp = [p for p in written if p.get("kind", "project") == kind]
    if not grp:
        continue
    grp.sort(key=lambda p: (not is_featured(p), p["name"].lower()))
    idx += [f"## {emoji} {label}", ""]
    idx += [row(p) for p in grp]
    idx.append("")

idx += ["---", "",
        "*This list is hand-maintained. Working on something that should be here, or "
        "spot something to fix? Mention it on the list or at a meeting.*"]
with open(os.path.join(PDIR, "index.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(idx))

# ---- patch mkdocs.yml nav: add Projects (after Highlights, else after Home) ----
mk = os.path.join(ROOT, "mkdocs.yml")
txt = open(mk).read()
if "projects/index.md" not in txt:
    if "  - Highlights: highlights.md\n" in txt:
        txt = txt.replace("  - Highlights: highlights.md\n",
                          "  - Highlights: highlights.md\n  - Projects: projects/index.md\n")
    else:
        txt = txt.replace("  - Home: index.md\n",
                          "  - Home: index.md\n  - Projects: projects/index.md\n")
    open(mk, "w").write(txt)

by_kind = {k: sum(1 for p in written if p.get("kind", "project") == k) for k, _, _ in KINDS}
print(f"projects: {len(written)} entries "
      f"({by_kind['project']} project / {by_kind['reference']} reference / "
      f"{by_kind['preservation']} preservation; {len(active_now)} active-now)")
for p in written:
    miss = [fn for fn in p.get("threads", []) if fn not in num2thread]
    if miss:
        print(f"  WARN {p['slug']}: thread first_nums not found: {miss}")
