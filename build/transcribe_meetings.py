#!/usr/bin/env python3
"""
Transcribe the backlog of Timex/Sinclair Zoom user-group meetings with whisper.cpp.

Source : one or more folders of <YYYY-MM-DD HH.MM.SS  Title>/ meeting dirs — by default
         ~/Documents/Zoom (fresh recordings) and /Volumes/TS1000/Zoom (archive); override
         with TS_ZOOM_DIR (os.pathsep-separated). Audio is audio_only.m4a / audioNNN.m4a,
         else extracted from the mp4.
Output : data/meetings/<YYYY-MM-DD>-<slug>.{vtt,txt,meta.json}
Engine : whisper-cli (Homebrew whisper-cpp), model ggml-large-v3-turbo, Metal-accelerated.
         Chosen over faster-whisper because this venv is on Python 3.14 (no wheels yet).

Resumable: a meeting is skipped if its .vtt already exists, so the run survives
interrupts / disk unmounts. Processes newest meetings first (they tie to active
projects). A domain prompt seeds the model with TS jargon + member names to cut the
usual mis-hearings ("Wespi" not "Westby", "PicoVideo" not "Eco Video").

  python3 build/transcribe_meetings.py            # full backlog, newest first
  python3 build/transcribe_meetings.py --list      # dry run: what would be done
  python3 build/transcribe_meetings.py --only 2026-03-15   # one meeting (test)
  python3 build/transcribe_meetings.py --limit 1   # just the first pending
"""
import os, re, sys, json, subprocess, tempfile, time, argparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Zoom recordings are read from one or more source folders. New meetings usually land in
# ~/Documents/Zoom (where they're edited before YouTube upload); the TS1000 disk holds the
# archived backlog. Override with TS_ZOOM_DIR as an os.pathsep-separated list of folders.
_ENV_DIRS = os.environ.get("TS_ZOOM_DIR")
ZOOM_DIRS = (_ENV_DIRS.split(os.pathsep) if _ENV_DIRS
             else [os.path.expanduser("~/Documents/Zoom"), "/Volumes/TS1000/Zoom"])
OUT = os.path.join(ROOT, "data", "meetings")
MODEL = os.environ.get("TS_WHISPER_MODEL",
                       os.path.expanduser("~/.cache/whisper-cpp/ggml-large-v3-turbo.bin"))
WHISPER = os.environ.get("TS_WHISPER_CLI", "/opt/homebrew/bin/whisper-cli")
FFMPEG = os.environ.get("TS_FFMPEG", "/opt/homebrew/bin/ffmpeg")

# whisper caps the initial prompt at ~224 tokens, so this is a curated ~26 of the
# recurring MEETING voices (from the user-group roster, ranked by archive activity and
# augmented with known spoken regulars who post little) + key jargon. NOT the full
# timexsinclair.com people directory (thousands of historical names → only noise).
PROMPT = ("Timex Sinclair TS2068 TS1000 TS1500 ZX81 ZX Spectrum online user group meeting. "
          "Jargon: TS-Pico, PicoVideo, ZX-Wespi, ZX-Wespi-V, Kilo Z, TS1510, LarKen, JLO, "
          "AROS, DCK cartridge, Twister board, UnoDos, FPGA, Z80, CP/M, VCF. "
          "Participants: David Anderson, Adam Trionfo, Ryan Gray, Carl Miles, Jeff Burrell, "
          "Tim Swenson, Louis Florit, Willie Jones, Ricardo Calcagno, Jack Boatwright, "
          "Paul Holmgren, John Mobley, Larry Lorenson, Richard Jelen, Paul Anderson, "
          "Joao Diogo Ramos, Thomas Hynes, Christian Mann, Mark Martin, Gustavo Pane, "
          "Ingo Schmied, Tim Horner, Michael Kutzner, Mowgli Assor, Joe Vandezande, "
          "Johnny Red, Eduardo Fuentes.")

DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})(?:[ ._]+(\d{2})\.(\d{2})\.(\d{2}))?\s*(.*)$")


def slugify(s):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s.lower()).strip("-")[:50]
    return s or "meeting"


def parse_folder(name):
    m = DATE_RE.match(name)
    if not m:
        return None
    date, hh, mm, _ss, title = m.groups()
    hhmm = (hh + mm) if hh else ""
    return {"date": date, "hhmm": hhmm, "title": title.strip(), "slug": slugify(title)}


def pick_audio(folder):
    """Return (path, needs_extract). Prefer m4a; fall back to a video file."""
    files = os.listdir(folder)
    # ignore tiny/empty audio files — some older Zoom exports wrote an empty
    # audio_only.m4a while the real audio is only in the video. >1MB ~= has content.
    m4a = [f for f in files if f.lower().endswith(".m4a")
           and os.path.getsize(os.path.join(folder, f)) > 1_000_000]
    if m4a:
        m4a.sort(key=lambda f: (f != "audio_only.m4a", len(f)))
        return os.path.join(folder, m4a[0]), False
    vids = [f for f in files if f.lower().endswith((".mp4", ".m4v", ".mov"))]
    if vids:
        vids.sort(key=lambda f: (not f.startswith("zoom_"), len(f)))
        return os.path.join(folder, vids[0]), True
    return None, False


def build_plan():
    dirs = [d for d in ZOOM_DIRS if os.path.isdir(d)]
    if not dirs:
        sys.exit("No Zoom source folder found. Looked in:\n  " + "\n  ".join(ZOOM_DIRS) +
                 "\n(mount the TS1000 disk, create ~/Documents/Zoom, or set TS_ZOOM_DIR)")
    raw = []
    for zdir in dirs:
        for d in sorted(os.listdir(zdir)):
            full = os.path.join(zdir, d)
            if not os.path.isdir(full) or d.startswith("."):
                continue
            info = parse_folder(d)
            if not info:
                continue
            info["folder"] = full
            raw.append(info)
    # disambiguate same (date, slug) by appending the time
    from collections import Counter
    key = Counter((p["date"], p["slug"]) for p in raw)
    for p in raw:
        base = f"{p['date']}-{p['slug']}"
        if key[(p["date"], p["slug"])] > 1 and p["hhmm"]:
            base += f"-{p['hhmm']}"
        p["base"] = base
    # the same meeting may sit in both the staging folder and the archive — keep one per
    # base (first wins; dirs are scanned in ZOOM_DIRS order, so ~/Documents/Zoom wins).
    seen = {}
    for p in raw:
        seen.setdefault(p["base"], p)
    plan = sorted(seen.values(), key=lambda p: (p["date"], p["hhmm"]), reverse=True)
    return plan


def transcribe(p):
    base = os.path.join(OUT, p["base"])
    audio, needs_extract = pick_audio(p["folder"])
    if not audio:
        print(f"  SKIP (no audio): {p['base']}")
        return False
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "a.wav")
        subprocess.run([FFMPEG, "-y", "-i", audio, "-ar", "16000", "-ac", "1",
                        "-c:a", "pcm_s16le", wav],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        dur = 0.0
        try:
            o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "csv=p=0", wav], capture_output=True, text=True)
            dur = float(o.stdout.strip() or 0)
        except Exception:
            pass
        t0 = time.time()
        # -mc 0 (max-context 0): don't carry a segment's text forward as context into
        # the next. Prevents whisper.cpp's "speaker label" hallucination, where a stray
        # "Name:" prefix propagates and gets stamped on every subsequent line.
        subprocess.run([WHISPER, "-m", MODEL, "-f", wav, "-l", "en", "-mc", "0",
                        "-otxt", "-ovtt", "-of", base, "--prompt", PROMPT],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elapsed = time.time() - t0
    json.dump({"date": p["date"], "time": p["hhmm"], "title": p["title"],
               "folder": os.path.basename(p["folder"]),
               "audio": os.path.basename(audio), "extracted_from_video": needs_extract,
               "model": os.path.basename(MODEL), "duration_sec": round(dur),
               "transcribe_sec": round(elapsed)},
              open(base + ".meta.json", "w"), indent=1)
    rate = (dur / elapsed) if elapsed else 0
    print(f"  ✓ {p['base']}  ({dur/60:.0f} min audio in {elapsed/60:.1f} min = {rate:.1f}x)")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true", help="dry run: show the plan")
    ap.add_argument("--only", help="only folders whose name contains this substring")
    ap.add_argument("--limit", type=int, help="process at most N pending meetings")
    args = ap.parse_args()

    os.makedirs(OUT, exist_ok=True)
    plan = build_plan()
    if args.only:
        plan = [p for p in plan if args.only in p["folder"]]
    pending = [p for p in plan if not os.path.exists(os.path.join(OUT, p["base"] + ".vtt"))]
    done = len(plan) - len(pending)
    print(f"meetings: {len(plan)} | already transcribed: {done} | pending: {len(pending)}")
    if args.limit:
        pending = pending[:args.limit]
    if args.list:
        for p in pending:
            print(f"  - {p['base']}   <- {os.path.basename(p['folder'])}")
        return
    if not os.path.exists(MODEL):
        sys.exit(f"model not found: {MODEL}")
    n = 0
    for p in pending:
        n += 1
        print(f"[{n}/{len(pending)}] {p['base']}")
        try:
            transcribe(p)
        except subprocess.CalledProcessError as e:
            print(f"  ERROR on {p['base']}: {e}")
    print("done.")


if __name__ == "__main__":
    main()
