"""Assemble the 2026-11-09 SHU redraft: drafts/*.json -> gate report + Outlook load plan. Class C, offline.

    py -3 areas/network/outbox/2026-11-09-shu-redraft/assemble.py            # gate + plan
    py -3 areas/network/outbox/2026-11-09-shu-redraft/assemble.py --loaded   # mark ids already in Outlook (reads loaded.jsonl)

Writes, next to this file:
  gate.md          every draft through bin/outbound/human_voice.py (per-message tells + cross-batch sameness),
                   plus the structural checks below. A draft that fails stays OUT of the plan.
  load-plan.json   the drafts that pass, in load order (redo first), each with its Outlook compose deeplink.
  queue.json       the same set in the mailbox_cdp.py queue shape (lane s-and-t), for OUTCRY's own tooling.
NOTHING HERE SENDS. Outlook web saves a compose as a draft; Kenneth sends by hand.
"""
from __future__ import annotations

import glob
import json
import re
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / "bin" / "outbound"))
import human_voice as hv  # noqa: E402

COMPOSE = "https://outlook.cloud.microsoft/mail/deeplink/compose?"
# 2026-11-10: Kenneth's Oct 20 shape, brief (restyle.py). The v1 block sign-off lives in assemble.v1.py.
SIGNOFF = "Best,\nKenneth"
# His identity line, call ask and closer repeat by design (restyle.py rotates his own wordings); sameness
# is judged on the one line about the person.
REPEATS = r"Seton Hall|Mathematical Finance|Kenneth Lionel|get on (a|the) (call|phone)|perspective would mean|how you got there|working toward|founder"
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")
BANNED = [r"I hope this (email )?finds you", r"quick call", r"\b1[05] ?min", r"pick your brain", r"passionate",
          r"I was impressed", r"exactly the gap", r"rather say that upfront", r"reset what they think",
          r"—", r"–", r"!", r"^\s*I'm a sophomore", r"[Yy]our [A-Za-z&.' ]{0,30}bio (says|notes|lists|traces)",
          r"According to your", r"I came across", r"I noticed"]
KIND_ORDER = {"redo": 0, "redo-followup": 1, "new": 2}


def strip_signoff(body: str) -> str:
    """The sign-off is identical by design, like the compliance footer human_voice strips; it is not boilerplate."""
    b = body.rstrip()
    return b[: -len(SIGNOFF)].rstrip() if b.endswith(SIGNOFF) else b


def words(body: str) -> int:
    core = strip_signoff(body)
    return len(re.findall(r"[A-Za-z0-9']+", core))


def structural(d: dict) -> list[str]:
    out = []
    body = d.get("body", "")
    if not body.rstrip().endswith(SIGNOFF):
        out.append("sign-off is not the exact block")
    # the opener = the first paragraph after the greeting; "^" patterns apply to it alone
    paras = [x for x in re.split(r"\n\s*\n", body) if x.strip()]
    opener = paras[1] if len(paras) > 1 else ""
    for pat in BANNED:
        if pat.startswith("^"):
            hit = re.search(pat, opener)
        else:
            hit = re.search(pat, strip_signoff(body), re.M)
        if hit:
            out.append("banned pattern: %s" % pat)
    n = words(body)
    lo, hi = (12, 80) if d.get("kind") == "redo-followup" else (35, 90)
    if not lo <= n <= hi:
        out.append("body is %d words (want %d-%d)" % (n, lo, hi))
    if d.get("email_status") == "verified":
        if not EMAIL.match(d.get("to", "")):
            out.append("verified but `to` is not an address")
        if not d.get("email_evidence_url") and d.get("kind") == "new":
            out.append("verified address with no evidence url")
    else:
        if d.get("to"):
            out.append("unverified address placed in `to`")
    if not d.get("evidence") or not d.get("evidence_url"):
        out.append("no quoted evidence / url")
    if not d.get("subject"):
        out.append("no subject")
    if d.get("kind") == "redo-followup" and not d.get("subject", "").startswith("RE:"):
        out.append("follow-up subject must keep RE:")
    if d.get("stale_seat"):
        out.append("stale seat: current seat not confirmed first-party; held out of Outlook until it is")
    return out


def main() -> int:
    drafts = []
    for p in sorted(glob.glob(str(HERE / "drafts" / "*.json"))):
        try:
            drafts.append(json.loads(Path(p).read_text(encoding="utf-8-sig")))
        except Exception as e:  # noqa: BLE001
            print("BAD JSON", p, e)
    live = [d for d in drafts if not d.get("skip")]
    skipped = [d for d in drafts if d.get("skip")]
    # Sameness, scoped (JARVIS 2026-11-09): Kenneth's own identity line and his ratified Mon/Wed/Fri call ask
    # repeat by design, the way any student reuses his own intro. What reads as a template is a reused hook or
    # question, or two people at ONE firm getting the same note. So: (1) the hook + question (everything except
    # the identity and ask sentences) must be unique across the whole set; (2) drafts to the same firm must be
    # unique in full. Per-message tells (check_voice) apply unchanged.
    def core(body: str) -> str:
        keep = []
        for s in re.split(r"(?<=[.?])\s+", strip_signoff(body)):
            if re.search(REPEATS, s):
                continue
            keep.append(s)
        return " ".join(keep)

    shares = hv.batch_boilerplate([core(d.get("body", "")) for d in live])
    firm_of = lambda d: re.sub(r"[^a-z]", "", (d.get("firm") or "").lower().split(",")[0])[:14]
    firm_share = {}
    by_firm: dict[str, list[int]] = {}
    for i, d in enumerate(live):
        by_firm.setdefault(firm_of(d), []).append(i)
    for idxs in by_firm.values():
        if len(idxs) > 1:
            # 2026-11-10: core only. restyle.py already gives each person at one firm a different identity /
            # ask / closer wording, so what must differ between colleagues is the line about them.
            fs = hv.batch_boilerplate([core(live[i].get("body", "")) for i in idxs])
            for i, s in zip(idxs, fs):
                firm_share[i] = s
    loaded = set()
    lp = HERE / "loaded.jsonl"
    if lp.exists():
        for line in lp.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
                if row.get("saved"):
                    loaded.add(row["id"])
            except Exception:  # noqa: BLE001
                pass
    rows, plan = [], []
    for i, (d, sh) in enumerate(zip(live, shares)):
        voice = hv.check_voice(d.get("subject", ""), d.get("body", ""))
        if d.get("kind") == "redo-followup":
            # a follow-up keeps the sent thread's exact "RE:" subject so it threads; the subject rules don't apply
            voice = [v for v in voice if not v.lower().startswith(("subject", "colon in subject"))]
        probs = structural(d) + voice
        if sh > hv.MAX_BATCH_SHARE:
            probs.append("hook/question %.0f%% shared with other drafts (max %.0f%%)" % (sh * 100, hv.MAX_BATCH_SHARE * 100))
        if firm_share.get(i, 0) > hv.MAX_BATCH_SHARE:
            probs.append("%.0f%% shared with another draft to the same firm" % (firm_share[i] * 100))
        rows.append((d, probs))
        if not probs:
            q = {"to": d.get("to", ""), "subject": d["subject"], "body": d["body"]}
            plan.append({"id": d["id"], "name": d.get("name", ""), "kind": d.get("kind", "new"), "to": d.get("to", ""),
                         "email_status": d.get("email_status", ""), "subject": d["subject"], "body": d["body"],
                         "existing_subject": d.get("existing_subject"), "same_firm_in_scope": d.get("same_firm_in_scope", 1),
                         "loaded": d["id"] in loaded,
                         "url": COMPOSE + urllib.parse.urlencode(q, quote_via=urllib.parse.quote)})
    plan.sort(key=lambda x: (KIND_ORDER.get(x["kind"], 3), x["email_status"] != "verified", x["id"]))
    (HERE / "load-plan.json").write_text(json.dumps({"built": "2026-11-09", "count": len(plan), "drafts": plan}, indent=1, ensure_ascii=False), encoding="utf-8")
    queue = {"generated": "2026-11-09", "lane": "s-and-t", "mailbox": "outlook", "signature": "",
             "emails": [{"id": x["id"], "name": x["name"], "to": x["to"], "subject": x["subject"], "body": x["body"],
                         "lane": "s-and-t", "email_status": x["email_status"], "source": "2026-11-09-shu-redraft"} for x in plan]}
    (HERE / "queue.json").write_text(json.dumps(queue, indent=1, ensure_ascii=False), encoding="utf-8")
    fails = [(d, p) for d, p in rows if p]
    md = ["# Gate report, 2026-11-09 SHU redraft", "",
          "%d draft files, %d skipped by research, %d pass every gate, %d held for a fix." % (len(drafts), len(skipped), len(plan), len(fails)), ""]
    if fails:
        md += ["## Held (fix, then re-run assemble.py)", "", "| id | problems |", "|---|---|"]
        md += ["| %s | %s |" % (d["id"], "; ".join(p).replace("|", "/")) for d, p in fails]
        md.append("")
    if skipped:
        md += ["## Skipped by research", "", "| id | reason |", "|---|---|"]
        md += ["| %s | %s |" % (d["id"], (d.get("skip_reason") or "").replace("|", "/")) for d in skipped]
    (HERE / "gate.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    ver = sum(1 for x in plan if x["email_status"] == "verified")
    print("drafts %d | skipped %d | pass %d (verified %d, no-address %d) | held %d | already loaded %d"
          % (len(drafts), len(skipped), len(plan), ver, len(plan) - ver, len(fails), sum(1 for x in plan if x["loaded"])))
    for d, p in fails[:15]:
        print("HELD", d["id"], "->", "; ".join(p)[:160])
    return 0


if __name__ == "__main__":
    sys.exit(main())
