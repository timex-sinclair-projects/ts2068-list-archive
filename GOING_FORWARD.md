# Keeping the archive current

The archive regenerates from canonical data in `data/` (the 4 GB mbox was only the
original import). Updates are **incremental** and run **locally**.

> **Trigger (as of 2026-06-15): ON DEMAND, not scheduled.** Run `refresh_local.sh` by clicking
> **Run weekly update** in the **"TS2068 Archive Updater.app"** (see memory `updater-app-tk`).
> The weekly launchd schedule described below is **currently disabled** (job unloaded; installed
> plist renamed to `…/LaunchAgents/com.timexsinclair.archive.refresh.plist.disabled`). The
> "One-time setup" steps below still apply if you ever want to re-enable the automatic schedule.

## How state is tracked (the meta index)

`data/topic_index.json` is the authoritative record of AI processing, keyed by each
thread's **`first_num`** (its first message's groups.io number — stable, unlike a thread's
position). For every thread it stores its topics, interest score, blurb, mid-thread anchors,
and the message count when it was last classified. Because it keys on `first_num`, it survives
`threads.json` being re-sorted on every rebuild (an earlier tid/position-based scheme silently
mis-aligned tags whenever a new thread arrived — fixed by this index).

This is what makes **net-new** processing possible: a thread needs (re)classification only if
its `first_num` is absent from the index (new) or its message count changed (grown). Everything
else is left untouched.

## Weekly local job (launchd)

`build/refresh_local.sh`, scheduled by `deploy/com.timexsinclair.archive.refresh.plist`
(**Saturday 4:30 AM local time** — launchd honors the clock/DST, unlike cron). Each run:

1. `git pull`, then `build/fetch_imap.py` (IMAP read-only) pulls the `TS2068List` label into
   `data/incoming/`, and `build/ingest_emails.py` appends genuine new posts (footer number,
   footer stripped, dedup by Message-ID + number, sender name recovered).
2. If no new messages → exits. Otherwise rebuilds `threads.json` + the scaffold.
3. `build/find_new.py` lists only the new/changed threads.
4. **Net-new AI** (skipped if none): a short `claude -p` call classifies just those threads →
   `build/merge_netnew.py` folds them into `topic_index.json` and reports the **affected topics**;
   a second `claude -p` call re-summarizes only those topics. (Tiny — usually 1–3 threads, a few topics.)
5. `build/apply_topics.py` rebuilds topic pages + Highlights, `mkdocs gh-deploy` publishes,
   and the updated data/docs are committed to `main`.

### One-time setup
1. **Secrets:** `cp .env.local.example .env.local` and fill in your Gmail **App Password**
   (Google Account → Security → App passwords; enable IMAP in Gmail settings). `.env.local` is gitignored.
2. **Install the schedule:**
   ```bash
   cp deploy/com.timexsinclair.archive.refresh.plist ~/Library/LaunchAgents/
   launchctl load ~/Library/LaunchAgents/com.timexsinclair.archive.refresh.plist
   ```
3. **Test it now:** `bash build/refresh_local.sh` (or `launchctl start com.timexsinclair.archive.refresh`).
   Watch `data/refresh.log`. Requires the `claude` CLI on PATH and the `.venv`.

> The Mac must be awake at the scheduled time; launchd runs a missed job at next wake.

## Fallbacks / other pieces
- **`.github/workflows/weekly-update.yml`** — kept as a **manual** cloud fallback (Run workflow
  button) that does mechanical ingest only (no AI). Its scheduled trigger is disabled so it
  doesn't double-process with the local job. Needs the `GMAIL_USER`/`GMAIL_APP_PASSWORD` repo secrets.
- The remote Claude routine `trig_01BuHe133cMxbDStbMoM9auh` is **disabled** (superseded by the local job).
- **Full re-classification (drift pass)** — re-runs AI on every ≥6-msg thread + re-summarizes all
  topics — runs **on demand** via `build/reclassify_all.sh` (or the **Full re-classify** button in the
  updater app). It reuses the validated bulk scripts (`find_new.py --all` → `classify_bulk.sh` →
  `merge_netnew.py` → `resummarize_all.sh` → build → deploy). Heavy: many `claude -p` calls, minutes.
  (The old cloud path — `build/make_batches_drift.py` + `build/workflows/monthly-refresh.js` — still
  exists but is superseded by this local one-button version.)

## Attachments
Linked to the original groups.io message (members view/download there); not re-hosted.

## Notes
- Keep `messages.mbox` backed up locally — original source, not in git.
- `data/messages.jsonl` (full bodies) is committed to the **private** repo and is canonical.
- Dedup by Message-ID + number means your manual label-flushing timing is safe.
