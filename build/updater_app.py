#!/usr/bin/env python3
"""TS2068 Archive Updater — a small native (Tkinter) desktop app that runs the weekly
refresh (build/refresh_local.sh) on demand and streams its output, so the maintainer
can update the archive with a button instead of the terminal.

Runs under the SYSTEM python (/usr/bin/python3) which ships Tk; the refresh script it
launches uses the project's own .venv internally. Because the user launches this app
interactively, it has the macOS Documents/TCC permissions that the background launchd
job lacks (that job fails with "Operation not permitted").

Launched by the generated "TS2068 Archive Updater.app" (see build/make_updater_app.sh).
"""
import os, subprocess, threading, queue, datetime, webbrowser
import tkinter as tk
from tkinter import scrolledtext

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "build", "refresh_local.sh")
SITE = "https://timex-sinclair-projects.github.io/ts2068-list-archive/"
BG, FG, SUB = "#1b1d22", "#e8e8e8", "#9aa0aa"
ACCENT = "#3b82f6"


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
        self.btn = tk.Button(bar, text="  ⟳  Run weekly update  ", command=self.start,
                             font=("Helvetica Neue", 14, "bold"), fg="white", bg=ACCENT,
                             activebackground="#2f6fd0", relief="flat", bd=0,
                             highlightthickness=0, padx=10, pady=8)
        self.btn.pack(side="left")
        self.stop_btn = tk.Button(bar, text="Stop", command=self.stop, state="disabled",
                                  relief="flat", bd=0, padx=10, pady=8)
        self.stop_btn.pack(side="left", padx=(8, 0))
        self.dot = tk.Label(bar, text="●", bg=BG, fg="#6b7280", font=("Helvetica Neue", 16))
        self.dot.pack(side="right")
        self.status = tk.Label(bar, text="Idle", bg=BG, fg=SUB, font=("Helvetica Neue", 12))
        self.status.pack(side="right", padx=(0, 8))

        self.log = scrolledtext.ScrolledText(root, bg="#0f1115", fg="#cdd3da",
            insertbackground=FG, relief="flat", font=("Menlo", 11), wrap="word",
            highlightthickness=1, highlightbackground="#2a2d34")
        self.log.pack(fill="both", expand=True, padx=18, pady=(6, 6))
        self.log.configure(state="disabled")

        foot = tk.Frame(root, bg=BG)
        foot.pack(fill="x", padx=18, pady=(0, 14))
        self._link(foot, "Open live site", lambda: webbrowser.open(SITE))
        self._link(foot, "Open project folder", lambda: subprocess.run(["open", ROOT]))
        self.last = tk.Label(foot, text="", bg=BG, fg=SUB, font=("Helvetica Neue", 11))
        self.last.pack(side="right")

        if not os.path.exists(SCRIPT):
            self._append(f"⚠ refresh script not found:\n  {SCRIPT}\n")
            self.btn.config(state="disabled")
        else:
            self._append("Ready. Click “Run weekly update”.\n"
                         f"Project: {ROOT}\n")
        root.after(120, self._drain)

    def _link(self, parent, text, cmd):
        b = tk.Button(parent, text=text, command=cmd, relief="flat", bd=0, bg=BG,
                      fg="#7aa2f7", activebackground=BG, activeforeground="#a7c0ff",
                      font=("Helvetica Neue", 12), cursor="pointinghand")
        b.pack(side="left", padx=(0, 16))

    def _set(self, text, color):
        self.status.config(text=text)
        self.dot.config(fg=color)

    def _append(self, s):
        self.log.configure(state="normal")
        self.log.insert("end", s)
        self.log.see("end")
        self.log.configure(state="disabled")

    def start(self):
        if self.proc:
            return
        self.btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self._set("Running…", "#f5a623")
        self.log.configure(state="normal"); self.log.delete("1.0", "end"); self.log.configure(state="disabled")
        t0 = datetime.datetime.now().strftime("%H:%M:%S")
        self._append(f"[{t0}] starting weekly update…\n\n")
        threading.Thread(target=self._worker, daemon=True).start()

    def _worker(self):
        try:
            env = dict(os.environ)
            env["PATH"] = (os.path.expanduser("~/.local/bin") + ":/opt/homebrew/bin:"
                           "/usr/local/bin:/usr/bin:/bin:" + env.get("PATH", ""))
            self.proc = subprocess.Popen(["/bin/bash", SCRIPT], cwd=ROOT, env=env,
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
        self.btn.config(state="normal")
        self.stop_btn.config(state="disabled")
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
