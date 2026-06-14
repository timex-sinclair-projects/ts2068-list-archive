#!/bin/bash
# Local weekly maintenance for the TS2068 archive: ingest new list mail, classify
# ONLY net-new/changed threads, re-summarize ONLY affected topics, rebuild, deploy.
# Designed for launchd (runs in local time, so 4:30 ET stays correct across DST).
#
# Requires: .env.local with GMAIL_USER + GMAIL_APP_PASSWORD (gitignored), the .venv,
# and the `claude` CLI on PATH for the two small AI steps.
# Space-safe: cd's into the repo root and uses RELATIVE paths throughout (the project
# path contains a space), so all invocations are quoted / relative.
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
log(){ echo "[$(date '+%F %T')] $*"; }

if [ ! -f .env.local ]; then
  log "ERROR: .env.local not found. Run:  cp .env.local.example .env.local"
  log "then put your (quoted) Gmail App Password in it. See GOING_FORWARD.md."
  exit 1
fi
set -a; . ./.env.local; set +a
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"

log "pull latest"; git pull --rebase --quiet origin main || true

log "fetch + ingest new list mail"
"$PY" build/fetch_imap.py   || { log "fetch failed — aborting (no partial publish)"; exit 1; }
"$PY" build/ingest_emails.py || { log "ingest failed — aborting"; exit 1; }

MSGS_CHANGED=0; git diff --quiet -- data/messages.jsonl || MSGS_CHANGED=1

log "rebuild threads + scaffold"
"$PY" build/threads.py
"$PY" build/site.py

log "detect net-new / unclassified threads"
"$PY" build/find_new.py
NEW=$("$PY" -c "import json;print(len(json.load(open('data/netnew/batch.json'))))")

if [ "$MSGS_CHANGED" -eq 0 ] && [ "$NEW" -eq 0 ]; then
  log "no new messages and nothing unclassified — done"; exit 0
fi

if [ "$NEW" -gt 0 ]; then
  log "classify $NEW net-new thread(s)"
  claude -p --dangerously-skip-permissions \
"You are in the repo root. Read data/netnew/batch.json (threads needing classification: each has fn,title,count,subjects,samples sampled across the whole thread) and data/topics_def.json (taxonomy: slug,title,def). For EACH thread, over its whole arc, decide: topics = all applicable slugs (a drifted thread gets opening AND later topics); interest 0=logistics/noise,1=normal,2=high long-term reference value; blurb <=18 words; anchors = [{topic,num}] for topics that begin mid-thread (omit for opening topic). Write {\"results\":[{\"fn\":N,\"topics\":[...],\"interest\":N,\"blurb\":\"...\",\"anchors\":[...]}]} to data/netnew/out.json covering every thread. Output nothing else."
  "$PY" build/merge_netnew.py
  AFF=$("$PY" -c "import json;print(','.join(json.load(open('data/netnew/affected_topics.json'))))")
  if [ -n "$AFF" ]; then
    log "re-summarize affected topics: $AFF"
    claude -p --dangerously-skip-permissions \
"You are in the repo root. Re-summarize these TS2068-archive topic slugs (comma list): $AFF . For EACH slug: read its definition in data/topics_def.json, then run  TIDS=\$(python3 build/topic_tids.py <slug>) && python3 build/dump_threads.py \"\$TIDS\"  to read its threads across their arcs. Then write data/sum/<slug>.json as {\"summary_md\":\"2-4 short paragraphs synthesizing what the group figured out (note where a thread drifted into the topic)\",\"key_threads\":[{\"num\":N,\"title\":\"...\",\"why\":\"...\"}]}. Output nothing else."
  fi
fi

log "rebuild topic pages + project tracker + meeting recaps + deploy"
"$PY" build/apply_topics.py
"$PY" build/projects.py
"$PY" build/meetings.py
"$PY" build/wordpress.py
"$PY" -m mkdocs gh-deploy --force

log "commit canonical data"
git add data/ docs/ mkdocs.yml
git commit -m "Local refresh: ingest + net-new topics [skip ci]" || log "nothing to commit"
git push origin HEAD:main || log "push failed"
log "done"
