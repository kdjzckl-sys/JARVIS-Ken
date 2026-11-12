"""Build the S&T recruiting workbook. Deterministic, Class C, no model, no network.

    python os/career/st-workbook/build.py            -> os/career/st-workbook/ST-Recruiting-Workbook.xlsx

Sources (read-only):
  areas/network/contacts/*.md                      CRM (frontmatter)
  areas/network/outbox/st-emails*.json, emails.json drafted emails (sendable / held)
  areas/network/outbox/st-emails.in-gmail-*.tsv     drafts already sitting in Gmail
  areas/network/connect/queue.json                  today's connect-ladder moves
  ~/Downloads/Complete_LinkedInDataExport_*         LinkedIn connections + messages (via bin/network/linkedin_graph.py)
  os/career/st-workbook/crm_export.mjs              the /network tab's own multi-CRM classifier + crm-overrides.json
  areas/network/learning/outcomes.jsonl             sends / replies / calls logged by mark_sent.py + mark_reply.py
  os/career/small-firm-2027/research/firms-ranked.json  the Summer 2027 small-firm universe

CONNECTED TO /network (2026-10-15): the Outreach Tracker is the S&T CRM's roster, decided by the SAME
classifier and override file the /network tab uses (crm_export.mjs imports its libs). Reassign someone in
the tab and the next rebuild moves them here. Every contact in every CRM is on the CRM Map tab.

Kenneth's yellow inputs SURVIVE a rebuild: they're read from the existing workbook first and written back by
row key. A value only overwrites fresh data when the fresh cell is empty or the saved value is "Yes". The old
file is copied to backups/ first. If Excel holds the file open (~$ lock), the build writes
ST-Recruiting-Workbook.NEW.xlsx instead of failing. Replies/calls marked Yes here that the outcome ledger
doesn't have yet are listed in RECONCILE.md with the exact mark_sent / mark_reply commands, because the north
star counts only logged replies.
"""
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys

from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "bin", "network"))
sys.path.insert(0, HERE)
import linkedin_graph as lg  # noqa: E402
import content as C  # noqa: E402
import banks_content as B  # noqa: E402

OUT = os.path.join(HERE, "ST-Recruiting-Workbook.xlsx")
TODAY = dt.date.today()

# ---------------------------------------------------------------- styles
F = "Arial"
H_FILL = PatternFill("solid", fgColor="1F2937")
H_FONT = Font(name=F, bold=True, color="FFFFFF", size=10)
BODY = Font(name=F, size=10)
BOLD = Font(name=F, size=10, bold=True)
TITLE = Font(name=F, size=16, bold=True)
SUB = Font(name=F, size=10, italic=True, color="555555")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
SECTION_FILL = PatternFill("solid", fgColor="DCE6F1")
THIN = Side(style="thin", color="D0D0D0")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
DATE_FMT = "yyyy-mm-dd"


def d(s):
    """Parse the date shapes these sources use; '' / junk -> None."""
    s = (s or "").strip().strip('"')
    if not s:
        return None
    for fmt, n in (("%Y-%m-%d", 10), ("%d %b %Y", None)):
        try:
            return dt.datetime.strptime(s[:n] if n else s, fmt).date()
        except ValueError:
            pass
    return None


def frontmatter(path):
    t = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        mm = re.match(r"^(\w+):\s*(.*)$", line)
        if mm:
            v = mm.group(2).split("  #")[0].strip().strip('"')
            out[mm.group(1)] = v
    return out


def name_slug(full):
    parts = re.sub(r"\(.*?\)", "", full).replace(",", " ").split()
    if not parts:
        return ""
    return lg.slug(parts[0], " ".join(parts[1:]))


def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font, cell.fill, cell.border = H_FONT, H_FILL, BOX
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 30


def body(ws, r1, r2, ncol, wrap_cols=(), date_cols=(), input_cols=()):
    for r in range(r1, r2 + 1):
        for c in range(1, ncol + 1):
            cell = ws.cell(row=r, column=c)
            cell.font, cell.border = BODY, BOX
            cell.alignment = WRAP if c in wrap_cols else Alignment(vertical="top")
            if c in date_cols:
                cell.number_format = DATE_FMT
            if c in input_cols:
                cell.fill = INPUT_FILL


def dv_list(ws, rng, items):
    v = DataValidation(type="list", formula1='"%s"' % ",".join(items), allow_blank=True)
    ws.add_data_validation(v)
    v.add(rng)


# ---------------------------------------------------------------- load data
def load_crm():
    rows = {}
    for p in sorted(glob.glob(os.path.join(REPO, "areas", "network", "contacts", "*.md"))):
        key = os.path.basename(p)[:-3]
        if key.lower() == "readme":
            continue
        fm = frontmatter(p)
        if fm.get("name"):
            fm["_file"] = os.path.relpath(p, REPO).replace("\\", "/")
            rows[key] = fm
    return rows


def load_drafts():
    ob = os.path.join(REPO, "areas", "network", "outbox")
    drafts = {}

    def take(fname, state):
        p = os.path.join(ob, fname)
        if not os.path.exists(p):
            return
        for e in json.load(open(p, encoding="utf-8")).get("emails", []):
            drafts.setdefault(e["id"], {"state": state, "subject": e.get("subject", ""),
                                        "to": e.get("to", ""), "planned": e.get("planned", ""),
                                        "email_status": e.get("email_status", "")})

    take("st-emails.json", "Email draft - sendable (verified)")
    take("st-emails.held.json", "Email draft - held")
    take("emails.json", "Email draft")
    in_gmail = set()
    for tsv in glob.glob(os.path.join(ob, "st-emails.in-gmail-*.tsv")):
        for line in open(tsv, encoding="utf-8"):
            parts = line.rstrip("\n").split("\t")
            if parts and parts[0]:
                in_gmail.add(parts[0])
    return drafts, in_gmail


NETWORK_URL = "http://127.0.0.1:3001/network?crm=%s"
CRM_LABEL = {"st": "S&T", "auctus": "Auctus", "altego": "Alt. Ego", "entrepreneurship": "Entrepreneurship"}
TARGETS = ["SA 2028 bank S&T", "Summer 2027 small firm", "SHU alumni", "LinkedIn DM only"]
_FIRM_STOP = (" Capital", " Management", " Technologies", " Trading", " Securities", " Partners", " Group",
              " Investment", " LP", " LLC", " Inc", " &", " (", ",")


def load_crm_assign():
    """CRM per contact from the /network tab's own classifier. A failure is loud, never a silent 'all S&T'."""
    try:
        res = subprocess.run(["node", os.path.join(HERE, "crm_export.mjs")], capture_output=True,
                             text=True, encoding="utf-8", timeout=180)
        if res.returncode != 0:
            raise RuntimeError(res.stderr.strip()[-400:])
        return json.loads(res.stdout)
    except Exception as e:  # noqa: BLE001
        print("WARNING: crm_export.mjs failed, CRM columns read '?': %s" % e, file=sys.stderr)
        return {"contacts": {}, "errors": ["crm_export.mjs failed: %s" % e], "today": str(TODAY)}


def load_outcomes():
    """Latest sent/replied/call per contact from the outcome ledger (mark_sent.py / mark_reply.py)."""
    p = os.path.join(REPO, "areas", "network", "learning", "outcomes.jsonl")
    out = {}
    if not os.path.exists(p):
        return out
    for line in open(p, encoding="utf-8"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        o = out.setdefault(r.get("id", ""), {"sent": None, "replied": None, "call": None})
        for k, src in (("sent", "sent_at"), ("replied", "replied_at"), ("call", "call_booked_at")):
            v = d(r.get(src) or "")
            if v and (o[k] is None or v > o[k]):
                o[k] = v
    return out


def firm_key(name):
    """Short wildcard key for a firm: 'Graham Capital Management' -> 'Graham'. Approximate by design."""
    k = name
    for s in _FIRM_STOP:
        i = k.find(s)
        if i >= 3:
            k = k[:i]
    return k.strip()


def load_small_firms():
    p = os.path.join(REPO, "os", "career", "small-firm-2027", "research", "firms-ranked.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []


def norm_firm(s):
    return re.sub(r"[^a-z0-9 ]", "", (s or "").lower()).strip()


def target_of(key, c, a, sf_keys):
    camp = (a.get("campaign") or c.get("campaign") or "").lower()
    if "shu-alumni" in camp:
        return "SHU alumni"
    if "small-firm-2027" in camp or a.get("small_firm_2027"):
        return "Summer 2027 small firm"
    f = norm_firm(c.get("firm"))
    if f and any(k and re.search(r"(^| )%s( |$)" % re.escape(k), f) for k in sf_keys):
        return "Summer 2027 small firm"
    return "SA 2028 bank S&T"


# ---------------------------------------------------------------- Kenneth's inputs survive a rebuild
INPUTS = {  # sheet: (key column, yellow input columns)
    "Outreach Tracker": (1, [19, 20, 21, 22, 23, 24, 28]),
    "Connections - Help Now": (3, [17, 18, 19]),
    "Question Bank": (4, [8, 9, 10, 11, 12, 15, 16, 18]),
    "Question Intel": (2, [11, 12, 13]),
    "Banks - Interview Intel": (1, [15, 16]),
    "Small Firm 2027": (3, [16, 17, 18, 19]),
    "Common Ground": (1, [12, 13]),
}


def harvest(path):
    """Read every yellow input out of the existing workbook, keyed by row identity, not row number."""
    if not os.path.exists(path):
        return {}, {}
    wb = load_workbook(path)
    saved = {}
    for sh, (kc, cols) in INPUTS.items():
        if sh not in wb.sheetnames:
            continue
        ws, m = wb[sh], {}
        hdr = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
        for r in range(2, ws.max_row + 1):
            key = ws.cell(row=r, column=kc).value
            if key in (None, ""):
                continue
            vals = {c: ws.cell(row=r, column=c).value for c in cols
                    if ws.cell(row=r, column=c).value not in (None, "")}
            if vals:
                m[str(key)] = {"vals": vals, "hdr": {c: hdr[c - 1] if c - 1 < len(hdr) else c for c in vals}}
        saved[sh] = m
    # Inputs parked on the previous build's "Kept inputs (no row)" tab carry forward too; restore() puts each
    # back on its row by column header if the row has come back, else parks it again. Never dropped.
    if "Kept inputs (no row)" in wb.sheetnames:
        for tab, key, colname, val in wb["Kept inputs (no row)"].iter_rows(min_row=2, max_col=4, values_only=True):
            if tab in INPUTS and key not in (None, "") and val not in (None, ""):
                hdr = [wb[tab].cell(row=1, column=c).value for c in range(1, wb[tab].max_column + 1)] \
                    if tab in wb.sheetnames else []
                col = (hdr.index(colname) + 1) if colname in hdr else None
                if col is None:
                    continue
                rec = saved.setdefault(tab, {}).setdefault(str(key), {"vals": {}, "hdr": {}})
                rec["vals"].setdefault(col, val)
                rec["hdr"].setdefault(col, colname)
    weights = {}
    if "Rubric" in wb.sheetnames:
        for r in range(3, 7):
            v = wb["Rubric"].cell(row=r, column=2).value
            if isinstance(v, (int, float)):
                weights[r] = v
    return saved, weights


def restore(wb, saved, weights):
    """Write saved inputs back. Fresh data wins unless the fresh cell is empty or Kenneth's value is 'Yes'."""
    n, orphans, typed_yes = 0, [], set()
    for sh, m in saved.items():
        if sh not in wb.sheetnames:
            orphans += [(sh, k, v) for k, v in m.items()]
            continue
        ws, kc = wb[sh], INPUTS[sh][0]
        rows = {str(ws.cell(row=r, column=kc).value): r for r in range(2, ws.max_row + 1)}
        for key, rec in m.items():
            # A LinkedIn-only row ("li:slug") that has since got a CRM file keeps its inputs under the slug.
            r = rows.get(key) or (rows.get(key[3:]) if key.startswith("li:") else rows.get("li:" + key))
            if not r:
                orphans.append((sh, key, rec))
                continue
            for c, v in rec["vals"].items():
                cur = ws.cell(row=r, column=c).value
                if cur in (None, "") or (v == "Yes" and cur != "Yes"):
                    ws.cell(row=r, column=c, value=v)
                    n += 1
                    if sh == "Outreach Tracker" and c in (20, 22) and v == "Yes":
                        typed_yes.add(str(ws.cell(row=r, column=1).value))
    for r, v in weights.items():
        wb["Rubric"].cell(row=r, column=2, value=v)
    if orphans:
        ws = wb.create_sheet("Kept inputs (no row)")
        header(ws, 1, ["Tab", "Row key", "Column", "Your value"], [24, 30, 24, 60])
        i = 2
        for sh, key, rec in orphans:
            for c, v in rec["vals"].items():
                for col, val in enumerate([sh, key, str(rec["hdr"].get(c, c)), v], 1):
                    ws.cell(row=i, column=col, value=val)
                i += 1
        body(ws, 2, max(i - 1, 2), 4, wrap_cols=(4,))
        ws["A1"].comment = Comment("Inputs saved on a row that no longer exists in this build (the person moved "
                                   "to another CRM in /network, or a source dropped them). Nothing is thrown away.", "OUTCRY")
    return n, len(orphans), typed_yes


def reconcile(wb, outcomes, crm, typed_yes):
    """Rows where YOU typed Replied / Call booked = Yes and the ledger doesn't have it. The north star reads the ledger.
    Yes values prefilled from the LinkedIn export are history, not a fresh outcome, so they are not listed."""
    ws = wb["Outreach Tracker"]
    lines = []
    for r in range(2, ws.max_row + 1):
        key = str(ws.cell(row=r, column=1).value or "")
        if key.startswith("li:") or key not in crm or key not in typed_yes:
            continue
        rep, rdate = ws.cell(row=r, column=20).value, ws.cell(row=r, column=21).value
        call, cdate = ws.cell(row=r, column=22).value, ws.cell(row=r, column=23).value
        o = outcomes.get(key, {})
        need_reply = rep == "Yes" and not o.get("replied")
        need_call = call == "Yes" and not o.get("call")
        if not (need_reply or need_call):
            continue
        day = rdate or cdate
        day = day.date() if isinstance(day, dt.datetime) else day
        cmd = []
        if not o.get("sent"):
            sd = ws.cell(row=r, column=19).value
            sd = sd.date() if isinstance(sd, dt.datetime) else sd
            if not sd:
                lines.append("- **%s** (%s): fill in Date sent (column S) first; mark_sent needs the real send date."
                             % (ws.cell(row=r, column=2).value, key))
                continue
            cmd.append("py -3 bin/network/mark_sent.py %s --date %s" % (key, sd))
        cmd.append("py -3 bin/network/mark_reply.py %s%s%s" % (key, " --date %s" % day if day else "",
                                                              " --booked" if need_call else ""))
        lines.append("- **%s** (%s): %s" % (ws.cell(row=r, column=2).value, key, " && ".join("`%s`" % c for c in cmd)))
    p = os.path.join(HERE, "RECONCILE.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("# Workbook -> ledger reconcile (%s)\n\n" % TODAY)
        f.write("The north star (live recruiting conversations per week) reads only `areas/network/learning/outcomes.jsonl`. "
                "These rows are marked Yes in the workbook but aren't in the ledger. Run each line from the repo root.\n\n")
        f.write("\n".join(lines) if lines else "Nothing to reconcile: every Yes in the workbook is already logged.")
        f.write("\n")
    return len(lines)


def load_linkedin():
    path = lg.find_export(None)
    conns, msgs = lg.load(path)
    threads = {}
    for m in msgs:
        when = (m.get("DATE") or "")[:10]
        frm = (m.get("FROM") or "").strip()
        for who in ((m.get("TO") or "").strip(), frm):
            if not who or who == lg.ME:
                continue
            t = threads.setdefault(who, {"n": 0, "first": None, "first_from": "", "last": None,
                                         "last_from": "", "replied": False})
            t["n"] += 1
            day = d(when)
            if day and (t["first"] is None or day < t["first"]):
                t["first"], t["first_from"] = day, frm
            if day and (t["last"] is None or day >= t["last"]):
                t["last"], t["last_from"] = day, frm
            if frm == who:
                t["replied"] = True
    graph = lg.build(path)
    return threads, graph, os.path.basename(path), len(conns)


# ---------------------------------------------------------------- sheets
def readme(wb, stats):
    ws = wb.active
    ws.title = "README"
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 110
    ws["A1"] = "S&T Recruiting Workbook"
    ws["A1"].font = TITLE
    ws["A2"] = ("Built %s by os/career/st-workbook/build.py from the CRM, the /network multi-CRM, the outbox, the outcome ledger and the LinkedIn export. "
                "Re-run to refresh; your yellow inputs are carried over." % TODAY)
    ws["A2"].font = SUB
    rows = [
        ("TAB", "PURPOSE"),
        ("Dashboard", "North-star numbers, computed live from Outreach Tracker. Nothing to type here."),
        ("Outreach Tracker", "The S&T CRM from /network (same classifier, same overrides) + LinkedIn DM-only threads. One row per person. "
                             "Target column splits SA 2028 bank S&T / Summer 2027 small firm / SHU alumni. Yellow columns are yours."),
        ("Small Firm 2027", "The 81-firm Summer 2027 universe (500 or fewer employees), with live people / sent / replies / calls per firm and your Applied? columns."),
        ("CRM Map", "Every contact in every CRM (S&T, Auctus, Alt. Ego, Entrepreneurship, Unclassified), filed exactly as /network files them, with a link into the tab."),
        ("Connected to /network", "Reassign someone in /network -> rebuild -> they move here. Your yellow inputs survive a rebuild (keyed by person, not row). "
                                  "A Yes you type under Replied?/Call booked? that the ledger lacks lands in os/career/st-workbook/RECONCILE.md with the mark_reply command."),
        ("Connections - Help Now", "Your 1st-degree LinkedIn connections at banks/funds/market makers + warm CRM contacts, ranked by evidence (a reply beats a title), with the move for each."),
        ("Networking Playbook", "The move for each relationship state, message skeletons, and follow-up cadence."),
        ("Question Bank", "%d S&T interview questions with answer keys. Write your answer, score it on the 4-axis rubric, the sheet grades it." % len(C.QUESTIONS)),
        ("Rubric", "Scoring axes, weights (editable) and per-category averages."),
        ("Question Intel", "Every S&T interview question found in the public record (forum reports, review sites, guides, bank pages), clustered and ranked by independent evidence. Built by os/career/interview-lab/learn.py. Frequency in public sources is not the probability you get asked."),
        ("Banks - Interview Intel", "%d banks, asset managers and market makers: what each is known for, what makes it different, interview style, your angle, a smart question, what to avoid, and live counts of YOUR connections there. Write and score your Why-this-firm per bank." % len(B.BANKS)),
        ("KB - Seats / Products / Trader Types / Calendar / Formulas / Glossary / Firms", "Everything to know about S&T. General knowledge only - no live market levels (those go stale; read them from :3001/markets the morning of)."),
        ("", ""),
        ("COLOR KEY", ""),
        ("Yellow fill", "Input cells - type here. Everything else is data from the sources or a formula."),
        ("Dates", "yyyy-mm-dd. Formulas use TODAY(), so stages and due dates move on their own."),
        ("", ""),
        ("HARD RULES", ""),
        ("Nothing sends", "Every draft is sent by you, by hand. This workbook tracks; it never sends."),
        ("Class year", "Apply regardless of class year; record eligible: no where it applies. Never fake a grad date."),
        ("", ""),
        ("DATA AS OF", ""),
        ("CRM contacts", str(stats["crm"])),
        ("CRM assignment", "From /network's classifier as of %s. %s" % (
            stats["crm_today"], "Errors: " + "; ".join(stats["crm_errors"]) if stats["crm_errors"] else "No errors.")),
        ("LinkedIn export", "%s (%d connections, %d DM threads). Older than a month = request a new export." % (stats["export"], stats["conns"], stats["threads"])),
        ("Jan-2026 cold email batch", "50 finance cold emails (Jan 2 - Jan 13) live only as aggregates in os/career/outreach/sent-history-2026-09-30.md: 10 bounced, 1 reply (decline), 0 calls, 0 follow-ups. Names are not in the repo, so they are not rows here."),
    ]
    for i, (a, b) in enumerate(rows, 4):
        ws.cell(row=i, column=1, value=a).font = BOLD if a.isupper() or i == 4 else BODY
        ws.cell(row=i, column=2, value=b).font = BODY
        ws.cell(row=i, column=2).alignment = WRAP
        if a in ("TAB", "COLOR KEY", "HARD RULES", "DATA AS OF"):
            ws.cell(row=i, column=1).fill = SECTION_FILL
            ws.cell(row=i, column=2).fill = SECTION_FILL
        if a == "Yellow fill":
            ws.cell(row=i, column=1).fill = INPUT_FILL


OT_COLS = ["Key", "Name", "Firm", "Role", "Lane", "Tier", "Priority", "Channel", "Email",
           "Email confidence", "LinkedIn", "Hook / subject", "Draft status", "Planned send",
           "LI first msg", "LI msgs", "LI last msg", "LI last from", "Date sent", "Replied?",
           "Reply date", "Call booked?", "Call date", "Follow-ups sent", "Next follow-up due",
           "Stage", "Days since last touch", "Notes", "CRM file",
           "CRM", "Also in", "CRM source", "Target", "Due now (/network)", "Open in /network"]
OT_W = [16, 22, 26, 30, 10, 9, 9, 10, 28, 14, 30, 38, 26, 12, 12, 8, 12, 18, 12, 10, 12, 11, 12, 10, 14, 18, 11, 40, 30,
        9, 16, 10, 20, 11, 30]
LANE_ORDER = {"s-and-t": 0, "faculty": 1, "college": 2, "linkedin": 3, "auctus": 4, "alt-ego": 5}
PRI = {"high": 0, "medium": 1, "low": 2}


def outreach(wb, crm, drafts, in_gmail, threads, assign, outcomes, sf_keys):
    ws = wb.create_sheet("Outreach Tracker")
    header(ws, 1, OT_COLS, OT_W)
    rows = []
    matched = set()
    acon = assign.get("contacts", {})
    for key, c in crm.items():
        a = acon.get(key, {})
        # The S&T CRM's roster, as /network files it. If the export failed (no assignments at all),
        # fall back to every row rather than an empty tracker; the CRM column then reads '?'.
        if acon and a.get("crm") != "st":
            # Still match their LinkedIn thread so it doesn't resurface below as a "DM only" stranger.
            for who in threads:
                if name_slug(who) == key.lower():
                    matched.add(who)
            continue
        t = None
        for who, th in threads.items():
            if name_slug(who) == key.lower():
                t, _ = th, matched.add(who)
                break
        dr = drafts.get(key, {})
        email = c.get("email") or dr.get("to", "")
        conf = c.get("email_verified") and "verified %s" % c.get("email_verified") or dr.get("email_status", "")
        if not email and c.get("email_pattern"):
            email, conf = c["email_pattern"], "PATTERN - unverified"
        if key in in_gmail:
            dstate = "In Gmail drafts - ready"
        elif dr:
            dstate = dr["state"]
        elif c.get("planned_first_touch") or c.get("headline"):
            dstate = "Draft in CRM file"
        else:
            dstate = "None"
        sent = d(c.get("first_touch")) or outcomes.get(key, {}).get("sent")
        if not sent and t and t["first_from"] == lg.ME:
            sent = t["first"]
        rows.append({
            "a": a, "o": outcomes.get(key, {}), "target": target_of(key, c, a, sf_keys),
            "key": key, "name": c.get("name"), "firm": c.get("firm", ""), "role": c.get("role", ""),
            "lane": c.get("network", ""), "tier": c.get("tier", ""), "priority": c.get("priority", ""),
            "channel": c.get("channel", ""), "email": email, "conf": conf,
            "li": c.get("linkedin", ""), "hook": dr.get("subject") or c.get("headline", ""),
            "dstate": dstate, "planned": d(dr.get("planned") or c.get("planned_first_touch") or c.get("next_touch")),
            "t": t, "sent": sent, "file": c["_file"], "status": c.get("status", ""),
        })
    for who, t in threads.items():
        if who in matched:
            continue
        rows.append({"key": "li:" + name_slug(who), "name": who, "firm": "", "role": "", "lane": "linkedin",
                     "tier": "", "priority": "", "channel": "linkedin", "email": "", "conf": "", "li": "",
                     "hook": "", "dstate": "None", "planned": None, "t": t,
                     "sent": t["first"] if t["first_from"] == lg.ME else None, "file": "", "status": "",
                     "a": {}, "o": {}, "target": "LinkedIn DM only"})
    rows.sort(key=lambda r: (LANE_ORDER.get(r["lane"], 9), PRI.get(r["priority"], 3),
                             0 if r["t"] and r["t"]["replied"] else 1, r["name"] or ""))

    for i, r in enumerate(rows, 2):
        t = r["t"] or {}
        o = r["o"]
        replied = ("Yes" if t.get("replied") or o.get("replied") else "No") if r["sent"] else None
        reply_date = o.get("replied") or (t.get("last") if replied == "Yes" and t.get("last_from") != lg.ME else None)
        call = "Yes" if o.get("call") else None
        if t and not r["sent"] and t.get("first_from") and t.get("first_from") != lg.ME and r["dstate"] == "None":
            r["dstate"] = "Inbound - they messaged first"
        vals = [r["key"], r["name"], r["firm"], r["role"], r["lane"], r["tier"], r["priority"], r["channel"],
                r["email"], r["conf"], r["li"], r["hook"], r["dstate"], r["planned"],
                t.get("first"), t.get("n"), t.get("last"), t.get("last_from"),
                r["sent"], replied, reply_date, call, o.get("call"), 0 if r["sent"] else None]
        for c, v in enumerate(vals, 1):
            ws.cell(row=i, column=c, value=v)
        a = r["a"]
        crm_id = a.get("crm")
        tail = [CRM_LABEL.get(crm_id, "?" if not a else "Unclassified"),
                ", ".join(CRM_LABEL.get(s, s) for s in a.get("secondary", [])),
                a.get("source", ""), r["target"],
                ("Yes" if a.get("due") else "No") if a else "",
                (NETWORK_URL % crm_id) if crm_id else ""]
        for c, v in enumerate(tail, 30):
            ws.cell(row=i, column=c, value=v)
        if crm_id:
            ws.cell(row=i, column=35).hyperlink = NETWORK_URL % crm_id
        ws.cell(row=i, column=25, value=(
            '=IF(OR(S{r}="",T{r}="Yes",V{r}="Yes"),"",IF(N(X{r})>=2,"done",WORKDAY(S{r},IF(N(X{r})=0,5,10))))'
        ).format(r=i))
        ws.cell(row=i, column=26, value=(
            '=IF(V{r}="Yes","Call booked",IF(T{r}="Yes","Replied",IF(S{r}<>"",'
            'IF(AND(ISNUMBER(Y{r}),Y{r}<=TODAY()),"Follow-up due",IF(Y{r}="done","Closed - no reply","Sent - waiting")),'
            'IF(M{r}<>"None","Drafted - not sent","Sourced"))))'
        ).format(r=i))
        ws.cell(row=i, column=27, value='=IF(MAX(S{r},U{r},Q{r},W{r})=0,"",TODAY()-MAX(S{r},U{r},Q{r},W{r}))'.format(r=i))
        ws.cell(row=i, column=29, value=r["file"])
    last = len(rows) + 1
    body(ws, 2, last, len(OT_COLS), wrap_cols=(4, 12), date_cols=(14, 15, 17, 19, 21, 23, 25),
         input_cols=(19, 20, 21, 22, 23, 24, 28))
    dv_list(ws, "T2:T%d" % last, ["Yes", "No"])
    dv_list(ws, "V2:V%d" % last, ["Yes", "No"])
    dv_list(ws, "X2:X%d" % last, ["0", "1", "2"])
    ws.conditional_formatting.add("Z2:Z%d" % last, FormulaRule(formula=['Z2="Follow-up due"'], fill=PatternFill("solid", fgColor="F8CBAD")))
    ws.conditional_formatting.add("Z2:Z%d" % last, FormulaRule(formula=['OR(Z2="Replied",Z2="Call booked")'], fill=PatternFill("solid", fgColor="C6EFCE")))
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(OT_COLS)), last)
    ws["S1"].comment = Comment("Prefilled from the CRM first_touch, or the first LinkedIn message when YOU opened the thread. Edit freely.", "OUTCRY")
    ws["Y1"].comment = Comment("Follow-up 1 = 5 business days after send, follow-up 2 = 10 business days after send. Two follow-ups max, then the row closes. Assumption set by OUTCRY; change the 5/10 in the formula if you want.", "OUTCRY")
    ws["T1"].comment = Comment("Prefilled Yes when the outcome ledger (mark_reply.py) or the LinkedIn export shows a reply. "
                               "If you mark Yes by hand, the next rebuild lists the mark_reply command in RECONCILE.md: "
                               "the north star only counts logged replies.", "OUTCRY")
    ws["AD1"].comment = Comment("The CRM /network files this person under: same classifier, same crm-overrides.json. This tab holds "
                                "only the S&T CRM. To move someone, reassign them in /network and rebuild. Everyone is on the CRM Map tab.", "OUTCRY")
    ws["AG1"].comment = Comment("SA 2028 bank S&T = the JPM / JPM AM Summer 2028 lane. Summer 2027 small firm = a firm in "
                                "os/career/small-firm-2027 (500 or fewer employees) or a small-firm-2027 campaign. SHU alumni = the "
                                "shu-alumni campaign. LinkedIn DM only = a thread with no CRM file.", "OUTCRY")
    ws.conditional_formatting.add("AH2:AH%d" % last, CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="F8CBAD")))
    return last


def crm_map(wb, crm, assign, sf_keys):
    """Every contact in every CRM, as /network files them. Read-only mirror of the tab."""
    ws = wb.create_sheet("CRM Map")
    cols = ["Key", "Name", "Firm", "Role", "Lane", "CRM", "Also in", "Source", "Why this CRM", "Target",
            "Status", "Due now", "Open in /network", "CRM file"]
    header(ws, 1, cols, [18, 22, 26, 32, 11, 14, 16, 9, 48, 20, 16, 9, 30, 32])
    acon = assign.get("contacts", {})
    order = {"st": 0, "auctus": 1, "altego": 2, "entrepreneurship": 3}
    keys = sorted(crm, key=lambda k: (order.get(acon.get(k, {}).get("crm"), 9), crm[k].get("name", "")))
    for i, key in enumerate(keys, 2):
        c, a = crm[key], acon.get(key, {})
        cid = a.get("crm")
        vals = [key, c.get("name"), c.get("firm", ""), c.get("role", ""), c.get("network", ""),
                CRM_LABEL.get(cid, "Unclassified" if a else "?"),
                ", ".join(CRM_LABEL.get(s, s) for s in a.get("secondary", [])), a.get("source", ""), a.get("reason", ""),
                target_of(key, c, a, sf_keys) if cid == "st" else "", c.get("status", ""),
                ("Yes" if a.get("due") else "No") if a else "", NETWORK_URL % (cid or "st") + ("" if cid else "&desk=sort"),
                c["_file"]]
        for col, v in enumerate(vals, 1):
            ws.cell(row=i, column=col, value=v)
        ws.cell(row=i, column=13).hyperlink = vals[12]
    last = len(keys) + 1
    body(ws, 2, last, len(cols), wrap_cols=(4, 9))
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = "A1:N%d" % last
    ws["F1"].comment = Comment("Computed by the /network tab's own classifier (jarvis-ui/apps/web/lib/network-crm.mjs) plus your "
                               "overrides in areas/network/crm-overrides.json. Unclassified = the tab's Unclassified desk: assign them there.", "OUTCRY")
    return last


def common_ground(wb):
    """People at S&T firms who share an interest with Kenneth (os/career/common-ground/leads.json, kept by
    bin/career/common_ground.py and the weekly OUTCRY common-ground run). Rows with status filed / in_crm are
    S&T CRM contacts, so they are also on the Outreach Tracker. Added 2026-11-12."""
    path = os.path.join(REPO, "os", "career", "common-ground", "leads.json")
    rows = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
    ws = wb.create_sheet("Common Ground")
    cols = ["Key", "Person", "Firm", "Seat", "Shared interest", "Evidence", "Source", "Status", "CRM file",
            "First seen", "Last checked", "Reached out?", "Notes"]
    header(ws, 1, cols, [26, 22, 26, 30, 14, 48, 40, 13, 24, 11, 11, 12, 30])
    order = {"filed": 0, "in_crm": 1, "confirmed": 2, "confirm_seat": 3, "held": 4, "moved": 5, "dropped": 6}
    rows.sort(key=lambda r: (order.get(r.get("status"), 9), r.get("interest", ""), r.get("firm", ""), r.get("name", "")))
    for i, r in enumerate(rows, 2):
        vals = [(r.get("name", "") + "|" + r.get("firm", "")).strip(),
                ((r.get("title", "") + " ") if r.get("title") else "") + r.get("name", ""),
                r.get("firm", ""), r.get("seat", ""), r.get("interest", ""), r.get("evidence", ""),
                r.get("source_url", ""), r.get("status", ""), r.get("contact_slug", ""),
                r.get("first_seen", ""), r.get("last_checked", "")]
        for col, v in enumerate(vals, 1):
            ws.cell(row=i, column=col, value=v)
        if str(vals[6]).startswith("http"):
            ws.cell(row=i, column=7).hyperlink = vals[6]
    last = max(len(rows) + 1, 2)
    body(ws, 2, last, len(cols), wrap_cols=(4, 6), input_cols=(12, 13))
    dv_list(ws, "L2:L%d" % last, ["Yes", "No"])
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = "A1:M%d" % last
    ws["H1"].comment = Comment("filed / in_crm = in the S&T CRM, also on the Outreach Tracker. confirmed = current firm and seat "
                               "type confirmed on FINRA BrokerCheck (Series 57 = trader, 7 = sales); next weekly run files them "
                               "into the CRM. confirm_seat = the interest and "
                               "firm are sourced but the current seat isn't confirmed: check LinkedIn first. held = seat "
                               "found but it isn't S&T. Refreshed weekly by the OUTCRY common-ground run.", "OUTCRY")
    return last


def small_firms(wb, firms, ot_last):
    """The Summer 2027 small-firm universe, with live counts from the Outreach Tracker."""
    ws = wb.create_sheet("Small Firm 2027")
    cols = ["Rank", "Score", "Firm", "Tier", "Type", "Desks", "Location", "Summer 2027 status", "Eligible (May 2029 grad)",
            "Careers", "People in tracker", "Sent", "Replies", "Calls", "Stage",
            "Applied?", "Applied on", "Next step", "Notes"]
    header(ws, 1, cols, [6, 7, 26, 6, 12, 40, 22, 34, 34, 30, 9, 7, 8, 7, 16, 9, 11, 30, 40])
    BUCKET = {"a": "Prop / MM", "b": "Hedge fund", "c": "Commodities", "d": "Boutique BD", "e": "AI / ML trading"}
    OT = "'Outreach Tracker'!"
    rng = lambda col: "%s$%s$2:$%s$%d" % (OT, col, col, ot_last)  # noqa: E731
    for i, f in enumerate(firms, 2):
        k = firm_key(f["firm"]).replace('"', "")
        crit = '%s,"*%s*",%s,"Summer 2027 small firm"' % (rng("C"), k, rng("AG"))
        flat = lambda v: "; ".join(map(str, v)) if isinstance(v, (list, tuple)) else (v or "")  # noqa: E731
        vals = [i - 1, f.get("score"), f["firm"], flat(f.get("tier")),
                flat(f.get("bucket_name")) or BUCKET.get(f.get("bucket"), flat(f.get("bucket"))),
                flat(f.get("desks"))[:220], flat(f.get("loc")), flat(f.get("s27")), flat(f.get("elig")), flat(f.get("careers_url"))]
        for c, v in enumerate(vals, 1):
            ws.cell(row=i, column=c, value=v)
        if f.get("careers_url"):
            ws.cell(row=i, column=10).hyperlink = f["careers_url"]
        ws.cell(row=i, column=11, value="=COUNTIFS(%s)" % crit)
        ws.cell(row=i, column=12, value='=COUNTIFS(%s,%s,"<>")' % (crit, rng("S")))
        ws.cell(row=i, column=13, value='=COUNTIFS(%s,%s,"Yes")' % (crit, rng("T")))
        ws.cell(row=i, column=14, value='=COUNTIFS(%s,%s,"Yes")' % (crit, rng("V")))
        ws.cell(row=i, column=15, value=('=IF(N{r}>0,"Call",IF(M{r}>0,"Replied",IF(L{r}>0,"Contacted",'
                                         'IF(P{r}="Yes","Applied",IF(K{r}>0,"Person on file","No person yet")))))').format(r=i))
    last = len(firms) + 1
    body(ws, 2, last, len(cols), wrap_cols=(6, 8, 9, 18, 19), date_cols=(17,), input_cols=(16, 17, 18, 19))
    dv_list(ws, "P2:P%d" % last, ["Yes", "No", "Not open"])
    ws.conditional_formatting.add("O2:O%d" % last, FormulaRule(formula=['OR(O2="Call",O2="Replied")'], fill=PatternFill("solid", fgColor="C6EFCE")))
    ws.conditional_formatting.add("O2:O%d" % last, FormulaRule(formula=['O2="No person yet"'], fill=PatternFill("solid", fgColor="FCE4D6")))
    ws.conditional_formatting.add("H2:H%d" % last, FormulaRule(formula=['LEFT(H2,4)="LIVE"'], fill=PatternFill("solid", fgColor="C6EFCE")))
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = "A1:S%d" % last
    ws["A1"].comment = Comment("Ranked by hunter, os/career/small-firm-2027/firms.md (rebuild: rank.py). Firms of 500 or fewer employees; "
                               "Tier A under 200, B 200-500, ? unsized.", "OUTCRY")
    ws["K1"].comment = Comment("Live count from the Outreach Tracker: Firm matches the short name AND Target = Summer 2027 small firm. "
                               "Approximate: firm names vary.", "OUTCRY")
    return last


def dashboard(wb, last, cm_last):
    ws = wb.create_sheet("Dashboard", 1)
    ws.column_dimensions["A"].width = 38
    for col in "BCDEFG":
        ws.column_dimensions[col].width = 15
    ws["A1"] = "Outreach Dashboard"
    ws["A1"].font = TITLE
    ws["A2"] = "North star: live recruiting conversations per week. Target: Summer 2028 SA, JPM / JPM AM S&T; JPM peers on the list: GS, MS, BofA, Citi. Desks: cash equities, equity derivatives, delta one / program trading, rates, commodities."
    ws["A2"].font = SUB
    T = "'Outreach Tracker'!"
    rng = lambda col: "%s$%s$2:$%s$%d" % (T, col, col, last)  # noqa: E731
    kpis = [
        ("People tracked", "=COUNTA(%s)" % rng("B")),
        ("Drafted, not sent", '=COUNTIF(%s,"Drafted - not sent")' % rng("Z")),
        ("Sent (all time)", "=COUNT(%s)" % rng("S")),
        ("Sent - last 7 days", '=COUNTIFS(%s,">="&(TODAY()-7))' % rng("S")),
        ("Replies (all time)", '=COUNTIF(%s,"Yes")' % rng("T")),
        ("Reply rate", "=IFERROR(B9/B7,0)"),
        ("Calls booked (all time)", '=COUNTIF(%s,"Yes")' % rng("V")),
        ("Reply -> call conversion", "=IFERROR(B11/B9,0)"),
        ("LIVE CONVERSATIONS - last 7 days (north star)", '=COUNTIFS(%s,">="&(TODAY()-7))+COUNTIFS(%s,">="&(TODAY()-7))' % (rng("U"), rng("W"))),
        ("Follow-ups due now", '=COUNTIF(%s,"Follow-up due")' % rng("Z")),
        ("Gmail drafts ready to send", '=COUNTIF(%s,"In Gmail drafts - ready")' % rng("M")),
        ("Due now in /network (S&T CRM)", '=COUNTIF(%s,"Yes")' % rng("AH")),
    ]
    header(ws, 4, ["Metric", "Value"])
    ws.column_dimensions["A"].width = 46
    for i, (k, f) in enumerate(kpis, 5):
        ws.cell(row=i, column=1, value=k)
        ws.cell(row=i, column=2, value=f)
        if k in ("Reply rate", "Reply -> call conversion"):
            ws.cell(row=i, column=2).number_format = "0.0%"
    body(ws, 5, 4 + len(kpis), 2)
    ws.cell(row=13, column=1).font = BOLD
    ws.cell(row=13, column=2).font = Font(name=F, size=12, bold=True, color="0000AA")

    r0 = 19
    ws.cell(row=r0 - 1, column=1, value="By target (the two lanes this workbook runs)").font = BOLD
    header(ws, r0, ["Target", "Tracked", "Drafted", "Sent", "Replies", "Calls", "Reply rate"])
    for i, tgt in enumerate(TARGETS, r0 + 1):
        ws.cell(row=i, column=1, value=tgt)
        ws.cell(row=i, column=2, value='=COUNTIF(%s,A%d)' % (rng("AG"), i))
        ws.cell(row=i, column=3, value='=COUNTIFS(%s,A%d,%s,"Drafted - not sent")' % (rng("AG"), i, rng("Z")))
        ws.cell(row=i, column=4, value='=COUNTIFS(%s,A%d,%s,"<>")' % (rng("AG"), i, rng("S")))
        ws.cell(row=i, column=5, value='=COUNTIFS(%s,A%d,%s,"Yes")' % (rng("AG"), i, rng("T")))
        ws.cell(row=i, column=6, value='=COUNTIFS(%s,A%d,%s,"Yes")' % (rng("AG"), i, rng("V")))
        ws.cell(row=i, column=7, value="=IFERROR(E%d/D%d,0)" % (i, i))
        ws.cell(row=i, column=7).number_format = "0.0%"
    body(ws, r0 + 1, r0 + len(TARGETS), 7)

    rc = r0 + len(TARGETS) + 3
    ws.cell(row=rc - 1, column=1, value="By CRM: every contact, filed exactly as /network files them (CRM Map tab)").font = BOLD
    header(ws, rc, ["CRM", "Contacts", "Due now", "Open in /network"])
    CM = "'CRM Map'!"
    for i, (cid, lab) in enumerate(list(CRM_LABEL.items()) + [(None, "Unclassified")], rc + 1):
        ws.cell(row=i, column=1, value=lab)
        ws.cell(row=i, column=2, value='=COUNTIF(%s$F$2:$F$%d,A%d)' % (CM, cm_last, i))
        ws.cell(row=i, column=3, value='=COUNTIFS(%s$F$2:$F$%d,A%d,%s$L$2:$L$%d,"Yes")' % (CM, cm_last, i, CM, cm_last))
        url = NETWORK_URL % (cid or "st") + ("" if cid else "&desk=sort")
        ws.cell(row=i, column=4, value=url).hyperlink = url
    body(ws, rc + 1, rc + 5, 4)

    r1 = rc + 8
    ws.cell(row=r1 - 1, column=1, value="Benchmark (from os/career/outreach/sent-history-2026-09-30.md)").font = BOLD
    header(ws, r1, ["Historical batch", "Sent", "Bounced", "Replies", "Calls"])
    hist = [("Finance cold email, Jan-Sep 2026", 50, 10, 1, 0), ("Auctus cold email, Jun-Aug 2026", 44, 18, 3, 1)]
    for i, h in enumerate(hist, r1 + 1):
        for c, v in enumerate(h, 1):
            ws.cell(row=i, column=c, value=v)
    body(ws, r1 + 1, r1 + 2, 5)
    ws.cell(row=r1 + 3, column=1, value="Source: Kenneth's Gmail Sent folder backfill, 2026-09-30. Every call on record came from a warm path.").font = SUB


# Kenneth's desk picks (2026-10-01): cash equities, equity derivatives, delta one / program trading,
# rates, commodities. Open to learning the others. Word-bounded so "officer" or "infrastructure" don't match.
DESK_PICKS = [
    ("Eq derivatives", re.compile(r"equity deriv|\bderivatives?\b.*(trad|sales|struct)|\bvol(atility)? trad|\boptions? trad|exotics|cross[- ]asset deriv", re.I)),
    ("Delta one / PT", re.compile(r"delta[- ]one|program trad|portfolio trad|\betf\b.*(trad|market)|index arb|synthetic", re.I)),
    ("Cash equities", re.compile(r"cash equit|equity trad|equities trad|equity sales|equities sales|high[- ]touch|\bequities\b|single[- ]stock", re.I)),
    ("Rates", re.compile(r"\brates\b|treasur(y|ies) trad|\bgovt\b|government bond|\bswaps?\b trad|interest rate (trad|sales|deriv)|\brepo\b|\bstir\b|\bagency\b trad", re.I)),
    ("Commodities", re.compile(r"commodit|\bmetals?\b|\boil\b|\benergy trad|natural gas|\bpower trad|\bags?\b trad|precious", re.I)),
]


def connections(wb, graph, crm, threads, queue):
    ws = wb.create_sheet("Connections - Help Now")
    cols = ["Rank", "Priority", "Name", "Firm", "Position", "Desk fit", "Target", "Thread state",
            "Msgs", "Last msg", "Last msg from", "Connected on", "In CRM", "Can help with",
            "Recommended move", "Today's connect-ladder move", "Next action date", "Done?", "Outcome / notes", "LinkedIn"]
    header(ws, 1, cols, [6, 8, 24, 26, 36, 12, 9, 15, 6, 11, 16, 12, 8, 30, 55, 40, 12, 8, 30, 34])
    qmap = {m["name"]: m for m in queue.get("moves", [])}
    jpm = re.compile(r"j\.?\s?p\.?\s?morgan|jpmorgan|chase", re.I)
    # JPM peers: the other US bulge brackets with a full FICC + equities flow franchise.
    peer = re.compile(r"goldman|morgan stanley|bank of america|\bbofa\b|merrill|\bciti(group|bank)?\b", re.I)
    recruit = re.compile(r"recruit|campus|talent|university relations", re.I)

    def desk_of(pos):
        for label, rx in DESK_PICKS:
            if rx.search(pos or ""):
                return label
        return None

    out = []
    for g in graph:
        th = threads.get(g["name"], {})
        out.append(dict(g, last=th.get("last"), last_from=th.get("last_from", ""), src="LinkedIn"))
    seen = {name_slug(x["name"]) for x in out}
    for key, c in crm.items():
        warm = c.get("status", "cold") not in ("cold", "dropped", "") or c.get("how_met") in ("school", "mutual", "cold-converted")
        if not warm or key.lower() in seen or name_slug(c["name"]) in seen or c.get("network") not in ("s-and-t", "faculty", "college"):
            continue
        out.append({"name": c["name"], "company": c.get("firm", ""), "position": c.get("role", ""),
                    "connected": "", "url": c.get("linkedin", ""), "in_crm": True,
                    "state": "CRM warm: " + (c.get("status") if c.get("status") not in ("cold", "", None) else "met via " + c.get("how_met", "")), "msgs": 0, "markets": c.get("network") == "s-and-t",
                    "senior": c.get("tier") in ("md", "vp"), "last": None, "last_from": "", "src": "CRM"})

    def score(x):
        s = 0
        s += {"REPLIED": 100, "SENT-NO-REPLY": 40}.get(x["state"], 60 if x["state"].startswith("CRM") else 0)
        s += 30 if x["markets"] else 0
        s += 15 if x["senior"] else 0
        s += 25 if jpm.search(x["company"] or "") else (15 if peer.search(x["company"] or "") else 0)
        s += 20 if recruit.search(x["position"] or "") else 0
        s += 20 if desk_of(x["position"]) else 0
        s += 50 if x["name"] in qmap else 0
        return s

    out.sort(key=lambda x: (-score(x), x["name"]))
    for i, x in enumerate(out, 2):
        pos = x["position"] or ""
        is_rec = bool(recruit.search(pos))
        is_jpm = bool(jpm.search(x["company"] or ""))
        is_peer = not is_jpm and bool(peer.search(x["company"] or ""))
        sc = score(x)
        pri = "A" if sc >= 100 else ("B" if sc >= 45 else "C")
        if is_rec:
            helps = "Program timelines, sophomore/insight events, getting your resume read"
        elif x["senior"]:
            helps = "Referral weight; an intro to the desk head or the analyst class"
        elif x["markets"]:
            helps = "Real desk day-to-day, what the interview tests, a resume flag to HR"
        else:
            helps = "A redirect to a markets colleague at their firm"
        st = x["state"]
        days = (TODAY - x["last"]).days if x.get("last") else None
        if st == "REPLIED":
            move = ("REPORT BACK + ASK. They answered before - you have standing. Tell them one concrete thing you did since (HSF pitch, FOMC post, sector book), "
                    "then one specific question about their seat, then offer two dates for 15 min.")
            if days and days > 90:
                move += " Thread is %d days cold: open with the report-back, not the ask." % days
        elif st == "SENT-NO-REPLY":
            move = ("ONE FOLLOW-UP WITH NEW VALUE. Do not re-send the same ask. Lead with something new (a post, a pitch, a result), one question, no call ask. "
                    "If no answer in 10 business days, stop.")
        elif "strained" in st:
            move = "REPAIR FIRST. Read the CRM file before touching this one; no ask until the relationship is level again."
        elif st.startswith("CRM"):
            move = "WARM CONTACT - use the existing relationship: report back on what you've done, then ask for one introduction to a markets seat."
        elif x["markets"] or is_rec:
            move = ("FIRST MESSAGE. They accepted your connection, so this is not cold. One line on who you are (Math Finance '29, Hall Street Fund), "
                    "one specific question about their desk. No call ask in message one.")
        else:
            move = "LOW PRIORITY. Only after you've worked A/B rows: ask who on their firm's markets floor would be worth 10 minutes."
        if is_jpm:
            move += " JPM = target firm: ask specifically about the S&T SA program and which desks take sophomores to events."
        elif is_peer:
            move += " JPM peer = target firm: ask about their sophomore / early-insight program and when the S&T SA application opens."
        q = qmap.get(x["name"])
        vals = [i - 1, pri, x["name"], x["company"], pos,
                desk_of(pos) or ("Markets seat" if x["markets"] else ("Senior" if x["senior"] else "Other")),
                "JPM" if is_jpm else ("JPM peer" if is_peer else ""), st, x["msgs"], x.get("last"), x.get("last_from"),
                d(x.get("connected")), "Yes" if x["in_crm"] else "No", helps, move,
                ("%s: %s" % (q["move"], q["do"])) if q else "", None, None, None, x.get("url")]
        for c, v in enumerate(vals, 1):
            ws.cell(row=i, column=c, value=v)
    last = len(out) + 1
    body(ws, 2, last, len(cols), wrap_cols=(5, 14, 15, 16, 19), date_cols=(10, 12, 17), input_cols=(17, 18, 19))
    dv_list(ws, "R2:R%d" % last, ["Yes", "No"])
    for p, color in (("A", "C6EFCE"), ("B", "FFEB9C")):
        ws.conditional_formatting.add("B2:B%d" % last, CellIsRule(operator="equal", formula=['"%s"' % p], fill=PatternFill("solid", fgColor=color)))
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(cols)), last)
    ws["B1"].comment = Comment("A = replied before / today's connect move / JPM or JPM-peer markets seat (peers = GS, MS, BofA, Citi). B = markets seat or sent-no-reply. C = everything else. "
                               "Ranking: a reply outranks every title (it is the only evidence someone will engage).", "OUTCRY")
    return len(out)


def playbook(wb):
    ws = wb.create_sheet("Networking Playbook")
    header(ws, 1, ["Relationship state", "The move", "Message skeleton (fill the [brackets] with real facts only)", "Follow-up cadence", "Never do"],
           [24, 40, 80, 30, 40])
    rows = [
        ("Replied before (warm)", "Report back, then ask.",
         "Hi [first name] - you told me [their specific advice] back in [month]. I [did X], and [result]. One question as I go into [program/season]: [specific question about their desk]. Would 15 minutes on [day] or [day] work?",
         "Once at 7 business days, then let it rest 30 days.", "Open with the ask. Pretend you forgot what they said."),
        ("Connected, never messaged", "One sharp question, then a call ask. Every first touch ends in a call ask (ratified 10-15).",
         "Hi [first name] - thanks for connecting. I'm a Math Finance student at Seton Hall ('29) running [HSF role/sector]. I've been reading about [their product/desk]; how much of [specific desk question] is [option A] vs [option B] day to day? Would 15 minutes on [day] or [day] work to hear how you see it?",
         "One nudge at 10 business days, then stop.", "Paste the same note to 30 people. Ask for a referral in message one. A bank MD gets a path question, not a call ask (md gate)."),
        ("Messaged, no reply", "One follow-up carrying something new.",
         "Hi [first name] - following my note from [date]. Since then I [published / pitched / built X] ([link]). Still curious about [one question].",
         "One follow-up. Then stop.", "'Just bumping this.' A third message."),
        ("Cold (email)", "About them -> a fact specific to their desk/group -> short intro of you -> when to take a call (Kenneth's order, 10-10).",
         "Subject: [their topic], seen from [your angle]. Body: their work (1 line) -> a sourced fact about their desk/group (1 line) -> who you are, academic path first (1-2 lines) -> 15 minutes, [day] or [day]? Sent from kenneth.lionel@student.shu.edu.",
         "T+5 and T+10 business days, then close.", "Guessed addresses on a sendable draft. Self-first opener ('My name is...'). Sending S&T mail from the personal Gmail."),
        ("MD / founder / desk head", "Firm of 500 or fewer people: call ask allowed (md_small_firm, ratified 10-15). Bank or large firm: path question only, the gate HOLDS the call ask.",
         "Small firm: [their seat] -> [sourced fact about the firm] -> [you, 1 line] -> 15 minutes, [day] or [day]? Bank MD: [their seat] -> [fact] -> [you] -> 'Who on your desk would be the right person for a student to learn [desk] from?'",
         "One follow-up at 10 business days.", "Bypass the levels.json gate. Ask a bulge-bracket MD for a call in message one."),
        ("Call booked", "Short and high quality: a one-page call card, 6-8 questions, your story in 20 seconds or less, end early.",
         "Card: [their path in 3 lines] / [2 desk questions only they can answer] / [your 20s story] / [the one thing you want to leave with].",
         "Log it the same day: mark_reply.py (replied + booked). An unlogged call never reaches the north star.", "Run over time. Pitch yourself for 2 minutes. Ask for a referral on the call."),
        ("After a call", "Thank-you within 24h, then report back in 4-6 weeks.",
         "Thank you for [specific thing they said]. I'm going to [action]. [Optional: Would you be open to me reaching out when the [program] application opens?]",
         "Report back once per quarter.", "Ask for a referral on the thank-you note."),
        ("Recruiter / campus team", "Ask about process, not a job, then a short call.",
         "Hi [first name] - I'm a Math Finance student at Seton Hall ('29) targeting [firm] Markets / S&T. Are there [insight / early-ID] programs this [season] I should be applying to? Would 10 minutes on [day] or [day] work to walk through the Markets timeline?",
         "One follow-up at 10 business days.", "Lie about grad year. Apply regardless; mark eligible: no where it applies. Ask about IB-only programs (insights are S&T-only, 10-11)."),
    ]
    for i, r in enumerate(rows, 2):
        for c, v in enumerate(r, 1):
            ws.cell(row=i, column=c, value=v)
    body(ws, 2, len(rows) + 1, 5, wrap_cols=(1, 2, 3, 4, 5))
    n = len(rows) + 3
    ws.cell(row=n, column=1, value="What the data says").font = BOLD
    facts = [
        "Ledger as of 10-15: 5 logged sends, 3 replies, 2 calls (Sarah Hart, JPM, 10-07, off a Hall Street Fund alumni hook; Adeel Quraish, MS QIS, 10-09, he opened the thread). Before that: 0 calls from ~67 cold emails (sent-history-2026-09-30). The shared-path hook is what moved it.",
        "Mailbox (Kenneth, 10-16): all S&T networking email goes from kenneth.lionel@student.shu.edu, never the personal Gmail. Drafts only; Kenneth sends every one.",
        "LinkedIn beats cold email (connect path layer: 89 of 213 LinkedIn-opened vs 0 calls from 66 cold emails).",
        "Hobby hooks: 0/27. The hook that works is the improbable academic path (S&T personal-hook yield).",
        "Zero follow-ups were sent on the 50 Jan finance emails. A follow-up is the cheapest untested lever you have.",
    ]
    for i, f in enumerate(facts, n + 1):
        ws.cell(row=i, column=1, value="-")
        ws.cell(row=i, column=2, value=f).alignment = WRAP
        ws.merge_cells(start_row=i, start_column=2, end_row=i, end_column=5)
        ws.cell(row=i, column=2).font = BODY


def qbank(wb):
    ws = wb.create_sheet("Question Bank")
    cols = ["#", "Category", "Difficulty", "Question", "What they're testing", "A strong answer hits",
            "Red flags", "Your answer", "Technical (1-5)", "Structure (1-5)", "Market (1-5)", "Delivery (1-5)",
            "Weighted score", "Verdict", "Last attempt", "Attempts", "Re-drill?", "Grader notes"]
    header(ws, 1, cols, [5, 12, 9, 40, 30, 60, 30, 60, 10, 10, 10, 10, 10, 12, 12, 9, 10, 40])
    for i, q in enumerate(C.QUESTIONS, 2):
        cat, diff, qq, test, hit, red = q
        for c, v in enumerate([i - 1, cat, diff, qq, test, hit, red], 1):
            ws.cell(row=i, column=c, value=v)
        ws.cell(row=i, column=13, value="=IF(COUNT(I{r}:L{r})<4,\"\",I{r}*Rubric!$B$3+J{r}*Rubric!$B$4+K{r}*Rubric!$B$5+L{r}*Rubric!$B$6)".format(r=i))
        ws.cell(row=i, column=13).number_format = "0.00"
        ws.cell(row=i, column=14, value='=IF(M{r}="","",IF(M{r}>=4.5,"Hire",IF(M{r}>=3.75,"Strong",IF(M{r}>=3,"Borderline","No hire"))))'.format(r=i))
        ws.cell(row=i, column=17, value='=IF(M{r}="","Not tried",IF(M{r}<3.75,"Yes",IF(AND(ISNUMBER(O{r}),TODAY()-O{r}>21),"Refresh","No")))'.format(r=i))
    last = len(C.QUESTIONS) + 1
    body(ws, 2, last, len(cols), wrap_cols=(4, 5, 6, 7, 8, 18), date_cols=(15,), input_cols=(8, 9, 10, 11, 12, 15, 16, 18))
    v = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    ws.add_data_validation(v)
    v.add("I2:L%d" % last)
    for txt, color in (("Hire", "C6EFCE"), ("Strong", "E2EFDA"), ("Borderline", "FFEB9C"), ("No hire", "F8CBAD")):
        ws.conditional_formatting.add("N2:N%d" % last, CellIsRule(operator="equal", formula=['"%s"' % txt], fill=PatternFill("solid", fgColor=color)))
    ws.freeze_panes = "E2"
    ws.auto_filter.ref = "A1:R%d" % last
    ws["H1"].comment = Comment("Write the answer the way you'd SAY it - out loud first, then type it. "
                               "To get it graded as a trader would: paste the row into /grill (kenny) or belfort and put the scores they give you in I-L.", "OUTCRY")
    return last


def rubric(wb, qlast):
    ws = wb.create_sheet("Rubric")
    ws["A1"] = "Scoring rubric"
    ws["A1"].font = TITLE
    header(ws, 2, ["Axis", "Weight", "1 - weak", "3 - fine", "5 - desk-ready"], [22, 10, 40, 40, 50])
    for i, (ax, w, one, three, five) in enumerate(C.RUBRIC, 3):
        for c, v in enumerate([ax, w, one, three, five], 1):
            ws.cell(row=i, column=c, value=v)
        ws.cell(row=i, column=2).number_format = "0%"
    ws.cell(row=7, column=1, value="Total (must = 100%)")
    ws.cell(row=7, column=2, value="=SUM(B3:B6)")
    ws.cell(row=7, column=2).number_format = "0%"
    body(ws, 3, 7, 5, wrap_cols=(3, 4, 5), input_cols=(2,))
    ws["B3"].comment = Comment("Weights are an OUTCRY assumption (technical heaviest because a wrong answer ends the interview). Edit B3:B6; keep the total at 100%.", "OUTCRY")
    ws.cell(row=8, column=1, value="Verdict bands: >= 4.5 Hire / >= 3.75 Strong / >= 3.0 Borderline / below = No hire. Re-drill anything under 3.75, refresh after 21 days.").font = SUB

    ws.cell(row=10, column=1, value="Example scored answer (format reference)").font = BOLD
    header(ws, 11, ["Question", "Answer given", "Tech", "Struct", "Market", "Delivery", "Score", "Why"])
    ex = ["A bond has modified duration 7. Yields rise 50bp. Roughly what happens to price?",
          "Down about 3.5%, 7 times 0.5. A bit less in practice because of convexity.", 5, 5, 3, 5, None,
          "Right and complete; market axis is 3 because the question didn't need a level."]
    for c, v in enumerate(ex, 1):
        ws.cell(row=12, column=c, value=v)
    ws.cell(row=12, column=7, value="=C12*$B$3+D12*$B$4+E12*$B$5+F12*$B$6")
    ws.cell(row=12, column=7).number_format = "0.00"
    body(ws, 12, 12, 8, wrap_cols=(1, 2, 8))

    ws.cell(row=14, column=1, value="Progress by category").font = BOLD
    header(ws, 15, ["Category", "Questions", "Attempted", "Avg score", "Below 3.75"])
    cats = []
    for q in C.QUESTIONS:
        if q[0] not in cats:
            cats.append(q[0])
    QB = "'Question Bank'!"
    for i, cat in enumerate(cats, 16):
        ws.cell(row=i, column=1, value=cat)
        ws.cell(row=i, column=2, value='=COUNTIF(%s$B$2:$B$%d,A%d)' % (QB, qlast, i))
        ws.cell(row=i, column=3, value='=COUNTIFS(%s$B$2:$B$%d,A%d,%s$M$2:$M$%d,">0")' % (QB, qlast, i, QB, qlast))
        ws.cell(row=i, column=4, value='=IFERROR(AVERAGEIFS(%s$M$2:$M$%d,%s$B$2:$B$%d,A%d),"")' % (QB, qlast, QB, qlast, i))
        ws.cell(row=i, column=4).number_format = "0.00"
        ws.cell(row=i, column=5, value='=COUNTIFS(%s$B$2:$B$%d,A%d,%s$M$2:$M$%d,"<3.75")' % (QB, qlast, i, QB, qlast))
    body(ws, 16, 15 + len(cats), 5)


def qintel(wb):
    """Question Intel tab from the interview lab's ranked bank. Absent bank = a tab that says so, not a crash."""
    ws = wb.create_sheet("Question Intel")
    path = os.path.join(REPO, "os", "career", "interview-lab", "bank.json")
    if not os.path.exists(path):
        ws["A1"] = "No interview-lab bank yet. Run: py os/career/interview-lab/learn.py, then rebuild."
        return
    data = json.load(open(path, encoding="utf-8"))
    rows, meta = data["questions"], data["meta"]
    cols = ["Rank", "Question", "Desk", "Category", "Sources", "Sites", "Reported asked", "Firms named",
            "In Question Bank", "Score", "Your score (1-5)", "Re-drill?", "Notes", "Top source"]
    header(ws, 1, cols, [6, 70, 17, 13, 8, 7, 9, 26, 11, 7, 10, 9, 36, 50])
    for i, r in enumerate(rows, 2):
        vals = [r["rank"], r["q"], r["desk"], r["category"], r["sources"], r["domains"], r["reported_asked"],
                ", ".join(r["firms"]), ", ".join("#%d" % n for n in r["in_workbook_bank"]) or "missing",
                r["score"], None, None, None, (r["urls"] or [""])[0]]
        for c, v in enumerate(vals, 1):
            ws.cell(row=i, column=c, value=v)
    last = len(rows) + 1
    body(ws, 2, last, len(cols), wrap_cols=(2, 8, 13), input_cols=(11, 12, 13))
    v = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    ws.add_data_validation(v)
    v.add("K2:K%d" % last)
    dv_list(ws, "L2:L%d" % last, ["Yes", "No"])
    picks = ("cash-equities", "equity-derivatives", "delta-one", "rates", "commodities")
    for d in picks:
        ws.conditional_formatting.add("C2:C%d" % last, CellIsRule(operator="equal", formula=['"%s"' % d], fill=PatternFill("solid", fgColor="DDEBF7")))
    ws.conditional_formatting.add("I2:I%d" % last, CellIsRule(operator="equal", formula=['"missing"'], fill=PatternFill("solid", fgColor="FCE4D6")))
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(cols)), last)
    ws["A1"].comment = Comment("Ranked by independent public evidence: distinct sites, first-hand reports weighted over guides, one site capped so it "
                               "can't outvote others. %d records from %d sites. Frequency in public sources is NOT the probability you get asked. "
                               "Full report: os/career/interview-lab/evidence.md" % (meta["records"], meta["domains"]), "OUTCRY")
    ws["C1"].comment = Comment("Blue = your desk picks (cash equities, equity derivatives, delta one, rates, commodities).", "OUTCRY")
    ws["I1"].comment = Comment("Which workbook Question Bank row covers it. 'missing' (orange) = the public record asks it and your bank doesn't have it yet.", "OUTCRY")


TARGET_TIER = {
    "J.P. Morgan": "#1 target",
    "J.P. Morgan Asset Management": "#2 target",
    # JPM peers: the other US bulge brackets with a full FICC + equities flow franchise.
    "Goldman Sachs": "JPM peer",
    "Morgan Stanley": "JPM peer",
    "Bank of America": "JPM peer",
    "Citi": "JPM peer",
}


def banks(wb, conn_last, ot_last):
    ws = wb.create_sheet("Banks - Interview Intel")
    cols = ["Firm", "Target", "Type", "HQ", "Known for in markets", "Unique things to say", "Recent context (verify week-of)",
            "Interview / culture", "Your angle", "Smart question to ask them", "Avoid",
            "Your connections (LinkedIn + warm)", "Replied before", "In outreach tracker",
            "Your 'Why this firm' answer", "Score (1-5)", "Verify at"]
    header(ws, 1, cols, [26, 11, 18, 16, 38, 60, 36, 32, 34, 40, 28, 12, 10, 12, 50, 9, 36])
    CN = "'Connections - Help Now'!"
    OT = "'Outreach Tracker'!"
    for i, b in enumerate(B.BANKS, 2):
        firm, typ, hq, known, uniq, ctx, cult, angle, ask, avoid, keys, verify = b
        for c, v in enumerate([firm, TARGET_TIER.get(firm, ""), typ, hq, known, uniq, ctx, cult, angle, ask, avoid], 1):
            ws.cell(row=i, column=c, value=v)
        ws.cell(row=i, column=12, value="=" + "+".join(
            'COUNTIF(%s$D$2:$D$%d,"%s")' % (CN, conn_last, k) for k in keys))
        ws.cell(row=i, column=13, value="=" + "+".join(
            'COUNTIFS(%s$D$2:$D$%d,"%s",%s$H$2:$H$%d,"REPLIED")' % (CN, conn_last, k, CN, conn_last) for k in keys))
        ws.cell(row=i, column=14, value="=" + "+".join(
            'COUNTIF(%s$C$2:$C$%d,"%s")' % (OT, ot_last, k) for k in keys))
        ws.cell(row=i, column=17, value=verify)
    last = len(B.BANKS) + 1
    body(ws, 2, last, len(cols), wrap_cols=(1, 5, 6, 7, 8, 9, 10, 11, 15, 17), input_cols=(15, 16))
    v = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    ws.add_data_validation(v)
    v.add("P2:P%d" % last)
    for txt, color in (("#1 target", "C6EFCE"), ("#2 target", "C6EFCE"), ("JPM peer", "DDEBF7")):
        ws.conditional_formatting.add("B2:B%d" % last, CellIsRule(operator="equal", formula=['"%s"' % txt], fill=PatternFill("solid", fgColor=color)))
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = "A1:Q%d" % last
    ws["B1"].comment = Comment("Target list. #1 = JPM, #2 = JPM AM, JPM peer = the other US bulge brackets with a full FICC + equities flow franchise "
                               "(GS, MS, BofA, Citi). Filter on this column to work the target list.", "OUTCRY")
    ws["F1"].comment = Comment("Durable facts only. Anything marked (verify) is time-sensitive: check the firm's latest earnings "
                               "release and news the week of the interview. Never quote a revenue figure or ranking you haven't checked that week.", "OUTCRY")
    ws["L1"].comment = Comment("Live counts by firm-name wildcard match against the Connections and Outreach tabs. Approximate: name variants differ.", "OUTCRY")
    ws["O1"].comment = Comment("Your 60-second 'Why [firm]'. Score it on the Question Bank rubric. It should name someone you actually spoke to there.", "OUTCRY")


def kb(wb, title, cols, widths, rows):
    ws = wb.create_sheet(title)
    header(ws, 1, cols, widths)
    for i, r in enumerate(rows, 2):
        for c, v in enumerate(r, 1):
            ws.cell(row=i, column=c, value=v)
    body(ws, 2, len(rows) + 1, len(cols), wrap_cols=tuple(range(1, len(cols) + 1)))
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(cols)), len(rows) + 1)


def main():
    out = OUT
    if "--out" in sys.argv:
        out = os.path.abspath(sys.argv[sys.argv.index("--out") + 1])
    # Excel holds an exclusive lock on an open workbook; the ~$ owner file alone can be stale (one from 10-01 was).
    if out == OUT and os.path.exists(OUT):
        try:
            open(OUT, "r+b").close()
        except PermissionError:
            out = OUT.replace(".xlsx", ".NEW.xlsx")
            print("NOTE: Excel has the workbook open. Writing %s instead. Unsaved edits in Excel are NOT carried "
                  "over: save in Excel, close it, rebuild." % os.path.basename(out))
    saved, weights = harvest(OUT)

    crm = load_crm()
    assign = load_crm_assign()
    outcomes = load_outcomes()
    firms = load_small_firms()
    sf_keys = {norm_firm(firm_key(f["firm"])) for f in firms if len(firm_key(f["firm"])) >= 3}
    drafts, in_gmail = load_drafts()
    threads, graph, export, nconn = load_linkedin()
    queue = json.load(open(os.path.join(REPO, "areas", "network", "connect", "queue.json"), encoding="utf-8"))
    wb = Workbook()
    readme(wb, {"crm": len(crm), "export": export, "conns": nconn, "threads": len(threads),
                "crm_today": assign.get("today", ""), "crm_errors": assign.get("errors", [])})
    last = outreach(wb, crm, drafts, in_gmail, threads, assign, outcomes, sf_keys)
    sf_last = small_firms(wb, firms, last)
    cm_last = crm_map(wb, crm, assign, sf_keys)
    common_ground(wb)
    dashboard(wb, last, cm_last)
    ncon = connections(wb, graph, crm, threads, queue)
    playbook(wb)
    qlast = qbank(wb)
    rubric(wb, qlast)
    qintel(wb)
    banks(wb, ncon + 1, last)
    kb(wb, "KB - Seats", ["Seat", "What they do", "Skills", "Day shape", "Paid on", "Interview angle"], [24, 50, 34, 34, 30, 40], C.SEATS)
    kb(wb, "KB - Products", ["Asset class", "Product", "What it is", "How it's quoted", "Key risk / measure", "What moves it", "Desk at a bank"], [12, 28, 44, 24, 24, 40, 26], C.PRODUCTS)
    kb(wb, "KB - Trader Types", ["Type", "What they do", "Where they sit"], [26, 60, 44], C.TRADER_TYPES)
    kb(wb, "KB - Calendar", ["Release / event", "When (typical, ET)", "Why it matters", "Most sensitive"], [34, 40, 40, 30], C.CALENDAR)
    kb(wb, "KB - Formulas", ["Concept", "Formula", "Use"], [28, 50, 50], C.FORMULAS)
    kb(wb, "KB - Glossary", ["Term", "Meaning"], [30, 90], C.GLOSSARY)
    kb(wb, "KB - Firms", ["Firm / division", "What to know", "Verify at"], [36, 90, 44], C.FIRM_NOTES)
    restored, orphaned, typed_yes = restore(wb, saved, weights)
    nrec = reconcile(wb, outcomes, crm, typed_yes)
    wb.calculation.fullCalcOnLoad = True  # no cached values from openpyxl; Excel computes on open
    if os.path.exists(OUT) and out == OUT:
        bdir = os.path.join(HERE, "backups")
        os.makedirs(bdir, exist_ok=True)
        shutil.copy2(OUT, os.path.join(bdir, "ST-Recruiting-Workbook.%s.xlsx" % dt.datetime.now().strftime("%Y%m%d-%H%M%S")))
        for old in sorted(glob.glob(os.path.join(bdir, "ST-Recruiting-Workbook.*.xlsx")))[:-10]:
            os.remove(old)
    wb.save(out)
    print("wrote %s  outreach(S&T CRM)=%d small-firms=%d crm-map=%d connections=%d questions=%d"
          % (out, last - 1, sf_last - 1, cm_last - 1, ncon, len(C.QUESTIONS)))
    print("inputs carried over: %d cells, %d rows with no home (see 'Kept inputs (no row)')  reconcile: %d (RECONCILE.md)"
          % (restored, orphaned, nrec))
    if assign.get("errors"):
        print("CRM export errors: %s" % "; ".join(assign["errors"]))


if __name__ == "__main__":
    main()
