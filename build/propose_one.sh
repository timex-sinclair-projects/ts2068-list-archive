#!/bin/bash
# Scan ONE corpus chunk for untracked projects via the local `claude` CLI. Resumable.
# Args: <chunk_json> <out_json>.  Used by propose_projects.sh (xargs -P).
#
# By default this runs `claude -p` with NORMAL permissions (it may prompt). For an
# UNATTENDED run (the scheduled Sunday job), export CLAUDE_FLAGS before calling, e.g.
#   CLAUDE_FLAGS="--dangerously-skip-permissions"
# matching the project's other AI steps (classify_one.sh etc.). Opting into that is a
# deliberate choice — it is not baked into this file.
set -uo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:$PATH"
CHUNK="$1"; OUT="$2"
PY="./.venv/bin/python"; [ -x "$PY" ] || PY="python3"
CLAUDE_FLAGS="${CLAUDE_FLAGS:-}"
[ -f "$OUT" ] && { echo "skip (exists): $OUT"; exit 0; }
echo "scan -> $OUT"
claude -p $CLAUDE_FLAGS \
"You are in the repo root. Read $CHUNK — JSON {existing_projects:[{slug,name,summary}], docs:[...]}. The docs are Timex/Sinclair community discussions: mailing-list thread one-liners ('#NUM (year, Nmsg, interest I) Title — blurb [topics: ...]') and meeting recaps ('MEETING date \"title\": summary … Highlights: …'). Identify distinct, nameable COMMUNITY PROJECTS discussed here that are NOT already in existing_projects: a specific piece of hardware, software, tool, clone/reproduction, preservation effort, or ongoing initiative someone is building or maintaining. DO NOT propose: general topics, one-off questions, help requests, for-sale/wanted posts, events, or anything that matches an existing project (by slug, name, or clear synonym). Be conservative — only real, identifiable projects. For EACH new project output: slug (kebab-case, unique), name, kind (one of: project, preservation, reference), summary (one line), owners (array of people names if clear, else []), threads (array of the integer #NUMs that evidence it), meetings (array of the meeting date strings), confidence ('high'|'med'|'low'), rationale (<=20 words why it's a distinct untracked project). Write {\"proposals\":[{...}]} to $OUT (use [] if none). Output nothing else."
"$PY" -c "import json; d=json.load(open('$OUT')); assert isinstance(d.get('proposals'),list); print('  ok: %d candidate(s)' % len(d['proposals']))" \
  || { echo "BAD/empty output: $OUT (removing so it re-runs)"; rm -f "$OUT"; exit 1; }
