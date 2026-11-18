# Cold-email gap map: the "Arkyniq outreach engine" reel vs what TORQUE runs (2026-11-18)

**Source.** Kenneth's saved reel (@iam.kahaf, posted 2026-11-17): a Claude-built cold-email system that scrapes leads, qualifies them, writes one personalised email per prospect and tracks follow-ups. The dashboard says "demo clock", so its numbers (30,006 leads, 22,905 sent, 7.9% reply, 201 meetings) may be demo data. Treat them as the design target, not a benchmark.

**Bottom line.** JARVIS already has more of this machine than the reel shows. Sourcing, ICP checks, per-lead drafting, the anti-template voice gate, send pacing, kill rules and plain-text sending are all built. Three things decide whether any of it produces a conversation, and none of them is drafting:

1. **Deliverability verification is missing.** "Verified" in the gate means provenance (dyno or bosch vouched for the address), not that the mailbox exists. 5 of the 7 auto-sends on 10-20 hard-bounced (71%), so `bin/outbound/KILLSWITCH` has been down since 10-27. The reel's stage 1 is "verified-email import", and that is exactly the stage that killed this lane. It needs a mailbox-level verifier, which is a vendor plus Class A egress, so it's Kenneth's call with an Ultron gate (`os/auctus/2026-10-27-bounce-kill.md`).
2. **Volume infrastructure is missing, by choice.** The reel runs 10 lookalike domains x 3 inboxes = 30 mailboxes at about 1,170 sends a day. TORQUE runs one Workspace mailbox capped at 10 a day on the company's primary domain. That's a 117x gap, and it is a `/board` question (capital, domain reputation, the client portal shares the domain), not a build.
3. **Follow-up tracking was missing.** Built today (below). 13 addresses are due a second touch right now and nothing said so.

Lifetime email output so far: 18 addresses emailed (7 through the auto lane on 10-20, 11 by hand from SHU Outlook on 11-13), 5 bounced, 0 replies on record.

## Stage by stage

| # | Reel stage | Status | Where it lives | The gap |
|---|---|---|---|---|
| 1 | Lead scraping | **Built** | bmw (`.claude/agents/bmw.md`), `os/auctus/leadsources/` (SEC Form D, SEC advisers + Schedule A, NPI, NY brokers, FINRA BrokerCheck, NY attorneys, CA CSLB), `os/auctus/reviewmine/` (Google Maps low reviews) | 1,669 deals (1,326 sourced, 333 contacted). Fewer, verified leads by design; the reel claims 3-5k qualified a week. reviewmine is behind Google's sign-in wall since 11-18 00:14. |
| 2 | Verified-email import | **Partial, and the binding constraint** | dyno email check in `areas/auctus/bmw/outbound.json` (398 leads routed to cruise with email "pass"); bosch sidecar `areas/auctus/enrich/channels.json` (144 verified); `send_gate.load_verified_recipients` (362 addresses, 56 of them role inboxes) | No mailbox-existence check. dyno's email "pass" carries no evidence field, and its own spec excludes role inboxes, yet 4 of the 5 bounces were role inboxes. 1,000+ pipeline leads have no usable email at all (11-11 Outlook drafts README). |
| 3 | Research engine (reads the prospect's site, checks each claim) | **Partial** | `bin/auctus/signal_scan.py` (own careers/news pages + job-board APIs, dated, cited), bosch `bin/enrich/crawlee/profile_hunt.py` (site emails), `send_gate.check_fact` (fact must be in the body, sourced and dated) | `check_fact` never confirms the fact is actually on `source_url`. The reel's gate passes only when the evidence quote appears word for word on the page. That check doesn't exist for site-derived facts. reviewmine facts are now computed from the capture (`first_touch.py`), which closes it for that lane only. |
| 4 | Qualify against the ICP | **Built** | dyno (`.claude/agents/dyno.md`: ICP, email, social, referral, phone, compliance), bmw's seven-check gate, the 11-12 strong-signal rule (`os/auctus/outbound/2026-11-12-signal-filter-smb/`: 48 kept, 179 held) | No per-segment ICP score feeding the send order. |
| 5 | Quality gate (66% auto, 23% human review, 11% skip) | **Partial** | `bin/outbound/human_voice.py` (dashes, markdown, slop lexicon, template lines, 120 words, 7-word subject, 30% 5-gram sameness vs batch + 30 days of sends), `draft-held` rows (168) | It's binary, deny or allow, with no "human review" lane and no measured auto-approve rate. The 11-11 Outlook batch went out by hand at a median 84% sameness, because hand sends never pass through the gate. |
| 6 | One personalised email per prospect, no templates | **Built** | cruise (`.claude/agents/cruise.md`, claude-sonnet-5-5), 940 `drafted` rows in `areas/auctus/lambo/log.csv`, the sameness check above | Drafting was never the constraint: 397 drafts and 0 sends on 09-28. |
| 7 | Model chain (Gemini, then Groq, then local Ollama) | **Not built, by policy** | CLAUDE.md §8 | Drafts carry prospect PII, so they are Class A and never leave Anthropic. Not a gap to close. |
| 8 | Send window (one at a time, 45-180 s gap, weekdays, recipient-local mornings) | **Partial** | `bin/outbound/send_cdp.py` (08:30-17:30 ET, 45-150 s jitter), `autosend_daily.py` (Mon-Thu) | Eastern only. California is the focus market, so an 08:30 ET send lands at 05:30 PT. No recipient-local clock in the transport (`lib/day.mjs`/`lib/market.mjs` have one for /dial). |
| 9 | Mailbox fleet (10 lookalike domains x 3 inboxes, warm-up ramp, 120/day per domain) | **Missing, by choice** | `bin/outbound/gate.config.json`: one sender, `daily_cap: 10`; `decisions/2026-10-15-auctus-sender-workspace-warmup.md` | Volume is 1/117 of the reel. Lookalike domains protect the primary domain, which today also carries the client portal. That's a `/board` call, plus SPF/DKIM/DMARC per domain (the primary passes DMARC, `p=none`, 11-06). |
| 10 | Auto-pause (domain bounce, mailbox bounce, spam complaints via Postmaster Tools, low reply rate) | **Built, minus Postmaster** | `KILLSWITCH`, `autosend_daily.py` kill check (bounce >3%, 0 replies after 200), `auctus_autosend.py watch` (rogue-send detector), the triage bounce-to-suppression step | It worked: it fired on 10-27. There's no Google Postmaster Tools read, so spam-complaint rate is invisible until a person sees a warning. |
| 11 | No open/click tracking, plain text, replies as the metric | **Built** | Gmail compose over CDP, plain text | The w44 second touch carried UTM-tagged Calendly links. That's a link, not a pixel, but the reel drops links entirely. |
| 12 | Reply check every 5 minutes | **Partial** | `bin/outbound/auctus_mail_triage.py` (Workspace inbox, read-only), `send_cdp` per-message inbound search before each send | Triage has run once (10-27). `TORQUE-Auctus-Triage` is not registered. SHU Outlook, where the 11-13 sends went out, is read by nothing. |
| 13 | Reply labels (Interested, Question first, Not now, Not a fit, Referred) | **Partial** | triage buckets: booking, lead_meeting, lead_reply, opt_out, bounce, unknown_human, auto_reply, system | No intent labels inside "lead_reply". lambo reads every reply by hand, which is fine at 0 replies and not at 40. |
| 14 | Sequence stops on any reply | **Built for the auto lane** | `send_cdp.reply_state_problem` (stage + log.csv + bosch owners), the 3-business-day callback window | The auto lane can't send touch 2 at all: the runner drops any address it ever emailed (Ultron P1-1, kept). So follow-ups are hand sends, and they had no tracker. |
| 15 | Follow-up tracking (who got what, next touch due) | **Was missing, built today** | `os/auctus/outbound/followups/followups.py` writes `board.md` + `state.json` | See below. |
| 16 | Funnel + reply rate by segment | **Partial** | `auctus_autosend.py status` (reply rate per template arm, 40-send floor), `/pipeline` board, `bin/lambo-board.py` (stale / overdue `next_touch`) | No segment cut (trade, state, signal type), and no single funnel from sourced to meeting for email. |
| 17 | Email shape: a site-specific observation, a one-line intro, a process question, a "reply stop" footer | **Partial, now built for reviewmine leads** | footer in `auctus_autosend.footer()` ("reply stop"), optional `fact` line, `os/auctus/reviewmine/first_touch.py` | cruise's standing rule is a named day/time ask, from the 09-28 finding that 0 of 65 drafts asked for one. Diagnosis drafts ask the one process question instead and move the day/time ask to touch 2, tagged `diag-<leak>`, so the two arms get compared at 40 sends each. |

## What was built today

**1. Diagnosis-first first touches: `os/auctus/reviewmine/first_touch.py`** (tests: `test_first_touch.py`, 12/12).

- **`seed`** reads reviewmine's saved captures and re-scores them with reviewmine's own `score()`. It joins each diagnosed business to its deal (phone, then normalized name, then site domain) and keeps only leads cruise may email: a gate-verified address, an open stage, no reply on record, not suppressed, never emailed, not a role inbox, a named decision-maker.
- For each lead it writes the opener sentence. That sentence is computed from the capture, never typed. Example: "Three of the six 1 and 2 star reviews I read on your Google listing say nobody called them back, two of them from the last year."
- It also writes the one question (reviewmine's `ask_first`), the fix, and the gate's `fact` object (source_url is the Maps listing, read_on is the run date).
- seed writes no body on purpose. A filled-in skeleton is exactly the template the voice gate denies, and two plumbers in one town will compare notes.
- cruise writes the subject and body. Then **`build`** holds any draft that doesn't open with the opener, asks more than one question, names a second leak (classify.py run on the draft), carries 6 consecutive words of a captured review or any quotation marks, or carries a footer.
- build also holds anything `human_voice` or `send_gate.check_message` would deny once the runner's footer is on. Passing drafts go to `outbox.json` in cruise's format and get one `drafted` row each in log.csv.
- Nothing is queued: `autosend-queue.json` and the gate are untouched.

**Today it seeds 0 leads, and that's the honest number.**
- reviewmine has read 4 businesses with a leak (Montclair NJ, 11-17).
- 2 are too thin to open with: a single review over a year old.
- The other 2 (John Heyrich Inc., explanation 3 of 5; Stamp Plumbing & Heating, callback 1 of 2 and recent) aren't in the pipeline. reviewmine stages only, and they have no email yet.
- The path to a first diagnosis email: `run.py --from-raw <raw> --promote N`, then bosch finds a first-party address on the site, then dyno passes the email check, then `seed`.

**2. Follow-up tracking: `os/auctus/outbound/followups/followups.py`** (tests: `test_followups.py`, 4/4).

- It joins the transport audit, every `email-sent` row in lambo's log (auto lane, SHU Outlook, hand sends), suppression, inbox triage and deal stage. Out of that comes one row per address ever emailed: touches sent, the thread to reply in, the next touch and its due date, and STOPPED on a bounce, opt-out, reply or stage move.
- Cadence: touch 2 at +3 business days, touch 3 at +5, at most 3 emails, never inside the 3-business-day callback window after a call.
- A due row is **CHECK**, not DUE, when the mailbox it went from hasn't been read since the send. "Stop on reply" is only as good as the last inbox read.

Board as of today:

| | Count | Who |
|---|---|---|
| Emailed | 18 | |
| Stopped | 5 | the 10-20 bounces |
| Due, all CHECK | 13 | |
| ...overdue since 10-23 | 2 | DeFino and Mid-Realty. Their w44 second touch was drafted and never sent. The Workspace inbox was last read 10-27. |
| ...due today | 11 | the 11-13 SHU Outlook call follow-ups. Nothing reads that inbox. |

`.claude/agents/cruise.md` now points at both tools.

## What would move the number most, in order

1. **Mailbox-level verification before any send.** Kenneth's call (vendor, Class A egress, Ultron). Without it, every other stage feeds a lane that is killed.
2. **Read the inboxes, then send the 13 due follow-ups by hand.** The board lists each thread and what to check first. This is the only email action available today that needs no new decision.
3. **Recipient-local send times** for the CA focus market (a transport change, so Ultron re-pins `send_cdp.py`).
4. **Volume:** lookalike sending domains with warm-up, as a `/board` question, not a build.
5. **An evidence check on site-derived facts**, so `check_fact` confirms the fact is on `source_url`, as the reel's gate does.
