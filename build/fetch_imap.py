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

USER = (os.environ.get("GMAIL_USER") or "").strip()
PW = os.environ.get("GMAIL_APP_PASSWORD") or ""
PW = PW.strip().replace(" ", "")          # app passwords are shown with spaces but used without
FOLDER = os.environ.get("GMAIL_FOLDER", "TS2068List")
if not USER or not PW:
    sys.exit("ERROR: GMAIL_USER / GMAIL_APP_PASSWORD not set.\n"
             "Create .env.local (copy from .env.local.example) and add your Gmail App\n"
             "Password, then re-run. See GOING_FORWARD.md for setup.")

out = pathlib.Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) / "data" / "incoming"
out.mkdir(parents=True, exist_ok=True)
for old in out.glob("*.eml"):
    old.unlink()

try:
    M = imaplib.IMAP4_SSL("imap.gmail.com")
except Exception as e:
    sys.exit(f"ERROR: cannot reach imap.gmail.com ({e})")

try:
    M.login(USER, PW)
except imaplib.IMAP4.error as e:
    sys.exit(f"ERROR: Gmail IMAP login failed: {e}\n"
             "  - Enable IMAP: Gmail -> Settings -> Forwarding and POP/IMAP -> Enable IMAP\n"
             "  - GMAIL_APP_PASSWORD must be a Google *App Password* (needs 2-Step Verification),\n"
             "    not your normal password\n"
             f"  - Check GMAIL_USER ({USER!r}) and the app password in .env.local")

try:
    typ, _ = M.select(f'"{FOLDER}"', readonly=True)
    if typ != "OK":
        typ2, boxes = M.list()
        names = []
        for b in (boxes or []):
            s = b.decode(errors="replace")
            names.append(s.split(' "/" ')[-1].strip().strip('"') if ' "/" ' in s else s)
        sys.exit(f"ERROR: cannot open label/folder {FOLDER!r} over IMAP.\n"
                 f"  Available mailboxes: {', '.join(n for n in names if n)[:600]}\n"
                 f"  Set GMAIL_FOLDER in .env.local to the exact label name shown above.")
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
    try:
        M.logout()
    except Exception:
        pass
