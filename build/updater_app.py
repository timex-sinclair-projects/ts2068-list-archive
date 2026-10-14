#!/usr/bin/env python3
"""TS2068 Archive Updater — a small native (Tkinter) desktop app for maintaining the
archive. Three tabs:
  • Run       — run the weekly refresh / full re-classify on demand, with a live log.
  • Projects  — edit the community-project tracker (data/projects.json).
  • Topics    — edit the topic taxonomy the classifier extracts into (data/topics_def.json).

Runs under a python with a MODERN Tk (Homebrew python3.13 + Tk 9 — install once with
`brew install python-tk@3.13`). Do NOT run it under /usr/bin/python3: that ships Apple's
ancient Tk 8.5.9, which on modern macOS ignores widget background colors and renders the
dark UI as invisible light-on-white. See build/make_updater_app.sh.

Custom dark widgets live in build/ui_kit.py; the editors in build/editors.py.
Launched by the generated "TS2068 Archive Updater.app" (see build/make_updater_app.sh).
"""
import os, subprocess, threading, queue, datetime, webbrowser
import tkinter as tk
from tkinter import messagebox

from ui_kit import (BG, FG, SUB, ACCENT, ACCENT_HOVER, PANEL, PANEL_FG, SUBTLE, SUBTLE_HOVER,
                    LINK, LINK_HOVER, BORDER, OK, WARN, ERR,
                    FlatButton, DarkScrollbar, Segmented)
from editors import ProjectsEditor, TopicsEditor, ProposalsEditor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "build", "refresh_local.sh")
RECLASSIFY = os.path.join(ROOT, "build", "reclassify_all.sh")
PROPOSE = os.path.join(ROOT, "build", "propose_projects.sh")
SITE = "https://timex-sinclair-projects.github.io/ts2068-list-archive/"


class Updater:
    def __init__(self, root):
        self.root = root
        self.q = queue.Queue()
        self.proc = None
        root.title("TS2068 Archive Updater")
        root.geometry("920x660")
        root.configure(bg=BG)
        root.minsize(760, 560)

        head = tk.Frame(root, bg=BG)
        head.pack(fill="x", padx=18, pady=(16, 6))
        tk.Label(head, text="TS2068 Archive Updater", bg=BG, fg=FG,
                 font=("Helvetica Neue", 18, "bold")).pack(anchor="w")
        tk.Label(head, text="Run updates · edit the project tracker & topic taxonomy",
                 bg=BG, fg=SUB, font=("Helvetica Neue", 12)).pack(anchor="w")

        tabs = tk.Frame(root, bg=BG)
        tabs.pack(fill="x", padx=18, pady=(8, 4))
        self.tabbar = Segmented(tabs, ["Run", "Projects", "Topics", "Proposals"], command=self._show_tab)
        self.tabbar.pack(side="left")

        # Content area: views swapped in/out.
        self.content = tk.Frame(root, bg=BG)
        self.content.pack(fill="both", expand=True, padx=18, pady=(4, 6))
        self.run_view = tk.Frame(self.content, bg=BG)
        self._build_run_view(self.run_view)
        self.projects_view = self._make_editor(ProjectsEditor)
        self.topics_view = self._make_editor(TopicsEditor)
        self.proposals_view = self._make_editor(
            ProposalsEditor, on_project_added=lambda: getattr(self.projects_view, "reload", lambda: None)())
        self._views = {"Run": self.run_view, "Projects": self.projects_view,
                       "Topics": self.topics_view, "Proposals": self.proposals_view}
        self._show_tab("Run")

        foot = tk.Frame(root, bg=BG)
        foot.pack(fill="x", padx=18, pady=(0, 14))
        self._link(foot, "Open live site", lambda: webbrowser.open(SITE))
        self._link(foot, "Open project folder", lambda: subprocess.run(["open", ROOT]))
        self.last = tk.Label(foot, text="", bg=BG, fg=SUB, font=("Helvetica Neue", 11))
        self.last.pack(side="right")

        root.after(120, self._drain)

    def _make_editor(self, cls, **kw):
        try:
            return cls(self.content, ROOT, **kw)
        except Exception as e:                          # never let an editor break the app
            f = tk.Frame(self.content, bg=BG)
            tk.Label(f, text=f"{cls.__name__} unavailable:\n{e}", bg=BG, fg=ERR,
                     font=("Helvetica Neue", 12), justify="left").pack(padx=20, pady=20)
            return f

    def _show_tab(self, name):
        for v in self._views.values():
            v.pack_forget()
        self._views[name].pack(fill="both", expand=True)
        self.tabbar.set(name)
        if name == "Proposals" and hasattr(self.proposals_view, "reload"):
            self.proposals_view.reload()                # pick up any newly-scanned proposals

    # ---- Run view -------------------------------------------------------------
    def _build_run_view(self, parent):
        bar = tk.Frame(parent, bg=BG)
        bar.pack(fill="x", pady=(0, 6))
        self.btn = FlatButton(bar, "⟳  Run weekly update", self.start_weekly,
                              bg=ACCENT, fg="white", hover=ACCENT_HOVER)
        self.btn.pack(side="left")
        self.reclass_btn = FlatButton(bar, "⟲  Full re-classify", self.start_reclassify,
                                      bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                                      font=("Helvetica Neue", 14))
        self.reclass_btn.pack(side="left", padx=(8, 0))
        self.propose_btn = FlatButton(bar, "⌕  Find new projects", self.start_propose,
                                      bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                                      font=("Helvetica Neue", 14))
        self.propose_btn.pack(side="left", padx=(8, 0))
        self.stop_btn = FlatButton(bar, "Stop", self.stop,
                                   bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                                   font=("Helvetica Neue", 14))
        self.stop_btn.pack(side="left", padx=(8, 0))
        self.stop_btn.set_enabled(False)
        self.dot = tk.Label(bar, text="●", bg=BG, fg="#6b7280", font=("Helvetica Neue", 16))
        self.dot.pack(side="right")
        self.status = tk.Label(bar, text="Idle", bg=BG, fg=SUB, font=("Helvetica Neue", 12))
        self.status.pack(side="right", padx=(0, 8))

        panel = tk.Frame(parent, bg=BORDER, highlightthickness=0, bd=0)
        panel.pack(fill="both", expand=True, pady=(6, 0))
        inner = tk.Frame(panel, bg=PANEL)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        self.sb = DarkScrollbar(inner)
        self.sb.pack(side="right", fill="y")
        self.log = tk.Text(inner, bg=PANEL, fg=PANEL_FG, insertbackground=FG,
                           relief="flat", bd=0, font=("Menlo", 11), wrap="word",
                           highlightthickness=0, padx=10, pady=8, yscrollcommand=self.sb.set)
        self.log.pack(side="left", fill="both", expand=True)
        self.sb.attach(self.log.yview)
        self.log.configure(state="disabled")

        if not os.path.exists(SCRIPT):
            self._append(f"⚠ refresh script not found:\n  {SCRIPT}\n")
            self.btn.set_enabled(False)
        else:
            self._append("Ready.\n"
                         "  • Run weekly update — pull new mail, classify net-new, deploy.\n"
                         "  • Full re-classify — re-run AI on the whole back catalogue, re-summarize only\n"
                         "    the topics that changed (drift pass; slow).\n"
                         "Use the Projects / Topics tabs to edit the tracker and taxonomy.\n"
                         f"Project: {ROOT}\n")
        if not os.path.exists(RECLASSIFY):
            self.reclass_btn.set_enabled(False)
        if not os.path.exists(PROPOSE):
            self.propose_btn.set_enabled(False)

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

    # ---- running scripts ------------------------------------------------------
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

    def start_propose(self):
        if self.proc:
            return
        self._start(PROPOSE, "find new projects", args=["--recent", "30"])

    def _start(self, script, label, args=None):
        if self.proc:
            return
        self._script = script
        self._args = args or []
        self._show_tab("Run")
        self.btn.set_enabled(False)
        self.reclass_btn.set_enabled(False)
        self.propose_btn.set_enabled(False)
        self.stop_btn.set_enabled(True)
        self._set("Running…", WARN)
        self.log.configure(state="normal"); self.log.delete("1.0", "end"); self.log.configure(state="disabled")
        t0 = datetime.datetime.now().strftime("%H:%M:%S")
        self._append(f"[{t0}] starting {label}…\n\n")
        threading.Thread(target=self._worker, daemon=True).start()

    def _worker(self):
        try:
            env = dict(os.environ)
            env["PATH"] = (os.path.expanduser("~/.local/bin") + ":/opt/homebrew/bin:"
                           "/usr/local/bin:/usr/bin:/bin:" + env.get("PATH", ""))
            self.proc = subprocess.Popen(["/bin/bash", self._script, *self._args], cwd=ROOT, env=env,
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
        self.propose_btn.set_enabled(os.path.exists(PROPOSE))
        self.stop_btn.set_enabled(False)
        was_propose = getattr(self, "_script", None) == PROPOSE
        ts = datetime.datetime.now().strftime("%a %H:%M")
        if code == 0:
            self._set("Done ✓", OK)
            if was_propose:
                if hasattr(self.proposals_view, "reload"):
                    self.proposals_view.reload()
                self._append("\n✓ Scan complete — see the Proposals tab for candidates.\n")
            else:
                self._append("\n✓ Update complete — site deployed.\n")
            self.last.config(text=f"Last run: {ts} · success")
        else:
            self._set("Failed ✗", ERR)
            self._append(f"\n✗ Failed (exit {code}). See the log above.\n")
            self.last.config(text=f"Last run: {ts} · failed (exit {code})")


if __name__ == "__main__":
    root = tk.Tk()
    Updater(root)
    root.mainloop()
