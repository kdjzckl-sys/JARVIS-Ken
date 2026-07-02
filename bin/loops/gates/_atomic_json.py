"""Atomic JSON writer for the shared deals.json store.

Any script that writes `areas/auctus/lambo/deals.json` (or any file the live
cockpit reads concurrently) MUST go through this. A plain `open(path,'w')` +
`json.dump` truncates the target and streams into it, so a reader that lands
mid-write gets a half-written file — `JSON.parse`/`json.load` throws, and the
UI's `readDeals` used to treat that as an empty store and rebuild the whole
pipeline from the BMW CSVs, flattening every stage/note. Writing to a temp file
on the SAME directory and `os.replace`-ing it over the target is atomic on one
volume: a concurrent reader only ever sees the OLD file or the NEW file in full.

Matches the TS `writeDeals` contract: UTF-8, LF newlines, 2-space indent, a
trailing newline, and NO BOM (the BOM was the earlier corruption trigger).
"""
import json
import os


def write_json_atomic(path: str, data) -> None:
    """Serialize `data` to `path` atomically (temp file + os.replace)."""
    tmp = f"{path}.tmp-{os.getpid()}"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)  # atomic on the same filesystem
