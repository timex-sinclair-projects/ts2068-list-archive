#!/bin/bash
# Re-summarize a set of topic slugs across both eras, in bounded parallel.
# Default: all slugs in data/topics_def.json. Pass a comma-list to limit.
# Backs up data/sum/ once before starting.
#
#   bash build/resummarize_all.sh [slug,slug,...] [parallelism]
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
PAR="${2:-4}"
log(){ echo "[$(date '+%T')] $*"; }

if [ -n "${1:-}" ]; then
  SLUGS=$(echo "$1" | tr ',' ' ')
else
  SLUGS=$("$PY" -c "import json;print(' '.join(d['slug'] for d in json.load(open('data/topics_def.json'))))")
fi

[ -d data/sum.bak ] || { cp -r data/sum data/sum.bak; log "backed up data/sum -> data/sum.bak"; }
log "re-summarizing: $SLUGS  (parallelism $PAR)"
echo "$SLUGS" | tr ' ' '\n' | grep -v '^$' | \
  xargs -P "$PAR" -I{} bash build/resummarize_one.sh {}
log "done"
