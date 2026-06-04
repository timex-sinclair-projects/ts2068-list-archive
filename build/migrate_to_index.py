#!/usr/bin/env python3
"""One-time migration: convert tid-keyed classifications (data/cls, data/cls2)
into a STABLE meta index keyed by thread first_num.

tids were positions in the threads.json that existed at classification time
(commit e129f73). We pass that old threads.json so each tid maps to a stable
first_num. Output: data/topic_index.json — the authoritative AI state going forward.

  python3 build/migrate_to_index.py /tmp/old_threads.json
"""
import os, json, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
old_threads = json.load(open(sys.argv[1]))

def load(sub):
    recs = {}
    for fp in sorted(glob.glob(os.path.join(DATA, sub, "out_*.json"))):
        try:
            obj = json.load(open(fp))
        except Exception:
            continue
        for row in obj.get("results", []):
            tid = row.get("tid")
            if isinstance(tid, int) and 0 <= tid < len(old_threads):
                recs[tid] = row
    return recs

base = load("cls")
drift = load("cls2")                 # overrides per tid
merged = {**base, **drift}

index = {}
for tid, row in merged.items():
    t = old_threads[tid]
    fn = str(t["first_num"])
    anchors = {}
    for a in row.get("anchors", []) or []:
        if a.get("topic") and isinstance(a.get("num"), int):
            anchors[a["topic"]] = a["num"]
    index[fn] = {
        "topics": [s for s in (row.get("topics") or [])],
        "interest": int(row.get("interest", 0) or 0),
        "blurb": row.get("blurb", ""),
        "anchors": anchors,
        "msg_count": t["count"],
    }

out = {"version": 1, "threads": index}
with open(os.path.join(DATA, "topic_index.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=0)

print(f"migrated {len(index)} threads into data/topic_index.json")
# sanity check
ts1510 = index.get("5854")
print("TS1510 (first_num 5854):", ts1510["topics"] if ts1510 else "MISSING",
      "| anchors:", ts1510["anchors"] if ts1510 else "-")
