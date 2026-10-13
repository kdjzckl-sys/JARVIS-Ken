"""The HUD — a frameless, always-on-top, screen-share-invisible panel.

The invisibility is one Win32 call: SetWindowDisplayAffinity(hwnd,
WDA_EXCLUDEFROMCAPTURE). The compositor then omits the window from every
capture path — Zoom/Teams/Meet screen share, OBS, PrintScreen — while it stays
fully visible on the physical display. It is the entire trick behind this class
of tool, and it is a documented Windows API, not a hack.

Tk is not thread-safe, so every update goes through a queue drained on the Tk
thread by an `after` tick. Nothing else in FRIDAY touches a widget.
"""
from __future__ import annotations

import ctypes
import queue
import tkinter as tk
from typing import Callable

from .config import HudConfig

WDA_NONE = 0x00000000
WDA_EXCLUDEFROMCAPTURE = 0x00000011

BG = "#0b0d10"
BG_SOFT = "#12161b"
FG = "#e6edf3"
DIM = "#7d8590"
ACCENT = "#4ea1ff"
WARN = "#f0a35e"
BAD = "#ff6b6b"
GOOD = "#3fb950"


class Hud:
    def __init__(self, cfg: HudConfig, on_close: Callable[[], None] | None = None):
        self.cfg = cfg
        self._q: "queue.Queue[tuple]" = queue.Queue()
        self._on_close = on_close
        self._visible = True
        self._drag = (0, 0)
        self.capture_excluded = False

        self.root = tk.Tk()
        self.root.title("FRIDAY")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        try:
            self.root.attributes("-alpha", cfg.opacity)
        except tk.TclError:
            pass
        self.root.configure(bg=BG)
        self._place()

        mono = ("Consolas", cfg.font_size)
        ui = (cfg.font_family, cfg.font_size)
        ui_small = (cfg.font_family, max(8, cfg.font_size - 2))

        # ── header: draggable, shows state ────────────────────────────────
        head = tk.Frame(self.root, bg=BG_SOFT)
        head.pack(fill="x")
        self.dot = tk.Label(head, text="●", bg=BG_SOFT, fg=DIM, font=ui)
        self.dot.pack(side="left", padx=(10, 4), pady=6)
        self.state_lbl = tk.Label(head, text="idle", bg=BG_SOFT, fg=FG,
                                  font=(cfg.font_family, cfg.font_size, "bold"))
        self.state_lbl.pack(side="left")
        self.meta_lbl = tk.Label(head, text="", bg=BG_SOFT, fg=DIM, font=ui_small)
        self.meta_lbl.pack(side="right", padx=10)
        for w in (head, self.dot, self.state_lbl, self.meta_lbl):
            w.bind("<Button-1>", self._grab)
            w.bind("<B1-Motion>", self._move)

        # ── degraded-capture banner ───────────────────────────────────────
        self.banner_lbl = tk.Label(self.root, text="", bg="#2a1e14", fg=WARN,
                                   font=ui_small, wraplength=cfg.width - 24,
                                   justify="left", anchor="w", padx=10, pady=5)

        # ── answer ────────────────────────────────────────────────────────
        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True)
        self.answer = tk.Text(body, bg=BG, fg=FG, font=ui, wrap="word",
                              bd=0, highlightthickness=0, padx=12, pady=10,
                              height=8, insertwidth=0, cursor="arrow")
        self.answer.pack(fill="both", expand=True)
        self.answer.tag_configure("dim", foreground=DIM)
        self.answer.tag_configure("bad", foreground=BAD)
        self.answer.tag_configure("accent", foreground=ACCENT)
        self.answer.configure(state="disabled")

        # ── live transcript tail ──────────────────────────────────────────
        self.heard = tk.Label(self.root, text="", bg=BG, fg=DIM, font=mono,
                              wraplength=cfg.width - 24, justify="left",
                              anchor="w", padx=12, pady=(0))
        self.heard.pack(fill="x")

        # ── footer ────────────────────────────────────────────────────────
        self.foot = tk.Label(self.root, text="", bg=BG_SOFT, fg=DIM,
                             font=ui_small, anchor="w", padx=10, pady=5)
        self.foot.pack(fill="x")

        self.root.protocol("WM_DELETE_WINDOW", self._close)
        self.root.after(60, self._drain)
        if not cfg.show_when_idle:
            self.root.withdraw()
            self._visible = False
        # Synchronously, not on an `after` tick: the boot line reads
        # capture_excluded right after construction, and on a deferred tick it
        # always read the default False even when the call had succeeded.
        self.root.update_idletasks()
        self._apply_capture_exclusion()

    # ── window plumbing ───────────────────────────────────────────────────

    def _place(self) -> None:
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        w, h, m = self.cfg.width, self.cfg.max_height, self.cfg.margin
        x = sw - w - m if "right" in self.cfg.anchor else m
        y = m if "top" in self.cfg.anchor else sh - h - m - 60
        self.root.geometry(f"{w}x{h}+{max(0, x)}+{max(0, y)}")

    def _hwnd(self) -> int:
        hwnd = self.root.winfo_id()
        parent = ctypes.windll.user32.GetParent(hwnd)
        return parent if parent else hwnd

    def _apply_capture_exclusion(self) -> None:
        """Returns silently on failure — an overlay that is merely visible in a
        screen share is still a working overlay. The status line says which."""
        self.capture_excluded = False
        if not self.cfg.exclude_from_capture:
            return
        try:
            ok = ctypes.windll.user32.SetWindowDisplayAffinity(
                ctypes.wintypes.HWND(self._hwnd()) if hasattr(ctypes, "wintypes") else self._hwnd(),
                WDA_EXCLUDEFROMCAPTURE,
            )
            self.capture_excluded = bool(ok)
        except Exception:
            self.capture_excluded = False

    def _grab(self, e) -> None:
        self._drag = (e.x_root - self.root.winfo_x(), e.y_root - self.root.winfo_y())

    def _move(self, e) -> None:
        self.root.geometry(f"+{e.x_root - self._drag[0]}+{e.y_root - self._drag[1]}")

    def _close(self) -> None:
        if self._on_close:
            self._on_close()

    # ── thread-safe API (call from anywhere) ──────────────────────────────

    def set_state(self, text: str, color: str = DIM, meta: str = "") -> None:
        self._q.put(("state", text, color, meta))

    def set_answer(self, text: str, tag: str | None = None) -> None:
        self._q.put(("answer", text, tag))

    def set_heard(self, text: str) -> None:
        self._q.put(("heard", text))

    def set_banner(self, text: str | None) -> None:
        self._q.put(("banner", text))

    def set_footer(self, text: str) -> None:
        self._q.put(("footer", text))

    def show(self) -> None:
        self._q.put(("show",))

    def hide(self) -> None:
        self._q.put(("hide",))

    def toggle(self) -> None:
        self._q.put(("toggle",))

    def quit(self) -> None:
        self._q.put(("quit",))

    # ── Tk-thread drain ───────────────────────────────────────────────────

    def _drain(self) -> None:
        try:
            while True:
                msg = self._q.get_nowait()
                op = msg[0]
                if op == "state":
                    _, text, color, meta = msg
                    self.state_lbl.configure(text=text)
                    self.dot.configure(fg=color)
                    self.meta_lbl.configure(text=meta)
                elif op == "answer":
                    _, text, tag = msg
                    self.answer.configure(state="normal")
                    self.answer.delete("1.0", "end")
                    self.answer.insert("1.0", text, tag or ())
                    self.answer.configure(state="disabled")
                elif op == "heard":
                    self.heard.configure(text=msg[1])
                elif op == "banner":
                    text = msg[1]
                    if text:
                        self.banner_lbl.configure(text=text)
                        self.banner_lbl.pack(fill="x", after=self.state_lbl.master)
                    else:
                        self.banner_lbl.pack_forget()
                elif op == "footer":
                    self.foot.configure(text=msg[1])
                elif op in ("show", "toggle", "hide"):
                    want = {"show": True, "hide": False}.get(op, not self._visible)
                    if want:
                        self.root.deiconify()
                        self.root.attributes("-topmost", True)
                        self._apply_capture_exclusion()
                    else:
                        self.root.withdraw()
                    self._visible = want
                elif op == "quit":
                    self.root.quit()
                    return
        except queue.Empty:
            pass
        self.root.after(60, self._drain)

    def run(self) -> None:
        self.root.mainloop()
