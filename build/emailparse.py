#!/usr/bin/env python3
"""Parse a single raw RFC822 list email into an archive message record.

Handles: MIME decode (prefer text/plain, else HTML->text), groups.io footer
stripping (the footer carries the recipient's email + unsubscribe token and must
NOT be stored/published), and exact message-number extraction from the footer
permalink (falling back to the X-Groupsio-MsgNum header).
"""
import re, hashlib, email
from email import policy
from email.parser import BytesParser
from email.header import decode_header, make_header

TAG = re.compile(r"<[^>]+>")
# footer begins at the "-=-=-=" delimiter line immediately preceding "Groups.io Links:"
FOOTER = re.compile(r"\n[ \t]*[-=]{6,}[ \t]*\nGroups\.io Links:.*\Z", re.S)
MSGNUM_BODY = re.compile(r"/g/main/message/(\d+)", re.I)
MSGNUM_PAREN = re.compile(r"View/Reply Online \(#(\d+)\)", re.I)


def decode_hdr(raw):
    if raw is None:
        return ""
    try:
        return str(make_header(decode_header(raw))).strip()
    except Exception:
        return str(raw).strip()


def norm_subject(s):
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"(?i)^\s*(re|fwd|fw|aw|sv)\s*(\[\d+\])?\s*:\s*", "", s)
        s = re.sub(r"(?i)^\s*\[ts2068\]\s*", "", s)
    return s.strip()


def html_to_text(h):
    import html as _html
    h = re.sub(r"(?is)<(script|style).*?</\1>", "", h)
    h = re.sub(r"(?i)<br\s*/?>", "\n", h)
    h = re.sub(r"(?i)</p>", "\n\n", h)
    h = TAG.sub("", h)
    h = _html.unescape(h)
    return re.sub(r"\n{3,}", "\n\n", h).strip()


def real_address(rewritten):
    """groups.io rewrites From to local=domain@groups.io -> recover local@domain."""
    m = re.match(r"^(.+)=([^=@]+)@groups\.io$", rewritten.strip(), re.I)
    return f"{m.group(1)}@{m.group(2)}" if m else rewritten.strip()


def parse_eml(raw, sender_names=None):
    sender_names = sender_names or {}
    msg = BytesParser(policy=policy.compat32).parsebytes(raw)
    subject = decode_hdr(msg.get("Subject", ""))
    from_raw = decode_hdr(msg.get("From", ""))
    name, addr = email.utils.parseaddr(from_raw)
    real = real_address(addr)
    # prefer the historical display name for this address
    disp = (sender_names.get(real.lower())
            or (name.strip().strip('"').strip() if name and "@" not in name else "")
            or real)

    to_all = " ".join(filter(None, [msg.get("To", ""), msg.get("Cc", "")])).lower()

    plain, html = [], []
    attachments = []
    for part in msg.walk():
        if part.is_multipart():
            continue
        ctype = (part.get_content_type() or "").lower()
        disp_hdr = (part.get("Content-Disposition") or "").lower()
        fn = part.get_filename()
        try:
            payload = part.get_payload(decode=True)
        except Exception:
            payload = None
        is_attach = bool(fn) or "attachment" in disp_hdr or (
            payload and not ctype.startswith("text/") and ctype != "")
        if is_attach and payload is not None:
            attachments.append({
                "sha1": hashlib.sha1(payload).hexdigest(),
                "filename": decode_hdr(fn) if fn else (ctype.replace("/", ".")),
                "content_type": ctype,
                "size": len(payload),
            })
            continue
        if payload is None:
            continue
        cs = part.get_content_charset() or "utf-8"
        try:
            text = payload.decode(cs, errors="replace")
        except Exception:
            text = payload.decode("utf-8", errors="replace")
        (plain if ctype == "text/plain" else html if ctype == "text/html" else plain).append(text)

    body = "\n".join(plain) if plain else (html_to_text("\n".join(html)) if html else "")
    body = body.replace("\r\n", "\n")

    # message number from footer (exact), before stripping it
    num = None
    mm = MSGNUM_PAREN.search(body) or MSGNUM_BODY.search(body)
    if mm:
        num = int(mm.group(1))
    elif msg.get("X-Groupsio-MsgNum"):
        try:
            num = int(re.search(r"\d+", msg["X-Groupsio-MsgNum"]).group(0))
        except Exception:
            num = None

    body = FOOTER.sub("", body).strip()

    rec = {
        "num": num,
        "num_confident": num is not None,
        "url": f"https://ts2068.groups.io/g/main/message/{num}" if num else "",
        "date": decode_hdr(msg.get("Date", "")),
        "from": (f"{disp} <{real}>" if disp and disp != real else real),
        "from_addr": real,
        "subject": subject,
        "subject_norm": norm_subject(subject),
        "message_id": (msg.get("Message-ID") or msg.get("Message-Id") or "").strip().strip("<>"),
        "in_reply_to": (msg.get("In-Reply-To") or "").strip().strip("<>"),
        "references": re.findall(r"<([^>]+)>", msg.get("References", "") or ""),
        "to_all": to_all,
        "from_is_groupsio": addr.lower().endswith("@groups.io"),
        "is_noreply": addr.lower().startswith("noreply@"),
        "attachments": attachments,
        "body": body[:200000],
        "body_truncated": len(body) > 200000,
    }
    return rec
