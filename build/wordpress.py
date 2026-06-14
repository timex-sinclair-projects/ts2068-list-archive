#!/usr/bin/env python3
"""Generate a self-contained 'Community Projects' HTML page for timexsinclair.com
from the same data that drives the GitHub archive (data/projects.json + the meeting
summaries). Full project write-ups live on the page; the exhaustive related-discussion
and meeting lists are tucked into <details> blocks that deep-link into the GitHub site.

Output: wordpress/community-projects.html  — paste into a WordPress "Custom HTML" block
(or the Classic editor). Styling is scoped to .tsx-projects so it won't fight the theme.

  python3 build/wordpress.py
"""
import os, re, json, glob, html
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "wordpress")
os.makedirs(OUT, exist_ok=True)
GH = "https://timex-sinclair-projects.github.io/ts2068-list-archive"

STATUS = {"active": ("🟢", "Active"), "evergreen": ("🌲", "Evergreen"),
          "experimental": ("🧪", "Experimental"), "dormant": ("💤", "Dormant")}
KINDS = [("project", "🔧", "Projects"), ("reference", "📚", "Reference &amp; findings"),
         ("preservation", "🗄️", "Preservation")]
_MONTHS = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def pdate(iso):
    try:
        y, m, d = (int(x) for x in iso.split("-")); return f"{_MONTHS[m]} {d}, {y}"
    except Exception:
        return iso
def span(p):
    a, b = p.get("started", ""), p.get("last_activity", "")
    return f"{a} → {b}" if a and b and a != b else (a or b or "")
def yr(s):
    return int(s[:4]) if s and s[:4].isdigit() else 0
def featured(p):
    return p.get("status") == "active" or yr(p.get("last_activity", "")) >= date.today().year - 1
def e(s):
    return html.escape(s or "")
def slugify(s, n):
    s = re.sub(r"[^A-Za-z0-9]+", "-", (s or "").lower()).strip("-")[:60]
    return f"{s or 'thread'}-{n}"

projects = json.load(open(os.path.join(DATA, "projects.json")))["projects"]
topic_title = {d["slug"]: d["title"] for d in json.load(open(os.path.join(DATA, "topics_def.json")))}
threads = json.load(open(os.path.join(DATA, "threads.json")))
num2thread = {t["first_num"]: t for t in threads}
def has_page(t):
    return t["count"] >= 2 or t["attachment_count"] > 0 or t.get("source") == "yahoo"

# public meetings per project (respect data/meetings.json visibility)
pub = None
mcur = os.path.join(DATA, "meetings.json")
if os.path.exists(mcur):
    pub = {x["base"] for x in json.load(open(mcur)) if x.get("public", True)}
proj_meetings = {}
for sfp in glob.glob(os.path.join(DATA, "meetings", "*.summary.json")):
    b = os.path.basename(sfp)[:-len(".summary.json")]
    if pub is not None and b not in pub:
        continue
    mfp = os.path.join(DATA, "meetings", b + ".meta.json")
    if not os.path.exists(mfp):
        continue
    try:
        s = json.load(open(sfp)); meta = json.load(open(mfp))
    except Exception:
        continue
    for ps in (s.get("projects") or []):
        proj_meetings.setdefault(ps, []).append(
            {"base": b, "date": meta.get("date", ""), "title": (meta.get("title") or "Meeting").strip()})
for v in proj_meetings.values():
    v.sort(key=lambda x: x["date"], reverse=True)

def thread_li(fn):
    t = num2thread.get(fn)
    if not t:
        return None
    url = (f"{GH}/threads/t/{slugify(t['title'], fn)}/" if has_page(t) else t["first_url"])
    era = "Yahoo era" if t.get("source") == "yahoo" else "groups.io"
    return (f'<li><a href="{url}">{e(t["title"][:80])}</a> '
            f'<span class="muted">— {t["count"]} msg · {e(t["end"][:10])} · {era}</span></li>')

def render(p):
    slug = p["slug"]
    badge_e, badge_t = STATUS.get(p.get("status", ""), ("•", p.get("status", "")))
    out = ['<div class="tsx-proj">']
    out.append(f'<h3><a href="{GH}/projects/{slug}/">{e(p["name"])}</a> '
               f'<span class="tsx-badge">{badge_e} {badge_t}</span></h3>')
    meta = []
    if p.get("owners"):
        meta.append(("Owner: " if len(p["owners"]) == 1 else "Owners: ") + e(", ".join(p["owners"])))
    if span(p):
        meta.append(e(span(p)))
    if meta:
        out.append(f'<p class="tsx-meta">{" · ".join(meta)}</p>')
    if p.get("summary"):
        out.append(f'<p class="tsx-summary"><em>{e(p["summary"])}</em></p>')
    if p.get("description"):
        for para in p["description"].split("\n\n"):
            out.append(f"<p>{e(para.strip())}</p>")
    links = [l for l in p.get("links", []) if l.get("url")]
    if links:
        out.append("<p><strong>Links:</strong> "
                   + " · ".join(f'<a href="{e(l["url"])}">{e(l.get("label", "link"))}</a>' for l in links)
                   + "</p>")
    # related discussions (collapsible, deep-links to the archive)
    rels = [li for li in (thread_li(fn) for fn in p.get("threads", [])) if li]
    if rels:
        out.append(f"<details><summary>Related discussions ({len(rels)})</summary>"
                   f'<ul class="tsx-list">{"".join(rels)}</ul></details>')
    # meetings (collapsible)
    mtgs = proj_meetings.get(slug, [])
    if mtgs:
        items = "".join(f'<li><a href="{GH}/meetings/{m["base"]}/">{pdate(m["date"])} — {e(m["title"])}</a></li>'
                        for m in mtgs[:40])
        out.append(f"<details><summary>In the meetings ({len(mtgs)} recaps)</summary>"
                   f'<ul class="tsx-list">{items}</ul></details>')
    tops = [topic_title[t] for t in p.get("topics", []) if t in topic_title]
    if tops:
        out.append(f'<p class="tsx-topics muted">Topics: {e(" · ".join(tops))}</p>')
    out.append("</div>")
    return "\n".join(out)

STYLE = """<style>
.tsx-projects{max-width:60rem;margin:0 auto;line-height:1.55}
.tsx-projects h2{margin:1.8rem 0 .6rem;border-bottom:2px solid #ddd;padding-bottom:.2rem}
.tsx-proj{margin:0 0 1.6rem;padding:1rem 1.2rem;border:1px solid #e3e3e3;border-radius:8px;background:#fafafa}
.tsx-proj h3{margin:.1rem 0 .3rem;font-size:1.2rem}
.tsx-badge{font-size:.8rem;font-weight:600;white-space:nowrap;margin-left:.4rem}
.tsx-meta{margin:.1rem 0 .5rem;font-size:.9rem;color:#555}
.tsx-summary{margin:.3rem 0 .6rem}
.tsx-proj details{margin:.4rem 0}
.tsx-proj summary{cursor:pointer;font-weight:600;font-size:.92rem}
.tsx-list{margin:.4rem 0 .4rem 1.2rem}
.tsx-list li{margin:.15rem 0;font-size:.92rem}
.tsx-projects .muted{color:#777;font-size:.85rem}
.tsx-active{margin:.4rem 0 1rem;font-size:.95rem}
.tsx-cta{margin:2rem 0 .5rem;padding:1rem;border-radius:8px;background:#eef;text-align:center;font-size:1.05rem}
</style>"""

html_parts = ['<div class="tsx-projects">', STYLE,
    "<p>The Timex/Sinclair community's ongoing projects, reference knowledge, and "
    "preservation efforts — hardware builds, software tools, and the work of keeping "
    "this little corner of computing history alive. Each entry links into the "
    f'<a href="{GH}/">searchable archive</a> for the discussions and meetings behind it.</p>']

active = sorted([p for p in projects if featured(p)], key=lambda p: p.get("last_activity", ""), reverse=True)
if active:
    html_parts.append('<p class="tsx-active"><strong>🚀 Active right now:</strong> '
        + " · ".join(f'<a href="{GH}/projects/{p["slug"]}/">{e(p["name"])}</a>' for p in active) + "</p>")
for kind, emoji, label in KINDS:
    grp = [p for p in projects if p.get("kind", "project") == kind]
    if not grp:
        continue
    grp.sort(key=lambda p: (not featured(p), p["name"].lower()))
    html_parts.append(f"<h2>{emoji} {label}</h2>")
    html_parts += [render(p) for p in grp]
html_parts.append(f'<div class="tsx-cta">📚 <a href="{GH}/"><strong>Browse the full searchable '
                  "archive →</strong></a><br><span class=\"muted\">25 years of list discussion + "
                  "meeting recaps</span></div>")
html_parts.append("</div>")

dest = os.path.join(OUT, "community-projects.html")
open(dest, "w", encoding="utf-8").write("\n".join(html_parts))
print(f"wrote {dest}  ({len(projects)} projects, {sum(len(v) for v in proj_meetings.values())} meeting links)")
