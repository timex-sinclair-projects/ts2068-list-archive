#!/bin/bash
# Classify ONE net-new chunk via the local `claude` CLI. Resumable + validated.
# Args: <chunk_json> <out_json>.  Used by classify_bulk.sh (xargs -P).
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
CHUNK="$1"; OUT="$2"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
[ -f "$OUT" ] && { echo "skip (exists): $OUT"; exit 0; }
echo "classify -> $OUT"
claude -p --dangerously-skip-permissions \
"You are in the repo root. Read $CHUNK (a JSON list of mailing-list threads; each has fn,title,count,subjects, and samples taken across the whole thread) and data/topics_def.json (the topic taxonomy: slug,title,def). These are threads from the Timex/Sinclair 2068 community list. For EACH thread, judging its whole arc, decide: topics = ALL applicable topic slugs (a thread that drifts in subject gets both its opening AND later topics); interest = 0 (logistics/noise), 1 (normal discussion), or 2 (high long-term reference value — technical solutions, how-tos, project results, definitive answers worth finding again); blurb = a <=18-word summary; anchors = [{\"topic\":slug,\"num\":N}] for any topic that only BEGINS mid-thread (omit for the opening topic; num is the sample's num where it starts). Use ONLY slugs that exist in data/topics_def.json. Write {\"results\":[{\"fn\":N,\"topics\":[...],\"interest\":N,\"blurb\":\"...\",\"anchors\":[...]}]} to $OUT covering EVERY thread in the chunk. Output nothing else."
"$PY" -c "import json; d=json.load(open('$OUT')); assert isinstance(d.get('results'),list) and d['results']; print('  ok: %d results' % len(d['results']))" \
  || { echo "BAD/empty output: $OUT (removing so it re-runs)"; rm -f "$OUT"; exit 1; }
