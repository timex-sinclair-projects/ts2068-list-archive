#!/bin/bash
# Regenerate the whole wiki from the mbox seeds (groups.io + Yahoo).
# Usage: bash build/build_all.sh
# NOTE: this reuses the existing AI outputs in data/topic_index.json + data/sum/.
#       To re-run the AI topic pass, regenerate those first (classify_bulk.sh /
#       resummarize_all.sh, or the curation workflow).
# Requires BOTH messages.mbox AND yahoo_messages.mbox locally (both gitignored). The
# Yahoo step aborts loudly if its mbox is missing — that's intentional, so a full
# rebuild never silently drops the Yahoo era from messages.jsonl.
set -e
cd "$(dirname "$0")/.."

echo "[1/7] extract groups.io messages + attachments"
python3 build/extract.py
echo "[2/7] extract Yahoo-era messages (archive.org mbox)"
python3 build/extract_yahoo.py
echo "[3/7] assemble threads"
python3 build/threads.py
echo "[4/7] generate site scaffold (index, thread pages)"
python3 build/site.py
echo "[5/7] apply AI topic classifications + summaries"
python3 build/apply_topics.py
echo "[6/8] generate community project tracker"
python3 build/projects.py
echo "[7/9] generate meeting recaps (from AI summaries)"
python3 build/meetings.py
echo "[8/9] build static site -> ./site"
.venv/bin/mkdocs build -q
echo "[9/9] export Community Projects page for WordPress"
python3 build/wordpress.py
echo "done. preview with: .venv/bin/mkdocs serve"
