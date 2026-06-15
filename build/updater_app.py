#!/usr/bin/env python3
"""TS2068 Archive Updater — a small native (Tkinter) desktop app that runs the weekly
refresh (build/refresh_local.sh) on demand and streams its output, so the maintainer
can update the archive with a button instead of the terminal.

Runs under a python with a MODERN Tk (Homebrew python3.13 + Tk 9 — install once with
`brew install python-tk@3.13`). Do NOT run it under /usr/bin/python3: that ships Apple's
ancient Tk 8.5.9, which on modern macOS ignores widget background colors and renders the
dark UI as invisible light-on-white. See build/make_updater_app.sh.

macOS Aqua refuses to recolor native tk.Button and tk.Scrollbar widgets, so the UI uses
custom flat widgets (FlatButton, DarkScrollbar) to keep every element dark and consistent.

Launched by the generated "TS2068 Archive Updater.app" (see build/make_updater_app.sh).
"""
import os, subprocess, threading, queue, datetime, webbrowser
import tkinter as tk
from tkinter import messagebox

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "build", "refresh_local.sh")
RECLASSIFY = os.path.join(ROOT, "build", "reclassify_all.sh")
SITE = "https://timex-sinclair-projects.github.io/ts2068-list-archive/"

# Palette
BG, FG, SUB = "#1b1d22", "#e8e8e8", "#9aa0aa"
ACCENT, ACCENT_HOVER = "#3b82f6", "#2f6fd0"
PANEL, PANEL_FG = "#0f1115", "#cdd3da"
SUBTLE, SUBTLE_HOVER = "#2a2d34", "#363a43"
DISABLED_BG, DISABLED_FG = "#23262d", "#5b616b"
LINK, LINK_HOVER = "#7aa2f7", "#a7c0ff"
BORDER = "#2a2d34"
THUMB, THUMB_HOVER = "#3a3e47", "#4a4f5a"


class FlatButton(tk.Frame):
    """A flat, fully-themeable button (a Label in a Frame). Unlike tk.Button it honors
    its colors on macOS Aqua, supports hover, and has an enabled/disabled state."""

    def __init__(self, parent, text, command, *, bg, fg, hover,
                 disabled_bg=DISABLED_BG, disabled_fg=DISABLED_FG,
                 font=("Helvetica Neue", 14, "bold"), padx=16, pady=9):
        super().__init__(parent, bg=bg, highlightthickness=0, bd=0)
        self._command = command
        self._bg, self._fg, self._hover = bg, fg, hover
        self._dbg, self._dfg = disabled_bg, disabled_fg
        self._enabled = True
        self.lbl = tk.Label(self, text=text, bg=bg, fg=fg, font=font, padx=padx, pady=pady)
        self.lbl.pack()
        for w in (self, self.lbl):
            w.bind("<Enter>", self._enter)
            w.bind("<Leave>", self._leave)
            w.bind("<Button-1>", self._click)
        self.configure(cursor="pointinghand")

    def _paint(self, bg, fg):
        self.configure(bg=bg)
        self.lbl.configure(bg=bg, fg=fg)

    def _enter(self, _):
        if self._enabled:
            self._paint(self._hover, self._fg)

    def _leave(self, _):
        if self._enabled:
            self._paint(self._bg, self._fg)

    def _click(self, _):
        if self._enabled and self._command:
            self._command()

    def set_enabled(self, on):
        self._enabled = bool(on)
        self.configure(cursor="pointinghand" if on else "arrow")
        self._paint(self._bg if on else self._dbg, self._fg if on else self._dfg)


class DarkScrollbar(tk.Canvas):
    """A thin, dark, rounded scrollbar drawn on a Canvas. Pairs with a Text widget:
    set the Text's yscrollcommand to .set and call .attach(text.yview)."""

    def __init__(self, parent, *, width=12, trough=PANEL, thumb=THUMB, thumb_hover=THUMB_HOVER):
        super().__init__(parent, width=width, bg=trough, highlightthickness=0, bd=0)
        self._thumb, self._thumb_hover = thumb, thumb_hover
        self._first, self._last = 0.0, 1.0
        self._command = None
        self._drag_off = 0.0
        self._hot = False
        self.bind("<Configure>", lambda e: self._redraw())
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._press)
        self.bind("<B1-Motion>", self._drag)

    def attach(self, command):
        self._command = command

    def set(self, first, last):                       # Text yscrollcommand callback
        self._first, self._last = float(first), float(last)
        self._redraw()

    def _on_enter(self, _):
        self._hot = True
        self._redraw()

    def _on_leave(self, _):
        self._hot = False
        self._redraw()

    def _round_rect(self, x0, y0, x1, y1, r, **kw):
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        pts = [x0 + r, y0, x1 - r, y0, x1, y0, x1, y0 + r, x1, y1 - r, x1, y1,
               x1 - r, y1, x0 + r, y1, x0, y1, x0, y1 - r, x0, y0 + r, x0, y0]
        return self.create_polygon(pts, smooth=True, **kw)

    def _redraw(self):
        self.delete("thumb")
        if self._last - self._first >= 0.999:         # nothing to scroll → no thumb
            return
        h = self.winfo_height() or 1
        w = self.winfo_width() or 1
        top = self._first * h + 2
        bottom = self._last * h - 2
        color = self._thumb_hover if self._hot else self._thumb
        self._round_rect(3, top, w - 3, bottom, (w - 6) / 2, fill=color, outline="", tags="thumb")

    def _press(self, e):
        h = self.winfo_height() or 1
        top, bottom = self._first * h, self._last * h
        if top <= e.y <= bottom:
            self._drag_off = e.y - top                # grabbed the thumb
        else:
            self._drag_off = (bottom - top) / 2       # jump: center thumb on click
            self._move_to(e.y)

    def _drag(self, e):
        self._move_to(e.y)

    def _move_to(self, y):
        if not self._command:
            return
        h = self.winfo_height() or 1
        span = self._last - self._first
        first = max(0.0, min(1.0 - span, (y - self._drag_off) / h))
        self._command("moveto", first)


class Updater:
    def __init__(self, root):
        self.root = root
        self.q = queue.Queue()
        self.proc = None
        root.title("TS2068 Archive Updater")
        root.geometry("780x540")
        root.configure(bg=BG)
        root.minsize(620, 420)

        head = tk.Frame(root, bg=BG)
        head.pack(fill="x", padx=18, pady=(16, 6))
        tk.Label(head, text="TS2068 Archive Updater", bg=BG, fg=FG,
                 font=("Helvetica Neue", 18, "bold")).pack(anchor="w")
        tk.Label(head, text="Pull new list mail · classify · rebuild · deploy to the live site",
                 bg=BG, fg=SUB, font=("Helvetica Neue", 12)).pack(anchor="w")

        bar = tk.Frame(root, bg=BG)
        bar.pack(fill="x", padx=18, pady=6)
        self.btn = FlatButton(bar, "⟳  Run weekly update", self.start_weekly,
                              bg=ACCENT, fg="white", hover=ACCENT_HOVER)
        self.btn.pack(side="left")
        self.reclass_btn = FlatButton(bar, "⟲  Full re-classify", self.start_reclassify,
                                      bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                                      font=("Helvetica Neue", 14))
        self.reclass_btn.pack(side="left", padx=(8, 0))
        self.stop_btn = FlatButton(bar, "Stop", self.stop,
                                   bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                                   font=("Helvetica Neue", 14))
        self.stop_btn.pack(side="left", padx=(8, 0))
        self.stop_btn.set_enabled(False)
        self.dot = tk.Label(bar, text="●", bg=BG, fg="#6b7280", font=("Helvetica Neue", 16))
        self.dot.pack(side="right")
        self.status = tk.Label(bar, text="Idle", bg=BG, fg=SUB, font=("Helvetica Neue", 12))
        self.status.pack(side="right", padx=(0, 8))

        # Log panel: a Text + custom dark scrollbar inside a thin-bordered frame.
        panel = tk.Frame(root, bg=BORDER, highlightthickness=0, bd=0)
        panel.pack(fill="both", expand=True, padx=18, pady=(6, 6))
        inner = tk.Frame(panel, bg=PANEL)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        self.sb = DarkScrollbar(inner)
        self.sb.pack(side="right", fill="y")
        self.log = tk.Text(inner, bg=PANEL, fg=PANEL_FG, insertbackground=FG,
                           relief="flat", bd=0, font=("Menlo", 11), wrap="word",
                           highlightthickness=0, padx=10, pady=8,
                           yscrollcommand=self.sb.set)
        self.log.pack(side="left", fill="both", expand=True)
        self.sb.attach(self.log.yview)
        self.log.configure(state="disabled")

        foot = tk.Frame(root, bg=BG)
        foot.pack(fill="x", padx=18, pady=(0, 14))
        self._link(foot, "Open live site", lambda: webbrowser.open(SITE))
        self._link(foot, "Open project folder", lambda: subprocess.run(["open", ROOT]))
        self.last = tk.Label(foot, text="", bg=BG, fg=SUB, font=("Helvetica Neue", 11))
        self.last.pack(side="right")

        if not os.path.exists(SCRIPT):
            self._append(f"⚠ refresh script not found:\n  {SCRIPT}\n")
            self.btn.set_enabled(False)
        else:
            self._append("Ready.\n"
                         "  • Run weekly update — pull new mail, classify net-new, deploy.\n"
                         "  • Full re-classify — re-run AI on the whole back catalogue, re-summarize only\n"
                         "    the topics that changed (drift pass; slow).\n"
                         f"Project: {ROOT}\n")
        if not os.path.exists(RECLASSIFY):
            self.reclass_btn.set_enabled(False)
        root.after(120, self._drain)

    def _link(self, parent, text, cmd):
        lbl = tk.Label(parent, text=text, bg=BG, fg=LINK,
                       font=("Helvetica Neue", 12), cursor="pointinghand")
        lbl.pack(side="left", padx=(0, 16))
        lbl.bind("<Enter>", lambda _: lbl.configure(fg=LINK_HOVER))
        lbl.bind("<Leave>", lambda _: lbl.configure(fg=LINK))
        lbl.bind("<Button-1>", lambda _: cmd())

    def _set(self, text, color):
        self.status.config(text=text)
        self.dot.config(fg=color)

    def _append(self, s):
        self.log.configure(state="normal")
        self.log.insert("end", s)
        self.log.see("end")
        self.log.configure(state="disabled")

    def start_weekly(self):
        self._start(SCRIPT, "weekly update")

    def start_reclassify(self):
        if self.proc:
            return
        if not messagebox.askyesno(
                "Full re-classify",
                "Re-run AI classification on every thread with ≥6 messages, then "
                "re-summarize only the topics that changed?\n\n"
                "This makes many Claude calls, takes several minutes, and will "
                "commit + deploy the result. Use it occasionally to catch topic "
                "drift — the weekly update already handles new mail.",
                icon="warning", default="no", parent=self.root):
            return
        self._start(RECLASSIFY, "full re-classify")

    def _start(self, script, label):
        if self.proc:
            return
        self._script = script
        self.btn.set_enabled(False)
        self.reclass_btn.set_enabled(False)
        self.stop_btn.set_enabled(True)
        self._set("Running…", "#f5a623")
        self.log.configure(state="normal"); self.log.delete("1.0", "end"); self.log.configure(state="disabled")
        t0 = datetime.datetime.now().strftime("%H:%M:%S")
        self._append(f"[{t0}] starting {label}…\n\n")
        threading.Thread(target=self._worker, daemon=True).start()

    def _worker(self):
        try:
            env = dict(os.environ)
            env["PATH"] = (os.path.expanduser("~/.local/bin") + ":/opt/homebrew/bin:"
                           "/usr/local/bin:/usr/bin:/bin:" + env.get("PATH", ""))
            self.proc = subprocess.Popen(["/bin/bash", self._script], cwd=ROOT, env=env,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
            for line in self.proc.stdout:
                self.q.put(("log", line))
            code = self.proc.wait()
            self.q.put(("done", code))
        except Exception as e:
            self.q.put(("log", f"\nERROR launching update: {e}\n"))
            self.q.put(("done", -1))
        finally:
            self.proc = None

    def stop(self):
        if self.proc:
            self._append("\n⏹ stopping…\n")
            try:
                self.proc.terminate()
            except Exception:
                pass

    def _drain(self):
        try:
            while True:
                kind, val = self.q.get_nowait()
                if kind == "log":
                    self._append(val)
                else:
                    self._finish(val)
        except queue.Empty:
            pass
        self.root.after(120, self._drain)

    def _finish(self, code):
        self.btn.set_enabled(True)
        self.reclass_btn.set_enabled(os.path.exists(RECLASSIFY))
        self.stop_btn.set_enabled(False)
        ts = datetime.datetime.now().strftime("%a %H:%M")
        if code == 0:
            self._set("Done ✓", "#22c55e")
            self._append(f"\n✓ Update complete — site deployed.\n")
            self.last.config(text=f"Last run: {ts} · success")
        else:
            self._set("Failed ✗", "#ef4444")
            self._append(f"\n✗ Update failed (exit {code}). See the log above.\n")
            self.last.config(text=f"Last run: {ts} · failed (exit {code})")


if __name__ == "__main__":
    root = tk.Tk()
    Updater(root)
    root.mainloop()
