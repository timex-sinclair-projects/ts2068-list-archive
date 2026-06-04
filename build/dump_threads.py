#!/usr/bin/env python3
"""Dump content for a set of threads, for a topic-summary agent.

Usage: python3 build/dump_threads.py <tid,tid,...>
Prints, per thread (largest first, capped): title, groups.io url, date span,
and the first ~3 non-quoted messages (capped). tid = index into threads.json.
"""
import os, json, sys, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
threads = json.load(open(os.path.join(DATA, "threads.json")))
bodies = {}
for line in open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8"):
    m = json.loads(line)
    bodies[m["index"]] = m["body"]

def clean(b):
    out = []
    for ln in b.splitlines():
        s = ln.strip()
        if s.startswith(">"):
            continue
        if re.match(r"^On .*wrote:$", s) or re.match(r"^-{3,}.*wrote", s):
            continue
        if re.match(r"^(From|Sent|To|Subject|Date):", s):
            continue
        out.append(ln)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()

def sample_indices(n, k=6):
    if n <= k:
        return list(range(n))
    idx = {0, 1, n - 2, n - 1}
    mid = k - len(idx)
    for j in range(1, mid + 1):
        idx.add(round(j * (n - 1) / (mid + 1)))
    return sorted(idx)

tids = [int(x) for x in sys.argv[1].split(",") if x.strip() != ""]
tids = sorted(set(tids), key=lambda i: -threads[i]["count"])[:22]
for tid in tids:
    t = threads[tid]
    print(f"\n##### THREAD {tid}: {t['title']}  ({t['count']} msgs, "
          f"{t['start'][:10]}->{t['end'][:10]})  {t['first_url']}")
    msgs = t["messages"]
    for i in sample_indices(len(msgs)):
        m = msgs[i]
        body = clean(bodies.get(m["index"], ""))[:700]
        print(f"--- #{m['num']} (msg {i+1}/{len(msgs)}) {m['from']}: {m['subject'][:70]}")
        print(body)
