#!/bin/bash
# Bulk-classify a large net-new backlog (e.g. the Yahoo-era import) by splitting
# data/netnew/batch.json into chunks and running classify_one.sh in bounded parallel.
# Resumable: re-running only redoes chunks whose cout_*.json is missing/invalid.
# Produces data/netnew/out.json for build/merge_netnew.py.
#
#   bash build/classify_bulk.sh [chunk_size] [parallelism]
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
SIZE="${1:-40}"; PAR="${2:-4}"
CH="data/netnew/chunks"
log(){ echo "[$(date '+%T')] $*"; }

[ -f data/netnew/batch.json ] || { echo "run build/find_new.py first"; exit 1; }
mkdir -p "$CH"
N=$("$PY" - "$SIZE" <<'PYEOF'
import json,sys,os
size=int(sys.argv[1]); b=json.load(open('data/netnew/batch.json'))
n=0
for i in range(0,len(b),size):
    json.dump(b[i:i+size],open(f'data/netnew/chunks/chunk_{n:03d}.json','w'),ensure_ascii=False)
    n+=1
print(n)
PYEOF
)
log "split into $N chunk(s) of $SIZE; classifying with parallelism $PAR"

ls "$CH"/chunk_*.json | sed -E 's#.*chunk_([0-9]+)\.json#\1#' | \
  xargs -P "$PAR" -I{} bash build/classify_one.sh "$CH/chunk_{}.json" "$CH/cout_{}.json"

log "combining"
"$PY" - <<'PYEOF'
import json,glob
res=[]; miss=[]
for f in sorted(glob.glob('data/netnew/chunks/chunk_*.json')):
    o=f.replace('chunk_','cout_')
    try:
        d=json.load(open(o)); assert d.get('results'); res+=d['results']
    except Exception:
        miss.append(o)
json.dump({'results':res},open('data/netnew/out.json','w'),ensure_ascii=False)
print(f"combined: {len(res)} results; missing/failed chunks: {len(miss)}")
for m in miss: print("  MISSING:", m)
PYEOF
log "done -> data/netnew/out.json"
