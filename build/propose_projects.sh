#!/bin/bash
# Scan the archive for untracked community projects and write data/project_proposals.json
# for review in the updater app's Proposals tab. Does NOT edit projects.json.
#
#   bash build/propose_projects.sh --all          # whole corpus (one-time backlog scan)
#   bash build/propose_projects.sh --recent 14     # last 14 days (the weekly run uses this)
#   bash build/propose_projects.sh --recent 14 6   # ... with parallelism 6
#
# Uses the local `claude` CLI. For an unattended run, export CLAUDE_FLAGS first, e.g.
#   CLAUDE_FLAGS="--dangerously-skip-permissions" bash build/propose_projects.sh --recent 14
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
log(){ echo "[$(date '+%T')] $*"; }
export CLAUDE_FLAGS="${CLAUDE_FLAGS:-}"

command -v claude >/dev/null 2>&1 || { log "ERROR: the 'claude' CLI is not on PATH."; exit 1; }

MODE="${1:-}"; CH="data/proposals/chunks"
if [ "$MODE" = "--all" ]; then
  PAR="${2:-4}"
  "$PY" build/propose_projects.py chunks --all
elif [ "$MODE" = "--recent" ]; then
  DAYS="${2:-14}"; PAR="${3:-4}"
  "$PY" build/propose_projects.py chunks --recent "$DAYS"
else
  echo "usage: $0 --all [par] | --recent <days> [par]" >&2; exit 2
fi

N=$(ls "$CH"/chunk_*.json 2>/dev/null | wc -l | tr -d ' ')
[ "$N" -eq 0 ] && { log "no chunks (nothing in scope) — leaving proposals unchanged"; exit 0; }
log "scanning $N chunk(s) with parallelism $PAR"
ls "$CH"/chunk_*.json | sed -E 's#.*chunk_([0-9]+)\.json#\1#' | \
  xargs -P "$PAR" -I{} bash build/propose_one.sh "$CH/chunk_{}.json" "data/proposals/pout_{}.json"

log "merging"
"$PY" build/propose_projects.py merge
log "done -> data/project_proposals.json"
