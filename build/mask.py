"""Email-address masking for the public site.

mask_name : a sender/participant string -> display name, or the local-part only
            (no @domain) for bare addresses, so nothing harvestable is rendered.
mask_text : free text (titles, subjects, summaries) -> email addresses replaced
            with [email].
Only rendered fields are masked; raw message bodies are never published.
"""
import re
import email.utils

EMAIL = re.compile(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}')

# An address can be split by a quoted-printable soft line break (a "=" at end of line)
# in archived mail, e.g.  "nf6x=\n@nf6x.net" / "user@ya=\nhoo.com".  A plain EMAIL match
# would miss those and leak a reconstructable address, so allow an optional "=<newline>"
# between any two address characters. Still requires the @domain.tld shape (won't hit code).
_SB = r'(?:=\r?\n)?'
SOFTBREAK_EMAIL = re.compile(
    r'[A-Za-z0-9._%+\-]+' + _SB + r'[A-Za-z0-9._%+\-]*@'
    r'[A-Za-z0-9.\-]*' + _SB + r'[A-Za-z0-9.\-]+\.[A-Za-z]{2,}')


def mask_text(s):
    if not s:
        return s
    return SOFTBREAK_EMAIL.sub('[email]', s)


def mask_name(s):
    if not s:
        return s
    s = s.strip().strip('"').strip()
    name, addr = email.utils.parseaddr(s)
    name = name.strip().strip('"').strip()
    if name and not EMAIL.search(name):
        return name
    a = addr or s
    m = EMAIL.search(a)
    if m:
        return m.group(0).split('@', 1)[0]
    return mask_text(s)
