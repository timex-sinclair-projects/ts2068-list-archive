#!/usr/bin/env python3
"""Net-new detection: which threads need (re)classification this cycle.

A thread needs work if its first_num isn't in data/topic_index.json (NEW) or its
message count changed since it was indexed (GROWN — its topics/interest may shift).
Emits a rich classification batch keyed by first_num (stable), plus the topics those
threads currently carry (so the caller knows which topic pages to re-summarize).

  python3 build/find_new.py            # net-new/changed only (the weekly cadence)
  python3 build/find_new.py --all 6    # FULL re-classify: every thread with >= 6 msgs
                                       #   (drift pass — feeds build/reclassify_all.sh)
Writes data/netnew/{batch.json, old_topics.json}; prints the count.
"""
import os, sys, json, re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(DATA, "netnew")
os.makedirs(OUT, exist_ok=True)

ALL = "--all" in sys.argv[1:]                                  # re-classify everything,
MIN_MSGS = next((int(a) for a in sys.argv[1:] if a.isdigit()), 0)  # gated by msg count

threads = json.load(open(os.path.join(DATA, "threads.json")))
index = json.load(open(os.path.join(DATA, "topic_index.json")))["threads"]
bodies = {}
for line in open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8"):
    m = json.loads(line)
    if m["index"] not in bodies:
        bodies[m["index"]] = m["body"]

def norm(s):
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"(?i)^\s*(re|fwd|fw|aw|sv)\s*(\[\d+\])?\s*:\s*", "", s)
        s = re.sub(r"(?i)^\s*\[ts2068\]\s*", "", s)
    return s.strip()

def clean(b):
    out = [l for l in b.splitlines()
           if not l.strip().startswith(">")
           and not re.match(r"^(On .*wrote:|From|Sent|To|Subject|Date):", l.strip())]
    return re.sub(r"\s+", " ", " ".join(out)).strip()

def sample_indices(n, k=8):
    if n <= k:
        return list(range(n))
    idx = {0, 1, n - 2, n - 1}
    for j in range(1, k - len(idx) + 1):
        idx.add(round(j * (n - 1) / (k - len(idx) + 1)))
    return sorted(idx)

batch, old_topics = [], {}
for t in threads:
    fn = t["first_num"]
    rec = index.get(str(fn))
    if ALL:
        if t["count"] < MIN_MSGS:
            continue                   # below the drift threshold — skip
    elif rec is not None and rec.get("msg_count") == t["count"]:
        continue                       # already classified, unchanged
    if rec:
        old_topics[str(fn)] = rec.get("topics", [])
    msgs = t["messages"]
    samples = [{"num": m["num"], "pos": f"{i+1}/{len(msgs)}", "from": m["from"][:40],
                "text": clean(bodies.get(m["index"], ""))[:320]}
               for i in sample_indices(len(msgs))]
    batch.append({"fn": fn, "title": t["title"][:140], "count": t["count"],
                  "subjects": [s for s, _ in Counter(norm(m["subject"]) for m in msgs).most_common()][:8],
                  "samples": samples})

json.dump(batch, open(os.path.join(OUT, "batch.json"), "w", encoding="utf-8"), ensure_ascii=False)
json.dump(old_topics, open(os.path.join(OUT, "old_topics.json"), "w", encoding="utf-8"), ensure_ascii=False)
mode = f"ALL >= {MIN_MSGS} msgs (full re-classify)" if ALL else "net-new / changed"
print(f"threads needing (re)classification [{mode}]: {len(batch)}")
for r in batch[:15]:
    print(f"  #{r['fn']} ({r['count']} msg) {r['title'][:50]}")
