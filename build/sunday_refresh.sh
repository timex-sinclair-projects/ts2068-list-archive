#!/bin/bash
# Sunday full maintenance + new-project scan. A superset of build/refresh_local.sh:
#   1. transcribe + summarize NEW Zoom meetings  (if the TS1000 drive is mounted)
#   2. standard refresh: new list mail -> classify net-new -> build -> deploy -> commit/push
#   3. scan recent discussions for UNTRACKED community projects -> data/project_proposals.json
#      (review them in the updater app's Proposals tab)
#   4. rebuild + deploy + commit, so meeting/proposal changes land even if step 2 found no new mail
#
# This script never calls `claude` directly — it delegates the AI work to the project's
# existing scripts (refresh_local.sh, summarize_meetings.sh) and to propose_projects.sh.
# For UNATTENDED operation those need Claude Code's skip-permissions flag; the existing
# scripts hardcode it, and the project scan reads it from build/ai_flags.env — see
# build/ai_flags.env.example.  Scheduled by deploy/com.timexsinclair.archive.sunday.plist.
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
[ -f build/ai_flags.env ] && . build/ai_flags.env
export CLAUDE_FLAGS="${CLAUDE_FLAGS:-}"
log(){ echo "[$(date '+%F %T')] $*"; }

log "===== Sunday refresh starting ====="

ZOOM="${TS_ZOOM_DIR:-/Volumes/TS1000/Zoom}"
if [ -d "$ZOOM" ]; then
  log "transcribe + summarize new Zoom meetings (source: $ZOOM)"
  caffeinate -i "$PY" build/transcribe_meetings.py || log "transcription had issues (continuing)"
  bash build/summarize_meetings.sh                  || log "summarize had issues (continuing)"
else
  log "TS1000 Zoom drive not mounted ($ZOOM) — skipping meeting transcription"
fi

log "standard refresh (new list mail -> classify -> build -> deploy)"
bash build/refresh_local.sh || log "refresh_local returned nonzero (continuing)"

log "scan recent discussions for untracked projects"
bash build/propose_projects.sh --recent 14 || log "project scan failed (continuing)"

# Ensure meeting + proposal changes are built, deployed and committed even if
# refresh_local.sh exited early (no new mail). Redundant when it already deployed.
log "rebuild + deploy + commit"
"$PY" build/threads.py       || true
"$PY" build/apply_topics.py  || true
"$PY" build/projects.py      || true
"$PY" build/meetings.py      || true
"$PY" build/wordpress.py     || true
"$PY" -m mkdocs gh-deploy --force || log "gh-deploy failed"
git add data/ docs/ mkdocs.yml
git commit -m "Sunday refresh: meetings + project proposals [skip ci]" || log "nothing to commit"
git push origin HEAD:main || log "push failed"
log "===== Sunday refresh done ====="
