#!/usr/bin/env python3
"""Extract a meeting-date -> YouTube video-ID map from a YouTube 'Table data.csv'
export, into data/youtube.json (committed). build/meetings.py uses it to add a
"Watch on YouTube" link to each recap page that has a video.

Re-run whenever you export fresh YouTube data after posting new meeting videos:
  python3 build/youtube_map.py ["/path/to/Table data.csv"]
(defaults to the most recent export in ~/Downloads/Content*Timex Sinclair Fans/).
"""
import csv, re, os, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def find_csv():
    if len(sys.argv) > 1:
        return sys.argv[1]
    hits = glob.glob(os.path.expanduser("~/Downloads/Content*Timex Sinclair Fans*/Table data.csv"))
    if not hits:
        sys.exit("no CSV given and none found in ~/Downloads/Content*Timex Sinclair Fans*/")
    return sorted(hits)[-1]

def mon(s):
    return {"jan":1,"feb":2,"mar":3,"apr":4,"may":5,"jun":6,"jul":7,
            "aug":8,"sep":9,"oct":10,"nov":11,"dec":12}.get(s.lower()[:3])

def parse_date(t):
    m = re.search(r'(\d{1,2})[/-](\d{1,2})[/-](\d{2,4})', t)
    if m:
        mm, dd, yy = int(m.group(1)), int(m.group(2)), int(m.group(3))
        yy = yy + 2000 if yy < 100 else yy
        return f"{yy:04d}-{mm:02d}-{dd:02d}"
    m = re.search(r'(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})[,.]?\s+(\d{2,4})', t, re.I)
    if m and mon(m.group(1)):
        yy = int(m.group(3)); yy = yy + 2000 if yy < 100 else yy
        return f"{yy:04d}-{mon(m.group(1)):02d}-{int(m.group(2)):02d}"
    return None

def is_meeting(tl):
    return bool(re.search(r'users?\s+group', tl) or 'tsu meeting' in tl)

def main():
    csv_path = find_csv()
    rows = []
    with open(csv_path) as f:
        for r in csv.reader(f):
            if len(r) < 2:
                continue
            vid, title = r[0].strip(), r[1].strip()
            if vid in ("Content", "Total") or not vid:
                continue
            if not is_meeting(title.lower()):
                continue
            d = parse_date(title)
            if d:
                rows.append({"date": d, "video_id": vid, "title": title})
    rows.sort(key=lambda x: x["date"])
    out = os.path.join(ROOT, "data", "youtube.json")
    json.dump(rows, open(out, "w"), ensure_ascii=False, indent=1)
    sys.stderr.write(f"wrote {len(rows)} meeting videos -> data/youtube.json (source: {csv_path})\n")

if __name__ == "__main__":
    main()
