# TS2068 Archive — Session Handoff

**Project location:** `/Users/david/Documents/Projects/TS2068 Group/` (note the space in the path — all scripts handle it).
**Open a new session rooted here.** If memory doesn't auto-load, tell Claude: *"Read HANDOFF.md in this project."*

**Live site:** https://timex-sinclair-projects.github.io/ts2068-list-archive/
**Repo (PRIVATE):** https://github.com/timex-sinclair-projects/ts2068-list-archive

---

## What this is
A searchable, AI-curated topic wiki built from the Timex/Sinclair 2068 **groups.io** mailing list
(9,454+ messages, 2020→present). It lets members see what's been discussed before, read per-topic
syntheses, and jump to the original messages. Built with MkDocs Material, published to GitHub Pages,
and it **updates itself weekly**.

## How it's structured
- **Canonical data:** `data/messages.jsonl` (one record per message, full body; committed to the private repo).
  The 4.2 GB original export is `messages.mbox.gz` (local only, gitignored — disaster-recovery seed; `gunzip` to use).
- **Threads:** `data/threads.json` — messages grouped by References + normalized subject.
- **AI state:** `data/topic_index.json` — the authoritative classification record, **keyed by each thread's
  `first_num`** (stable across rebuilds; an earlier position-based scheme was buggy). Holds topics, an
  interest score (0–2), a blurb, and mid-thread "anchors" per thread.
- **Topic taxonomy:** `data/topics_def.json` (29 topics). Summaries: `data/sum/<slug>.json`.
- **Site source:** `docs/` + `mkdocs.yml`. Two layers: complete **thread index** (mechanical) and
  **topic pages + Highlights** (AI-curated). Client-side search.

## Message numbering (important)
groups.io URLs are `https://ts2068.groups.io/g/main/message/N`. N ≠ mbox position (deletions make it
drift). Historical N came from `X-Groupsio-MsgNum` anchors + interpolation; **new messages get their
exact N from the delivered email's footer** (`View/Reply Online (#N)`). See memory `groupsio-msgnum-mapping`.

## The pipeline (`build/`)
`extract.py` (one-time mbox→data) · `threads.py` · `site.py` · `apply_topics.py` (reads topic_index →
topic pages + highlights) · `find_new.py`/`merge_netnew.py` (net-new detection, keyed by first_num) ·
`fetch_imap.py`/`ingest_emails.py` (weekly ingest) · `emailparse.py` (parse one list email) ·
`refresh_local.sh` (the weekly local job) · `migrate_to_index.py` (one-time, already run).

## Going-forward automation (already set up & validated)
- **Weekly LOCAL job** via launchd: `deploy/com.timexsinclair.archive.refresh.plist` →
  `build/refresh_local.sh`, **Saturday 4:30 AM local time** (DST-correct). It: pulls new list mail
  (IMAP, label `TS2068List`) → ingests genuine new posts (dedup by Message-ID + number; footer
  stripped; sender name recovered) → classifies ONLY net-new/unclassified threads and re-summarizes
  ONLY affected topics (via the local `claude` CLI) → builds → `gh-deploy` → commits/pushes.
  Logs to `data/refresh.log` (launchd runs only). Credentials in `.env.local` (gitignored; **quote the
  Gmail app password — it has spaces**).
- **Cloud fallback:** `.github/workflows/weekly-update.yml` — manual "Run workflow" only (mechanical
  ingest, no AI). Secrets `GMAIL_USER`/`GMAIL_APP_PASSWORD` are set.
- **Disabled:** remote Claude routine `trig_01BuHe133cMxbDStbMoM9auh` (superseded by the local job).
- Full details: `GOING_FORWARD.md`.

## Privacy posture
Repo is **private** (full message bodies live in it); the **site is public** (org is on the Team plan,
which allows public Pages from a private repo). Published pages never render raw bodies, and member
email addresses are **masked** (`build/mask.py`). Attachments are **linked to the original groups.io
message** (members view there) — archive.org hosting was dropped.

## Gotchas already solved (don't re-litigate)
- `.env.local`: app password MUST be quoted (spaces). `fetch_imap.py` also strips spaces + gives clear errors.
- The project path has a space → scripts use relative `./.venv/bin/python`, quoted vars, relative paths in `claude -p` prompts.
- `launchctl load` may print "Input/output error" but still succeed — verify with `launchctl list | grep timexsinclair` (status 0 = loaded). Modern reload: `bootout` then `bootstrap gui/501 <plist>`.
- `data/refresh.log` only exists for launchd runs; manual runs print to the terminal (use `| tee data/refresh.log`).
- `.venv` has absolute paths — recreate it if the project ever moves again (`rm -rf .venv && python3 -m venv .venv && .venv/bin/pip install mkdocs-material`).

## Rebuild / common commands
```bash
cd "/Users/david/Documents/Projects/TS2068 Group"
bash build/refresh_local.sh                 # full weekly cycle on demand
.venv/bin/mkdocs serve                       # local preview at 127.0.0.1:8000
launchctl start com.timexsinclair.archive.refresh   # trigger the scheduled job now
```
"Run the monthly/topic refresh" → ask Claude; for a full re-classification use
`build/make_batches_drift.py` + `build/workflows/monthly-refresh.js`.

---

## NEXT TASK: integrate the older **Yahoo Groups** era

The TS2068 community predates groups.io — there was a Yahoo Groups list. Yahoo Groups is gone, but its
**mbox file(s) and attachments are on archive.org**. Goal: fold that pre-groups.io history into this
same wiki so the archive is complete.

**Open questions to resolve first (ask David):**
1. The archive.org item URL(s) for the Yahoo mbox + attachments.
2. Per-message linking: Yahoo is dead, so there's no live per-message URL. Likely approach: **render
   Yahoo-era message text directly in the wiki** (we have the mbox), with a provenance link to the
   archive.org item; if the item exposes per-message files, deep-link `archive.org/download/<item>/<file>`.
   (David mentioned wanting to "add an individual message archive to the existing archive.org entry" —
   clarify whether he wants to upload a per-message index/files to that archive.org item.)

**Likely implementation sketch:**
- Add a `source` field to message records (`"yahoo"` vs `"groupsio"`) and branch the `url` logic; give
  Yahoo messages their own numbering namespace (Yahoo Groups had its own sequential msg numbers — check
  the mbox headers, e.g. `X-Yahoo-...` / eGroups message numbers) so they don't collide with groups.io N.
- Write `build/extract_yahoo.py` (Yahoo mbox format differs from groups.io — different headers, footers,
  attachment encoding) to parse into the SAME `messages.jsonl` schema with `source="yahoo"`.
- Merge: re-run `threads.py` (threads/topics will absorb the new messages; `find_new.py` + the net-new
  AI step classify the Yahoo threads automatically). Topic pages and Highlights then span both eras.
- Attachments: reference them on archive.org (same pattern as groups.io message links).
- Decide how the thread index distinguishes eras (e.g., a "Yahoo era" badge / separate year buckets).

Start by getting the archive.org URL and sampling the Yahoo mbox structure (headers, numbering,
footer format, attachment encoding) before writing any parser — exactly how the groups.io mbox was
approached.
