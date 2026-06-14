#!/bin/bash
# Summarize ONE meeting transcript into a PUBLIC summary via the local `claude` CLI.
# The raw transcript stays private; only this summary is published. Writes to a .tmp
# first and swaps in only on valid output. Arg: <base> (path without extension, e.g.
# data/meetings/2026-06-01-tsu-meeting-monday).
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
BASE="$1"; TXT="$BASE.txt"; OUT="$BASE.summary.json"; TMP="$OUT.tmp"
[ -f "$TXT" ] || { echo "no transcript: $TXT"; exit 1; }
echo "summarize -> $OUT"
claude -p --dangerously-skip-permissions \
"You are in the repo root. Read the Timex/Sinclair user-group Zoom meeting transcript at '$TXT'. Also read data/projects.json (community projects: each has slug,name) and data/topics_def.json (topic taxonomy: slug,title). The transcript is PRIVATE; the summary you write is PUBLIC, so summarize the substance and skip personal/off-topic chit-chat, health updates, and side conversation. Write $TMP as JSON: {\"summary_md\":\"2-4 short paragraphs recapping what the group actually covered — project updates, technical findings/answers, demos, announcements, decisions\",\"topics\":[up to 6 of the MOST relevant topic slugs from topics_def.json — the meeting's main subjects, not every passing mention],\"projects\":[slugs from projects.json of any community project discussed or updated in this meeting],\"attendees\":[named participants you can confidently identify from the transcript],\"highlights\":[up to 5 short one-line bullets of the most notable items]}. Use ONLY slugs that exist in those two files. Output nothing else." \
  >/dev/null 2>&1
if "$PY" -c "import json;d=json.load(open('$TMP'));assert d.get('summary_md') and isinstance(d.get('projects'),list)"; then
  mv "$TMP" "$OUT"
  "$PY" -c "import json;d=json.load(open('$OUT'));print('  ok: topics=%d projects=%s highlights=%d'%(len(d.get('topics',[])),d.get('projects',[]),len(d.get('highlights',[]))))"
else
  echo "  BAD output, keeping none"; rm -f "$TMP"; exit 1
fi
