"""The writer credential at rest: Windows DPAPI, CurrentUser scope. Stdlib (ctypes).

Ruling: the write credential never goes in setx and never into git, and only the
exporter's scheduled task can read it. DPAPI ties the blob to Kenneth's Windows
logon: another account on the box, or a copy of the file on another machine,
cannot decrypt it. It does NOT protect against code running as Kenneth, which
is the same boundary every other JARVIS secret has; ultron's call whether that
is enough for a write-only, fake-snapshot blast radius.

    python -I -B exporter/export_snapshot.py store-writer-url   # prompts, no echo
"""
from __future__ import annotations

import ctypes
import os
import sys
from ctypes import wintypes
from pathlib import Path

ENTROPY = b"jarvis-cockpit-writer-v1"


class _Blob(ctypes.Structure):
    _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]


def _blob(data: bytes) -> _Blob:
    buf = ctypes.create_string_buffer(data, len(data))
    return _Blob(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))


def _crypt(fn_name: str, data: bytes) -> bytes:
    if sys.platform != "win32":
        raise OSError("DPAPI is Windows-only")
    crypt32 = ctypes.WinDLL("crypt32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    fn = getattr(crypt32, fn_name)
    fn.argtypes = [ctypes.POINTER(_Blob), ctypes.c_void_p, ctypes.POINTER(_Blob), ctypes.c_void_p,
                   ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(_Blob)]
    fn.restype = wintypes.BOOL
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    src, ent, out = _blob(data), _blob(ENTROPY), _Blob()
    CRYPTPROTECT_UI_FORBIDDEN = 0x1
    if not fn(ctypes.byref(src), None, ctypes.byref(ent), None, None, CRYPTPROTECT_UI_FORBIDDEN, ctypes.byref(out)):
        raise OSError(f"{fn_name} failed: {ctypes.get_last_error()}")
    try:
        return ctypes.string_at(out.pbData, out.cbData)
    finally:
        kernel32.LocalFree(out.pbData)


def protect(data: bytes) -> bytes:
    return _crypt("CryptProtectData", data)


def unprotect(blob: bytes) -> bytes:
    return _crypt("CryptUnprotectData", blob)


def blob_path() -> Path:
    lad = os.environ.get("LOCALAPPDATA")
    if not lad:
        raise OSError("LOCALAPPDATA is unset")
    return Path(lad) / "jarvis" / "cockpit" / "writer-url.dpapi"


def store_writer_url(url: str) -> Path:
    p = blob_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(protect(url.encode("utf-8")))
    os.replace(tmp, p)
    return p


def load_writer_url() -> str | None:
    try:
        return unprotect(blob_path().read_bytes()).decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None
