# Keeping the archive current (Cowork email monitor)

The archive regenerates from `messages.mbox`. To keep it live, new list emails need to be
appended and the affected topic pages refreshed. New emails self-number (they carry the
`X-Groupsio-MsgNum` header), so no guesswork is involved.

## Recommended Cowork setup

Create a scheduled Cowork action (e.g. daily) that does:

1. **Collect new messages.** Search Gmail for mail from `main@ts2068.groups.io` (or `*@ts2068.groups.io`)
   since the last run. Save each raw message as a `.eml` into `data/incoming/`.
   - The Gmail tools available in this workspace (`search_threads` / `get_thread`) can pull these;
     or set a Gmail filter that auto-labels group mail and export that label.
2. **Ingest:** `python3 build/ingest_new.py` — appends them to `messages.mbox` in date order and
   moves the `.eml` files to `data/incoming/processed/`.
3. **Rebuild the mechanical layers:** `python3 build/extract.py && python3 build/threads.py && python3 build/site.py`
   (fast — a minute or two; attachments for new messages are extracted automatically).
4. **Refresh topics for changed threads only.** Identify threads that gained messages this run and
   re-run the classification + summary step for just their topics (a scoped version of the
   `ts2068-topic-curation` workflow). For a handful of new messages you can also skip this and let
   topics refresh on a weekly/monthly cadence — the thread index + search stay current regardless.
5. **Publish:** `python3 build/apply_topics.py && .venv/bin/mkdocs gh-deploy` (pushes to GitHub Pages).

## Lighter-weight alternative

If a daily full refresh of summaries feels heavy, split the cadence:
- **Daily:** steps 1-3 + `mkdocs gh-deploy` (index + search always current; topic prose unchanged).
- **Monthly:** re-run the full `ts2068-topic-curation` workflow + `apply_topics.py` to refresh all
  syntheses and interest scores from the latest data.

## Notes

- `ingest_new.py` is idempotent per file (processed `.eml`s are moved aside).
- Attachments are deduped by content hash, so re-quoted images don't bloat the archive; new unique
  attachments should be re-uploaded to the archive.org item periodically (`build/prep_archive_org.py`
  regenerates the manifest + command).
- Keep `messages.mbox` backed up — it's the single source of truth and is not in git.
