"""System-wide hotkeys via Win32 RegisterHotKey — no third-party dependency.

Tkinter bindings only fire when the window has focus, which is useless for an
overlay you never click. RegisterHotKey works while you are inside Zoom. It
needs its own thread with its own message loop, because the hotkey message is
delivered to the thread that registered it.
"""
from __future__ import annotations

import ctypes
import threading
from ctypes import wintypes
from typing import Callable

user32 = ctypes.windll.user32

MOD_ALT = 0x0001
MOD_CONTROL = 0x0002
MOD_SHIFT = 0x0004
MOD_WIN = 0x0008
MOD_NOREPEAT = 0x4000
WM_HOTKEY = 0x0312
WM_QUIT = 0x0012

_VK = {
    "space": 0x20, "enter": 0x0D, "return": 0x0D, "tab": 0x09, "esc": 0x1B,
    "escape": 0x1B, "backspace": 0x08, "up": 0x26, "down": 0x28,
    "left": 0x25, "right": 0x27, "insert": 0x2D, "delete": 0x2E,
    "home": 0x24, "end": 0x23, "pageup": 0x21, "pagedown": 0x22,
    "`": 0xC0, "-": 0xBD, "=": 0xBB, "[": 0xDB, "]": 0xDD, "\\": 0xDC,
    ";": 0xBA, "'": 0xDE, ",": 0xBC, ".": 0xBE, "/": 0xBF,
}
for _i in range(1, 25):
    _VK[f"f{_i}"] = 0x6F + _i
for _c in "abcdefghijklmnopqrstuvwxyz":
    _VK[_c] = ord(_c.upper())
for _d in "0123456789":
    _VK[_d] = ord(_d)

_MODS = {"ctrl": MOD_CONTROL, "control": MOD_CONTROL, "alt": MOD_ALT,
         "shift": MOD_SHIFT, "win": MOD_WIN, "super": MOD_WIN}


def parse(spec: str) -> tuple[int, int] | None:
    """'ctrl+alt+space' -> (modifiers, vk). None if the spec is unparseable."""
    mods = 0
    vk = None
    for part in str(spec).lower().replace(" ", "").split("+"):
        if part in _MODS:
            mods |= _MODS[part]
        elif part in _VK:
            vk = _VK[part]
        else:
            return None
    if vk is None or mods == 0:
        return None            # a bare key would swallow it globally. Refuse.
    return mods | MOD_NOREPEAT, vk


class HotkeyManager(threading.Thread):
    """Registers a spec->callback map and pumps its own message loop.

    Callbacks run on this thread — hand work straight to the app's queue, do
    not touch Tk from here.
    """

    def __init__(self) -> None:
        # daemon via the constructor: a class attribute named `daemon` shadows
        # Thread's property and only works by accident of CPython internals.
        super().__init__(name="friday-hotkeys", daemon=True)
        self._bindings: dict[str, Callable[[], None]] = {}
        self._ids: dict[int, str] = {}
        self._thread_id: int | None = None
        self.failures: dict[str, str] = {}
        self.registered: dict[str, str] = {}

    def bind(self, name: str, spec: str, fn: Callable[[], None]) -> None:
        self._bindings[name] = fn
        self._specs = getattr(self, "_specs", {})
        self._specs[name] = spec

    def run(self) -> None:
        self._thread_id = ctypes.windll.kernel32.GetCurrentThreadId()
        specs = getattr(self, "_specs", {})
        hid = 1
        for name, spec in specs.items():
            parsed = parse(spec)
            if not parsed:
                self.failures[name] = f"unparseable hotkey {spec!r}"
                continue
            mods, vk = parsed
            if user32.RegisterHotKey(None, hid, mods, vk):
                self._ids[hid] = name
                self.registered[name] = spec
                hid += 1
            else:
                # Almost always: another app already owns that combination.
                self.failures[name] = f"{spec} is taken by another app"

        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            if msg.message == WM_HOTKEY:
                name = self._ids.get(msg.wParam)
                fn = self._bindings.get(name or "")
                if fn:
                    try:
                        fn()
                    except Exception:
                        pass      # a bad callback must not kill the hotkey loop
        for hid in self._ids:
            user32.UnregisterHotKey(None, hid)

    def stop(self) -> None:
        if self._thread_id:
            user32.PostThreadMessageW(self._thread_id, WM_QUIT, 0, 0)
