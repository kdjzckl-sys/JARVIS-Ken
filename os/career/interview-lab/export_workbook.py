"""Export the INTERVIEW half of the S&T recruiting workbook for Belfort. Class C, deterministic, no model.

    py -3 -I os/career/interview-lab/export_workbook.py            -> workbook.json + workbook-kb.md (this folder)
    py -3 -I os/career/interview-lab/export_workbook.py --check    -> print what would be exported, write nothing

Kenneth, 2026-11-06: "upload the S&T recruiting workbook into Jordan Belfort agent".

Source: os/career/st-workbook/ST-Recruiting-Workbook.xlsx (built by st-workbook/build.py; Kenneth's yellow cells,
including his own drafted answers, live only in the .xlsx, which is why this reads the workbook and not content.py).

WHAT IS EXPORTED is an allowlist of interview tabs: Question Bank, Rubric, Banks - Interview Intel and the KB tabs.
The recruiting tabs (Outreach Tracker, CRM Map, Connections, Small Firm 2027, Dashboard, Networking Playbook,
README) are NEVER read: they hold hundreds of real contacts with emails, and the S&T Interview Desk sends its
context to a third-party model (NVIDIA). An allowlist, not a denylist, so a new tab added to the workbook later
stays out until someone decides it belongs.

REDACTION: every exported string passes through the Muse gateway's egress filter (os/forge/muse-mcp/server.py:
egress_filter + compile_terms over the 3,000+ filed contact/prospect names from bin/revolver/lib/denylist.mjs,
plus emails, phones, addresses). One definition of "someone else's personal data", two consumers. A field that
trips a CREDENTIAL rule is dropped whole. Kenneth's own story stays: the filter redacts other people, not him.
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
XLSX = REPO / "os" / "career" / "st-workbook" / "ST-Recruiting-Workbook.xlsx"
MUSE = REPO / "os" / "forge" / "muse-mcp" / "server.py"

# tab -> export key. Order is the order they appear in workbook-kb.md.
TABS = {
    "Question Bank": "question_bank",
    "Rubric": "rubric",
    "Banks - Interview Intel": "banks",
    "KB - Seats": "seats",
    "KB - Products": "products",
    "KB - Trader Types": "trader_types",
    "KB - Calendar": "calendar",
    "KB - Formulas": "formulas",
    "KB - Glossary": "glossary",
    "KB - Firms": "firm_notes",
}
NEVER = {"Outreach Tracker", "CRM Map", "Connections - Help Now", "Small Firm 2027", "Dashboard", "Networking Playbook", "README"}


def key_of(header: str) -> str:
    k = re.sub(r"[^a-z0-9]+", "_", str(header).strip().lower()).strip("_")
    return k or "col"


def cell(v) -> str:
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return re.sub(r"[ \t]+", " ", str(v)).strip()


def table(rows: list[tuple]) -> tuple[list[str], list[dict]]:
    """Header = the first row with at least 2 non-empty cells (title rows have one). Empty rows are dropped."""
    vals = [[cell(c) for c in r] for r in rows]
    h = next((i for i, r in enumerate(vals) if sum(1 for c in r if c) >= 2), None)
    if h is None:
        return [], []
    raw = vals[h]
    keys, seen = [], {}
    for c in raw:
        k = key_of(c) if c else ""
        if k:
            seen[k] = seen.get(k, 0) + 1
            if seen[k] > 1:
                k = f"{k}_{seen[k]}"
        keys.append(k)
    out = []
    for r in vals[h + 1:]:
        rec = {k: r[i] for i, k in enumerate(keys) if k and i < len(r) and r[i]}
        if rec:
            out.append(rec)
    return [k for k in keys if k], out


# Public market institutions that interview content names constantly. The denylist holds firm names because
# Kenneth's CONTACTS work at them, which is right for an outbound draft (a client's firm is sensitive) and wrong
# for interview prep (Goldman Sachs is the subject, not a person). Firms named in the workbook's own Banks / Firms
# tabs and in the public question bank are allowed too; see public_orgs(). Everything else stays redacted.
PUBLIC_ORGS = (
    "Bloomberg", "Reuters", "CME", "CME Group", "ICE", "Nasdaq", "NYSE", "Cboe", "Federal Reserve", "Fed", "FOMC",
    "Treasury", "ECB", "Bank of England", "Bank of Japan", "BlackRock", "Vanguard", "State Street", "Fidelity",
    "PIMCO", "Citadel", "Citadel Securities", "Jane Street", "Susquehanna", "SIG", "Optiver", "IMC", "Virtu",
    "Two Sigma", "Point72", "Millennium", "Bridgewater", "PGIM", "J.P. Morgan", "JPMorgan", "JP Morgan",
    # Not an org: an ordinary word a filed firm name was trimmed down to. Measured 2026-11-06, it redacted
    # "independent investment bank" in two firm descriptions. It's the only ordinary word that hit.
    "Independent",
)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9& ]+", " ", str(s).lower())).strip()


def public_orgs(xlsx: Path) -> set[str]:
    """Organization names that are interview SUBJECTS: PUBLIC_ORGS + the firm column of the Banks and Firms tabs +
    every firm the public question bank (bank.json `firms`) names. Read raw, before any redaction."""
    import openpyxl
    orgs = {norm(o) for o in PUBLIC_ORGS}
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    try:
        for tab, col in (("Banks - Interview Intel", "firm"), ("KB - Firms", "firm_division")):
            if tab in wb.sheetnames:
                for r in table(list(wb[tab].iter_rows(values_only=True)))[1]:
                    for part in re.split(r"[/,(]| - ", r.get(col, "")):
                        if norm(part):
                            orgs.add(norm(part))
    finally:
        wb.close()
    try:
        bank = json.loads((HERE / "bank.json").read_text(encoding="utf-8"))
        for q in bank.get("questions", []):
            for f in q.get("firms") or []:
                if isinstance(f, str) and norm(f):
                    orgs.add(norm(f))
    except (OSError, ValueError):
        pass
    return {o for o in orgs if len(o) >= 2}


def is_public_org(term: str, orgs: set[str]) -> bool:
    """A denylist term is a public org if it equals one, or one contains the other at a word boundary
    ("Morgan Stanley Fixed Income" vs "Morgan Stanley")."""
    t = norm(term)
    if not t:
        return False
    for o in orgs:
        if t == o or t.startswith(o + " ") or o.startswith(t + " "):
            return True
    return False


def muse_redactor(xlsx: Path = XLSX):
    """The Muse gateway's egress filter as a str -> str|None function (None = a credential: drop the field),
    with interview-subject organizations removed from its identity terms. People, emails, phones, addresses and
    credentials are filtered exactly as the gateway filters them."""
    spec = importlib.util.spec_from_file_location("muse_mcp_server", MUSE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    terms, problems = mod.build_identity_terms(REPO)
    if not terms:
        raise RuntimeError("no identity terms loaded: refusing to export without the name filter")
    orgs = public_orgs(xlsx)
    kept = [t for t in terms if not is_public_org(t, orgs)]
    rx = mod.compile_terms(kept)

    def redact(text: str):
        out, blocked, _counts = mod.egress_filter(text, rx)
        return None if out is None else out
    redact.allowed_orgs = len(terms) - len(kept)  # type: ignore[attr-defined]
    return redact, len(kept), problems


def export(xlsx: Path, redact, date: str) -> dict:
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    try:
        present = set(wb.sheetnames)
        data: dict = {"meta": {"source": "os/career/st-workbook/ST-Recruiting-Workbook.xlsx", "exported": date,
                               "tabs": {}, "redacted_fields": 0, "dropped_fields": 0,
                               "never_exported": sorted(NEVER & present)}}
        for tab, key in TABS.items():
            if tab not in present:
                data["meta"]["tabs"][tab] = "missing"
                data[key] = []
                continue
            cols, recs = table(list(wb[tab].iter_rows(values_only=True)))
            clean = []
            for rec in recs:
                c = {}
                for k, v in rec.items():
                    r = redact(v)
                    if r is None:
                        data["meta"]["dropped_fields"] += 1
                        continue
                    if r != v:
                        data["meta"]["redacted_fields"] += 1
                    c[k] = r
                if c:
                    clean.append(c)
            data[key] = clean
            data["meta"]["tabs"][tab] = {"rows": len(clean), "columns": cols}
        return data
    finally:
        wb.close()


def render_md(data: dict) -> str:
    m = data["meta"]
    lines = [
        "# S&T workbook: interview knowledge for Belfort",
        "",
        f"Exported {m['exported']} from `{m['source']}` by `os/career/interview-lab/export_workbook.py`. Do not edit by hand;"
        " re-run the exporter after the workbook changes. Other people's names, emails and phones are redacted; the"
        " recruiting tabs are never exported.",
        "",
    ]

    def section(title: str, rows: list[dict], fmt) -> None:
        lines.append(f"## {title} ({len(rows)})")
        lines.append("")
        for r in rows:
            lines.append(fmt(r))
        lines.append("")

    g = lambda r, *ks: next((r[k] for k in ks if r.get(k)), "")  # noqa: E731
    section("Question Bank (hand-written, with answer keys)", data["question_bank"], lambda r: (
        f"- **Q{g(r, 'col', 'q', 'number', 'no')} [{g(r, 'category')}{', ' + g(r, 'difficulty') if g(r, 'difficulty') else ''}]** "
        f"{g(r, 'question')}\n  - Testing: {g(r, 'what_they_re_testing', 'what_they_are_testing')}\n"
        f"  - A strong answer hits: {g(r, 'a_strong_answer_hits')}\n  - Red flags: {g(r, 'red_flags')}"
        + (f"\n  - Kenneth's answer: {g(r, 'your_answer')}" if g(r, 'your_answer') else "")))
    section("Rubric", data["rubric"], lambda r: "- " + " | ".join(f"{k}: {v}" for k, v in r.items()))
    section("Banks: interview intel", data["banks"], lambda r: (
        f"- **{g(r, 'firm')}** ({g(r, 'type')}, {g(r, 'hq')}; target: {g(r, 'target')})\n"
        f"  - Known for: {g(r, 'known_for_in_markets')}\n  - Unique things to say: {g(r, 'unique_things_to_say')}\n"
        f"  - Interview / culture: {g(r, 'interview_culture')}\n  - Your angle: {g(r, 'your_angle')}\n"
        f"  - Smart question to ask: {next((v for k, v in r.items() if k.startswith('smart_question')), '')}"))
    for key, title in (("seats", "Seats"), ("products", "Products"), ("trader_types", "Trader types"),
                       ("calendar", "Data calendar"), ("formulas", "Formulas"), ("glossary", "Glossary"),
                       ("firm_notes", "Firm notes")):
        section(title, data[key], lambda r: "- " + " | ".join(f"**{k.replace('_', ' ')}:** {v}" for k, v in r.items()))
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="print the summary, write nothing")
    ap.add_argument("--xlsx", type=Path, default=XLSX)
    ap.add_argument("--out", type=Path, default=HERE)
    ap.add_argument("--date", default=dt.datetime.now().astimezone().strftime("%Y-%m-%d"))
    a = ap.parse_args()
    if not a.xlsx.exists():
        print(f"workbook not found: {a.xlsx}", file=sys.stderr)
        return 2
    redact, n_terms, problems = muse_redactor(a.xlsx)
    data = export(a.xlsx, redact, a.date)
    data["meta"]["identity_terms"] = n_terms
    data["meta"]["public_org_terms_allowed"] = getattr(redact, "allowed_orgs", 0)
    print(f"  identity terms filtered: {n_terms} (public orgs allowed: {data['meta']['public_org_terms_allowed']})")
    for tab, info in data["meta"]["tabs"].items():
        print(f"  {tab:<26} {info if isinstance(info, str) else str(info['rows']) + ' rows'}")
    print(f"  redacted fields: {data['meta']['redacted_fields']}, dropped (credential-shaped): {data['meta']['dropped_fields']}")
    print(f"  never exported: {', '.join(data['meta']['never_exported'])}")
    if problems:
        print(f"  denylist warnings: {len(problems)}")
    if a.check:
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    for name, text in (("workbook.json", json.dumps(data, ensure_ascii=False, indent=1) + "\n"), ("workbook-kb.md", render_md(data))):
        tmp = a.out / f".{name}.tmp"
        tmp.write_text(text, encoding="utf-8", newline="\n")
        tmp.replace(a.out / name)
    print(f"  wrote {a.out / 'workbook.json'} and {a.out / 'workbook-kb.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
