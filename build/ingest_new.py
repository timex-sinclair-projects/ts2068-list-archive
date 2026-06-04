#!/usr/bin/env python3
"""Append newly-received list emails to messages.mbox.

Drop raw RFC822 messages (.eml) saved from the group's emails into data/incoming/.
This wraps each in the mbox envelope line the pipeline expects and appends it, in
Date order, to messages.mbox. Then re-run build/build_all.sh (+ the scoped AI step).

Delivered list emails carry the X-Groupsio-MsgNum header, so appended messages get
their exact groups.io number automatically — no interpolation needed.
"""
import os, sys, glob, email, email.utils

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MBOX = os.path.join(ROOT, "messages.mbox")
INC = os.path.join(ROOT, "data", "incoming")
os.makedirs(INC, exist_ok=True)

files = sorted(glob.glob(os.path.join(INC, "*.eml")))
if not files:
    print("no .eml files in data/incoming/ — nothing to do")
    sys.exit(0)

def envelope_date(raw):
    msg = email.message_from_bytes(raw)
    d = email.utils.parsedate_to_datetime(msg.get("Date", ""))
    if d is None:
        return "Thu Jan  1 00:00:00 2099"
    return d.strftime("%a %b %d %H:%M:%S %Y")

items = []
for fp in files:
    raw = open(fp, "rb").read()
    items.append((envelope_date(raw), raw, fp))

# keep chronological so mbox order stays sane (numbering comes from headers anyway)
items.sort(key=lambda x: x[0])
with open(MBOX, "ab") as out:
    for dt, raw, fp in items:
        env = f"From main@TS2068.groups.io {dt}\n".encode()
        if not raw.startswith(b"\n"):
            out.write(b"\n")
        out.write(env)
        out.write(raw)
        if not raw.endswith(b"\n"):
            out.write(b"\n")
        print("appended", os.path.basename(fp))

# move processed files aside
done = os.path.join(INC, "processed")
os.makedirs(done, exist_ok=True)
for _, _, fp in items:
    os.rename(fp, os.path.join(done, os.path.basename(fp)))
print(f"\n{len(items)} message(s) appended. Now run: bash build/build_all.sh")
