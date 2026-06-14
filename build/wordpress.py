#!/usr/bin/env python3
"""Cross-publish the Community Projects to timexsinclair.com from the same data that
drives the GitHub archive (data/projects.json + the public meeting summaries).

Emits THREE things:
  docs/community-projects.json              -> deploys to GitHub Pages (CORS-open), the
                                               live data source the WordPress page fetches
  wordpress/community-projects-embed.html   -> PASTE-ONCE WordPress snippet (HTML+CSS+JS):
                                               fetches the JSON above and renders it, so the
                                               page auto-updates whenever the archive redeploys
  wordpress/community-projects.html         -> static no-JS snapshot (fallback if a security
                                               plugin strips <script> from Custom HTML blocks)

  python3 build/wordpress.py
"""
import os, re, json, glob, html
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
WP = os.path.join(ROOT, "wordpress")
DOCS = os.path.join(ROOT, "docs")
os.makedirs(WP, exist_ok=True)
GH = "https://timex-sinclair-projects.github.io/ts2068-list-archive"
JSON_URL = f"{GH}/community-projects.json"

STATUS = {"active": ("🟢", "Active"), "evergreen": ("🌲", "Evergreen"),
          "experimental": ("🧪", "Experimental"), "dormant": ("💤", "Dormant")}
KINDS = [("project", "🔧", "Projects"), ("reference", "📚", "Reference & findings"),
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
def slugify(s, n):
    s = re.sub(r"[^A-Za-z0-9]+", "-", (s or "").lower()).strip("-")[:60]
    return f"{s or 'thread'}-{n}"

projects = json.load(open(os.path.join(DATA, "projects.json")))["projects"]
topic_title = {d["slug"]: d["title"] for d in json.load(open(os.path.join(DATA, "topics_def.json")))}
threads = json.load(open(os.path.join(DATA, "threads.json")))
num2thread = {t["first_num"]: t for t in threads}
def has_page(t):
    return t["count"] >= 2 or t["attachment_count"] > 0 or t.get("source") == "yahoo"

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
            {"title": (meta.get("title") or "Meeting").strip(), "date": pdate(meta.get("date", "")),
             "_d": meta.get("date", ""), "url": f"{GH}/meetings/{b}/"})
for v in proj_meetings.values():
    v.sort(key=lambda x: x["_d"], reverse=True)
    for x in v:
        x.pop("_d", None)

def thread_rows(p):
    rows = []
    for fn in p.get("threads", []):
        t = num2thread.get(fn)
        if not t:
            continue
        url = (f"{GH}/threads/t/{slugify(t['title'], fn)}/" if has_page(t) else t["first_url"])
        rows.append({"title": t["title"][:80], "url": url, "count": t["count"],
                     "date": t["end"][:10], "era": "Yahoo era" if t.get("source") == "yahoo" else "groups.io"})
    return rows

# ---- render-ready data (shared by JSON + static HTML) ----
pdata = []
for p in projects:
    st_e, st_l = STATUS.get(p.get("status", ""), ("•", p.get("status", "")))
    pdata.append({
        "slug": p["slug"], "name": p["name"], "url": f"{GH}/projects/{p['slug']}/",
        "kind": p.get("kind", "project"), "status_emoji": st_e, "status_label": st_l,
        "owners": p.get("owners", []), "span": span(p), "last_activity": p.get("last_activity", ""),
        "featured": featured(p), "summary": p.get("summary", ""),
        "description": [x.strip() for x in (p.get("description", "") or "").split("\n\n") if x.strip()],
        "links": [{"label": l.get("label", "link"), "url": l["url"]} for l in p.get("links", []) if l.get("url")],
        "topics": [topic_title[t] for t in p.get("topics", []) if t in topic_title],
        "threads": thread_rows(p), "meetings": proj_meetings.get(p["slug"], []),
    })

payload = {"archive_url": f"{GH}/", "projects": pdata}
json.dump(payload, open(os.path.join(DOCS, "community-projects.json"), "w"), ensure_ascii=False)

# ---- shared CSS ----
STYLE = """<style>
/* Tuned for a DARK site background: white text, translucent boxes. Links are left
   unstyled so they use the site theme's default link color. */
.tsx-projects{max-width:60rem;margin:0 auto;line-height:1.55;color:#fff}
.tsx-projects a:where(:not(.wp-element-button)){color:var(--wp--style--color--link,inherit)}
.tsx-projects h2{margin:1.8rem 0 .6rem;border-bottom:2px solid rgba(255,255,255,.25);padding-bottom:.2rem;color:#fff}
.tsx-proj{margin:0 0 1.6rem;padding:1rem 1.2rem;border:1px solid rgba(255,255,255,.18);border-radius:8px;background:rgba(255,255,255,.05)}
.tsx-proj h3{margin:.1rem 0 .3rem;font-size:1.2rem;color:#fff}
.tsx-badge{font-size:.8rem;font-weight:600;white-space:nowrap;margin-left:.4rem}
.tsx-meta{margin:.1rem 0 .5rem;font-size:.9rem;color:rgba(255,255,255,.7)}
.tsx-summary{margin:.3rem 0 .6rem}
.tsx-proj details{margin:.4rem 0}
.tsx-proj summary{cursor:pointer;font-weight:600;font-size:.92rem;color:#fff}
.tsx-list{margin:.4rem 0 .4rem 1.2rem}
.tsx-list li{margin:.15rem 0;font-size:.92rem}
.tsx-projects .muted{color:rgba(255,255,255,.55);font-size:.85rem}
.tsx-active{margin:.4rem 0 1rem;font-size:.95rem}
.tsx-cta{margin:2rem 0 .5rem;padding:1rem;border-radius:8px;background:rgba(255,255,255,.08);text-align:center;font-size:1.05rem}
</style>"""

# ---- static (server-rendered) blocks, shared HTML builder ----
def E(s):
    return html.escape(s or "")
def block_html(p):
    o = [f'<div class="tsx-proj"><h3><a href="{p["url"]}">{E(p["name"])}</a> '
         f'<span class="tsx-badge">{p["status_emoji"]} {E(p["status_label"])}</span></h3>']
    meta = []
    if p["owners"]:
        meta.append(("Owners: " if len(p["owners"]) > 1 else "Owner: ") + E(", ".join(p["owners"])))
    if p["span"]:
        meta.append(E(p["span"]))
    if meta:
        o.append(f'<p class="tsx-meta">{" · ".join(meta)}</p>')
    if p["summary"]:
        o.append(f'<p class="tsx-summary"><em>{E(p["summary"])}</em></p>')
    for par in p["description"]:
        o.append(f"<p>{E(par)}</p>")
    if p["links"]:
        o.append("<p><strong>Links:</strong> "
                 + " · ".join(f'<a href="{E(l["url"])}">{E(l["label"])}</a>' for l in p["links"]) + "</p>")
    if p["threads"]:
        items = "".join(f'<li><a href="{E(t["url"])}">{E(t["title"])}</a> '
                        f'<span class="muted">— {t["count"]} msg · {E(t["date"])} · {E(t["era"])}</span></li>'
                        for t in p["threads"])
        o.append(f'<details><summary>Related discussions ({len(p["threads"])})</summary>'
                 f'<ul class="tsx-list">{items}</ul></details>')
    if p["meetings"]:
        items = "".join(f'<li><a href="{E(m["url"])}">{E(m["date"])} — {E(m["title"])}</a></li>'
                        for m in p["meetings"][:40])
        o.append(f'<details><summary>In the meetings ({len(p["meetings"])} recaps)</summary>'
                 f'<ul class="tsx-list">{items}</ul></details>')
    if p["topics"]:
        o.append(f'<p class="tsx-topics muted">Topics: {E(" · ".join(p["topics"]))}</p>')
    o.append("</div>")
    return "\n".join(o)

INTRO = ("<p>The Timex/Sinclair community's ongoing projects, reference knowledge, and "
         "preservation efforts — hardware builds, software tools, and the work of keeping "
         "this little corner of computing history alive. Each entry links into the "
         f'<a href="{GH}/">searchable archive</a> for the discussions and meetings behind it.</p>')
CTA = (f'<div class="tsx-cta">📚 <a href="{GH}/"><strong>Browse the full searchable archive →'
       '</strong></a><br><span class="muted">25 years of list discussion + meeting recaps</span></div>')

def body_html():
    parts = [INTRO]
    active = sorted([p for p in pdata if p["featured"]], key=lambda p: p["last_activity"], reverse=True)
    if active:
        parts.append('<p class="tsx-active"><strong>🚀 Active right now:</strong> '
                     + " · ".join(f'<a href="{p["url"]}">{E(p["name"])}</a>' for p in active) + "</p>")
    for kind, emoji, label in KINDS:
        grp = [p for p in pdata if p["kind"] == kind]
        if not grp:
            continue
        grp.sort(key=lambda p: (not p["featured"], p["name"].lower()))
        parts.append(f"<h2>{emoji} {E(label)}</h2>")
        parts += [block_html(p) for p in grp]
    parts.append(CTA)
    return "\n".join(parts)

static = f'<div class="tsx-projects">\n{STYLE}\n{body_html()}\n</div>\n'
open(os.path.join(WP, "community-projects.html"), "w", encoding="utf-8").write(static)

# ---- dynamic embed (paste once; fetches the JSON and renders) ----
embed = '<div class="tsx-projects" id="tsx-projects"><p>Loading projects…</p></div>\n' + STYLE + """
<script>
(function(){
  var SRC=""" + json.dumps(JSON_URL) + """;
  var KINDS=[["project","🔧","Projects"],["reference","📚","Reference & findings"],["preservation","🗄️","Preservation"]];
  function esc(s){var d=document.createElement('div');d.textContent=(s==null?'':String(s));return d.innerHTML;}
  function node(htmlStr){var t=document.createElement('template');t.innerHTML=htmlStr.trim();return t.content.firstChild;}
  function block(p){
    var h='<div class="tsx-proj"><h3><a href="'+esc(p.url)+'">'+esc(p.name)+'</a> <span class="tsx-badge">'+p.status_emoji+' '+esc(p.status_label)+'</span></h3>';
    var meta=[]; if(p.owners&&p.owners.length){meta.push((p.owners.length>1?'Owners: ':'Owner: ')+esc(p.owners.join(', ')));} if(p.span){meta.push(esc(p.span));}
    if(meta.length){h+='<p class="tsx-meta">'+meta.join(' · ')+'</p>';}
    if(p.summary){h+='<p class="tsx-summary"><em>'+esc(p.summary)+'</em></p>';}
    (p.description||[]).forEach(function(par){h+='<p>'+esc(par)+'</p>';});
    if(p.links&&p.links.length){h+='<p><strong>Links:</strong> '+p.links.map(function(l){return '<a href="'+esc(l.url)+'">'+esc(l.label)+'</a>';}).join(' · ')+'</p>';}
    if(p.threads&&p.threads.length){h+='<details><summary>Related discussions ('+p.threads.length+')</summary><ul class="tsx-list">'+p.threads.map(function(t){return '<li><a href="'+esc(t.url)+'">'+esc(t.title)+'</a> <span class="muted">— '+t.count+' msg · '+esc(t.date)+' · '+esc(t.era)+'</span></li>';}).join('')+'</ul></details>';}
    if(p.meetings&&p.meetings.length){h+='<details><summary>In the meetings ('+p.meetings.length+' recaps)</summary><ul class="tsx-list">'+p.meetings.map(function(m){return '<li><a href="'+esc(m.url)+'">'+esc(m.date)+' — '+esc(m.title)+'</a></li>';}).join('')+'</ul></details>';}
    if(p.topics&&p.topics.length){h+='<p class="tsx-topics muted">Topics: '+esc(p.topics.join(' · '))+'</p>';}
    return node(h+'</div>');
  }
  function render(data){
    var root=document.getElementById('tsx-projects'), P=data.projects, GH=data.archive_url; root.innerHTML='';
    root.appendChild(node("<p>The Timex/Sinclair community’s ongoing projects, reference knowledge, and preservation efforts — hardware builds, software tools, and the work of keeping this little corner of computing history alive. Each entry links into the <a href=\\""+esc(GH)+"\\">searchable archive</a> for the discussions and meetings behind it.</p>"));
    var active=P.filter(function(p){return p.featured;}).sort(function(a,b){return (b.last_activity||'').localeCompare(a.last_activity||'');});
    if(active.length){root.appendChild(node('<p class="tsx-active"><strong>🚀 Active right now:</strong> '+active.map(function(p){return '<a href="'+esc(p.url)+'">'+esc(p.name)+'</a>';}).join(' · ')+'</p>'));}
    KINDS.forEach(function(k){
      var grp=P.filter(function(p){return (p.kind||'project')===k[0];}).sort(function(a,b){return (a.featured===b.featured)?a.name.toLowerCase().localeCompare(b.name.toLowerCase()):(a.featured?-1:1);});
      if(!grp.length){return;}
      root.appendChild(node('<h2>'+k[1]+' '+esc(k[2])+'</h2>'));
      grp.forEach(function(p){root.appendChild(block(p));});
    });
    root.appendChild(node('<div class="tsx-cta">📚 <a href="'+esc(GH)+'"><strong>Browse the full searchable archive →</strong></a><br><span class="muted">25 years of list discussion + meeting recaps</span></div>'));
  }
  fetch(SRC).then(function(r){return r.json();}).then(render).catch(function(){
    document.getElementById('tsx-projects').innerHTML='<p>Couldn’t load the project list — <a href="'+SRC.replace(/community-projects\\.json$/,'')+'">browse it on the archive site →</a></p>';
  });
})();
</script>
"""
open(os.path.join(WP, "community-projects-embed.html"), "w", encoding="utf-8").write(embed)

print(f"wrote docs/community-projects.json ({len(pdata)} projects), "
      f"wordpress/community-projects-embed.html (dynamic), community-projects.html (static)")
