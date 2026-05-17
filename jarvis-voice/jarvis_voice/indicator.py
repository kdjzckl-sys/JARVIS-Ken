"""State indicator.

Originally a Tk "pill" overlay; that crashed because Tk widgets must be
created and updated from the thread that owns the Tk mainloop, and pystray
holds the main thread. Trying to drive Tk from audio / hotkey worker threads
trips "RuntimeError: main thread is not in main loop".

Replaced with a thread-safe wrapper around the pystray.Icon tooltip + log.
- show(text)   → updates tray icon tooltip; logs at INFO
- hide()       → resets tray tooltip to the default
- attach(icon) → called by main once the tray icon is constructed

pystray's `icon.title` setter is safe to call from any thread.
"""
from __future__ import annotations

import logging
from typing import Optional

log = logging.getLogger("jarvis_voice.indicator")


class Pill:
    def __init__(self, default_title: str = "jarvis-voice") -> None:
        self._default = default_title
        self._icon = None  # type: ignore[assignment]

    def attach(self, icon) -> None:  # noqa: ANN001
        """Bind to the pystray.Icon. Call once, after icon construction."""
        self._icon = icon

    def show(self, text: str) -> None:
        log.info("[state] %s", text)
        if self._icon is not None:
            try:
                self._icon.title = f"jarvis-voice — {text}"
            except Exception:
                log.exception("Failed to update tray title")

    def hide(self) -> None:
        if self._icon is not None:
            try:
                self._icon.title = self._default
            except Exception:
                pass

    def shutdown(self) -> None:
        # nothing to clean up
        pass
