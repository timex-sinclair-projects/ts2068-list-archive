#!/usr/bin/env python3
"""Print comma-separated thread ids for a topic slug, merging base (cls/) with
drift re-classification (cls2/, which overrides per-thread). Sorted largest-first."""
import os, json, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
slug = sys.argv[1]

def load(sub):
    recs = {}
    for fp in glob.glob(os.path.join(DATA, sub, "out_*.json")):
        try:
            obj = json.load(open(fp))
        except Exception:
            continue
        for row in obj.get("results", []):
            tid = row.get("tid")
            if isinstance(tid, int):
                recs[tid] = row
    return recs

merged = {**load("cls"), **load("cls2")}
threads = json.load(open(os.path.join(DATA, "threads.json")))
tids = [tid for tid, row in merged.items()
        if slug in (row.get("topics") or []) and 0 <= tid < len(threads)]
tids.sort(key=lambda i: -threads[i]["count"])
print(",".join(map(str, tids)))
