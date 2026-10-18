#!/usr/bin/env python3
"""Has this PERSON already been drafted on a channel? Keyed on the human, not the lead id.

Why (2026-10-17): dyno's cohort marked a lead "fresh" when no draft existed under
its lead id. 25 of 126 "fresh" apex leads already had drafts under a different
slug (the same person re-sourced as a new deal), so the check missed them. apex
caught it by hand. This index keys on what identifies the human:
  - LinkedIn profile URL (normalized: lowercase, no scheme/www/query/trailing slash)
  - email address (lowercase)
  - contact name + firm token (fallback when neither is present)

Class C, deterministic, read-only. Use it in every cohort cut BEFORE bucketing
fresh vs touched:

    from prior_touch import PriorIndex
    idx = PriorIndex.build()
    if idx.touched(linkedin=url, email=addr, name=dm, firm=title): ...

CLI: python areas/auctus/dyno/prior_touch.py <cohort.json>   -> lists "fresh" rows that are not
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
APEX_DRAFTS = REPO / "areas/auctus/apex/drafts"
APEX_RETIRED = REPO / "areas/auctus/apex/retired"
CRUISE_ROOT = REPO / "areas/auctus/cruise"

_FM = re.compile(r"^---\s*$(.*?)^---\s*$", re.S | re.M)
_STOP = {"llc", "inc", "co", "company", "group", "the", "and", "of", "pc", "cpa", "cpas", "partners", "llp"}


def norm_linkedin(url: str) -> str:
    u = (url or "").strip().lower()
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^(www\.|[a-z]{2}\.)", "", u)
    u = u.split("?")[0].split("#")[0].rstrip("/")
    return u if "linkedin.com/in/" in u else ""


def firm_token(firm: str) -> str:
    words = [w for w in re.findall(r"[a-z0-9]+", (firm or "").lower()) if w not in _STOP]
    return words[0] if words else ""


def name_key(name: str, firm: str) -> str:
    n = " ".join(re.findall(r"[a-z]+", (name or "").lower()))
    t = firm_token(firm)
    return f"{n}|{t}" if n and t else ""


def _frontmatter(text: str) -> dict:
    m = _FM.search(text)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                out[k.strip().lower()] = v.strip()
    return out


class PriorIndex:
    def __init__(self):
        self.linkedin: dict[str, str] = {}
        self.email: dict[str, str] = {}
        self.names: dict[str, str] = {}

    @classmethod
    def build(cls, apex_dirs=(APEX_DRAFTS, APEX_RETIRED), cruise_root=CRUISE_ROOT) -> "PriorIndex":
        idx = cls()
        for d in apex_dirs:
            if not Path(d).exists():
                continue
            for f in Path(d).glob("*.md"):
                fm = _frontmatter(f.read_text(encoding="utf-8", errors="replace"))
                lid = fm.get("lead_id") or f.stem
                li = norm_linkedin(fm.get("linkedin", ""))
                if li:
                    idx.linkedin.setdefault(li, lid)
                nk = name_key(fm.get("contact", ""), fm.get("title", "").split(",")[-1])
                if nk:
                    idx.names.setdefault(nk, lid)
        if Path(cruise_root).exists():
            for f in Path(cruise_root).rglob("*.json"):
                try:
                    data = json.loads(f.read_text(encoding="utf-8-sig"))
                except Exception:
                    continue
                msgs = data if isinstance(data, list) else (data.get("messages") or data.get("outbox") or [])
                for m in msgs if isinstance(msgs, list) else []:
                    if isinstance(m, dict) and "@" in str(m.get("to", "")):
                        idx.email.setdefault(str(m["to"]).strip().lower(), str(m.get("lead_id") or m.get("slug") or f.name))
        return idx

    def touched(self, linkedin: str = "", email: str = "", name: str = "", firm: str = "") -> str:
        """Return the prior lead_id/file that already covers this person, or '' if none."""
        li = norm_linkedin(linkedin)
        if li and li in self.linkedin:
            return self.linkedin[li]
        em = (email or "").strip().lower()
        if em and em in self.email:
            return self.email[em]
        nk = name_key(name, firm)
        if nk and nk in self.names:
            return self.names[nk]
        return ""


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    cohort = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    idx = PriorIndex.build()
    hits = 0
    for ch, buckets in (cohort.get("cohort") or cohort).items():
        for row in (buckets or {}).get("fresh", []) if isinstance(buckets, dict) else []:
            prior = idx.touched(linkedin=row.get("linkedin", ""), email=row.get("email") or "",
                                name=row.get("dm", ""), firm=row.get("title", ""))
            if prior and prior != row.get("id"):
                hits += 1
                print(f"{ch:8} {row.get('id')}  already drafted as {prior}")
    print(f"{hits} 'fresh' rows already drafted under another id")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
