# Auctus sender change: what's on kenneth.lionel73@ and what moves

From TORQUE, 2026-10-02, working OUTCRY's handoff `os/career/proposals/2026-10-01-torque-auctus-sender-handoff.md`.
Nothing was sent, moved, deleted or opened in any mailbox. This is built from local records only.

## 1. Has anything ever sent? No.

`bin/outbound/audit.jsonl` holds 7 rows, every one `live: false`. Each is a DENY or REFUSE: 08-23 selftests, then
`physical_address is unset` on 08-23, 09-06 and 09-28. `gate.config.json` still has `"physical_address": null`, and the
gate fails closed on it. So zero Auctus email has ever left any account, and none can until Kenneth fills that field.

## 2. Auctus drafts on kenneth.lionel73@ (from receipts, last confirmed 2026-07-21)

The only Auctus batch ever written into that Gmail was **28 cold first-touches on 2026-07-17**. They were rewritten
in place on 07-21 (`write_all.log`: 28/28 ok). Subjects, newest first:

leasing calls vs sales calls · buyer-rep at kearny · the after-hours leasing gap · the calls after you hang up ·
after-hours leasing calls · 6 los, 6 manual intakes · fincen load on an investor book · the modernization window ·
$970m funded, manual intake · buyer-rep at an essex independent · fare act on staten island ·
westchester expansion + fare act · passaic rent-control takes effect · the clearance + orders desk ·
saw you're recruiting searchers · intake volume on a 51-lo branch · the lever after the front door ·
east orange rent-roll filing · buyer-rep across the hoboken team · 6,000 closings, one compliance trail ·
wny rent-leveling + buyer-rep · hoboken registration window · owner-operator + buyer-rep on every deal ·
buyer-rep at mega-team volume · single-owner in the jc audit zone · jc audit zone + buyer-rep ·
the compliance seat at park views · the 1003 intake across your LOs

Full thread ids: `~/browser-use-agent/drafts_rewrites.json`. Every Auctus draft since then (cruise batches 07-10 through
10-01, 397+ in total) lives as files in `areas/auctus/cruise/` and never reached Gmail.

**Recommendation: don't move these 28. Discard them.** They are 11 weeks stale, and they were written before the
09-28 voice rules. `human_voice.py` denied all 65 pre-09-28 drafts it was run on, so moving these to the new account
would just park 28 more messages the gate refuses. Re-draft from the current cohort on the new sender.

**Not Auctus, leave them alone:** the same mailbox has S&T networking drafts from 09-29 and 10-01
(`areas/network/` receipts, about 229 rows). Those are career's (OUTCRY). If Kenneth bulk-moves "drafts", he has to
filter by recipient. These are not Auctus mail.

**Not verified live.** I did not open the mailbox. That profile (`profiles/kenneth-lionel73`) IS the send capability
(Ultron R-1), and launching it with a debug port is the exposure the 09-28 audit flagged. A live Drafts-folder read
is one command once Kenneth says go. Drafts he deleted or sent by hand since July won't show up here.

## 3. Repointing the sender: every place it's hard-wired

The work is mostly inside TORQUE's walls (`bin/outbound/`). Waiting on the new address.

| Where | What | Owner |
|---|---|---|
| `bin/outbound/gate.config.json` | `sender_identity` + its help text (says consumer gmail, no DNS) | TORQUE |
| `bin/outbound/send_cdp.py:78` | `PROFILE_DIR = ...\profiles\kenneth-lionel73` (hard-coded) + docstring lines 3, 6 | TORQUE |
| `bin/outbound/test_send_cdp.py`, `test_build_outbox.py` | fixtures pin the old address | TORQUE |
| `~/browser-use-agent/profiles.json` + a new `profiles/<new>` login | the new Chrome profile Kenneth logs into once. Also remove kenneth-lionel73 from `access.auctus` (Ultron R-1) | Kenneth (outside repo) |
| `send_cdp.py` change | touches the send transport, so Ultron re-audits before a live run | ANVIL / ultron |

The account check (`who != sender_identity`) in send_cdp and auctus_autosend means a mismatched profile refuses the
whole batch. The repoint can't silently send from the wrong account. It fails closed.

## 4. Before anything sends from the new identity

1. **New address**: Kenneth to provide it.
2. **`physical_address`**: Kenneth to set it. A PO box or registered agent is fine. Still the hard block.
3. **Deliverability check (cruise owns it):** if the new address is on a custom domain (e.g. auctussystemsops.com), check SPF/DKIM/DMARC
   records, check blacklists, and warm it up (start well under the 25/day cap). New domains get bulk-foldered. If it's
   another consumer gmail.com, there's no DNS work, but a new account sending cold on day 1 is a suspension risk, so ramp it.
4. **Ultron re-audit** of the send_cdp profile change.
5. **Supervised first send** to Kenneth's own address. Still open from 09-28.
6. **Kill check** stays 2026-10-26 (`decisions/2026-09-28-auctus-email-auto-send.md`). With 0 sends, it's measuring nothing.
   A kernel item: flag to Kenneth, not something TORQUE edits.
