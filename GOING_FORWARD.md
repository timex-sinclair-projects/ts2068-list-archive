# Keeping the archive current

The archive regenerates from the canonical data in `data/` (no longer from the 4 GB mbox —
that was only the original bulk import). Going forward, new list messages are ingested from
your Gmail, threaded in, and republished automatically.

## Weekly job (automated — GitHub Action)

`.github/workflows/weekly-update.yml` runs **Saturdays at 09:30 UTC** (≈ 4:30 AM EST / 5:30 AM
EDT — GitHub cron is UTC and ignores DST) and also has a manual "Run workflow" button. Each run:

1. **Fetch** (`build/fetch_imap.py`) — IMAP, read-only, pulls every message in the `TS2068List`
   Gmail label into `data/incoming/*.eml`. It does not mark read or delete; you flush the label.
2. **Ingest** (`build/ingest_emails.py`) — for each message it:
   - keeps only genuine list posts (To `main@ts2068.groups.io`, From `…@groups.io`, not `noreply@`),
     so subscriber/admin notices are dropped;
   - reads the **exact** message number from the footer permalink (`View/Reply Online (#N)`);
   - **strips the groups.io footer** (it contains your email + a personal unsubscribe token);
   - **dedups by RFC Message-ID and by number** (so leftover/re-fetched mail is never double-added);
   - restores the sender's name from `data/sender_names.json` (delivered mail rewrites From to
     `local=domain@groups.io` and drops the display name);
   - appends to `data/messages.jsonl`.
3. **Rebuild** `threads.py` → `site.py` → `apply_topics.py` (threads re-link via `References` +
   subject, so replies attach to historical threads).
4. **Commit** the updated data/docs to `main` and **deploy** to GitHub Pages.
5. If no new messages: it stops before commit/deploy (no empty publishes).

### One-time setup (required before it works)
1. **Gmail:** enable IMAP (Gmail → Settings → Forwarding and POP/IMAP) and create an **App
   Password** (Google Account → Security → App passwords). You already have the `TS2068List` filter.
2. **Repo secrets** (Settings → Secrets and variables → Actions → New repository secret):
   - `GMAIL_USER` = `factus10@gmail.com`
   - `GMAIL_APP_PASSWORD` = the 16-char app password
3. Test it: Actions tab → "Weekly archive update" → **Run workflow**.

### Manual / local run (optional)
```bash
GMAIL_USER=… GMAIL_APP_PASSWORD=… python3 build/fetch_imap.py
python3 build/ingest_emails.py            # add --dry-run to preview
python3 build/threads.py && python3 build/site.py && python3 build/apply_topics.py
.venv/bin/mkdocs gh-deploy --force
```

## Attachments

Hosting on archive.org is no longer available, so the wiki **links attachments to the original
groups.io message** (members view/download them there). New attachments need no upload step — they
already live on groups.io. Historical attachment files remain backed up locally in `attachments/`.

## Monthly: refresh the AI topic pages

The weekly job keeps the **thread index, search, links, and tagging** current but does not re-run
the AI (classification + summaries) — that needs a Claude session, not a plain Action. About once a
month, run the topic refresh from Claude:

1. `python3 build/make_batches_drift.py` (rebuilds batches for ≥6-msg threads)
2. run the **drift-reclassify** workflow, then the **resummarize** workflow (see the saved workflow
   scripts), which refresh `data/cls2/` and `data/sum/`
3. `python3 build/apply_topics.py && .venv/bin/mkdocs gh-deploy --force`

(Or ask Claude to "run the monthly topic refresh.")

## Notes
- Keep `messages.mbox` backed up locally — it's the original source and is not in git.
- `data/messages.jsonl` is now committed and canonical; the job appends to it.
- Dedup means your manual-flush timing is safe: anything left in the label is skipped if already ingested.
