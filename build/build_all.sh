#!/bin/bash
# Regenerate the whole wiki from messages.mbox.
# Usage: bash build/build_all.sh
# NOTE: this reuses the existing AI outputs in data/cls/ and data/sum/.
#       To re-run the AI topic pass, regenerate those via the curation workflow first.
set -e
cd "$(dirname "$0")/.."

echo "[1/5] extract messages + attachments"
python3 build/extract.py
echo "[2/5] assemble threads"
python3 build/threads.py
echo "[3/5] generate site scaffold (index, thread pages)"
python3 build/site.py
echo "[4/5] apply AI topic classifications + summaries"
python3 build/apply_topics.py
echo "[5/5] build static site -> ./site"
.venv/bin/mkdocs build -q
echo "done. preview with: .venv/bin/mkdocs serve"
