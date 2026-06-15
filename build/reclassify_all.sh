#!/bin/bash
# FULL re-classification of the archive — the on-demand local equivalent of the old
# monthly cloud routine. Re-classifies EVERY drift-prone thread (>= MIN_MSGS messages)
# over its whole arc, re-summarizes the topics whose membership changed, then deploys.
#
# This is heavy: many `claude -p` calls, several minutes, and it commits + pushes +
# gh-deploys. The weekly refresh (build/refresh_local.sh) only touches net-new threads;
# this re-examines the back catalogue to catch classification drift as topics evolve.
# Only topics whose membership actually changed get re-summarized (merge_netnew
# --changed-only), so a pass that shifts few threads stays cheap.
# It reuses the validated bulk scripts (classify_bulk / merge_netnew / resummarize_all).
#
#   bash build/reclassify_all.sh [min_msgs] [chunk_size] [parallelism]
#       min_msgs    default 6  (only threads this long can really drift)
#       chunk_size  default 40 threads per claude call
#       parallelism default 4  concurrent claude calls
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
log(){ echo "[$(date '+%F %T')] $*"; }
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
MIN="${1:-6}"; SIZE="${2:-40}"; PAR="${3:-4}"

command -v claude >/dev/null 2>&1 || { log "ERROR: the 'claude' CLI is not on PATH — needed for the AI steps."; exit 1; }

log "pull latest"; git pull --rebase --quiet origin main || true

log "rebuild threads + scaffold (classify against current data)"
"$PY" build/threads.py
"$PY" build/site.py

log "select ALL drift-prone threads (>= $MIN msgs)"
"$PY" build/find_new.py --all "$MIN"
N=$("$PY" -c "import json;print(len(json.load(open('data/netnew/batch.json'))))")
log "$N thread(s) selected for re-classification"
[ "$N" -eq 0 ] && { log "nothing to re-classify — done"; exit 0; }

# Fresh start: clear any chunks from a previous run so nothing is silently reused.
rm -rf data/netnew/chunks data/netnew/out.json

log "classify in bounded parallel (chunk $SIZE, parallelism $PAR) — this is the long part"
bash build/classify_bulk.sh "$SIZE" "$PAR"
"$PY" build/merge_netnew.py --changed-only

AFF=$("$PY" -c "import json;print(','.join(json.load(open('data/netnew/affected_topics.json'))))")
if [ -n "$AFF" ]; then
  log "re-summarize ONLY changed topics: $AFF"
  bash build/resummarize_all.sh "$AFF" "$PAR"
else
  log "no topic memberships changed — skipping re-summarize"
fi

log "rebuild topic pages + project tracker + meeting recaps + WordPress, then deploy"
"$PY" build/apply_topics.py
"$PY" build/projects.py
"$PY" build/meetings.py
"$PY" build/wordpress.py
"$PY" -m mkdocs gh-deploy --force

log "commit canonical data"
git add data/ docs/ mkdocs.yml
git commit -m "Full re-classify: drift reclassification + topic resummaries [skip ci]" || log "nothing to commit"
git push origin HEAD:main || log "push failed"
log "done — full re-classify complete"
