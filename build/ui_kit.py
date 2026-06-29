#!/usr/bin/env python3
"""Shared dark UI primitives for the TS2068 desktop app.

macOS Aqua refuses to recolor native tk.Button / tk.Scrollbar (and styles entries
inconsistently), so the app draws its own flat dark widgets. These live here so both
the updater runner and the editors share one consistent theme. Requires a MODERN Tk
(python3.13 + Tk 9 — see build/make_updater_app.sh); under Tk 8.5 the dark colors are
ignored and the UI renders invisible light-on-white.
"""
import tkinter as tk

# Palette
BG, FG, SUB = "#1b1d22", "#e8e8e8", "#9aa0aa"
ACCENT, ACCENT_HOVER = "#3b82f6", "#2f6fd0"
PANEL, PANEL_FG = "#0f1115", "#cdd3da"
FIELD = "#15171c"
SUBTLE, SUBTLE_HOVER = "#2a2d34", "#363a43"
DISABLED_BG, DISABLED_FG = "#23262d", "#5b616b"
LINK, LINK_HOVER = "#7aa2f7", "#a7c0ff"
BORDER = "#2a2d34"
THUMB, THUMB_HOVER = "#3a3e47", "#4a4f5a"
DANGER, DANGER_HOVER = "#7f1d1d", "#991b1b"
OK, WARN, ERR = "#22c55e", "#f5a623", "#ef4444"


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

    def set_text(self, text):
        self.lbl.configure(text=text)

    def set_colors(self, bg, fg, hover):
        self._bg, self._fg, self._hover = bg, fg, hover
        if self._enabled:
            self._paint(bg, fg)

    def set_enabled(self, on):
        self._enabled = bool(on)
        self.configure(cursor="pointinghand" if on else "arrow")
        self._paint(self._bg if on else self._dbg, self._fg if on else self._dfg)


class DarkScrollbar(tk.Canvas):
    """A thin, dark, rounded scrollbar drawn on a Canvas. Pairs with any widget that has
    a yview (Text, Canvas): set its yscrollcommand to .set and call .attach(widget.yview)."""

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

    def set(self, first, last):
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
        if self._last - self._first >= 0.999:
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
            self._drag_off = e.y - top
        else:
            self._drag_off = (bottom - top) / 2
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


class Segmented(tk.Frame):
    """A segmented control: a row of FlatButtons where one is selected (accent). Used for
    the app's tab bar and for enum fields (project status). command(value) fires on click."""

    def __init__(self, parent, options, *, default=None, command=None, bg=BG,
                 font=("Helvetica Neue", 12, "bold"), padx=12, pady=6):
        super().__init__(parent, bg=bg)
        self._command = command
        self.value = default or options[0]
        self.btns = {}
        for opt in options:
            b = FlatButton(self, opt, lambda o=opt: self._click(o),
                           bg=SUBTLE, fg=PANEL_FG, hover=SUBTLE_HOVER,
                           font=font, padx=padx, pady=pady)
            b.pack(side="left", padx=(0, 6))
            self.btns[opt] = b
        self._select(self.value)

    def _click(self, opt):
        self._select(opt)
        if self._command:
            self._command(opt)

    def _select(self, val):
        self.value = val
        for opt, b in self.btns.items():
            if opt == val:
                b.set_colors(ACCENT, "white", ACCENT_HOVER)
            else:
                b.set_colors(SUBTLE, PANEL_FG, SUBTLE_HOVER)

    def get(self):
        return self.value

    def set(self, val):
        if val in self.btns:
            self._select(val)


def dark_entry(parent, **kw):
    return tk.Entry(parent, bg=FIELD, fg=FG, insertbackground=FG, relief="flat",
                    highlightthickness=1, highlightbackground=BORDER, highlightcolor=ACCENT,
                    disabledbackground=BG, disabledforeground=DISABLED_FG,
                    font=("Helvetica Neue", 12), **kw)


def dark_text(parent, height=4, **kw):
    return tk.Text(parent, bg=FIELD, fg=FG, insertbackground=FG, relief="flat", height=height,
                   highlightthickness=1, highlightbackground=BORDER, highlightcolor=ACCENT,
                   wrap="word", font=("Helvetica Neue", 12), padx=6, pady=4, **kw)


def dark_listbox(parent, **kw):
    return tk.Listbox(parent, bg=PANEL, fg=PANEL_FG, relief="flat",
                      highlightthickness=1, highlightbackground=BORDER, highlightcolor=ACCENT,
                      selectbackground=ACCENT, selectforeground="white",
                      activestyle="none", font=("Helvetica Neue", 12), **kw)


def field_label(parent, text):
    return tk.Label(parent, text=text, bg=BG, fg=SUB, anchor="w",
                    font=("Helvetica Neue", 11, "bold"))


class ScrollFrame(tk.Frame):
    """A vertically scrollable container (Canvas + inner body Frame + DarkScrollbar).
    Put content in `.body`. Mousewheel scrolls while the pointer is over it."""

    def __init__(self, parent, bg=BG):
        super().__init__(parent, bg=bg)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)
        self.sb = DarkScrollbar(self, trough=bg)
        self.body = tk.Frame(self.canvas, bg=bg)
        self._win = self.canvas.create_window((0, 0), window=self.body, anchor="nw")
        self.canvas.configure(yscrollcommand=self.sb.set)
        self.sb.attach(self.canvas.yview)
        self.sb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.body.bind("<Configure>",
                       lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>",
                         lambda e: self.canvas.itemconfigure(self._win, width=e.width))
        self.body.bind("<Enter>", lambda e: self.canvas.bind_all("<MouseWheel>", self._wheel))
        self.body.bind("<Leave>", lambda e: self.canvas.unbind_all("<MouseWheel>"))

    def _wheel(self, e):
        self.canvas.yview_scroll(-1 if e.delta > 0 else 1, "units")
