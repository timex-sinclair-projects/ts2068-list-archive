#!/usr/bin/env python3
"""Propose NEW community projects for the tracker by scanning discussions.

The archive's project tracker (data/projects.json) is hand-curated, so projects that
get discussed on the list or in meetings but never added slip through. This finds
candidates and writes them to data/project_proposals.json for review (in the updater
app's Proposals tab) — it never edits projects.json itself.

Corpus is compact on purpose: each thread is reduced to its AI one-liner (title + blurb
+ topics + interest, from data/topic_index.json) and each meeting to its summary, so a
scan is cheap. Mirrors the classify_bulk pattern:

  python3 build/propose_projects.py chunks --all          # whole corpus (backlog scan)
  python3 build/propose_projects.py chunks --recent 14     # last 14 days (weekly run)
  # ... run build/propose_one.sh on each data/proposals/chunk_*.json (see propose_projects.sh)
  python3 build/propose_projects.py merge                  # dedupe + filter -> project_proposals.json

Merge suppresses anything already tracked in projects.json and any proposal the user has
already accepted or dismissed, and preserves first_seen for still-pending ones.
"""
import os, sys, json, re, glob, argparse, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
CHUNKS = os.path.join(DATA, "proposals", "chunks")
PROPOSALS = os.path.join(DATA, "project_proposals.json")
THREAD_PER_CHUNK = 55
MEET_PER_CHUNK = 7

# Threads worth considering as project evidence: substantial or high-value ones.
MIN_INTEREST = 2          # interest==2 == "technical solution / project result"
MIN_COUNT = 6             # or a sustained thread (>= 6 messages)


def _norm(s):
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def _load_index():
    try:
        return json.load(open(os.path.join(DATA, "topic_index.json")))["threads"]
    except Exception:
        return {}


def _meeting_meta():
    """base -> (date, title) from data/meetings.json (for dates + display titles)."""
    meta = {}
    try:
        for m in json.load(open(os.path.join(DATA, "meetings.json"))).get("meetings", []):
            meta[m["base"]] = (m.get("date", ""), m.get("title", m["base"]))
    except Exception:
        pass
    return meta


def build_chunks(scope_all, days):
    os.makedirs(CHUNKS, exist_ok=True)
    for f in glob.glob(os.path.join(CHUNKS, "*.json")):
        os.remove(f)
    for f in glob.glob(os.path.join(DATA, "proposals", "pout_*.json")):
        os.remove(f)

    cutoff = None
    if not scope_all:
        cutoff = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()

    threads = json.load(open(os.path.join(DATA, "threads.json")))
    index = _load_index()
    tdocs = []
    for t in threads:
        fn = t["first_num"]
        rec = index.get(str(fn), {})
        interest = rec.get("interest", 0)
        count = t.get("count", 0)
        if not (interest >= MIN_INTEREST or count >= MIN_COUNT):
            continue
        if cutoff and (t.get("end", "")[:10] < cutoff):
            continue
        blurb = rec.get("blurb", "")
        topics = ",".join(rec.get("topics", []))
        year = (t.get("end") or t.get("start") or "")[:4]
        tdocs.append(f"#{fn} ({year}, {count}msg, interest {interest}) "
                     f"{t['title'][:120]} — {blurb} [topics: {topics}]")

    meta = _meeting_meta()
    mdocs = []
    for f in sorted(glob.glob(os.path.join(DATA, "meetings", "*.summary.json"))):
        base = os.path.basename(f)[:-len(".summary.json")]
        date, title = meta.get(base, (base[:10], base))
        if cutoff and date and date < cutoff:
            continue
        try:
            s = json.load(open(f))
        except Exception:
            continue
        hl = " · ".join(s.get("highlights", [])[:6])
        mdocs.append(f'MEETING {date} "{title}" [already-linked projects: '
                     f'{",".join(s.get("projects", []))}]\n'
                     f'{(s.get("summary_md") or "")[:900]}\nHighlights: {hl}')

    existing = [{"slug": p["slug"], "name": p.get("name", ""), "summary": p.get("summary", "")}
                for p in json.load(open(os.path.join(DATA, "projects.json")))["projects"]]

    n = 0
    for i in range(0, len(tdocs), THREAD_PER_CHUNK):
        _dump_chunk(n, existing, tdocs[i:i + THREAD_PER_CHUNK]); n += 1
    for i in range(0, len(mdocs), MEET_PER_CHUNK):
        _dump_chunk(n, existing, mdocs[i:i + MEET_PER_CHUNK]); n += 1

    scope = "ALL" if scope_all else f"last {days} days"
    print(f"corpus [{scope}]: {len(tdocs)} threads + {len(mdocs)} meetings -> {n} chunk(s)")
    return n


def _dump_chunk(n, existing, docs):
    json.dump({"existing_projects": existing, "docs": docs},
              open(os.path.join(CHUNKS, f"chunk_{n:03d}.json"), "w", encoding="utf-8"),
              ensure_ascii=False)


def merge():
    projects = json.load(open(os.path.join(DATA, "projects.json")))["projects"]
    taken = {_norm(p["slug"]) for p in projects} | {_norm(p.get("name", "")) for p in projects}

    prev = {"proposals": []}
    if os.path.exists(PROPOSALS):
        try:
            prev = json.load(open(PROPOSALS))
        except Exception:
            pass
    # Suppress anything already acted on; remember when a pending one was first seen.
    suppressed = {_norm(p["slug"]) for p in prev["proposals"] if p.get("status") in ("accepted", "dismissed")}
    first_seen = {_norm(p["slug"]): p.get("first_seen") for p in prev["proposals"]}

    merged = {}
    for f in sorted(glob.glob(os.path.join(DATA, "proposals", "pout_*.json"))):
        try:
            cands = json.load(open(f)).get("proposals", [])
        except Exception:
            continue
        for c in cands:
            slug = (c.get("slug") or "").strip()
            key = _norm(slug) or _norm(c.get("name", ""))
            if not key or key in taken or key in suppressed:
                continue
            if key in merged:
                m = merged[key]
                m["threads"] = sorted(set(m["threads"]) | set(c.get("threads", [])))
                m["meetings"] = sorted(set(m["meetings"]) | set(c.get("meetings", [])))
                rank = {"low": 0, "med": 1, "high": 2}
                if rank.get(c.get("confidence"), 0) > rank.get(m["confidence"], 0):
                    m["confidence"] = c.get("confidence", m["confidence"])
            else:
                merged[key] = {
                    "slug": slug,
                    "name": c.get("name", slug),
                    "kind": c.get("kind", "project"),
                    "summary": c.get("summary", ""),
                    "owners": c.get("owners", []),
                    "threads": sorted(set(c.get("threads", []))),
                    "meetings": sorted(set(c.get("meetings", []))),
                    "confidence": c.get("confidence", "low"),
                    "rationale": c.get("rationale", ""),
                    "status": "pending",
                    "first_seen": first_seen.get(key) or datetime.date.today().isoformat(),
                }

    # Keep the user's already-acted-on records so they stay suppressed next run.
    kept = [p for p in prev["proposals"] if p.get("status") in ("accepted", "dismissed")]
    out = {"generated": datetime.date.today().isoformat(),
           "proposals": kept + sorted(merged.values(),
                                      key=lambda p: ({"high": 0, "med": 1, "low": 2}.get(p["confidence"], 3),
                                                     p["name"].lower()))}
    tmp = PROPOSALS + ".tmp"
    json.dump(out, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    os.replace(tmp, PROPOSALS)
    pend = sum(1 for p in out["proposals"] if p.get("status") == "pending")
    print(f"merged -> {PROPOSALS}: {pend} pending proposal(s) ({len(kept)} already acted on)")
    for p in out["proposals"]:
        if p.get("status") == "pending":
            print(f"  [{p['confidence']:>4}] {p['slug']}: {p['name']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("chunks")
    g = c.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--recent", type=int, metavar="DAYS")
    sub.add_parser("merge")
    a = ap.parse_args()
    if a.cmd == "chunks":
        build_chunks(a.all, a.recent)
    else:
        merge()
