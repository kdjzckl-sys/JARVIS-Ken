"""Warm-250 tracker: one row per stage=contacted deal, tiered from evidence only.

Class C, deterministic, no model. Reads deals.json, log.csv, the call tape and the
two live cruise outboxes. Writes tracker.csv + call-block.md + summary.md next to
this file. Never edits deals.json or log.csv.

Tiers (evidence, never inference):
  A  a two-way exchange is on record: a conversation, a meeting, a named DM asked
     for an email/info, or a DM said "call back" after actually speaking.
  B  a gatekeeper gave a name/time, or a callback was promised, or a verified
     direct phone is on file.
  C  touched, no signal.
  X  said no / hung up / bad number / lost reason in notes. Do not contact.
Run: python areas/auctus/lambo/warm-250/build_tracker.py
"""
from __future__ import annotations
import csv, json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
DEALS = ROOT / "areas/auctus/lambo/deals.json"
LOG = ROOT / "areas/auctus/lambo/log.csv"
TAPE = ROOT / "areas/sales-trainer/ground-truth/calls.jsonl"
OUTBOXES = [ROOT / "areas/auctus/cruise/2026-10-20-w43-followup/outbox.json",
            ROOT / "areas/auctus/cruise/2026-10-20-w43-fresh/outbox.json"]
TRISTATE = {"201", "551", "973", "862", "908", "732", "848", "609", "640", "856",
            "212", "646", "332", "917", "718", "347", "929", "516", "631", "914",
            "845", "203", "475", "860", "959",
            # upstate NY is NY (pivot 2026-10-16: Tri-State = the three states, not just the metro)
            "518", "838", "315", "680", "585", "607", "716", "934"}
# Calendly 'strategy-call' open slots, read 2026-10-22 from the public booking API:
# Fri 10-23 has 8:00-10:00, 12:00, 12:30, 17:30-18:30 (NO 2pm); Sat 10-24 10:30-16:30.
# A same-day Friday slot sits behind the minimum-notice window, so Friday calls offer Saturday.
SLOTS = "Saturday at 11 or Saturday at 1"


def scrub(t: str) -> str:
    """deals.json subtitles carry double-encoded separators (A-circumflex + middle dot) and U+FFFD."""
    t = (t or "").replace("Â", "").replace("�", "")
    return re.sub(r"\s+", " ", t).strip(" ·")

A_PAT = re.compile(r"(spoke (to|with) (?!the gatekeeper|gk)|conversation|meeting with|meeting held|"
                   r"warm convo|send (me )?(an )?(email|info)|email me|uses chatgpt|interested in)", re.I)
X_PAT = re.compile(r"(not interested|do not call|remove me|hung up|not in service|wrong number|"
                   r"close-lost|unsubscribe)", re.I)
B_PAT = re.compile(r"(gatekeeper|\bgk\b|call back|callback|in the office|will pass|left (my )?(phone )?number)", re.I)


GK_NEAR = re.compile(r"(\bgk\b|gatekeeper|receptionist|front desk|assistant)", re.I)


def clean_a(text: str):
    """First A-signal match with no gatekeeper marker within the surrounding 80 chars.
    'Spoke to Don gk' is a gatekeeper exchange, not a DM conversation."""
    for m in A_PAT.finditer(text):
        window = text[max(0, m.start() - 80): m.end() + 80]
        if not GK_NEAR.search(window):
            return m
    return None


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def parse(v):
    if isinstance(v, dict):
        return v
    try:
        import ast
        return ast.literal_eval(v) if v else {}
    except Exception:
        return {}


def main() -> None:
    d = json.loads(DEALS.read_text(encoding="utf-8"))
    deals = d["deals"] if isinstance(d, dict) and "deals" in d else d
    contacted = [x for x in deals if x.get("stage") == "contacted"]

    log = list(csv.DictReader(LOG.open(encoding="utf-8")))
    by_co = defaultdict(list)
    for r in log:
        by_co[norm(r.get("company"))].append(r)

    tape = defaultdict(list)
    for line in TAPE.read_text(encoding="utf-8").splitlines():
        if line.strip():
            t = json.loads(line)
            tape[norm(t["company"])].append(t)

    queued = {}
    for ob in OUTBOXES:
        if ob.exists():
            o = json.loads(ob.read_text(encoding="utf-8"))
            for m in o.get("messages", []):
                queued[m.get("lead_slug")] = ob.parent.name

    rows = []
    for x in contacted:
        key = norm(x["title"])
        ch = parse(x.get("channels"))
        events = by_co.get(key, [])
        calls = tape.get(key, [])
        text = " ".join([x.get("notes") or ""] + [e.get("notes") or "" for e in events if e.get("event") == "note"]
                        + [c.get("evidence") or "" for c in calls])
        disp = [c["disposition"] for c in calls]
        phone_verified = any(e.get("event") == "phone-verified" for e in events)
        touches = [e for e in events if e.get("event") in ("email-sent", "stage-change", "call")] + calls
        dates = sorted({(e.get("date") or "")[:10] for e in touches if e.get("date")})
        last_ch = ""
        if any(e.get("event") == "email-sent" for e in events):
            last_ch = "email"
        if calls:
            last_ch = "phone" if not last_ch or calls[-1]["date"] >= max(
                (e["date"] for e in events if e.get("event") == "email-sent"), default="") else last_ch

        signal = ""
        if X_PAT.search(text) or "not-interested" in disp or "bad-number" in disp:
            tier = "X"
            m = X_PAT.search(text)
            signal = text[max(0, m.start() - 60): m.end() + 60] if m else ",".join(disp)
        elif "conversation" in disp or clean_a(text):
            tier = "A"
            m = clean_a(text)
            signal = text[max(0, m.start() - 60): m.end() + 100] if m else "tape: conversation"
        elif "callback" in disp or B_PAT.search(text) or phone_verified:
            tier = "B"
            m = B_PAT.search(text)
            signal = text[max(0, m.start() - 40): m.end() + 80] if m else ("phone-verified" if phone_verified else "")
        else:
            tier = "C"

        phone = str(ch.get("phone") or "")
        area = re.sub(r"\D", "", phone)[:3] if phone else ""
        email = str(ch.get("email") or "")
        dm = scrub((x.get("subtitle") or "").split("·")[0])
        if tier == "X":
            nxt = "do not contact"
        elif tier == "A":
            nxt = "call Thu/Fri: reference the prior exchange, offer 2 slots"
        elif phone and area in TRISTATE:
            nxt = "call Thu/Fri: owner-direct opener, offer 2 slots"
        elif x["slug" if "slug" in x else "id"] in queued:
            nxt = f"email follow-up queued ({queued[x['id']]})"
        else:
            nxt = "LinkedIn or email touch 2"
        rows.append({
            "slug": x["id"], "company": x["title"], "dm": dm, "phone": phone,
            "phone_verified": "yes" if phone_verified else "",
            "tristate": "yes" if area in TRISTATE else "",
            "email_on_file": email if "@" in email and not re.match(r"(first|firstname|flast|first\.last)", email, re.I) else "",
            "email_queued": queued.get(x["id"], ""),
            "linkedin": ch.get("linkedin") or "",
            "first_touch": dates[0] if dates else (x.get("created") or ""),
            "last_touch": dates[-1] if dates else (x.get("updated") or ""),
            "last_channel": last_ch, "touches": len(touches),
            "tape": ",".join(disp), "signal": scrub(signal)[:240],
            "tier": tier, "next_action": nxt,
        })

    order = {"A": 0, "B": 1, "C": 2, "X": 3}
    rows.sort(key=lambda r: (order[r["tier"]], r["phone_verified"] != "yes", r["tristate"] != "yes", r["company"]))
    with (HERE / "tracker.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    tiers = Counter(r["tier"] for r in rows)
    # A-tier is called on any number (a prior two-way exchange outranks the area-code rule);
    # B/C stay Tri-State only.
    callable_ = [r for r in rows if r["tier"] in ("A", "B", "C") and r["phone"]
                 and (r["tier"] == "A" or r["tristate"] == "yes")]
    block = [r for r in callable_ if r["tier"] == "A"] + [r for r in callable_ if r["tier"] == "B"] \
        + [r for r in callable_ if r["tier"] == "C" and r["phone_verified"] == "yes"]
    block = block[:120]

    L = ["# Fri 10-23 / Sat 10-24 call block (built by build_tracker.py)", "",
         "Fri morning order + per-lead notes for the A rows: 2026-10-23-fri-am.md (same folder).", "",
         "Order: A (prior two-way exchange) first, then B (GK name/time, callback, verified phone), "
         "then C with a verified phone. B/C Tri-State numbers only; A on any number. Window: 9:30-11:30 "
         "and 1:30-4:00 ET; owners pick up best before 10 and after 3. Log every dial in log.csv the same day.", "",
         f"**Every call ends on two named slots:** \"Would {SLOTS} work for 20 minutes?\" "
         "Never \"let me know what works.\" Calendly has no Friday 2pm, and a same-day Friday slot can't be "
         "self-booked through the link. If they insist on Friday, offer 12:30 or 5:30 and book it by hand.", "",
         "**Qualify on the call (0-6, bin/auctus/qualify.py):** (1) what the business is and who runs it, "
         "(2) headcount, roughly, (3) one workflow that repeats every week and how often. Under 3 = polite no.", "",
         "**A-tier opener:** \"Hi [name], it's Kenneth Lionel from Auctus. We spoke back in [month], and you said "
         "[their words]. I'm doing free 20-minute calls this weekend where I look at one workflow and tell "
         f"you honestly whether it's worth automating. {SLOTS}?\"", "",
         "**B/C opener (owner direct):** \"Hi [name], Kenneth Lionel, Auctus. Quick one, I build AI systems for "
         "[brokerages / agencies / shops] your size. Is there one thing your team does by hand every week that you'd "
         "kill if you could?\" Let them answer, then: \"That's exactly what the free 20 minutes is for. "
         f"{SLOTS}?\"", "",
         "**Gatekeeper:** don't leave your number (0 of 29 GK calls passed and 17 of 29 left a number). "
         "Ask: \"When's [name] usually in? I'll call back then.\" Log the time.", "",
         "| # | tier | company | DM | phone | last touch | signal / tape |", "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(block, 1):
        sig = (r["signal"] or r["tape"]).replace("|", "/")[:140]
        L.append(f"| {i} | {r['tier']} | {r['company'][:40]} | {r['dm'][:28]} | {r['phone']} | {r['last_touch']} | {sig} |")
    (HERE / "call-block.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    S = ["# Warm-250 summary", "",
         f"Contacted deals: {len(rows)}. Tiers: A {tiers['A']} / B {tiers['B']} / C {tiers['C']} / X {tiers['X']}.", "",
         f"- With any phone: {sum(1 for r in rows if r['phone'])}; Tri-State phone: {sum(1 for r in rows if r['tristate'])}; "
         f"phone-verified event on file: {sum(1 for r in rows if r['phone_verified'])}",
         f"- Real email on file: {sum(1 for r in rows if r['email_on_file'])}; already in a w43 outbox: {sum(1 for r in rows if r['email_queued'])}",
         f"- LinkedIn URL on file: {sum(1 for r in rows if r['linkedin'])}",
         f"- Call block rows: {len(block)}", "",
         "A-tier (verbatim evidence):"]
    for r in rows:
        if r["tier"] == "A":
            S.append(f"- {r['company']} ({r['dm']}): {r['signal'][:200]}")
    (HERE / "summary.md").write_text("\n".join(S) + "\n", encoding="utf-8")
    print("\n".join(S))


if __name__ == "__main__":
    main()
