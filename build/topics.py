#!/usr/bin/env python3
"""
Layer 2 (part 1): curated topic taxonomy + assignment.

Assigns every thread to one or more topics using keyword matching over the
thread title + member subjects + first-message snippet, then writes:
  data/topic_assignments.json     topic_slug -> [thread indices into threads.json]
  docs/topics/index.md            sectioned topic directory
  docs/topics/<slug>.md           per-topic page (auto stub summary + thread table)

The per-topic prose synthesis (the real "what we figured out") is filled in by
build/topic_summaries.py, which uses AI to read each topic's threads.
"""
import os, json, re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
DOCS = os.path.join(ROOT, "docs")
TDIR = os.path.join(DOCS, "topics")
os.makedirs(TDIR, exist_ok=True)

# (section, title, slug, [keyword regexes])  -- matched case-insensitively
TAXONOMY = [
 ("Machines", "TS2068 / TC2068", "ts2068", [r"\bts[\s-]?2068\b", r"\btc[\s-]?2068\b", r"\b2068\b", r"timex sinclair 2068"]),
 ("Machines", "TS1000 / ZX81 / TS1500", "ts1000-zx81", [r"\bts[\s-]?1000\b", r"\bzx[\s-]?81\b", r"\bts[\s-]?1500\b", r"\b1500\b"]),
 ("Machines", "ZX Spectrum", "zx-spectrum", [r"\bspectrum\b", r"\bzx[\s-]?spectrum\b", r"spectrum next", r"\b48k\b", r"\b128k\b"]),
 ("Machines", "Timex Computer (European: TC2048/3256)", "timex-computer-euro", [r"\btc[\s-]?2048\b", r"\btc[\s-]?3256\b", r"\b3256\b", r"timex computer", r"\btc[\s-]?2048\b", r"portugal|portuguese"]),
 ("Machines", "Prototypes & rarities", "prototypes", [r"prototype", r"\bproto\b", r"never released", r"unreleased"]),

 ("Storage & Peripherals", "Cartridges, EPROM & dumping", "cartridges", [r"cartridge", r"\beprom\b", r"\beeprom\b", r"\bcart\b", r"\baros\b", r"\blros\b", r"\bbank switch", r"dock\b"]),
 ("Storage & Peripherals", "Disk & floppy systems (Larken, AERCO, Oliger)", "disk-systems", [r"\blarken\b", r"\baerco\b", r"oliger", r"floppy", r"\bfdd\b", r"disk drive", r"\bdisk\b", r"\bzebra\b.*\bfdd\b", r"\bfd[\s-]?68\b"]),
 ("Storage & Peripherals", "TS1510 cartridge interface", "ts1510", [r"\bts[\s-]?1510\b", r"\b1510\b"]),
 ("Storage & Peripherals", "Tape, cassette & loading", "tape-loading", [r"cassette", r"\btape\b", r"loading", r"\bload error", r"\bwav\b", r"audio in"]),
 ("Storage & Peripherals", "RAM expansion & RAMdisk", "ram", [r"\bram\s*(disk|pack|expansion)", r"memory expansion", r"\bramdisk\b", r"\b32k\b ram"]),
 ("Storage & Peripherals", "Modems, serial & RS-232", "modems-serial", [r"\bmodem\b", r"rs[\s-]?232", r"serial port", r"\buart\b", r"voice[\s-]?over[\s-]?ip|voip", r"\b2050\b", r"\bdctc?\b", r"terminal program"]),
 ("Storage & Peripherals", "Printers & plotters", "printers", [r"printer", r"\bplotter\b", r"\b2040\b", r"\balphacom\b", r"thermal print"]),
 ("Storage & Peripherals", "Joysticks & controllers", "joysticks", [r"joystick", r"\bcontroller\b", r"\bkempston\b"]),
 ("Storage & Peripherals", "Pico / modern interfaces (UnoDos, etc.)", "modern-interfaces", [r"\bunodos\b", r"\buno[\s-]?dos\b", r"\bpico\b", r"\brp2040\b", r"raspberry", r"\bdivmmc\b", r"\bzxmmc\b", r"sd card", r"usb"]),

 ("Video & Hardware Mods", "Video upgrades (composite, RGB, HDMI)", "video-upgrades", [r"\bhdmi\b", r"composite", r"\brgb\b", r"video (upgrade|board|mod|out)", r"\bs[\s-]?video\b", r"\bvga\b", r"\bscart\b", r"\bntsc\b", r"\bpal\b", r"monitor"]),
 ("Video & Hardware Mods", "Repair & restoration", "repair", [r"repair", r"\bfix(ing)?\b", r"\bbroken\b", r"power supply", r"\bpsu\b", r"capacitor|\bcaps?\b", r"membrane", r"keyboard", r"\bdead\b", r"won't (turn|power|boot)", r"recap", r"voltage", r"\bsmd\b"]),
 ("Video & Hardware Mods", "Hardware projects & new boards", "hardware-projects", [r"\bpcb\b", r"\bgerber\b", r"\bkicad\b", r"new board", r"relay board", r"\bcpld\b", r"\bfpga\b", r"\bgal\b", r"interface board", r"expansion board"]),

 ("Software", "BASIC programming", "basic", [r"\bbasic\b", r"\bpoke\b", r"\bpeek\b", r"\busr\b", r"renumber", r"\brem\b kill", r"basic program"]),
 ("Software", "Machine code, Z80 & assemblers", "machine-code", [r"machine code", r"\bz80\b", r"assembl(er|y)", r"disassembl", r"\bopcode", r"\bhex\b dump", r"monitor.*disassem"]),
 ("Software", "CP/M", "cpm", [r"\bcp/?m\b"]),
 ("Software", "Games", "games", [r"\bgame\b", r"\bgames\b", r"\btetris\b", r"\bchess\b", r"adventure", r"\bcrown\b", r"\bescape\b", r"\barcade\b", r"play(ing)?\b"]),
 ("Software", "Utilities & applications", "utilities", [r"\butility\b", r"\butilities\b", r"word process", r"spreadsheet", r"database", r"\beditor\b", r"image convert", r"digitizer", r"\bmscript\b", r"\btasword\b"]),
 ("Software", "Spectrum emulation & software", "spectrum-emulation", [r"emulat", r"\bfuse\b", r"\bspecemu\b", r"\bsna\b", r"\bz80 file", r"\btzx\b", r"\btap\b file", r"run spectrum"]),

 ("Archiving & Media", "Tape & library archiving (TAP/TZX)", "archiving", [r"archiv", r"\btzx\b", r"\btap\b", r"preserv", r"library tape", r"\bdump(ing)?\b", r"digitiz"]),
 ("Archiving & Media", "Newsletters & documentation", "newsletters", [r"newsletter", r"\bsync\b", r"\bsincus\b", r"\btdm\b", r"time designs", r"\bzx[\s-]?appeal\b", r"\bcats\b", r"willie jones", r"scanning|scanned", r"\bocr\b", r"magazine"]),
 ("Archiving & Media", "Books & manuals", "books", [r"\bbook\b", r"\bmanual\b", r"\bbooks\b", r"documentation", r"\bguide\b", r"reference"]),

 ("Community", "User group meetings & events", "meetings", [r"meeting", r"\bvcf\b", r"\babq\b", r"user group", r"\bzoom\b", r"online meet", r"get[\s-]?together", r"\bfest\b", r"\bexpo\b", r"convention"]),
 ("Community", "For sale, wanted & collections", "marketplace", [r"for sale", r"\bwanted\b", r"\bwtb\b", r"\bebay\b", r"\bcollection\b", r"in need of a home", r"selling", r"\bfree\b to", r"giving away", r"\bauction\b"]),
 ("Community", "Other retro computers", "other-retro", [r"\bc64\b", r"commodore", r"\bapple ii\b", r"\btrs[\s-]?80\b", r"\batari\b", r"\bamiga\b", r"\bmsx\b", r"\bcoco\b"]),
]

with open(os.path.join(DATA, "threads.json"), encoding="utf-8") as f:
    threads = json.load(f)

def slugify(s, n):
    s = re.sub(r'[^A-Za-z0-9]+', '-', s.lower()).strip('-')[:60]
    return f"{s or 'thread'}-{n}"
for t in threads:
    t["slug"] = slugify(t["title"], t["first_num"])

# build searchable text per thread from messages.jsonl first-message bodies
firstbody = {}
with open(os.path.join(DATA, "messages.jsonl"), encoding="utf-8") as f:
    for line in f:
        m = json.loads(line)
        firstbody[m["index"]] = m["body"][:1500]

def thread_text(t):
    parts = [t["title"]]
    for m in t["messages"][:6]:
        parts.append(m["subject"])
        parts.append(firstbody.get(m["index"], ""))
    return " \n ".join(parts).lower()

compiled = [(sec, title, slug, [re.compile(k, re.I) for k in kws])
            for (sec, title, slug, kws) in TAXONOMY]

assign = defaultdict(list)   # slug -> [thread idx]
thread_topics = defaultdict(list)
for ti, t in enumerate(threads):
    txt = thread_text(t)
    matched = []
    for sec, title, slug, pats in compiled:
        if any(p.search(txt) for p in pats):
            matched.append(slug)
    for slug in matched:
        assign[slug].append(ti)
        thread_topics[ti].append(slug)

uncat = [ti for ti in range(len(threads)) if not thread_topics[ti]]

with open(os.path.join(DATA, "topic_assignments.json"), "w", encoding="utf-8") as f:
    json.dump({"assign": assign, "uncategorized": uncat}, f)

# ---- topic pages (stub summary + thread table) ----
meta = {slug: (sec, title) for (sec, title, slug, _) in TAXONOMY}
def md_escape(s): return s.replace("|", "\\|").replace("\n", " ").strip()

for slug, idxs in assign.items():
    sec, title = meta[slug]
    ts = sorted((threads[i] for i in idxs), key=lambda t: -t["count"])
    msgs = sum(t["count"] for t in ts)
    dates = sorted(t["end"][:10] for t in ts if t["end"])
    lines = [f"# {title}", "",
             "<!-- SUMMARY -->", "",
             f"*{len(ts)} threads · {msgs} messages"
             + (f" · {dates[0]} → {dates[-1]}*" if dates else "*"), "",
             "_A curated summary of this topic is being written._", "",
             "## Threads", "",
             "| Thread | Msgs | Activity | Started by |",
             "|--------|------|----------|-----------|"]
    for t in ts:
        title_md = md_escape(t["title"])[:80]
        cell = (f"[{title_md}](../threads/t/{t['slug']}.md)"
                if t["count"] >= 2 else title_md)
        cnt = f"[{t['count']} 💬]({t['first_url']})"
        starter = md_escape(t["participants"][0])[:24] if t["participants"] else ""
        att = " 📎" if t["attachment_count"] else ""
        lines.append(f"| {cell}{att} | {cnt} | {t['end'][:10]} | {starter} |")
    with open(os.path.join(TDIR, f"{slug}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

# ---- topics index (sectioned) ----
sections = []
seen = set()
for sec, title, slug, _ in TAXONOMY:
    if sec not in seen:
        sections.append(sec); seen.add(sec)
idx = ["# Topics", "",
       "Curated entry points into the archive. Each page summarizes what the group "
       "has discussed and links to the relevant threads. "
       "Threads can appear under more than one topic.", ""]
for sec in sections:
    idx.append(f"## {sec}")
    idx.append("")
    for s2, title, slug, _ in TAXONOMY:
        if s2 != sec:
            continue
        n = len(assign.get(slug, []))
        if n == 0:
            continue
        idx.append(f"- [{title}]({slug}.md) — {n} threads")
    idx.append("")
idx.append(f"\n*{len(uncat)} threads are not yet categorized; "
           "find them via the [thread index](../threads/index.md) or search.*")
with open(os.path.join(TDIR, "index.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(idx))

print(f"assigned {len(threads)-len(uncat)}/{len(threads)} threads to "
      f"{len([s for s in assign if assign[s]])} topics; {len(uncat)} uncategorized")
print("topic sizes:")
for sec, title, slug, _ in TAXONOMY:
    print(f"  {len(assign.get(slug,[])):4d}  {title}")
