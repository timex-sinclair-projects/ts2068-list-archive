#!/usr/bin/env python3
"""Public Meetings layer — built from the AI summaries ONLY (the raw transcripts in
data/meetings/*.txt|vtt stay private and are never published).

Reads  data/meetings/<base>.meta.json     (date, title)
       data/meetings/<base>.summary.json   (summary_md, topics, projects, attendees, highlights)
Writes docs/meetings/index.md              (all meetings, newest first, by year)
       docs/meetings/<base>.md              (one summary page per meeting)
and patches mkdocs.yml nav to include "Meetings".

A meeting page cross-links to the project pages it touched (and those project pages
link back via build/projects.py's "In the meetings" section).
"""
import os, re, json, glob
from datetime import date as _date
from mask import mask_text

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
MDIR = os.path.join(DATA, "meetings")
DOCS = os.path.join(ROOT, "docs")
ODIR = os.path.join(DOCS, "meetings")
os.makedirs(ODIR, exist_ok=True)
# meetings.py owns docs/meetings/ entirely — clear stale pages (e.g. now-hidden
# meetings) so the published set always matches the current curation.
for _old in glob.glob(os.path.join(ODIR, "*.md")):
    os.remove(_old)

topic_title = {d["slug"]: d["title"] for d in json.load(open(os.path.join(DATA, "topics_def.json")))}
proj = {p["slug"]: p["name"] for p in json.load(open(os.path.join(DATA, "projects.json")))["projects"]}

# hand-curated name fixes (data/name_corrections.json) — whisper mishears member names
_NAMEFIX = []
_nf = os.path.join(DATA, "name_corrections.json")
if os.path.exists(_nf):
    for k, v in json.load(open(_nf)).items():
        if not k.startswith("_"):
            _NAMEFIX.append((re.compile(r"\b" + re.escape(k) + r"\b"), v))
def fixnames(s):
    for rx, v in _NAMEFIX:
        s = rx.sub(v, s)
    return s
def fix_attendees(names):
    seen, out = set(), []
    for a in names:
        a = fixnames(a)
        if a not in seen:
            seen.add(a); out.append(a)
    return out

MONTHS = ["", "January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]


def pretty_date(iso):
    try:
        y, m, d = (int(x) for x in iso.split("-"))
        return f"{MONTHS[m]} {d}, {y}"
    except Exception:
        return iso


def md_esc(s):
    return (s or "").replace("|", "\\|").strip()


# load every meeting that has BOTH a meta and a summary
meetings = []
for meta_fp in glob.glob(os.path.join(MDIR, "*.meta.json")):
    base = meta_fp[:-len(".meta.json")]
    sum_fp = base + ".summary.json"
    if not os.path.exists(sum_fp):
        continue
    meta = json.load(open(meta_fp))
    s = json.load(open(sum_fp))
    txt = base + ".txt"
    words = len(open(txt, encoding="utf-8").read().split()) if os.path.exists(txt) else 0
    meetings.append({
        "slug": os.path.basename(base),
        "date": meta.get("date", ""),
        "title": meta.get("title", "").strip() or "Meeting",
        "folder": meta.get("folder", ""),
        "words": words,
        "summary_md": fixnames(mask_text((s.get("summary_md") or "").strip())),
        "topics": [t for t in (s.get("topics") or []) if t in topic_title],
        "projects": [p for p in (s.get("projects") or []) if p in proj],
        "attendees": fix_attendees([mask_text(a) for a in (s.get("attendees") or [])]),
        "highlights": [fixnames(mask_text(h)) for h in (s.get("highlights") or [])],
    })

# ---- curation: data/meetings.json is hand-editable (titles + visibility) ----
# Each entry {base, date, title, public}. EDIT THIS FILE to rename a meeting or hide
# it (public:false). meetings.py auto-adds any new meeting (default-hiding empty
# transcripts and non-public side meetings), and never overwrites your edits.
CURATION = os.path.join(DATA, "meetings.json")
cur = {}
if os.path.exists(CURATION):
    for e in json.load(open(CURATION)):
        cur[e["base"]] = e
JUNK = ("ts pico team", "personal meeting room", "david anderson's zoom meeting",
        "david & joao")
for m in meetings:
    e = cur.get(m["slug"])
    if e is None:        # new meeting -> sensible default, then it's yours to edit
        default_public = m["words"] >= 200 and not any(j in m["folder"].lower() for j in JUNK)
        e = {"base": m["slug"], "date": m["date"], "title": m["title"], "public": default_public}
        cur[m["slug"]] = e
    m["title"] = e.get("title") or m["title"]      # title override wins
    m["public"] = bool(e.get("public", True))
json.dump(sorted(cur.values(), key=lambda x: x.get("date", ""), reverse=True),
          open(CURATION, "w"), ensure_ascii=False, indent=1)

meetings = [m for m in meetings if m["public"]]    # publish only public meetings
meetings.sort(key=lambda m: m["date"], reverse=True)

# ---- match each meeting to its YouTube video (date ±1 day, exact preferred, 1:1) ----
def _d(iso):
    try:
        y, m, dd = (int(x) for x in iso.split("-")); return _date(y, m, dd)
    except Exception:
        return None
yt_path = os.path.join(DATA, "youtube.json")
vids = []
if os.path.exists(yt_path):
    for v in json.load(open(yt_path)):
        dd = _d(v.get("date", ""))
        if dd:
            vids.append({"d": dd, "id": v["video_id"]})
used = set()
for m in sorted(meetings, key=lambda m: m["date"]):   # chronological for stable assignment
    md = _d(m["date"])
    if not md:
        continue
    best = None
    for i, v in enumerate(vids):
        if i in used:
            continue
        delta = abs((v["d"] - md).days)
        if delta <= 1 and (best is None or delta < best[1]):
            best = (i, delta)
    if best is not None:
        used.add(best[0]); m["youtube"] = vids[best[0]]["id"]
n_yt = sum(1 for m in meetings if m.get("youtube"))

# ---- per-meeting pages ----
for m in meetings:
    lines = [f"# {m['title']} — {pretty_date(m['date'])}", ""]
    if m.get("youtube"):
        lines += [f"**[:material-youtube: Watch on YouTube](https://youtu.be/{m['youtube']})**", ""]
    if m["attendees"]:
        lines += ["*" + ", ".join(md_esc(a) for a in m["attendees"][:30]) + "*", ""]
    if m["summary_md"]:
        lines += [m["summary_md"], ""]
    if m["highlights"]:
        lines += ["## Highlights", ""] + [f"- {md_esc(h)}" for h in m["highlights"]] + [""]
    foot = []
    if m["projects"]:
        foot.append("**Projects discussed:** "
                    + " · ".join(f"[{md_esc(proj[p])}](../projects/{p}.md)" for p in m["projects"]))
    if m["topics"]:
        foot.append("**Topics:** "
                    + " · ".join(f"[{topic_title[t]}](../topics/{t}.md)" for t in m["topics"]))
    if foot:
        lines += ["---", ""] + foot + [""]
    lines.append("> Summary generated from the meeting recording; the full transcript is "
                 "kept in the group's private archive.")
    with open(os.path.join(ODIR, m["slug"] + ".md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

# ---- index (by year, newest first) ----
from collections import defaultdict
by_year = defaultdict(list)
for m in meetings:
    by_year[m["date"][:4] or "undated"].append(m)
years = sorted((y for y in by_year), reverse=True)
idx = ["# Meeting Recaps", "",
       f"Summaries of the **{len(meetings)}** Timex/Sinclair Online User Group meetings "
       f"(monthly Zoom calls). Each recap captures the project updates, technical answers, "
       f"demos, and announcements from that meeting. *(Full recordings/transcripts are kept "
       f"in the group's private archive.)*", ""]
for y in years:
    idx += [f"## {y}", ""]
    for m in sorted(by_year[y], key=lambda m: m["date"], reverse=True):
        teaser = (" — " + md_esc(m["highlights"][0])) if m["highlights"] else ""
        tags = ""
        if m["projects"]:
            tags = "  ·  " + ", ".join(proj[p] for p in m["projects"][:4])
        yt = f"  [:material-youtube:](https://youtu.be/{m['youtube']})" if m.get("youtube") else ""
        idx.append(f"- **[{pretty_date(m['date'])} — {md_esc(m['title'])}]({m['slug']}.md)**{yt}{teaser}{tags}")
    idx.append("")
with open(os.path.join(ODIR, "index.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(idx))

# ---- patch mkdocs.yml nav: add Meetings (after Projects, else after Highlights/Home) ----
mk = os.path.join(ROOT, "mkdocs.yml")
txt = open(mk).read()
if "meetings/index.md" not in txt:
    for anchor in ("  - Projects: projects/index.md\n",
                   "  - Highlights: highlights.md\n",
                   "  - Home: index.md\n"):
        if anchor in txt:
            txt = txt.replace(anchor, anchor + "  - Meetings: meetings/index.md\n")
            break
    open(mk, "w").write(txt)

# meeting-count per project (for build/projects.py to consume if it wishes)
proj_meetings = defaultdict(list)
for m in meetings:
    for p in m["projects"]:
        proj_meetings[p].append(m["slug"])
json.dump(proj_meetings, open(os.path.join(MDIR, "_project_meetings.json"), "w"), indent=0)

print(f"meetings: {len(meetings)} pages, {len(years)} years "
      f"({years[-1] if years else '-'}..{years[0] if years else '-'})")
print(f"meetings tagged with >=1 project: {sum(1 for m in meetings if m['projects'])}")
print(f"meetings linked to a YouTube video: {n_yt}/{len(meetings)}")
