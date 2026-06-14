#!/bin/bash
# Summarize all meeting transcripts that lack a .summary.json, in bounded parallel.
# Resumable. Produces data/meetings/<base>.summary.json for build/meetings.py.
#
#   bash build/summarize_meetings.sh [parallelism]
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
PAR="${1:-4}"
log(){ echo "[$(date '+%T')] $*"; }

LIST="$(mktemp)"
for t in data/meetings/*.txt; do
  b="${t%.txt}"
  [ -f "$b.summary.json" ] || printf '%s\n' "$b"
done > "$LIST"
n=$(wc -l < "$LIST" | tr -d ' ')
log "meetings needing a summary: $n (parallelism $PAR)"
[ "$n" -eq 0 ] && { rm -f "$LIST"; log "nothing to do"; exit 0; }
xargs -P "$PAR" -I{} bash build/summarize_one.sh {} < "$LIST"
rm -f "$LIST"
log "done"
