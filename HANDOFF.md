# TS2068 Archive — Session Handoff

**Project location:** `/Users/david/Projects/TS2068 Group/` (note the space in the path — all scripts handle it).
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

## Going-forward automation
> **As of 2026-06-15 the automatic schedule is DISABLED.** Updates now run **on demand** via the
> desktop **"TS2068 Archive Updater.app"** (a button that runs `refresh_local.sh` — see memory
> `updater-app-tk`). The launchd job below was unloaded and its installed plist renamed to
> `~/Library/LaunchAgents/com.timexsinclair.archive.refresh.plist.disabled`. To re-enable the
> schedule, reinstall from the repo template (see GOING_FORWARD.md → "One-time setup").

- **Weekly LOCAL job** via launchd (**now disabled**): `deploy/com.timexsinclair.archive.refresh.plist` →
  `build/refresh_local.sh`, was **Saturday 4:30 AM local time** (DST-correct). It: pulls new list mail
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
cd "/Users/david/Projects/TS2068 Group"
bash build/refresh_local.sh                 # full weekly cycle on demand
.venv/bin/mkdocs serve                       # local preview at 127.0.0.1:8000
launchctl start com.timexsinclair.archive.refresh   # trigger the scheduled job now
```
"Run the monthly/topic refresh" / full re-classification → `bash build/reclassify_all.sh`
(or the **Full re-classify** button in the updater app). Re-runs AI on every ≥6-msg thread +
re-summarizes all topics, then deploys. (The old cloud path `build/make_batches_drift.py` +
`build/workflows/monthly-refresh.js` is superseded by this.)

---

## DONE: the older **Yahoo Groups** era is integrated (2026-06-04)

The pre-groups.io **Yahoo Group** (archive.org item `ts2068messages`, 4,093 msgs 2001-09-30→2019-12-18,
owned by david@andertone.com) is folded into the wiki. **Built + verified locally; NOT yet committed/
deployed** — review with `.venv/bin/mkdocs serve`, then `git`-commit + `.venv/bin/mkdocs gh-deploy --force`.

What was built (full detail in memory `yahoo-groups-archive`):
- **Seed:** `yahoo_messages.mbox` at repo root (24MB, gitignored as `yahoo_messages.mbox*`; = the 3 zip
  chunks from the archive.org item concatenated). Re-fetch from the item if ever lost.
- **`build/extract_yahoo.py`** parses it into `messages.jsonl` with `source:"yahoo"`, `num = 1,000,000 +
  mbox_position` (stable, never collides with groups.io's 1.. numbers → `topic_index` first_num keys safe),
  `url` = the archive.org item. It also backfills `source:"groupsio"` on existing records and re-decodes
  **mislabeled quoted-printable** parts (raw `=3D`/`=XX`/`=<softbreak>` that both looked ugly and split
  email addresses past the mask). `messages.jsonl` is now **13,549** (9,456 gio + 4,093 yahoo).
- **No reliable per-message Yahoo URL** (only 6 msgs have a real number; archive.org has just 100 sparse
  individual files). Decision: **render Yahoo message TEXT in-wiki** (masked, verbatim) with a provenance
  link to the archive.org item.
- **Pipeline edits:** `threads.py` (era-aware `first_url`; subject-merge keyed by `(source,subject)` so
  generic subjects don't fuse eras), `site.py` (in-wiki Yahoo rendering, era badges, era-split thread
  index + nav, both-era landing page), `apply_topics.py` (era-aware topic links), `mask.py`
  (`SOFTBREAK_EMAIL` catches addresses split by a QP `=<newline>`), `topic_tids.py` (now reads the
  authoritative `topic_index.json` — fixed a latent bug where it read stale positional `cls/cls2`).
- **AI:** all 876 Yahoo threads classified into the 29 topics (`build/classify_bulk.sh` + `classify_one.sh`,
  chunked `claude -p`, bounded parallel) → merged into `topic_index.json`; all 29 topics re-summarized
  across both eras (`build/resummarize_all.sh` + `resummarize_one.sh`). 530 high-interest highlights span
  both eras. These 4 scripts are reusable for any future bulk import/backfill.
- **2,381 threads** (876 yahoo, 1,505 gio). Site builds clean (exit 0). **Privacy re-verified: a decisive
  scan of built `site/` shows ZERO real email addresses** despite rendering full Yahoo bodies (every
  harvestable addr masked; sender-self-masked `***@` and website URLs are not addresses).

### Possible follow-ups (not done)
- **Deploy** the integration (David's call — publishes Yahoo bodies publicly; masking verified).
- The ~150 separately-uploaded Yahoo **"Files"** (PDFs/schematics/software on the same archive.org item)
  could become a "Yahoo Files" page. Embedded mbox attachments currently just link to the archive.org item.
- The weekly `refresh_local.sh` only ingests new groups.io mail; the Yahoo era is static/frozen (no
  ongoing ingest needed).
