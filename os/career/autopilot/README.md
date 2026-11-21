# career autopilot (OUTCRY)

A daily job-search loop built on what already runs: hunter's verified role files, extro's CRM, the
S&T Gmail auto-send transport, the apply board and belfort's spaced-rep deck. It started from the
@anuragtech.ai post "7 prompts turn Claude into a career strategist" (saved 2026-11-09): a 30-day
blueprint, an ATS resume, cold outreach to hiring managers and STAR practice. Kenneth asked for it
"fully autonomous no guard rails" on 2026-11-18, relayed to this build by a workflow script.

**Status: built, dry-run verified, NOT armed.** Nothing has been sent or submitted.

## The post's seven prompts, mapped (OUTCRY, 2026-11-20)

| # | Prompt in the post | Where it lives | State |
|---|---|---|---|
| 1 | 30-day hiring blueprint (resume, LinkedIn authority plan, how to reach hiring managers) | step 1 `PLAN-30.md`, incl. the "LinkedIn authority" section | built |
| 2 | Resume rewrite for ATS and humans | step 3: routed variant + `ats_check.py`; per-posting rebuilds by `bin/resume/fit_one.py` / `ats_plain.py` | built; a daily per-posting rebuild is not automated (Word COM needs ~1.1 GB free) |
| 3 | LinkedIn headline, 3 variations | `os/career/linkedin/headline-variants.md`, listed in the plan | drafted; Kenneth sets it (LinkedIn is never automated) |
| 4 | Cold message to a hiring manager, under 100 words, clear ask | steps 4-5: extro writes from the contact's own facts; st-autosend sends | built; sends 0 until armed AND a verified door exists |
| 5 | STAR story from an achievement | step 7: belfort's `st-interview` deck, answer keys quote his bullets | built |
| 6 | Salary negotiation: counter email + talking points | `negotiation_card` / `offer_lines`: a card per role file at `status: offer` (add `offer_amount:`, `offer_deadline:`, `offer_contact:`) in `offers/` | built 11-20, inert until an offer exists; the reply is Kenneth's send |
| 7 | 30-day master map with an honest day-30 outcome | `PLAN-30.md` "Honest day-30 outcome", computed from `outcomes.jsonl` | built |

The negotiation card asks for the top of the posted band and never above it (Kenneth, 11-02). It names no figure when no band is on file, cites leverage only from role files at interview or offer, and holds any draft that fails `honesty_problems`.

## What a run does

| Step | What | Source / sink |
|---|---|---|
| 1 plan | `PLAN-30.md`: day N of 30, the S&T target, this week's phase, today's numbers, deadlines inside 14 days, an honest day-30 outcome computed from `outcomes.jsonl`, one log line per day | ledgers -> `os/career/autopilot/PLAN-30.md` |
| 2 pull | role files with `status: open`, a first-party `source_urls`, the track + seat gates, score >= 70, not applied, not past close (`queue_query.why_excluded`, the board's one scope rule); closing soonest first, 10 a day | `areas/career/roles/` |
| 3 packet | the routed resume PDF (`cv_variant`, set by `cv_route.py`), the ATS hard gate (`bin/resume/ats_check.py`) against the posting text when it is on disk, the reviewed cover letter from the packet (checklist notes stripped), posting terms on his record but not on the page (a tailoring hint; nothing is added). No packet -> a hunter packet-mode brief | `Downloads/resume-2026-08/`, `areas/career/postings/` |
| 4 door | a verified-email, never-touched, unblocked contact at the firm (aliases for corporate families, one door per firm, no MD at a large firm, nobody already in any outbox pack). None -> an extro door brief; LinkedIn-only doors are listed for Kenneth to send by hand | `areas/network/contacts/` |
| 5 outreach | extro writes each first touch from the contact file's fact sections (Oct-20 shape: `Hi <First>,` / the computed identity line / one paragraph about them / a M-W-F call ask / `Best,`) into `extro-drafts.json`. The autopilot gates it (honesty, greeting name, no CRM-note text, firm cooldown, SHU Sent) and queues it; the transport re-checks every rule at send time. Carried items are re-checked every run. Not named `drafts.json`: send_day.py reads those as follow-ups | `areas/network/outbox/career-autopilot/autopilot-queue.json` |
| 6 apply | auto-submit only where no account and no CAPTCHA stand in the way; everything else goes to the one-click queue with the packet inline | `queue/APPLY-QUEUE.md`; `.eml` drafts in `%LOCALAPPDATA%\jarvis\career-autopilot\eml\` (they embed both PDFs, so they stay out of the auto-pushed repo) |
| 7 star | 3 real reported behavioral questions per role from `interview-lab/bank.json`, matched to the posting's competencies, plus "Why <firm> specifically?"; the answer key quotes his own resume bullets verbatim and the workbook's "strong answer hits" | belfort's deck, track `st-interview`, under deckStore's lock protocol |

Live runs also dispatch hunter (2 packets a day) and extro (4 firms a day) through
`bin/agents/spawn.py` (RAM-guarded, refuses rather than crash the box) and keep a ledger in
`%LOCALAPPDATA%\jarvis\career-autopilot\ledger.jsonl` (outside the auto-pushed repo): one row per
processed posting, queued email, confirmed send (read back from the contact file the transport
stamps), submitted application and added card. Nobody is emailed twice: the door check reads the
contact file's `first_touch`, `outcomes.jsonl`, this ledger and every outbox pack, and the transport
checks its own ledger and Gmail Sent again at the click.

## Commands

```
py -3 -I os/career/autopilot/autopilot.py run --dry-run                 # everything except sends/submits/dispatch
py -3 -I os/career/autopilot/autopilot.py run --dry-run --max-postings 24 --label fullboard
py -3 -I os/career/autopilot/autopilot.py run --dry-run --only <role-slug>
py -3 -I os/career/autopilot/test_autopilot.py                          # the honesty, firm, gate and ledger tests
powershell -NoProfile -ExecutionPolicy Bypass -File os\career\autopilot\run-autopilot.ps1 -DryRun
```

A dry run writes only to `runs/<date>-dryrun/` (REPORT.md, outbound.json, APPLY-QUEUE.md,
deck-additions.jsonl, PLAN-30.preview.md, the hunter/extro briefs), its own `.eml` previews under
`%LOCALAPPDATA%\jarvis\career-autopilot\dryrun\<date>\eml\`, and, when there is email to
judge, a held copy of the pack at `areas/network/outbox/held/career-autopilot-dryrun/drafts.json`
for the transport's `run.py check` (send_day and the hook-reuse check never read `held/`). No ledger
row, deck card, CRM edit, send, submit or spawn.

## Arming (in order; none of it done)

**UPDATE 2026-11-21 ~00:10:** regate 7 = SHIP on 59f29c63. MANIFEST.json was WRITTEN at 59f29c63 (OUTCRY ran it on Kenneth's "do it for me because i cant do it" / "try now"; the permission system allowed it). `status` under the send venv reads `audit pin : OK, pinned by 2026-11-20-st-autosend-regate7.md` and `code : OK (gates, module origins, send venv)`, with ledger 0 rows. Run `status` with `C:\Users\lionelke\browser-use-agent\.venv\Scripts\python.exe -I`: under py 3.14 it reports 5 false "outside the pin" problems. The unattended transport task is still BLOCKED on RG7-P1-1 and RG7-P1-2; Ultron says to gate it on Track B (the sender principal, os/forge/sender-principal/), not regate 8. One supervised run is allowed after regate 7's pre-run checks. The text below is the 11-20 state, kept for history.

State on 2026-11-20: MANIFEST.json still reads 8c58eb43. Ultron's regate 5 (`os/forge/audits/2026-11-20-st-autosend-regate5.md`)
is SHIP on 4b316163 and binds once Kenneth runs `py -3 -I os/forge/st-autosend/run.py manifest` (it must print 4b3161639f04...)
and then `... manifest --write`. RG5-P1-1 (guard bypass by copy, `git archive` or `-C`; `bin/agents/_runner.ps1` launching extro,
hunter and pirate with skip-permissions and no guard) blocks registering the unattended transport task. The fix brief is
`inbox/routed/2026-11-20-st-autosend-rg5-guard-fixes.md`, then regate 6. That ANVIL batch edits pinned files, so it voids
4b316163: write the manifest (and run any supervised send) first, or skip the supervised send.

1. **The autopilot task:** `powershell -NoProfile -ExecutionPolicy Bypass -File os\career\autopilot\install-autopilot-cron.ps1`
   registers `OUTCRY-Career-Autopilot`, daily 10:40 ET. It sends nothing by itself.
2. **The sends** are the transport's own go-live. The current list is in Ultron's
   `os/forge/audits/2026-11-18-st-autosend-regate4.md` (SHIP-WITH-FIXES, no pin): an ANVIL batch in the
   transport, guard wiring for spawn.py, Kenneth's settings denies, a delta re-pin, one supervised run, then
   the task. The task's action must name the queue explicitly and use `-I`:
   `cmd.exe /d /c set "ST_AUTOSEND_ALLOW=1" && "C:\Users\lionelke\browser-use-agent\.venv\Scripts\python.exe" -I os\forge\st-autosend\run.py send-next --live --queue areas/network/outbox/career-autopilot/autopilot-queue.json`
   Without `--queue` it defaults to send_day's `send-day/<date>.json`, which run-autopilot.ps1 regenerates
   daily, so the same people would get mail from two mailboxes. Without `-I`, run.py refuses `--live`. No
   permission allow-rule is needed (the task runs python, not Claude). Weekdays every 10 min 09:00-16:00 ET.

## What it cannot automate, and why

- **Portal applications (23 of 24 today).** Greenhouse and Ashby guard submit with reCAPTCHA, Lever
  with hCaptcha (platform rules, not probed per posting); Workday, Oracle, iCIMS, Paycor, Taleo,
  SuccessFactors and Oleeo need a candidate account; LinkedIn is never automated (account risk,
  CLAUDE.md §6); custom portals have no adapter, so their CAPTCHA/account status is unknown. They go
  to `queue/APPLY-QUEUE.md` with the packet inline and the reason on each item.
- **Email applications (1 today, Brownstone).** No audited send path carries attachments: st-autosend
  composes plain first touches only and `bin/network/mailbox_cdp.py` is draft-only by assertion. The
  autopilot builds a ready `.eml` (`X-Unsent: 1`, so Outlook opens it as a compose window with both
  PDFs attached); Kenneth presses Send. Setting `apply.email_transport` needs a transport ANVIL builds
  and Ultron audits.
- **Google Forms.** Implemented (public read, exact-label answers from `profile.yml` + the packet's
  short-answer bank, no file upload, no sign-in). Today's one form (Traders at Berkeley) answers an
  anonymous read with HTTP 401, i.e. it needs a Google sign-in, so it is queued.
- **Doors.** Today 0 of the 24 firms has a verified, untouched email contact in the CRM; most doors
  are LinkedIn-only. Finding new ones is extro's sourced five-field gate (dispatched live). Addresses
  are never guessed: a guessed address never auto-sends, and a bounce burst is what throttled this
  Gmail account on 10-05.
- **Non-S&T outreach.** The 10-26 auto-send decision covers S&T only, and the transport enforces it
  (`network: s-and-t`). AI, sales and PE/VC doors are drafted to the manual list.
- **Per-posting resume rewrites.** The routed variant + ATS check run every day; a regenerated
  tailored page needs Word COM (`bin/resume/fit_one.py`, about 1.1 GB free RAM, one at a time), so the
  run reports posting terms that are on his record but not on the page instead of rebuilding it.
- **Posting text.** The ATS keyword report needs `areas/career/postings/<slug>.txt`; most roles have
  none on disk, so only the hard checks run for them.

## Honesty floor (no flag turns it off)

Every outgoing text is checked by `honesty_problems`: class of 2029 is the only graduation year; no
referral or relationship the contact file doesn't record; every number must appear in
`bin/resume/content.py`, `areas/career/profile.yml`, the role file (minus its packet and log) or the
posting text. A hit holds the item for Kenneth. The outreach template states only school, year and
major about him, the contact's own listed title, and the posting.

## Rules this build runs into (Kenneth's or the kernel's call, not this folder's)

- `os/career/os.json` hard rules ("Kenneth submits every application himself", "Nothing sends"),
  `.claude/agents/hunter.md` ("You never submit") and the 10-28 apply-board decline of auto-submit all
  predate this instruction. A live run that submits a form or hands email to the transport acts
  against them; a kernel decision that supersedes them is JARVIS's to write.
- The transport's ask lint (`send_day.lint`, Kenneth 10-20) requires Monday/Wednesday/Friday in the
  ask, while the 11-10 Oct-20 shape drops it. The template keeps the M/W/F line so the transport can
  send it; changing the lint is an ANVIL change plus an Ultron re-pin.
