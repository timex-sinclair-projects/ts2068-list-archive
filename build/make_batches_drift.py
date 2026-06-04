#!/usr/bin/env python3
"""Build RICH classification batches for drift-prone threads (>=6 messages).

Each thread record samples across the whole arc (opening + spaced middle + end +
all distinct subject lines), with message NUMBERS, so the classifier can multi-tag
a thread that drifts and point to the message where a sub-topic begins.

Output: data/cls2/dbatch_NNN.json  (prints batch count)
"""
import os, json, re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(DATA, "cls2")
os.makedirs(OUT, exist_ok=True)
MIN_MSGS = 6
BATCH = 22

threads = json.load(open(os.path.join(DATA, "threads.json")))
bodies = {}
for line in open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8"):
    m = json.loads(line)
    bodies[m["index"]] = m["body"]

def norm(s):
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"(?i)^\s*(re|fwd|fw|aw|sv)\s*(\[\d+\])?\s*:\s*", "", s)
        s = re.sub(r"(?i)^\s*\[ts2068\]\s*", "", s)
    return s.strip()

def clean(b):
    out = []
    for ln in b.splitlines():
        s = ln.strip()
        if s.startswith(">") or re.match(r"^On .*wrote:$", s) or re.match(r"^(From|Sent|To|Subject|Date):", s):
            continue
        out.append(ln)
    return re.sub(r"\s+", " ", " ".join(out)).strip()

def sample_indices(n, k=8):
    if n <= k:
        return list(range(n))
    idx = {0, 1, n - 2, n - 1}
    mid = k - len(idx)
    for j in range(1, mid + 1):
        idx.add(round(j * (n - 1) / (mid + 1)))
    return sorted(idx)

rows = []
for tid, t in enumerate(threads):
    if t["count"] < MIN_MSGS:
        continue
    msgs = t["messages"]
    subs = [s for s, _ in Counter(norm(m["subject"]) for m in msgs).most_common()]
    samples = []
    for i in sample_indices(len(msgs)):
        m = msgs[i]
        samples.append({
            "num": m["num"],
            "pos": f"{i+1}/{len(msgs)}",
            "from": m["from"][:40],
            "text": clean(bodies.get(m["index"], ""))[:320],
        })
    rows.append({
        "tid": tid,
        "title": t["title"][:140],
        "count": t["count"],
        "year": t["end"][:4],
        "subjects": subs[:8],
        "samples": samples,
    })

n = 0
for i in range(0, len(rows), BATCH):
    json.dump(rows[i:i+BATCH],
              open(os.path.join(OUT, f"dbatch_{n:03d}.json"), "w", encoding="utf-8"),
              ensure_ascii=False)
    n += 1
print(f"threads >= {MIN_MSGS} msgs: {len(rows)}  batches: {n}")
