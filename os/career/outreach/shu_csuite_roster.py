"""shu_csuite_roster.py - roll the SHU-tied C-suite contacts into one roster by club. Class C, read-only on contacts.

Reads areas/network/contacts/*.md whose frontmatter has `campaign: shu-csuite-2026-10` and writes
os/career/outreach/shu-csuite-roster.md: one table per club, plus a QA block that lists files missing a
sourced SHU tie, a required section, or carrying an email that is not first-party verified.

Usage: py -3 os/career/outreach/shu_csuite_roster.py [--campaign shu-csuite-2026-10]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTACTS = ROOT / "areas/network/contacts"
OUT = ROOT / "os/career/outreach/shu-csuite-roster.md"
NL = chr(10)
CLUBS = {"unity": "Unity Trendsetters", "hsf": "Hall Street Fund", "high-finance": "High Finance Club",
         "eclub": "Entrepreneurship Club"}
SECTIONS = ["## Who they are", "## Career", "## Education and college", "## Affiliations", "## SHU tie",
            "## Fit for Kenneth", "## Sources"]


def front(text):
    m = re.match(r"^---\s*" + NL + r"(.*?)" + NL + r"---", text, re.S)
    out = {}
    for line in (m.group(1).split(NL) if m else []):
        mm = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if mm:
            out[mm.group(1)] = mm.group(2).strip().strip('"').strip("'")
    return out


def clubs_of(raw):
    return [c for c in re.split(r"[\[\],\s]+", raw or "") if c in CLUBS]


def cell(s):
    return (s or "").replace("|", "/")


def main():
    campaign = sys.argv[sys.argv.index("--campaign") + 1] if "--campaign" in sys.argv else "shu-csuite-2026-10"
    rows, qa = [], []
    for p in sorted(CONTACTS.glob("*.md")):
        t = p.read_text(encoding="utf-8", errors="replace")
        f = front(t)
        if f.get("campaign") != campaign:
            continue
        cl = clubs_of(f.get("clubs"))
        rows.append((p, f, cl))
        miss = [s for s in SECTIONS if s not in t]
        if not f.get("shu_tie_source", "").startswith("http"):
            miss.append("shu_tie_source URL")
        if f.get("email") and f.get("email_status") != "verified":
            miss.append("email present but not verified")
        if not cl:
            miss.append("no club tag")
        if miss:
            qa.append(f"- `{p.name}`: " + "; ".join(miss))
    L = [f"# SHU-tied C-suite roster ({campaign})", "",
         f"{len(rows)} contacts. Built by `os/career/outreach/shu_csuite_roster.py` from the contact files, which are the truth.",
         "Nothing here has been sent. Every ask is Kenneth's to make by hand.", ""]
    for key, label in CLUBS.items():
        sel = [r for r in rows if key in r[2]]
        L += [f"## {label} ({len(sel)})", "", "| Name | Title | Firm | SHU tie | CRM | Email | File |", "|---|---|---|---|---|---|---|"]
        for p, f, _ in sorted(sel, key=lambda r: r[1].get("name", "")):
            L.append(f"| {cell(f.get('name'))} | {cell(f.get('role'))} | {cell(f.get('firm'))} | {cell(f.get('shu_tie'))} | "
                     f"{cell(f.get('crm'))} | {'yes' if f.get('email_status') == 'verified' else '-'} | "
                     f"`areas/network/contacts/{p.name}` |")
        L.append("")
    L += ["## QA", ""] + (qa or ["- clean: every file has a sourced tie, all seven sections and a club tag."])
    OUT.write_text(NL.join(L) + NL, encoding="utf-8")
    print(f"wrote {OUT}: {len(rows)} contacts, {len(qa)} QA flags")


if __name__ == "__main__":
    main()
