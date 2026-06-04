#!/usr/bin/env python3
"""Dump the top threads of a topic (title, url, first messages) for synthesis."""
import os, json, sys, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
slug = sys.argv[1]
topn = int(sys.argv[2]) if len(sys.argv) > 2 else 8

threads = json.load(open(os.path.join(DATA, "threads.json")))
asg = json.load(open(os.path.join(DATA, "topic_assignments.json")))["assign"]
bodies = {}
for line in open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8"):
    m = json.loads(line)
    bodies[m["index"]] = m["body"]

def clean(b):
    out = []
    for ln in b.splitlines():
        if ln.strip().startswith(">"):       # drop quoted text
            continue
        if re.match(r'^On .*wrote:$', ln.strip()):
            continue
        out.append(ln)
    return "\n".join(out).strip()

idxs = sorted(asg[slug], key=lambda i: -threads[i]["count"])[:topn]
for i in idxs:
    t = threads[i]
    print(f"\n===== THREAD: {t['title']}  ({t['count']} msgs, {t['start'][:10]}→{t['end'][:10]}) {t['first_url']}")
    for m in t["messages"][:3]:
        body = clean(bodies.get(m["index"], ""))[:900]
        print(f"--- msg {m['num']} | {m['from']} | {m['subject'][:60]}")
        print(body)
