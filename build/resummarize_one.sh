#!/bin/bash
# Re-summarize ONE topic slug across BOTH eras via the local `claude` CLI.
# Writes to a .tmp first and only swaps in on valid output, so a bad/failed run
# never clobbers the existing summary. Arg: <slug>.
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
SLUG="$1"; OUT="data/sum/$SLUG.json"; TMP="$OUT.tmp"
echo "summarize -> $OUT"
claude -p --dangerously-skip-permissions \
"You are in the repo root. Re-summarize the TS2068-archive topic '$SLUG', which now spans BOTH eras of the community list: the current groups.io era (2020->present) and the older Yahoo Group era (2001-2019, preserved from archive.org). Steps: (1) read this slug's definition in data/topics_def.json; (2) run  TIDS=\$($PY build/topic_tids.py $SLUG) && $PY build/dump_threads.py \"\$TIDS\"  to read its threads across their whole arcs — each thread header shows the date span and a URL (ts2068.groups.io = recent era, archive.org = Yahoo era). Then write $TMP as {\"summary_md\":\"2-4 short paragraphs synthesizing what the group figured out about this topic across BOTH eras — note where something traces back to early Yahoo-era discussion vs recent work\",\"key_threads\":[{\"num\":N,\"title\":\"...\",\"why\":\"...\"}]}. num = a thread's first-message number from the dump (plain groups.io numbers, or 1000000+ for Yahoo-era threads). Pick 4-8 of the most valuable key_threads spanning both eras where possible. Output nothing else."
if "$PY" -c "import json;d=json.load(open('$TMP'));assert d.get('summary_md') and isinstance(d.get('key_threads'),list)"; then
  mv "$TMP" "$OUT"
  "$PY" -c "import json;d=json.load(open('$OUT'));print('  ok:',len(d['key_threads']),'key threads')"
else
  echo "BAD output, keeping old $OUT"; rm -f "$TMP"; exit 1
fi
