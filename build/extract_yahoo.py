#!/usr/bin/env python3
"""
Parse the pre-groups.io **Yahoo Group** mbox into the same data/messages.jsonl schema,
APPENDING source="yahoo" records to the existing groups.io records.

Source: https://archive.org/details/ts2068messages  (4,093 msgs, 2001-09-30 → 2019-12-18).
Yahoo Groups is dead — there is no live per-message URL — so:
  * each message gets a STABLE synthetic number  num = YAHOO_BASE + mbox_position.
    YAHOO_BASE (1,000,000) puts Yahoo in its own namespace, far above groups.io's
    1.. numbers, so topic_index.json's first_num keys never collide across eras.
  * url points at the archive.org item (provenance); the message TEXT is rendered
    in-wiki (build/site.py) since there is nowhere else to read it.
  * embedded attachments are recorded as metadata only (name/type/size) and linked to
    the archive.org item — the bytes are not stored.

Side effect: backfills source="groupsio" onto any existing record that lacks it.
Idempotent: drops any prior source=="yahoo" records before appending, so re-running
after a fresh extract.py always yields one clean groups.io block + one yahoo block.

Run order:  extract.py  →  extract_yahoo.py  →  threads.py → site.py → …

  python3 build/extract_yahoo.py
"""
import os, sys, json, re, mailbox, quopri
from extract import decode_hdr, norm_subject, html_to_text, BODY_CAP

_QP_HEX = re.compile(r'=[0-9A-Fa-f]{2}')

def fix_mislabeled_qp(text, charset):
    """Some Yahoo parts are quoted-printable but lack the CTE header, so
    get_payload(decode=True) left raw QP (=3D, =XX hex, =<newline> soft breaks) in the
    text — ugly to read and it splits email addresses so masking can't catch them.
    When the text clearly looks QP-encoded, decode it properly."""
    if '=3D' in text or len(_QP_HEX.findall(text)) >= 3:
        try:
            raw = quopri.decodestring(text.encode('latin-1', 'replace'))
            return raw.decode(charset or 'utf-8', 'replace')
        except Exception:
            return text
    return text

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
MBOX = os.path.join(ROOT, "yahoo_messages.mbox")
JSONL = os.path.join(DATA, "messages.jsonl")
ITEM_URL = "https://archive.org/details/ts2068messages"
YAHOO_BASE = 1_000_000


def body_and_attachments(msg):
    plain, html, atts = [], [], []
    for part in msg.walk():
        if part.is_multipart():
            continue
        ctype = (part.get_content_type() or "").lower()
        disp = (part.get("Content-Disposition") or "").lower()
        filename = part.get_filename()
        try:
            payload = part.get_payload(decode=True)
        except Exception:
            payload = None
        is_attach = bool(filename) or "attachment" in disp or (
            payload and not ctype.startswith("text/") and ctype != "")
        if is_attach and payload is not None:
            atts.append({"filename": (decode_hdr(filename) if filename else "file"),
                         "content_type": ctype, "size": len(payload)})
            continue
        if payload is None:
            continue
        cs = part.get_content_charset() or "utf-8"
        try:
            text = payload.decode(cs, errors="replace")
        except Exception:
            text = payload.decode("utf-8", errors="replace")
        text = fix_mislabeled_qp(text, cs)
        if ctype == "text/plain":
            plain.append(text)
        elif ctype == "text/html":
            html.append(text)
    if plain:
        body = "\n".join(plain)
    elif html:
        body = html_to_text("\n".join(html))
    else:
        body = ""
    return body.replace("\r\n", "\n").strip(), atts


def load_existing_groupsio():
    """Existing records minus any prior yahoo block; backfill source=groupsio."""
    out = []
    if not os.path.exists(JSONL):
        return out
    with open(JSONL, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            if r.get("source") == "yahoo":
                continue
            r.setdefault("source", "groupsio")
            out.append(r)
    return out


def main():
    if not os.path.exists(MBOX):
        sys.exit(f"Yahoo mbox not found: {MBOX}\n"
                 f"  fetch it from https://archive.org/details/ts2068messages "
                 f"(messages.zip → concatenate the 3 mbox chunks).")
    groupsio = load_existing_groupsio()
    sys.stderr.write(f"existing groupsio records: {len(groupsio)}\n")

    yahoo = []
    for pos, msg in enumerate(mailbox.mbox(MBOX), start=1):
        num = YAHOO_BASE + pos
        subject = decode_hdr(msg.get("Subject", ""))
        body, atts = body_and_attachments(msg)
        yahoo.append({
            "index": num,
            "num": num,
            "num_confident": True,
            "source": "yahoo",
            "url": ITEM_URL,
            "date": decode_hdr(msg.get("Date", "")),
            "from": decode_hdr(msg.get("From", "")),
            "subject": subject,
            "subject_norm": norm_subject(subject),
            "message_id": (msg.get("Message-ID") or msg.get("Message-Id") or "").strip().strip("<>"),
            "in_reply_to": (msg.get("In-Reply-To") or "").strip().strip("<>"),
            "references": re.findall(r"<([^>]+)>", msg.get("References", "") or ""),
            "attachments": atts,
            "body": body[:BODY_CAP],
            "body_truncated": len(body) > BODY_CAP,
        })

    with open(JSONL, "w", encoding="utf-8") as f:
        for r in groupsio:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
        for r in yahoo:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    natt = sum(len(r["attachments"]) for r in yahoo)
    sys.stderr.write(f"yahoo: {len(yahoo)} messages appended "
                     f"({natt} embedded attachments noted)\n")
    sys.stderr.write(f"messages.jsonl total: {len(groupsio) + len(yahoo)}\n")


if __name__ == "__main__":
    main()
