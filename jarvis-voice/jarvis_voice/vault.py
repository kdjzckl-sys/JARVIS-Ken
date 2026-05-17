"""Safe append-only writes into the Syncthing-synced vault folder.

Rules:
  - Never overwrite. Append-only.
  - Create parent dirs if they don't exist.
  - Retry on EBUSY / EACCES / PermissionError — Syncthing may briefly lock
    a file while applying a remote write.
  - Always end appended content with a newline.
"""
from __future__ import annotations

import errno
import os
import time
from pathlib import Path


class VaultWriteError(Exception):
    """Raised when an append fails after all retries."""


def list_area_slugs(vault_path: Path) -> list[str]:
    """Enumerate area subfolders under <vault>/areas/. Returns folder names."""
    areas_dir = vault_path / "areas"
    if not areas_dir.is_dir():
        return []
    return sorted(
        p.name
        for p in areas_dir.iterdir()
        if p.is_dir() and not p.name.startswith(".")
    )


def append(
    vault_path: Path,
    relative: str | Path,
    entry: str,
    *,
    max_attempts: int = 5,
    base_delay_s: float = 0.2,
) -> Path:
    """Append `entry` to <vault>/<relative>, creating dirs as needed."""
    target = (vault_path / relative).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)

    payload = entry if entry.endswith("\n") else entry + "\n"

    last_err: Exception | None = None
    for attempt in range(max_attempts):
        try:
            _ensure_trailing_newline(target)
            with open(target, "a", encoding="utf-8", newline="\n") as f:
                f.write(payload)
                f.flush()
                os.fsync(f.fileno())
            return target
        except (PermissionError, OSError) as e:
            last_err = e
            code = getattr(e, "errno", None)
            if code not in (errno.EBUSY, errno.EACCES, errno.EPERM, errno.EAGAIN, None):
                raise VaultWriteError(f"Failed to append to {target}: {e}") from e
            time.sleep(base_delay_s * (attempt + 1))

    raise VaultWriteError(
        f"Failed to append to {target} after {max_attempts} attempts: {last_err}"
    )


def _ensure_trailing_newline(path: Path) -> None:
    if not path.exists() or path.stat().st_size == 0:
        return
    with open(path, "rb") as f:
        f.seek(-1, os.SEEK_END)
        last = f.read(1)
    if last != b"\n":
        with open(path, "ab") as f:
            f.write(b"\n")
