#!/usr/bin/env python3
"""Merge net-new classification results into the stable meta index.

Reads data/netnew/out.json = {"results":[{fn, topics, interest, blurb, anchors:[{topic,num}]}]}
(written by the AI classification step), updates data/topic_index.json keyed by first_num,
and prints the set of AFFECTED topic slugs (old topics of these threads ∪ new topics) so the
caller knows which topic pages to re-summarize. Writes that set to data/netnew/affected_topics.json.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NEW = os.path.join(DATA, "netnew")

idx_path = os.path.join(DATA, "topic_index.json")
doc = json.load(open(idx_path))
index = doc["threads"]
old_topics = json.load(open(os.path.join(NEW, "old_topics.json")))
results = json.load(open(os.path.join(NEW, "out.json"))).get("results", [])

# msg_count per fn from current threads (to stamp the index)
counts = {str(t["first_num"]): t["count"] for t in json.load(open(os.path.join(DATA, "threads.json")))}

affected = set()
for r in results:
    fn = str(r.get("fn"))
    if not fn or fn == "None":
        continue
    affected.update(old_topics.get(fn, []))      # topics it may be leaving
    topics = [s for s in (r.get("topics") or [])]
    affected.update(topics)                        # topics it joins
    anchors = {a["topic"]: a["num"] for a in (r.get("anchors") or [])
               if a.get("topic") and isinstance(a.get("num"), int)}
    index[fn] = {
        "topics": topics,
        "interest": int(r.get("interest", 0) or 0),
        "blurb": r.get("blurb", ""),
        "anchors": anchors,
        "msg_count": counts.get(fn, 0),
    }

json.dump(doc, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
affected = sorted(a for a in affected if a)
json.dump(affected, open(os.path.join(NEW, "affected_topics.json"), "w", encoding="utf-8"))
print(f"merged {len(results)} classifications; affected topics ({len(affected)}): {', '.join(affected)}")
