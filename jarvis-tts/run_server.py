"""Launcher for the autostart task.

Run directly (`pythonw run_server.py`) instead of `python -m uvicorn ...`.

Why: under pythonw.exe (no console window — what the scheduled task uses)
sys.stdout/sys.stderr are None, and uvicorn's default console logging crashes
on that before the app ever loads. So we (1) give the streams a sink, and
(2) run uvicorn with log_config=None so it doesn't try to configure stdout
logging — the app's own file handler (runtime/tts.log) does the logging.
"""
import os
import sys

# pythonw sets these to None; hand anything that writes to them a safe sink.
# encoding/errors guard against cp1252 blowups on Unicode (e.g. "→") in logs.
if sys.stdout is None:
    sys.stdout = open(os.devnull, "w", encoding="utf-8", errors="replace")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w", encoding="utf-8", errors="replace")

import uvicorn  # noqa: E402
from tts_server import app  # noqa: E402

if __name__ == "__main__":
    # log_config=None → uvicorn won't install its own stdout logging; the
    # app's RotatingFileHandler (set up in tts_server) captures everything.
    uvicorn.run(app, host="127.0.0.1", port=8001, log_config=None)
