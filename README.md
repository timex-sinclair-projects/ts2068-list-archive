# TS2068 List Archive

A searchable topic wiki built from the [TS2068 groups.io](https://ts2068.groups.io/g/main)
mailing-list export (`messages.mbox`). It lets members see what's been discussed before,
read curated per-topic summaries, and jump to the original messages on groups.io.

## What's here

- **`messages.mbox`** — the source export (9,454 messages, 2020–2026). *Not committed to git (4GB).*
- **`build/`** — the pipeline that turns the mbox into the wiki.
- **`data/`** — generated intermediate data (messages.jsonl, threads.json, classifications, summaries).
- **`attachments/`** — 2,758 decoded, deduped attachments (2.3GB). *Hosted on archive.org, not in git.*
- **`docs/` + `mkdocs.yml`** — the MkDocs (Material) site source.
- **`site/`** — the built static HTML (this is what gets published).

## The wiki has two layers

1. **Thread index** (`docs/threads/`) — every conversation, by year, with exact links to each
   message on groups.io. The mechanical "have we covered this?" lookup. Full-text search included.
2. **Topic pages** (`docs/topics/`) + **Highlights** (`docs/highlights.md`) — AI-curated. Each of
   ~29 topics has a written synthesis of what the group figured out, plus its threads. Every thread
   carries a long-term-interest score; the 385 high-value ones are collected on the Highlights page.

## Message-number mapping (important)

groups.io URLs are `https://ts2068.groups.io/g/main/message/N`. N does **not** equal the mbox
position — deleted messages make N run ahead. The `X-Groupsio-MsgNum` header (present on ~17% of
messages) anchors the true number; the rest are interpolated. Only ~13 messages were ever deleted,
so 98.9% of numbers are exact; the ~1.1% near a deletion are flagged with ⚠️.

## Rebuild

```bash
python3 -m venv .venv && .venv/bin/pip install mkdocs-material   # first time
bash build/build_all.sh                                          # regenerate everything
.venv/bin/mkdocs serve                                           # preview at 127.0.0.1:8000
```

Pipeline stages: `extract.py` (mbox → data + attachments) → `threads.py` (threading) →
`site.py` (scaffold) → `apply_topics.py` (AI topic pages + highlights) → `mkdocs build`.

## Going forward (keeping it current)

New list messages arrive by email and **carry the `X-Groupsio-MsgNum` header**, so they
self-number with no ambiguity. The intended flow for the planned Cowork email monitor:

1. Append new message(s) to `messages.mbox` (or a sidecar mbox).
2. Re-run `extract.py` + `threads.py` (fast).
3. For threads that are new or changed, re-run the topic classification/summary step for just
   the affected topics (the curation workflow, scoped to changed threads).
4. `mkdocs build` and publish.

## Publishing

Built for **GitHub Pages**: push the repo with Pages serving from the `site/` output (or use
`mkdocs gh-deploy`). Attachments live on archive.org and are linked from the wiki.
