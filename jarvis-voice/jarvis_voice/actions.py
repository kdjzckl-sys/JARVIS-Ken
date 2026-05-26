"""Side actions fired on wake — opening browsers, anything that isn't TTS.

Pure stdlib so this doesn't add deps.
"""
from __future__ import annotations

import logging
import os
import shutil
import subprocess
import sys
import webbrowser
from typing import Optional

log = logging.getLogger("jarvis_voice.actions")

# Common Chrome install paths on Windows. First-found wins.
_CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
]


def _find_chrome() -> Optional[str]:
    for p in _CHROME_PATHS:
        if p and os.path.exists(p):
            return p
    return shutil.which("chrome")


def open_url(url: str, browser: str = "chrome") -> bool:
    """Open url in the configured browser. Returns True on success.

    browser:
      - "chrome"  : try chrome.exe; fall back to default if not found
      - "default" : use the OS default browser
    """
    if not url:
        return False

    if browser == "chrome":
        chrome = _find_chrome()
        if chrome:
            try:
                # Popen returns immediately — we don't wait for the browser.
                subprocess.Popen([chrome, url])
                log.info("Opened %s in Chrome (%s)", url, chrome)
                return True
            except Exception:
                log.exception("Failed to launch Chrome at %s", chrome)
        else:
            log.warning(
                "Chrome not found in %s — falling back to default browser.",
                _CHROME_PATHS,
            )

    try:
        ok = webbrowser.open(url)
        if ok:
            log.info("Opened %s in default browser", url)
        else:
            log.warning("webbrowser.open returned False for %s", url)
        return ok
    except Exception:
        log.exception("Failed to open %s", url)
        return False


def focus_window(title_substring: str) -> bool:
    """Raise the first visible top-level window whose title contains
    `title_substring` (case-insensitive) to the foreground.

    Used on wake so the already-open orb window surfaces instead of JARVIS
    spawning a new Chrome tab every time. Windows-only (Win32 ctypes); a no-op
    that returns False on other platforms or when no window matches.

    The orb tab's title is "JARVIS", so Chrome reports the window as
    "JARVIS - Google Chrome" — match on "JARVIS".
    """
    if not title_substring:
        return False
    if sys.platform != "win32":
        return False

    import ctypes
    from ctypes import wintypes

    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32

    EnumWindowsProc = ctypes.WINFUNCTYPE(
        wintypes.BOOL, wintypes.HWND, wintypes.LPARAM
    )
    user32.EnumWindows.argtypes = [EnumWindowsProc, wintypes.LPARAM]
    user32.EnumWindows.restype = wintypes.BOOL
    user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
    user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user32.IsWindowVisible.argtypes = [wintypes.HWND]
    user32.IsIconic.argtypes = [wintypes.HWND]
    user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    user32.BringWindowToTop.argtypes = [wintypes.HWND]
    user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, wintypes.LPDWORD]
    user32.GetWindowThreadProcessId.restype = wintypes.DWORD

    needle = title_substring.lower()
    matches: list[int] = []

    def _cb(hwnd, _lparam):
        if not user32.IsWindowVisible(hwnd):
            return True
        length = user32.GetWindowTextLengthW(hwnd)
        if length <= 0:
            return True
        buf = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buf, length + 1)
        if needle in buf.value.lower():
            matches.append(hwnd)
        return True

    try:
        user32.EnumWindows(EnumWindowsProc(_cb), 0)
    except Exception:
        log.exception("EnumWindows failed while looking for %r", title_substring)
        return False

    if not matches:
        log.info("focus_window: no visible window matching %r", title_substring)
        return False

    hwnd = matches[0]
    SW_RESTORE = 9
    try:
        if user32.IsIconic(hwnd):
            user32.ShowWindow(hwnd, SW_RESTORE)
        # Win32 forbids stealing the foreground from another thread unless we
        # attach our input queue to the current foreground thread first.
        fg = user32.GetForegroundWindow()
        fg_thread = user32.GetWindowThreadProcessId(fg, None) if fg else 0
        cur_thread = kernel32.GetCurrentThreadId()
        attached = False
        if fg_thread and fg_thread != cur_thread:
            attached = bool(user32.AttachThreadInput(fg_thread, cur_thread, True))
        try:
            user32.BringWindowToTop(hwnd)
            user32.SetForegroundWindow(hwnd)
        finally:
            if attached:
                user32.AttachThreadInput(fg_thread, cur_thread, False)
        log.info("focus_window: raised window matching %r", title_substring)
        return True
    except Exception:
        log.exception("focus_window failed for %r", title_substring)
        return False
