#!/usr/bin/env python3
"""
Assemble messages.jsonl into threads.

Threading = connected components over two relations:
  (a) References / In-Reply-To message-id links  (catches subject drift "X; was: Y")
  (b) shared normalized subject                  (catches broken-reference web posts)
Generic/short subjects are excluded from (b) to avoid over-merging.

Output: data/threads.json  (list of thread dicts, newest-activity first)
"""
import os, json, re, email.utils
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

GENERIC = {
    "", "hello", "hi", "thanks", "thank you", "test", "help", "question",
    "introduction", "intro", "newsletter", "update", "for sale", "wanted",
}

def is_mergeable_subject(s):
    s2 = s.strip().lower()
    return len(s2) >= 6 and s2 not in GENERIC

def parse_dt(s):
    try:
        d = email.utils.parsedate_to_datetime(s)
        if d.tzinfo:
            d = d.astimezone(tz=None).replace(tzinfo=None)
        return d
    except Exception:
        return None

def disp_name(frm):
    name, addr = email.utils.parseaddr(frm)
    name = name.strip().strip('"').strip()
    if name:
        return name
    return addr or frm

# ---- load ----
msgs = []
with open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8") as f:
    for line in f:
        msgs.append(json.loads(line))

n = len(msgs)
id2idx = {}
for i, m in enumerate(msgs):
    if m["message_id"]:
        id2idx.setdefault(m["message_id"], i)

# ---- union-find ----
parent = list(range(n))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[max(ra, rb)] = min(ra, rb)

# (a) reference links
for i, m in enumerate(msgs):
    refs = list(m.get("references", []))
    if m.get("in_reply_to"):
        refs.append(m["in_reply_to"])
    for r in refs:
        j = id2idx.get(r)
        if j is not None:
            union(i, j)

# (b) subject grouping
subj_groups = defaultdict(list)
for i, m in enumerate(msgs):
    s = m.get("subject_norm", "")
    if is_mergeable_subject(s):
        subj_groups[s.lower()].append(i)
for idxs in subj_groups.values():
    for k in range(1, len(idxs)):
        union(idxs[0], idxs[k])

# ---- assemble ----
comps = defaultdict(list)
for i in range(n):
    comps[find(i)].append(i)

threads = []
for root, idxs in comps.items():
    items = sorted(idxs, key=lambda i: (parse_dt(msgs[i]["date"]) or __import__("datetime").datetime.min))
    subj_counter = Counter(msgs[i]["subject_norm"] for i in idxs if msgs[i]["subject_norm"].strip())
    title = subj_counter.most_common(1)[0][0] if subj_counter else msgs[items[0]]["subject"]
    dts = [d for d in (parse_dt(msgs[i]["date"]) for i in idxs) if d]
    participants = Counter(disp_name(msgs[i]["from"]) for i in idxs)
    nums = [msgs[i]["num"] for i in idxs]
    att = sum(len(msgs[i]["attachments"]) for i in idxs)
    threads.append({
        "title": title,
        "count": len(idxs),
        "start": min(dts).isoformat() if dts else "",
        "end": max(dts).isoformat() if dts else "",
        "first_num": min(nums),
        "first_url": f"https://ts2068.groups.io/g/main/message/{min(nums)}",
        "participants": [p for p, _ in participants.most_common()],
        "attachment_count": att,
        "messages": [
            {"num": msgs[i]["num"], "confident": msgs[i]["num_confident"],
             "date": msgs[i]["date"], "from": disp_name(msgs[i]["from"]),
             "subject": msgs[i]["subject"], "index": msgs[i]["index"],
             "attachments": msgs[i]["attachments"],
             "url": msgs[i]["url"]}
            for i in items
        ],
    })

threads.sort(key=lambda t: t["end"], reverse=True)
with open(os.path.join(DATA, "threads.json"), "w", encoding="utf-8") as f:
    json.dump(threads, f, ensure_ascii=False)

singletons = sum(1 for t in threads if t["count"] == 1)
multi = len(threads) - singletons
print(f"messages: {n}")
print(f"threads: {len(threads)}  (multi-message: {multi}, singletons: {singletons})")
print("largest threads:")
for t in sorted(threads, key=lambda t: -t["count"])[:15]:
    print(f"  {t['count']:4d}  {t['title'][:65]}")
