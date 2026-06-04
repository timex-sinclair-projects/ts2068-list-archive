# Uploading the attachment archive to archive.org

The wiki links every attachment to `https://archive.org/download/ts2068-groupsio-attachments/<path>`. To make those links work, upload the
local `attachments/` folder to an archive.org item named **`ts2068-groupsio-attachments`**, preserving paths.

There are **2758 files, 2.34 GB**. archive.org has no per-file size limit, so the
large PDFs/audio/video are fine.

## One-time setup
```bash
.venv/bin/pip install internetarchive
.venv/bin/ia configure          # log in with your archive.org email + password
```

## Upload (preserves the sha1 paths the wiki expects)
```bash
cd /Users/david/Downloads/TS2068/main
.venv/bin/ia upload ts2068-groupsio-attachments attachments/ \
  --metadata="title:Timex/Sinclair 2068 groups.io list — attachments" \
  --metadata="mediatype:data" \
  --metadata="collection:opensource" \
  --metadata="subject:Timex Sinclair 2068;TS2068;ZX Spectrum;retrocomputing" \
  --metadata="description:Attachments (images, software, documents, audio, video) from the TS2068 groups.io mailing list, 2020-2026. Linked from the list archive wiki."
```

`attachments/` keeps a `<sha1[:2]>/<sha1><ext>` layout, so each file lands at
`https://archive.org/download/ts2068-groupsio-attachments/<sha1[:2]>/<sha1><ext>` — exactly the URL the wiki uses.

## If you pick a different item name
Edit `archive_org_item` and `attachment_base_url` in `data/config.json`, then re-run
`python3 build/site.py && python3 build/apply_topics.py && .venv/bin/mkdocs build`.

See `data/attachments_manifest.csv` for the full file list and predicted URLs.
