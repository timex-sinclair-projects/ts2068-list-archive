#!/usr/bin/env python3
"""In-app editors for the two hand-maintained data files that drive the archive:

  • data/projects.json   — the community-project tracker  (ProjectsEditor)
  • data/topics_def.json — the topic taxonomy the classifier extracts into (TopicsEditor)

Each is a master list + detail form. Edits are committed to an in-memory copy as you
switch records; "Save to file" validates and writes atomically (after a one-time .bak).
Editing projects is self-contained — it just feeds build/projects.py on the next build.
Editing topics has consequences (classification keys, summaries, nav), so the topics
editor warns, with reference counts, before a slug is renamed or deleted, and reminds you
to run a Full re-classify afterward.
"""
import os, json, datetime
import tkinter as tk
from tkinter import messagebox

from ui_kit import (BG, FG, SUB, ACCENT, ACCENT_HOVER, PANEL, PANEL_FG, SUBTLE, SUBTLE_HOVER,
                    BORDER, DANGER, DANGER_HOVER, OK, WARN, ERR,
                    FlatButton, Segmented, ScrollFrame, dark_entry, dark_text, dark_listbox,
                    field_label)

STATUSES = ["active", "evergreen", "experimental", "dormant"]
KINDS = ["project", "preservation", "reference"]


def _write_json(path, obj):
    """Atomic write with a one-time .bak backup, so a bad save never corrupts the file."""
    if os.path.exists(path) and not os.path.exists(path + ".bak"):
        with open(path) as f:
            bak = f.read()
        with open(path + ".bak", "w") as f:
            f.write(bak)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def _csv(s):
    return [x.strip() for x in s.split(",") if x.strip()]


def _row(parent, label, widget, hint=None):
    field_label(parent, label).pack(fill="x", padx=2, pady=(10, 2))
    widget.pack(fill="x", padx=2)
    if hint:
        tk.Label(parent, text=hint, bg=BG, fg=SUB, font=("Helvetica Neue", 10),
                 anchor="w", justify="left").pack(fill="x", padx=2, pady=(2, 0))
    return widget


class _Status:
    """A small status line at the bottom of an editor."""
    def __init__(self, parent):
        self.lbl = tk.Label(parent, text="", bg=BG, fg=SUB, anchor="w",
                            font=("Helvetica Neue", 11))
        self.lbl.pack(fill="x", padx=2, pady=(8, 0))

    def show(self, text, color=SUB):
        self.lbl.config(text=text, fg=color)


class ProjectsEditor(tk.Frame):
    def __init__(self, parent, root_dir):
        super().__init__(parent, bg=BG)
        self.path = os.path.join(root_dir, "data", "projects.json")
        topics_path = os.path.join(root_dir, "data", "topics_def.json")
        self.current = None
        try:
            self.doc = json.load(open(self.path))
            self.projects = self.doc.setdefault("projects", [])
            self.topic_slugs = [t["slug"] for t in json.load(open(topics_path))]
        except Exception as e:
            tk.Label(self, text=f"Could not load projects.json:\n{e}", bg=BG, fg=ERR,
                     font=("Helvetica Neue", 12), justify="left").pack(padx=20, pady=20)
            return
        self._build()
        self._refresh_list()

    # ---- layout ---------------------------------------------------------------
    def _build(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        left = tk.Frame(self, bg=BG, width=240)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        left.grid_propagate(False)
        field_label(left, "Projects").pack(fill="x", pady=(0, 4))
        self.listbox = dark_listbox(left, exportselection=False)
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<<ListboxSelect>>", self._on_select)
        row = tk.Frame(left, bg=BG); row.pack(fill="x", pady=(8, 0))
        FlatButton(row, "＋ New", self._new, bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                   font=("Helvetica Neue", 12), padx=10, pady=6).pack(side="left")
        FlatButton(row, "🗑 Delete", self._delete, bg=SUBTLE, fg="#f3b0b0", hover=DANGER_HOVER,
                   font=("Helvetica Neue", 12), padx=10, pady=6).pack(side="left", padx=(6, 0))
        FlatButton(left, "💾 Save to file", self._save_file, bg=ACCENT, fg="white",
                   hover=ACCENT_HOVER, font=("Helvetica Neue", 13, "bold")).pack(fill="x", pady=(8, 0))

        right = tk.Frame(self, bg=BG)
        right.grid(row=0, column=1, sticky="nsew")
        form = ScrollFrame(right); form.pack(fill="both", expand=True)
        self.status = _Status(right)
        b = form.body

        self.f_name = _row(b, "Name", dark_entry(b))
        self.f_slug = _row(b, "Slug (identity — used in URLs & links)", dark_entry(b))
        field_label(b, "Kind").pack(fill="x", padx=2, pady=(10, 2))
        self.f_kind = Segmented(b, KINDS, font=("Helvetica Neue", 11)); self.f_kind.pack(anchor="w", padx=2)
        field_label(b, "Status").pack(fill="x", padx=2, pady=(10, 2))
        self.f_status = Segmented(b, STATUSES, font=("Helvetica Neue", 11)); self.f_status.pack(anchor="w", padx=2)
        self.f_owners = _row(b, "Owners (comma-separated)", dark_entry(b))
        self.f_summary = _row(b, "Summary (one line)", dark_entry(b))
        self.f_desc = _row(b, "Description", dark_text(b, height=5))
        self.f_topics = _row(b, "Topics", dark_listbox(b, selectmode="multiple", height=7,
                                                       exportselection=False),
                             hint="⌘-click to select several")
        for s in self.topic_slugs:
            self.f_topics.insert("end", s)
        self.f_links = _row(b, "Links (one per line:  label | url)", dark_text(b, height=4))
        self.f_threads = _row(b, "Threads (comma-separated message numbers)", dark_entry(b))
        self.f_meetings = _row(b, "Meetings (comma-separated meeting ids)", dark_entry(b))
        self.f_started = _row(b, "Started", dark_entry(b))
        self.f_activity = _row(b, "Last activity", dark_entry(b))
        self.f_review = _row(b, "Review note (optional — shows a 'needs confirmation' banner)",
                             dark_entry(b))

    def reload(self):
        """Re-read projects.json from disk (e.g. after a proposal is accepted)."""
        try:
            self.doc = json.load(open(self.path))
            self.projects = self.doc.setdefault("projects", [])
        except Exception:
            return
        self.current = None
        if hasattr(self, "listbox"):
            self._refresh_list()

    # ---- data <-> widgets -----------------------------------------------------
    def _refresh_list(self, keep=None):
        self.listbox.delete(0, "end")
        for p in self.projects:
            self.listbox.insert("end", p.get("name") or p.get("slug") or "(unnamed)")
        if keep is not None and 0 <= keep < len(self.projects):
            self.listbox.selection_set(keep)
            self.listbox.see(keep)

    def _on_select(self, _=None):
        sel = self.listbox.curselection()
        if not sel:
            return
        if self.current is not None and self.current != sel[0]:
            self._commit_current()
            self._refresh_list(keep=sel[0])   # name may have changed
        self.current = sel[0]
        self._load(self.projects[self.current])

    def _set_entry(self, w, val):
        w.delete(0, "end"); w.insert(0, val or "")

    def _load(self, rec):
        self._set_entry(self.f_name, rec.get("name", ""))
        self._set_entry(self.f_slug, rec.get("slug", ""))
        self.f_kind.set(rec.get("kind", KINDS[0]))
        self.f_status.set(rec.get("status", STATUSES[0]))
        self._set_entry(self.f_owners, ", ".join(rec.get("owners", [])))
        self._set_entry(self.f_summary, rec.get("summary", ""))
        self.f_desc.delete("1.0", "end"); self.f_desc.insert("1.0", rec.get("description", ""))
        self.f_topics.selection_clear(0, "end")
        for t in rec.get("topics", []):
            if t in self.topic_slugs:
                i = self.topic_slugs.index(t); self.f_topics.selection_set(i)
        self.f_links.delete("1.0", "end")
        self.f_links.insert("1.0", "\n".join(f"{l.get('label','')} | {l.get('url','')}"
                                             for l in rec.get("links", [])))
        self._set_entry(self.f_threads, ", ".join(str(n) for n in rec.get("threads", [])))
        self._set_entry(self.f_meetings, ", ".join(rec.get("meetings", [])))
        self._set_entry(self.f_started, rec.get("started", ""))
        self._set_entry(self.f_activity, rec.get("last_activity", ""))
        self._set_entry(self.f_review, rec.get("review", ""))

    def _commit_current(self):
        if self.current is None:
            return
        rec = self.projects[self.current]
        rec["name"] = self.f_name.get().strip()
        rec["slug"] = self.f_slug.get().strip()
        rec["kind"] = self.f_kind.get()
        rec["status"] = self.f_status.get()
        rec["owners"] = _csv(self.f_owners.get())
        rec["summary"] = self.f_summary.get().strip()
        rec["description"] = self.f_desc.get("1.0", "end").strip()
        rec["topics"] = [self.topic_slugs[i] for i in self.f_topics.curselection()]
        links = []
        for line in self.f_links.get("1.0", "end").splitlines():
            if not line.strip():
                continue
            parts = [p.strip() for p in line.split("|")]
            label = parts[0]
            url = parts[1] if len(parts) > 1 else ""
            links.append({"label": label, "url": url})
        rec["links"] = links
        ints, bad = [], []
        for tok in _csv(self.f_threads.get()):
            try:
                ints.append(int(tok))
            except ValueError:
                bad.append(tok)
        rec["threads"] = ints
        rec["meetings"] = _csv(self.f_meetings.get())
        rec["started"] = self.f_started.get().strip()
        rec["last_activity"] = self.f_activity.get().strip()
        review = self.f_review.get().strip()
        if review:
            rec["review"] = review
        else:
            rec.pop("review", None)
        return bad

    # ---- actions --------------------------------------------------------------
    def _new(self):
        if self.current is not None:
            self._commit_current()
        self.projects.append({"slug": "", "name": "New project", "kind": "project",
                              "owners": [], "status": "active", "summary": "", "description": "",
                              "topics": [], "links": [], "threads": [], "meetings": [],
                              "started": "", "last_activity": ""})
        self.current = len(self.projects) - 1
        self._refresh_list(keep=self.current)
        self._load(self.projects[self.current])
        self.status.show("New project added — fill in a unique slug, then Save to file.", WARN)

    def _delete(self):
        if self.current is None:
            return
        rec = self.projects[self.current]
        if not messagebox.askyesno("Delete project",
                                   f"Remove “{rec.get('name') or rec.get('slug')}” from the tracker?",
                                   icon="warning", default="no", parent=self):
            return
        del self.projects[self.current]
        self.current = None
        self._refresh_list()
        for w in (self.f_name, self.f_slug, self.f_owners, self.f_summary, self.f_threads,
                  self.f_meetings, self.f_started, self.f_activity, self.f_review):
            w.delete(0, "end")
        self.f_desc.delete("1.0", "end"); self.f_links.delete("1.0", "end")
        self.f_topics.selection_clear(0, "end")
        self.status.show("Project deleted (not yet written — click Save to file).", WARN)

    def _save_file(self):
        bad = self._commit_current() or []
        slugs = [p.get("slug", "").strip() for p in self.projects]
        if any(not s for s in slugs):
            self.status.show("Every project needs a non-empty slug before saving.", ERR)
            return
        dupes = {s for s in slugs if slugs.count(s) > 1}
        if dupes:
            self.status.show(f"Duplicate slug(s): {', '.join(sorted(dupes))} — must be unique.", ERR)
            return
        self.doc["updated"] = datetime.date.today().isoformat()
        try:
            _write_json(self.path, self.doc)
        except Exception as e:
            self.status.show(f"Write failed: {e}", ERR)
            return
        msg = f"Saved {len(self.projects)} projects. Run a weekly update (or rebuild) to publish."
        if bad:
            msg += f"  ⚠ ignored non-numeric thread ids: {', '.join(bad)}"
        self.status.show(msg, OK if not bad else WARN)


class TopicsEditor(tk.Frame):
    def __init__(self, parent, root_dir):
        super().__init__(parent, bg=BG)
        self.root_dir = root_dir
        self.path = os.path.join(root_dir, "data", "topics_def.json")
        self.current = None
        try:
            self.topics = json.load(open(self.path))
        except Exception as e:
            tk.Label(self, text=f"Could not load topics_def.json:\n{e}", bg=BG, fg=ERR,
                     font=("Helvetica Neue", 12), justify="left").pack(padx=20, pady=20)
            return
        self._orig_slugs = {t["slug"] for t in self.topics}
        self._build()
        self._refresh_list()

    def _build(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        left = tk.Frame(self, bg=BG, width=240)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        left.grid_propagate(False)
        field_label(left, "Topics (taxonomy)").pack(fill="x", pady=(0, 4))
        self.listbox = dark_listbox(left, exportselection=False)
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<<ListboxSelect>>", self._on_select)
        row = tk.Frame(left, bg=BG); row.pack(fill="x", pady=(8, 0))
        FlatButton(row, "＋ New", self._new, bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                   font=("Helvetica Neue", 12), padx=10, pady=6).pack(side="left")
        FlatButton(row, "🗑 Delete", self._delete, bg=SUBTLE, fg="#f3b0b0", hover=DANGER_HOVER,
                   font=("Helvetica Neue", 12), padx=10, pady=6).pack(side="left", padx=(6, 0))
        FlatButton(left, "💾 Save to file", self._save_file, bg=ACCENT, fg="white",
                   hover=ACCENT_HOVER, font=("Helvetica Neue", 13, "bold")).pack(fill="x", pady=(8, 0))

        right = tk.Frame(self, bg=BG)
        right.grid(row=0, column=1, sticky="nsew")
        form = ScrollFrame(right); form.pack(fill="both", expand=True)
        self.status = _Status(right)
        b = form.body
        tk.Label(b, text="The taxonomy the classifier sorts threads into. Renaming or deleting a "
                 "slug affects existing classifications — a Full re-classify is needed afterward.",
                 bg=BG, fg=SUB, font=("Helvetica Neue", 11), wraplength=520, justify="left",
                 anchor="w").pack(fill="x", padx=2, pady=(0, 4))
        self.f_slug = _row(b, "Slug (identity)", dark_entry(b))
        self.f_section = _row(b, "Section (groups topics in the nav)", dark_entry(b))
        self.f_title = _row(b, "Title (display name)", dark_entry(b))
        self.f_def = _row(b, "Definition (guides the AI classifier)", dark_text(b, height=8))

    def _refresh_list(self, keep=None):
        self.listbox.delete(0, "end")
        for t in self.topics:
            self.listbox.insert("end", f"{t.get('slug','')}  ·  {t.get('title','')}")
        if keep is not None and 0 <= keep < len(self.topics):
            self.listbox.selection_set(keep); self.listbox.see(keep)

    def _on_select(self, _=None):
        sel = self.listbox.curselection()
        if not sel:
            return
        if self.current is not None and self.current != sel[0]:
            self._commit_current()
            self._refresh_list(keep=sel[0])
        self.current = sel[0]
        t = self.topics[self.current]
        for w, k in ((self.f_slug, "slug"), (self.f_section, "section"), (self.f_title, "title")):
            w.delete(0, "end"); w.insert(0, t.get(k, ""))
        self.f_def.delete("1.0", "end"); self.f_def.insert("1.0", t.get("def", ""))

    def _commit_current(self):
        if self.current is None:
            return
        t = self.topics[self.current]
        t["slug"] = self.f_slug.get().strip()
        t["section"] = self.f_section.get().strip()
        t["title"] = self.f_title.get().strip()
        t["def"] = self.f_def.get("1.0", "end").strip()

    def _refs(self, slug):
        """Count where a topic slug is referenced, so a delete/rename can warn first."""
        n_threads = n_proj = 0
        has_sum = os.path.exists(os.path.join(self.root_dir, "data", "sum", f"{slug}.json"))
        try:
            idx = json.load(open(os.path.join(self.root_dir, "data", "topic_index.json")))["threads"]
            n_threads = sum(1 for r in idx.values() if slug in (r.get("topics") or []))
        except Exception:
            pass
        try:
            pj = json.load(open(os.path.join(self.root_dir, "data", "projects.json")))["projects"]
            n_proj = sum(1 for p in pj if slug in (p.get("topics") or []))
        except Exception:
            pass
        return n_threads, n_proj, has_sum

    def _new(self):
        if self.current is not None:
            self._commit_current()
        self.topics.append({"slug": "", "section": "", "title": "New topic", "def": ""})
        self.current = len(self.topics) - 1
        self._refresh_list(keep=self.current)
        self._on_select_index(self.current)
        self.status.show("New topic added — give it a unique slug, then Save to file. "
                         "Run a Full re-classify so threads can be sorted into it.", WARN)

    def _on_select_index(self, i):
        t = self.topics[i]
        for w, k in ((self.f_slug, "slug"), (self.f_section, "section"), (self.f_title, "title")):
            w.delete(0, "end"); w.insert(0, t.get(k, ""))
        self.f_def.delete("1.0", "end"); self.f_def.insert("1.0", t.get("def", ""))

    def _delete(self):
        if self.current is None:
            return
        t = self.topics[self.current]
        slug = t.get("slug", "")
        nt, npj, has = self._refs(slug)
        warn = (f"Delete topic “{slug}”?\n\n"
                f"It is referenced by {nt} classified thread(s) and {npj} project(s)"
                + (", and has a published summary page" if has else "") + ".\n\n"
                "Those references won't be cleaned up automatically — run a Full re-classify "
                "after saving to re-sort affected threads.")
        if not messagebox.askyesno("Delete topic", warn, icon="warning", default="no", parent=self):
            return
        del self.topics[self.current]
        self.current = None
        self._refresh_list()
        for w in (self.f_slug, self.f_section, self.f_title):
            w.delete(0, "end")
        self.f_def.delete("1.0", "end")
        self.status.show("Topic deleted (not yet written — click Save to file).", WARN)

    def _save_file(self):
        self._commit_current()
        slugs = [t.get("slug", "").strip() for t in self.topics]
        if any(not s for s in slugs):
            self.status.show("Every topic needs a non-empty slug before saving.", ERR)
            return
        dupes = {s for s in slugs if slugs.count(s) > 1}
        if dupes:
            self.status.show(f"Duplicate slug(s): {', '.join(sorted(dupes))} — must be unique.", ERR)
            return
        now = set(slugs)
        removed = self._orig_slugs - now
        added = now - self._orig_slugs
        if removed:
            details = []
            for s in sorted(removed):
                nt, npj, _ = self._refs(s)
                details.append(f"  • {s} — {nt} thread(s), {npj} project(s)")
            if not messagebox.askyesno(
                    "Confirm taxonomy change",
                    "These slugs are being removed or renamed:\n\n" + "\n".join(details) +
                    "\n\nClassified threads still reference the old slug(s) until you run a "
                    "Full re-classify. Save anyway?",
                    icon="warning", default="no", parent=self):
                return
        try:
            _write_json(self.path, self.topics)
        except Exception as e:
            self.status.show(f"Write failed: {e}", ERR)
            return
        self._orig_slugs = now
        msg = f"Saved {len(self.topics)} topics."
        if added or removed:
            msg += "  ⚠ Taxonomy changed — run a Full re-classify to apply."
        self.status.show(msg, WARN if (added or removed) else OK)


class ProposalsEditor(tk.Frame):
    """Review proposed new projects (data/project_proposals.json, written by the scan).
    Accept → appends a seeded record to projects.json (refine it in the Projects tab);
    Dismiss → marks it so the scan won't resurface it. Never auto-edits projects.json
    except on an explicit Accept."""

    def __init__(self, parent, root_dir, on_project_added=None):
        super().__init__(parent, bg=BG)
        self.root_dir = root_dir
        self.path = os.path.join(root_dir, "data", "project_proposals.json")
        self.projects_path = os.path.join(root_dir, "data", "projects.json")
        self.on_project_added = on_project_added
        self.current = None
        self._build()
        self.reload()

    def _build(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        left = tk.Frame(self, bg=BG, width=260)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        left.grid_propagate(False)
        field_label(left, "Proposed projects (pending)").pack(fill="x", pady=(0, 4))
        self.listbox = dark_listbox(left, exportselection=False)
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<<ListboxSelect>>", self._on_select)
        tk.Label(left, text="From the weekly scan + backlog scan.\nSee the Run tab to scan now.",
                 bg=BG, fg=SUB, font=("Helvetica Neue", 10), justify="left").pack(fill="x", pady=(8, 0))

        right = tk.Frame(self, bg=BG)
        right.grid(row=0, column=1, sticky="nsew")
        form = ScrollFrame(right); form.pack(fill="both", expand=True)
        self.body = form.body
        actions = tk.Frame(right, bg=BG); actions.pack(fill="x", pady=(8, 0))
        self.accept_btn = FlatButton(actions, "✓ Accept → add to Projects", self._accept,
                                     bg=ACCENT, fg="white", hover=ACCENT_HOVER,
                                     font=("Helvetica Neue", 13, "bold"))
        self.accept_btn.pack(side="left")
        self.dismiss_btn = FlatButton(actions, "✕ Dismiss", self._dismiss,
                                      bg=SUBTLE, fg="#f3b0b0", hover=DANGER_HOVER,
                                      font=("Helvetica Neue", 13))
        self.dismiss_btn.pack(side="left", padx=(8, 0))
        self.status = _Status(right)

    def reload(self):
        for w in self.body.winfo_children():
            w.destroy()
        self.pending = []
        self.doc = {"proposals": []}
        if os.path.exists(self.path):
            try:
                self.doc = json.load(open(self.path))
            except Exception as e:
                self.status.show(f"Could not read proposals: {e}", ERR)
        self.pending = [p for p in self.doc.get("proposals", []) if p.get("status") == "pending"]
        self.listbox.delete(0, "end")
        for p in self.pending:
            mark = {"high": "●", "med": "◐", "low": "○"}.get(p.get("confidence"), "·")
            self.listbox.insert("end", f"{mark}  {p.get('name', p.get('slug'))}")
        self.current = None
        self._show_placeholder()
        self._set_actions(False)

    def _set_actions(self, on):
        self.accept_btn.set_enabled(on)
        self.dismiss_btn.set_enabled(on)

    def _show_placeholder(self):
        for w in self.body.winfo_children():
            w.destroy()
        if self.pending:
            msg = "Select a proposal on the left to review it."
        else:
            msg = ("No pending proposals.\n\nThe weekly Sunday job and the backlog scan write "
                   "candidates here. To scan now, use the Run tab’s “Find new projects”.")
        tk.Label(self.body, text=msg, bg=BG, fg=SUB, font=("Helvetica Neue", 12),
                 justify="left", wraplength=520, anchor="w").pack(fill="x", padx=2, pady=10)

    def _field(self, label, value):
        field_label(self.body, label).pack(fill="x", padx=2, pady=(10, 1))
        tk.Label(self.body, text=value or "—", bg=BG, fg=FG, font=("Helvetica Neue", 12),
                 justify="left", wraplength=520, anchor="w").pack(fill="x", padx=2)

    def _on_select(self, _=None):
        sel = self.listbox.curselection()
        if not sel:
            return
        self.current = sel[0]
        p = self.pending[self.current]
        for w in self.body.winfo_children():
            w.destroy()
        self._field("Name", p.get("name"))
        self._field("Proposed slug", p.get("slug"))
        self._field("Kind", p.get("kind"))
        self._field("Confidence", p.get("confidence"))
        self._field("Summary", p.get("summary"))
        self._field("Owners", ", ".join(p.get("owners", [])))
        self._field("Why (rationale)", p.get("rationale"))
        self._field("Evidence — threads", ", ".join(f"#{n}" for n in p.get("threads", [])))
        self._field("Evidence — meetings", ", ".join(p.get("meetings", [])))
        self._field("First seen", p.get("first_seen"))
        self._set_actions(True)

    def _mark(self, status):
        """Set the current proposal's status in the on-disk file and refresh."""
        p = self.pending[self.current]
        for x in self.doc.get("proposals", []):
            if x.get("slug") == p.get("slug"):
                x["status"] = status
        _write_json(self.path, self.doc)

    def _accept(self):
        if self.current is None:
            return
        p = self.pending[self.current]
        try:
            doc = json.load(open(self.projects_path))
        except Exception as e:
            self.status.show(f"Could not read projects.json: {e}", ERR)
            return
        if any(pr.get("slug") == p.get("slug") for pr in doc.get("projects", [])):
            self.status.show(f"A project with slug “{p.get('slug')}” already exists.", ERR)
            return
        doc.setdefault("projects", []).append({
            "slug": p.get("slug", ""), "name": p.get("name", ""),
            "kind": p.get("kind", "project"), "owners": p.get("owners", []),
            "status": "active", "summary": p.get("summary", ""), "description": "",
            "topics": [], "links": [], "threads": p.get("threads", []),
            "meetings": p.get("meetings", []), "started": "", "last_activity": "",
            "review": f"Accepted from a scan proposal ({p.get('first_seen','')}) — confirm details.",
        })
        doc["updated"] = datetime.date.today().isoformat()
        try:
            _write_json(self.projects_path, doc)
        except Exception as e:
            self.status.show(f"Write failed: {e}", ERR)
            return
        self._mark("accepted")
        name = p.get("name")
        self.reload()
        self.status.show(f"Added “{name}” to projects.json — open the Projects tab to refine & save.", OK)
        if self.on_project_added:
            self.on_project_added()

    def _dismiss(self):
        if self.current is None:
            return
        name = self.pending[self.current].get("name")
        self._mark("dismissed")
        self.reload()
        self.status.show(f"Dismissed “{name}” — the scan won’t resurface it.", WARN)
