#!/usr/bin/env python3
"""Prepare the attachment set for upload to archive.org.

Writes:
  data/attachments_manifest.csv   one row per attachment file (sha1, path, filename, type, size, first_msg, predicted url)
  UPLOAD_archive_org.md           step-by-step upload instructions + the exact `ia` command

Uploading the attachments/ tree as-is preserves the <sha1[:2]>/<sha1><ext> paths, so the
predicted URLs (https://archive.org/download/<item>/<path>) match what the wiki links to.
Change the item id / base url in data/config.json before running if you want a different name.
"""
import os, json, csv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
cfg = json.load(open(os.path.join(DATA, "config.json")))
ITEM = cfg["archive_org_item"]
BASE = cfg["attachment_base_url"]
man = json.load(open(os.path.join(ROOT, "attachments", "manifest.json")))

rows = []
total = 0
for sha1, m in man.items():
    rel = m["path"].split("attachments/", 1)[-1]
    total += m["size"]
    rows.append([sha1, rel, m["filename"], m["content_type"], m["size"],
                 m.get("first_msg", ""), BASE + rel])
rows.sort(key=lambda r: -r[4])

with open(os.path.join(DATA, "attachments_manifest.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sha1", "path", "original_filename", "content_type", "size_bytes", "first_msg_num", "archive_url"])
    w.writerows(rows)

gb = total / 1e9
instr = f"""# Uploading the attachment archive to archive.org

The wiki links every attachment to `{BASE}<path>`. To make those links work, upload the
local `attachments/` folder to an archive.org item named **`{ITEM}`**, preserving paths.

There are **{len(man)} files, {gb:.2f} GB**. archive.org has no per-file size limit, so the
large PDFs/audio/video are fine.

## One-time setup
```bash
.venv/bin/pip install internetarchive
.venv/bin/ia configure          # log in with your archive.org email + password
```

## Upload (preserves the sha1 paths the wiki expects)
```bash
cd {ROOT}
.venv/bin/ia upload {ITEM} attachments/ \\
  --metadata="title:Timex/Sinclair 2068 groups.io list — attachments" \\
  --metadata="mediatype:data" \\
  --metadata="collection:opensource" \\
  --metadata="subject:Timex Sinclair 2068;TS2068;ZX Spectrum;retrocomputing" \\
  --metadata="description:Attachments (images, software, documents, audio, video) from the TS2068 groups.io mailing list, 2020-2026. Linked from the list archive wiki."
```

`attachments/` keeps a `<sha1[:2]>/<sha1><ext>` layout, so each file lands at
`https://archive.org/download/{ITEM}/<sha1[:2]>/<sha1><ext>` — exactly the URL the wiki uses.

## If you pick a different item name
Edit `archive_org_item` and `attachment_base_url` in `data/config.json`, then re-run
`python3 build/site.py && python3 build/apply_topics.py && .venv/bin/mkdocs build`.

See `data/attachments_manifest.csv` for the full file list and predicted URLs.
"""
with open(os.path.join(ROOT, "UPLOAD_archive_org.md"), "w", encoding="utf-8") as f:
    f.write(instr)

print(f"files: {len(man)}  total: {gb:.2f} GB")
print(f"wrote data/attachments_manifest.csv and UPLOAD_archive_org.md")
print(f"item: {ITEM}")
