#!/usr/bin/env python3
"""Write classification batches for the AI topic workflow.

data/cls/batch_NNN.json : list of {tid, title, count, year, starter, snippet}
tid = index into data/threads.json. Prints the batch count (for the workflow args).
"""
import os, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
CLS = os.path.join(DATA, "cls")
os.makedirs(CLS, exist_ok=True)
BATCH = 28

threads = json.load(open(os.path.join(DATA, "threads.json")))
firstbody = {}
for line in open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8"):
    m = json.loads(line)
    if m["index"] not in firstbody:
        firstbody[m["index"]] = m["body"]

def snippet(t):
    idx = t["messages"][0]["index"]
    b = firstbody.get(idx, "")
    b = "\n".join(l for l in b.splitlines() if not l.strip().startswith(">"))
    b = re.sub(r"\s+", " ", b).strip()
    return b[:450]

rows = []
for tid, t in enumerate(threads):
    rows.append({
        "tid": tid,
        "title": t["title"][:140],
        "count": t["count"],
        "year": t["end"][:4],
        "starter": (t["participants"][0] if t["participants"] else "")[:30],
        "snippet": snippet(t),
    })

n = 0
for i in range(0, len(rows), BATCH):
    with open(os.path.join(CLS, f"batch_{n:03d}.json"), "w", encoding="utf-8") as f:
        json.dump(rows[i:i+BATCH], f, ensure_ascii=False)
    n += 1
print(n)
