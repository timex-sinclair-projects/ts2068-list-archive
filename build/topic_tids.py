#!/usr/bin/env python3
"""Print comma-separated thread ids (tid = index into threads.json) for a topic slug,
read from the AUTHORITATIVE data/topic_index.json (keyed by stable first_num, spans
both the groups.io and Yahoo eras) and mapped to current tids. Sorted largest-first.

This matches what apply_topics.py renders. Earlier versions read the legacy positional
cls/ + cls2/ out_*.json files, which drift on every rebuild and predate the
topic_index migration — they are no longer authoritative.
"""
import os, json, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
slug = sys.argv[1]

threads = json.load(open(os.path.join(DATA, "threads.json")))
fn2tid = {t["first_num"]: i for i, t in enumerate(threads)}
idx = json.load(open(os.path.join(DATA, "topic_index.json")))["threads"]

tids = []
for fn, rec in idx.items():
    if slug in (rec.get("topics") or []):
        tid = fn2tid.get(int(fn))
        if tid is not None:
            tids.append(tid)
tids.sort(key=lambda i: -threads[i]["count"])
print(",".join(map(str, tids)))
