"""Side actions fired on wake — opening browsers, anything that isn't TTS.

Pure stdlib so this doesn't add deps.
"""
from __future__ import annotations

import logging
import os
import shutil
import subprocess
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
