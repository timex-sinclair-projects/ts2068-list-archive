#!/usr/bin/env python3
"""Build data/sender_names.json: email(lowercased) -> best display name, from history.

Used by ingest_emails.py to attribute going-forward messages, whose From is rewritten
by groups.io to `local=domain@groups.io` and stripped of the display name.
"""
import os, json, email.utils
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

names = defaultdict(Counter)
for line in open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8"):
    m = json.loads(line)
    nm, addr = email.utils.parseaddr(m.get("from", ""))
    nm = nm.strip().strip('"').strip()
    addr = addr.strip().lower()
    if addr and nm and "@" not in nm:
        names[addr][nm] += 1

out = {addr: c.most_common(1)[0][0] for addr, c in names.items()}
with open(os.path.join(DATA, "sender_names.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=0)
print(f"sender_names.json: {len(out)} addresses mapped to names")
