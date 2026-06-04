#!/usr/bin/env python3
"""Ingest new list emails (data/incoming/*.eml) into data/messages.jsonl.

Keeps only genuine list posts, dedups by RFC Message-ID and by groups.io number,
strips footers, and appends. Run threads.py/site.py/apply_topics.py afterwards.

  python3 build/ingest_emails.py [--dry-run]
"""
import os, sys, json, glob
from emailparse import parse_eml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
DRY = "--dry-run" in sys.argv

sn_path = os.path.join(DATA, "sender_names.json")
sender_names = json.load(open(sn_path)) if os.path.exists(sn_path) else {}

# existing state
seen_ids, seen_nums, max_idx = set(), set(), 0
jsonl = os.path.join(DATA, "messages.jsonl")
with open(jsonl, encoding="utf-8") as f:
    for line in f:
        m = json.loads(line)
        if m.get("message_id"):
            seen_ids.add(m["message_id"].lower())
        if m.get("num"):
            seen_nums.add(m["num"])
        max_idx = max(max_idx, m.get("index", 0))

FIELDS = ["index", "num", "num_confident", "url", "date", "from", "subject",
          "subject_norm", "message_id", "in_reply_to", "references",
          "attachments", "body", "body_truncated"]

new_records, skipped, rejected, batch_ids = [], 0, 0, set()
for fp in sorted(glob.glob(os.path.join(DATA, "incoming", "*.eml"))):
    rec = parse_eml(open(fp, "rb").read(), sender_names)
    # keep only genuine list posts
    if not (rec["from_is_groupsio"] and not rec["is_noreply"]
            and "main@ts2068.groups.io" in rec["to_all"]):
        rejected += 1
        continue
    if rec["num"] is None:
        print(f"  WARN no number found, skipping: {rec['subject'][:60]!r} ({os.path.basename(fp)})")
        rejected += 1
        continue
    mid = rec["message_id"].lower()
    if (mid and mid in seen_ids) or rec["num"] in seen_nums or (mid and mid in batch_ids):
        skipped += 1
        continue
    if mid:
        batch_ids.add(mid)
    max_idx += 1
    rec["index"] = max_idx
    new_records.append({k: rec[k] for k in FIELDS})

new_records.sort(key=lambda r: r["num"])
print(f"incoming parsed: new={len(new_records)} duplicates={skipped} rejected(non-post/no-num)={rejected}")
for r in new_records:
    att = f" +{len(r['attachments'])}att" if r["attachments"] else ""
    print(f"  #{r['num']:<6} {r['from'][:28]:28} | {r['subject'][:50]}{att}")

if DRY:
    print("\n[dry-run] messages.jsonl not modified")
elif new_records:
    with open(jsonl, "a", encoding="utf-8") as f:
        for r in new_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nappended {len(new_records)} message(s) to messages.jsonl")
else:
    print("\nnothing new to append")
