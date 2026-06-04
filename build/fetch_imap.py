#!/usr/bin/env python3
"""Fetch raw messages from a Gmail label into data/incoming/*.eml via IMAP.

Reads credentials from env:
  GMAIL_USER           your gmail address
  GMAIL_APP_PASSWORD   a Gmail app password (Google Account -> Security -> App passwords)
  GMAIL_FOLDER         label/folder name (default: TS2068List)

Read-only: does not mark read or delete (you flush the label yourself). Dedup happens
downstream in ingest_emails.py by Message-ID, so re-fetching is harmless.
"""
import imaplib, os, sys, pathlib

USER = os.environ.get("GMAIL_USER")
PW = os.environ.get("GMAIL_APP_PASSWORD")
FOLDER = os.environ.get("GMAIL_FOLDER", "TS2068List")
if not USER or not PW:
    sys.exit("ERROR: GMAIL_USER / GMAIL_APP_PASSWORD not set.\n"
             "Create .env.local (copy from .env.local.example) and add your Gmail App\n"
             "Password, then re-run. See GOING_FORWARD.md for setup.")

out = pathlib.Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) / "data" / "incoming"
out.mkdir(parents=True, exist_ok=True)
for old in out.glob("*.eml"):
    old.unlink()

M = imaplib.IMAP4_SSL("imap.gmail.com")
M.login(USER, PW)
try:
    typ, _ = M.select(f'"{FOLDER}"', readonly=True)
    if typ != "OK":
        print(f"could not select folder {FOLDER!r} — is IMAP enabled and the label present?")
        sys.exit(1)
    typ, data = M.search(None, "ALL")
    ids = data[0].split()
    n = 0
    for i in ids:
        typ, d = M.fetch(i, "(RFC822)")
        if typ == "OK" and d and d[0]:
            (out / f"{i.decode()}.eml").write_bytes(d[0][1])
            n += 1
    print(f"fetched {n} message(s) from '{FOLDER}' into data/incoming/")
finally:
    M.logout()
