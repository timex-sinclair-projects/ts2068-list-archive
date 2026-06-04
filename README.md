# TS2068 List Archive

A searchable topic wiki built from the [TS2068 groups.io](https://ts2068.groups.io/g/main)
mailing-list export (`messages.mbox`). It lets members see what's been discussed before,
read curated per-topic summaries, and jump to the original messages on groups.io.

**Live:** https://timex-sinclair-projects.github.io/ts2068-list-archive/

## What's here

- **`messages.mbox`** — the original bulk export (9,454 messages, 2020–2026). *Local only, not in git (4 GB). Needed only for the first import; updates no longer use it.*
- **`build/`** — the pipeline (import, threading, site, AI topic pages, weekly ingest).
- **`data/`** — canonical data: `messages.jsonl` (committed), `threads.json`, AI classifications/summaries, `sender_names.json`.
- **`attachments/`** — 2,758 decoded attachments (2.3 GB), *local backup only*. The wiki links attachments to their groups.io message.
- **`docs/` + `mkdocs.yml`** — the MkDocs (Material) site source.
- **`.github/workflows/weekly-update.yml`** — the automated weekly ingest (see [GOING_FORWARD.md](GOING_FORWARD.md)).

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

A weekly **GitHub Action** ingests new list mail from the `TS2068List` Gmail label via IMAP,
threads it in, and redeploys — no mbox needed. Delivered emails carry the groups.io footer
permalink, so new messages get their exact number. Full details and one-time setup (Gmail app
password + repo secrets) are in **[GOING_FORWARD.md](GOING_FORWARD.md)**. The AI topic pages are
refreshed monthly from a Claude session.

## Publishing

**GitHub Pages** from the `gh-pages` branch (`mkdocs gh-deploy`). Attachments are linked to the
original groups.io message (members view/download there); they are not re-hosted.
