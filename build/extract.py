#!/usr/bin/env python3
"""
Stream-parse the TS2068 groups.io mbox into structured data.

Outputs (under project root):
  data/messages.jsonl   one JSON record per message (metadata + decoded plain-text body)
  attachments/          decoded attachment files, deduped by sha1
  attachments/manifest.json   sha1 -> {filename, content_type, size, path, first_msg}

Message numbering: groups.io message number N (for the /g/main/message/N URL) is
derived from X-Groupsio-MsgNum header anchors + interpolation. See the project memory
'groupsio-msgnum-mapping' for why mbox position != N.
"""
import re, os, sys, json, hashlib, email, bisect
from email import policy
from email.parser import BytesParser
from email.header import decode_header, make_header

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MBOX = os.path.join(ROOT, "messages.mbox")
DATA = os.path.join(ROOT, "data")
ATT  = os.path.join(ROOT, "attachments")
os.makedirs(DATA, exist_ok=True)
os.makedirs(ATT, exist_ok=True)

ENV = re.compile(rb'^From main@TS2068\.groups\.io ')
HNUM = re.compile(rb'^X-Groupsio-MsgNum:\s*(\d+)', re.I)
TAG = re.compile(r'<[^>]+>')
WS  = re.compile(r'[ \t]+\n')

BODY_CAP = 200_000   # cap stored body text (huge BASIC type-in listings)

def decode_hdr(raw):
    if raw is None:
        return ""
    try:
        return str(make_header(decode_header(raw))).strip()
    except Exception:
        return str(raw).strip()

def norm_subject(s):
    s = s.strip()
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r'(?i)^\s*(re|fwd|fw|aw|sv)\s*(\[\d+\])?\s*:\s*', '', s)
        s = re.sub(r'(?i)^\s*\[ts2068\]\s*', '', s)
    return s.strip()

def html_to_text(h):
    h = re.sub(r'(?is)<(script|style).*?</\1>', '', h)
    h = re.sub(r'(?i)<br\s*/?>', '\n', h)
    h = re.sub(r'(?i)</p>', '\n\n', h)
    h = TAG.sub('', h)
    import html as _html
    h = _html.unescape(h)
    h = WS.sub('\n', h)
    h = re.sub(r'\n{3,}', '\n\n', h)
    return h.strip()

def safe_name(name):
    name = os.path.basename(name or "file")
    name = re.sub(r'[^A-Za-z0-9._-]', '_', name)[:80]
    return name or "file"

# ---- pass 1: collect X-Groupsio-MsgNum anchors (header block only) ----
def build_number_map():
    anchors = []  # (index, num)
    idx = -1
    in_headers = False
    cur_num = None
    total = 0
    with open(MBOX, 'rb') as f:
        for line in f:
            if ENV.match(line):
                if cur_num is not None:
                    anchors.append((idx, cur_num))
                total += 1
                idx = total - 1
                cur_num = None
                in_headers = True
                continue
            if in_headers:
                if line in (b'\n', b'\r\n'):
                    in_headers = False
                    continue
                m = HNUM.match(line)
                if m and cur_num is None:
                    cur_num = int(m.group(1))
        if cur_num is not None:
            anchors.append((idx, cur_num))
    aidx = [i for i, _ in anchors]
    aoff = [n - i for i, n in anchors]
    def number_for(i):
        p = bisect.bisect_left(aidx, i)
        if p < len(aidx) and aidx[p] == i:
            return aidx[p] + aoff[p], True
        lo = aoff[p-1] if p > 0 else (aoff[0] if aoff else 0)
        hi = aoff[p] if p < len(aoff) else (aoff[-1] if aoff else 0)
        if lo == hi:
            return i + lo, True
        return i + lo, False
    return total, number_for

# ---- attachment writer with dedup ----
manifest = {}
def store_attachment(payload, filename, ctype, msgnum):
    if not payload:
        return None
    sha1 = hashlib.sha1(payload).hexdigest()
    if sha1 not in manifest:
        ext = ""
        if filename and "." in filename:
            ext = "." + filename.rsplit(".", 1)[1]
        sub = os.path.join(ATT, sha1[:2])
        os.makedirs(sub, exist_ok=True)
        path = os.path.join(sub, sha1 + safe_name(ext if ext else ""))
        with open(path, "wb") as fh:
            fh.write(payload)
        manifest[sha1] = {
            "filename": filename or (sha1 + ext),
            "content_type": ctype,
            "size": len(payload),
            "path": os.path.relpath(path, ROOT),
            "first_msg": msgnum,
        }
    return sha1

def parse_message(raw, index, number_for, out):
    try:
        msg = BytesParser(policy=policy.compat32).parsebytes(raw)
    except Exception as e:
        return
    num, conf = number_for(index)
    subject = decode_hdr(msg.get("Subject", ""))
    rec = {
        "index": index + 1,
        "num": num,
        "num_confident": conf,
        "url": f"https://ts2068.groups.io/g/main/message/{num}",
        "date": decode_hdr(msg.get("Date", "")),
        "from": decode_hdr(msg.get("From", "")),
        "subject": subject,
        "subject_norm": norm_subject(subject),
        "message_id": (msg.get("Message-ID") or msg.get("Message-Id") or "").strip().strip("<>"),
        "in_reply_to": (msg.get("In-Reply-To") or "").strip().strip("<>"),
        "references": re.findall(r'<([^>]+)>', msg.get("References", "") or ""),
        "attachments": [],
    }
    plain_parts, html_parts = [], []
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
            filename = decode_hdr(filename) if filename else None
            sha1 = store_attachment(payload, filename, ctype, num)
            if sha1:
                rec["attachments"].append({
                    "sha1": sha1, "filename": manifest[sha1]["filename"],
                    "content_type": ctype, "size": manifest[sha1]["size"]})
            continue
        if payload is None:
            continue
        cs = part.get_content_charset() or "utf-8"
        try:
            text = payload.decode(cs, errors="replace")
        except (LookupError, Exception):
            text = payload.decode("utf-8", errors="replace")
        if ctype == "text/plain":
            plain_parts.append(text)
        elif ctype == "text/html":
            html_parts.append(text)
    if plain_parts:
        body = "\n".join(plain_parts)
    elif html_parts:
        body = html_to_text("\n".join(html_parts))
    else:
        body = ""
    body = body.replace("\r\n", "\n").strip()
    rec["body"] = body[:BODY_CAP]
    rec["body_truncated"] = len(body) > BODY_CAP
    out.write(json.dumps(rec, ensure_ascii=False) + "\n")

def main():
    sys.stderr.write("pass 1: building number map...\n")
    total, number_for = build_number_map()
    sys.stderr.write(f"  {total} messages, anchors loaded\n")
    sys.stderr.write("pass 2: parsing messages + extracting attachments...\n")
    out = open(os.path.join(DATA, "messages.jsonl"), "w", encoding="utf-8")
    raw = bytearray()
    index = -1
    n = 0
    with open(MBOX, "rb") as f:
        for line in f:
            if ENV.match(line):
                if index >= 0:
                    parse_message(bytes(raw), index, number_for, out)
                    n += 1
                    if n % 1000 == 0:
                        sys.stderr.write(f"  {n}/{total}\n"); sys.stderr.flush()
                raw = bytearray()
                index += 1
                continue
            if index >= 0:
                raw += line
        if index >= 0:
            parse_message(bytes(raw), index, number_for, out)
            n += 1
    out.close()
    with open(os.path.join(ATT, "manifest.json"), "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, ensure_ascii=False, indent=1)
    sys.stderr.write(f"done: {n} messages, {len(manifest)} unique attachments\n")

if __name__ == "__main__":
    main()
