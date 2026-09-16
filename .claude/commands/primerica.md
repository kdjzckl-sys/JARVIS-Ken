---
description: Run the Primerica warm-network SOP — build the list, gate the template, send under the send gate; unlicensed means invite only, never solicit.
---

# /primerica [run | status | list <export.csv> | check <template> | unblock]

## The one command

Everything automatable in this lane runs from one orchestrator. Prefer it over driving the steps by hand — the steps below are what it calls, and the reference for when a stage misbehaves:

```bash
python bin/sop/run_funnel.py                                    # full dry run, writes nothing
python bin/sop/run_funnel.py --apply --batch 15                 # build + render
python bin/sop/run_funnel.py --apply --messages "<export>/messages.csv"   # + capture + setter queue
```

Six automatable stages; **three links are Kenneth's and the runner stops dead at each** — paste the batch, paste the replies, log the outcome. It prints what to do at each wall and why. It never sends, never pastes, never logs an outcome.

Three behaviours worth knowing before you read a run:

- **`[hold]` is not `[FAIL]`.** The batch builder exits 3 when the existing queue is unpasted — backpressure, a working limit. The funnel continues past it, because the reply stages have nothing to do with building a new batch. Only a real break stops the run.
- **Capture is always scoped.** `capture_replies` without `--scope` puts *every LinkedIn thread Kenneth has* in scope — run bare on 2026-09-12 it captured 380 threads and appended 82 replies from conversations that were never pitched. The runner materialises the union of every `cohort-*.csv` into `cohort-all.csv` and passes it; with no cohort roster it **skips rather than sweeps**.
- **A missing export is a skip, not a failure.** There is no LinkedIn API, so `--messages` / `--connections` are hand-downloaded. Without them those stages skip with the reason stated and the rest still runs.

The unattended execution of `docs/primerica-sop.md`. Kenneth is **not licensed**, so this lane invites people to a conversation and never solicits insurance — the terminal state is a held conversation, and anything product-shaped is handed to a licensed upline. Sending runs over SMTP as `kenneth.lionel73@gmail.com` behind `bin/outbound/send_gate.py`; no browser automation is involved and none is needed. If the argument is empty, default to `run`.

## Read

1. `compass.md` then `memory.md` then today's daily note.
2. `docs/primerica-sop.md` — §1 (why the list is the constraint) and §3 (what unlicensed permits) before touching anything.
3. `bin/outbound/README.md` — what the gate enforces and refuses.
4. `areas/primerica/warm-list.json` — the list and its firewall report. If it does not exist, that is step 1, not an error to route around.

## Steps

1. **Instrument first.** Class C, free, and it decides whether the run is possible at all:

   ```bash
   python bin/sop/measure.py primerica-warm-outreach
   ```

   Exit 1 means BLOCKED. Report the failing preconditions with their unblock commands and **stop**.

2. **Build the list if it is missing.** LinkedIn Connections export plus Kenneth's existing sheet of who he already contacted. The importer excludes by construction everyone in `areas/network/contacts/`, `areas/network/alumni/` and the Auctus deal store, and routes career-adjacent connections to a review bucket:

   ```bash
   python bin/sop/import_warm_list.py <Connections.csv> --already-contacted <sheet.csv> --dry-run --report
   python bin/sop/import_warm_list.py <Connections.csv> --already-contacted <sheet.csv>
   ```

   **Read the FIREWALL and REVIEW counts out loud to Kenneth.** Firewalled rows are the S&T contacts, faculty and live consulting prospects the lane refused; never offer to disable that filter. Review rows are bankers, traders, recruiters and faculty from his own graph — present them one by one and let him keep or drop each. **Never move a review row into the send list on your own judgment.**

   Then build and render the paste queue — this is the real channel, 462 of 464 rows, and until 2026-09-12 it had **no builder at all** (`render_linkedin.py` only ever consumed an outbox JSON that nothing produced, and `build_outbox.py` serves the 7-address email lane):

   ```bash
   python bin/outbound/build_linkedin_outbox.py --template areas/primerica/templates/first-touch-linkedin.md --limit 15
   python bin/outbound/build_linkedin_outbox.py --template areas/primerica/templates/first-touch-linkedin.md --limit 15 --write
   python bin/outbound/render_linkedin.py --outbox areas/primerica/outbox/<batch>.json
   ```

   Dry-run first and read the bodies — a template flaw that reaches 15 people is recoverable and one that reaches 462 is not. It refuses an ungated template, a drifted receipt, an email-channel template, any gated row, and anyone already touched; read the SKIPPED reasons out loud.

   **Pace the batch to what the account already survived, not to the cap.** August was 99 messages over seven days, so ~15/day is proven and a 100-message burst is the thing that trips automation detection. A ban takes out apex, extro, pirate and hunter at the same time — the paste queue says so at the top for the same reason.

   **Be accurate about the rule when you report it.** §6 bans *headless-scheduled* LinkedIn actions and routes LinkedIn work as *interactive via `extro`* — so driving the paste in a supervised session is a listed path, and earlier text in this file wrongly called it forbidden. Keeping it manual is a risk judgement about burst detection on a five-lane account. Kenneth decides whether to spend that risk; never tell him it is impossible.

2a. **Run the qualification gate. Every import, no exceptions.** `import_warm_list.py` firewalls the career network by *keyword* — it matches the named brands and misses every firm not on the list. On 2026-09-12 that left **84 people sendable who must not be**, including a Primerica district leader, four Prudential staff, two Equitable advisors and a managing director at a boutique bank:

   ```bash
   python bin/sop/gate_queue.py --report        # dry run, shows every row
   python bin/sop/gate_queue.py --apply         # moves them linkedin_only -> review
   ```

   It only ever moves rows **out** of the send queue, never in, and backs the list up first. Read the three categories out loud. `competitor` and `career` are not negotiable. **`borderline` is Kenneth's call** — students and interns who happen to hold an industry job are peers, not gatekeepers; they are gated fail-closed and he restores any of them by hand. Never restore one on your own judgment, and never widen the regexes to make a batch bigger.

   A keyword firewall drifts as the graph grows, so this is a step, not a one-time cleanup.

3. **Gate the template.** Every template, every run — an edited body invalidates its receipt by hash:

   ```bash
   python bin/sop/check_template.py areas/primerica/templates/first-touch.md
   ```

   Exit 1 means it does not queue. Report the findings verbatim; do not soften the unlicensed ones and do not rewrite the message to slip the gate — bring the finding to Kenneth.

4. **Build the batch, then hand-review the first 10.** Once, not per message:

   ```bash
   python bin/outbound/build_outbox.py --template areas/primerica/templates/first-touch.md --limit 10 --preview 10
   ```

   Show the ten fully personalized bodies. A warm network is finite and non-renewable; a template flaw that reaches ten people is recoverable and one that reaches two hundred is not. After Kenneth clears the ten, the rest runs unattended. Read the SKIPPED lines out loud too — a row skipped for "the send gate would deny this" is information, not noise.

5. **Authorize and send, capped.** `--lane primerica` is not optional: it points the gate at the warm list for provenance instead of the Auctus deal store, and the deal store is exactly the set the importer firewalled out.

   ```bash
   python bin/outbound/send_gate.py authorize --outbox areas/primerica/outbox/<batch>.json --lane primerica --live
   python bin/outbound/send_gmail.py --authorized areas/primerica/outbox/<batch>.authorized.json --live
   ```

6. **Paste the LinkedIn batch one at a time, and log each one.** This is the real channel — 548 of 555 reachable rows. §6 bans *headless-scheduled* LinkedIn actions, not a supervised session, so keeping the paste manual is a risk judgement about burst detection on a five-lane account, not a prohibition (see the note in step 2). The paste run prints one message, waits for Kenneth to paste it, and records it when he confirms:

   ```bash
   python bin/outbound/render_linkedin.py --outbox areas/primerica/outbox/linkedin-<batch>.json
   python bin/sop/log_sent.py --batch areas/primerica/outbox/linkedin-<batch>.json --run
   ```

   `--run` requires a terminal and refuses to run headless — there is no unattended version, because there is no send path. Its own tests pin that it can never acquire one. It is resumable: re-run the same command and it picks up whoever is not yet logged. It stops the loop at **10 messages an hour**, which is a pace and not a formality — a burst of near-identical DMs is what trips LinkedIn's automation detection, and the restriction takes apex, extro, pirate and hunter down with it.

   **Do not paste before availability is set (step 8).** August ran this order backwards: 99 first touches, 41 replies, 0 held. Sending is the cheap half, and a reply with nowhere to land is the expensive kind of waste — it spends a warm relationship you cannot re-buy.

   `--status` is the resume point, `--list` the history. This ledger is what gives every downstream number a t-zero: a reply is defined as their message *after* his first, "gone quiet" is an age, and cadence is a rate. Before 2026-09-16 that instrument did not exist, which is why the August run can be described but not scored.

7. **Capture replies.** The conversations are on LinkedIn, so the reply record is the export's `messages.csv`, not IMAP:

   ```bash
   python bin/sop/capture_replies.py --messages <export>/messages.csv --me "Kenneth Lionel" \
     --scope areas/primerica/cohort-<batch>.csv
   ```

   Read the classification split out loud, including the `unclassified` count — those are Kenneth's to read, not the classifier's to guess at. **Route every shouted opt-out to `suppression.txt` the same day** — an ignored opt-out from someone who knows Kenneth is worse than a bounce.

8. **Work the setter queue.** This is the step that moves a reply to a held conversation, and the one the lane skipped — the queue was built 2026-09-06 and sat unread for six days while 39 threads aged:

   ```bash
   python bin/sop/setter_queue.py --messages <export>/messages.csv --me "Kenneth Lionel"
   python bin/sop/setter_queue.py --messages <export>/messages.csv --me "Kenneth Lionel" --state off_platform
   ```

   States, in the order they cost you something: **`gave_phone`** (they handed over a cell or asked to move off LinkedIn) and **`gave_email`** (they handed over an address) — the hottest threads in the book, and the ones the August classifier filed as `unclassified`. These were one state until 2026-09-12, which meant an email-giver was answered with "here is my number, I'll text you": a reply to a message they never sent. Then `time_agreed`, `time_passed` (the date has been and gone — log `held` or `no_show` before re-offering), `reschedule`, `owed_reply`, `needs_email`, `slot_unconfirmed`, `gone_quiet`.

   Pass `--my-number` for the phone handoffs. Your export holds several different numbers, so the queue will never pick one — without the flag the draft renders `(set --my-number)`. Threads past 14 days also carry a gap warning: **there is no gap-acknowledging line anywhere in your sent history** (the playbook's "no worries if that week got away from you" is you excusing *their* delay), so the queue flags the silence and leaves that sentence to you rather than inventing a register you have never used.

   **Read the `READ FIRST` lines and the `DECLINED` block out loud.** State comes from what the person actually typed, not from `replies.jsonl`'s label — the August classifier put a hard decline in `interested` and three handoffs in `unclassified`, so its label is a hypothesis and their words are the finding. Declines carry no draft and no slot by construction; confirm each one yourself and add it to `bin/outbound/suppression.txt`.

   **Availability is unset by design** (reset 2026-09-12 — the six August slots were reconstructed, never confirmed, and are discarded). The queue will not invent a time: with no slots it prints `NO AVAILABILITY SET`, renders every time-naming draft visibly incomplete, and suppresses the capacity math. Ask Kenneth for the times he can honour this week and pass them through — `--slots "Mon 2pm,Tue 7:30pm,Wed 4pm"` — or have him set `slots` in `areas/primerica/availability.json` for a standing week. **Never supply a slot on his behalf, and never re-derive one from a past run.**

   Once slots exist, respect the `CAPACITY` line. Offers rotate so two yeses don't land on the same slot, but more named-time drafts than slots means the calendar is the constraint — paste only what he can actually honour. A no-show he caused is worse than a thread he left alone one more day.

9. **Log the conversation outcome**, not the booking:

   ```bash
   python bin/sop/log_conversation.py --person "<name>" --outcome held
   python bin/sop/log_conversation.py --funnel
   ```

   Report **held**. The ledger is append-only — a correction is a new row, never an edit, because `booked → no_show → held` is the show rate. Then hand off with the new instrument line.

## Rules

- HARD: Kenneth is not licensed. Never name an insurance or securities product, never describe premiums, coverage, policy mechanics or returns, never quote a price, never run an FNA, never solicit an application. Invite to a conversation — that is the whole permitted motion.
- HARD: nothing sends outside `send_gate.py`. No browser automation of Gmail, ever — the UI-driving path is what gets a consumer Google account suspended, and that account is the recovery address for the whole stack. SMTP with an app password is the supported path and reaches the same mailbox.
- **Any income or opportunity claim requires the current Income Disclosure Statement with it.** No IDS, cut the claim.
- **The firewall is not adjustable.** Anyone in the network CRM, the alumni pipeline, or the Auctus pipeline is out. The career network is a compass-level bet and the consulting pipeline is mid-sequence; neither is a Primerica list.
- **Provenance is per lane and the two stores are never merged.** `--lane primerica` reads `warm-list.json` → `contacts[]` and nothing else. If a batch is denied for "no provenance," the answer is never to widen the store — it is that the address is in `review`, `linkedin_only` or `prior_contact`, and those buckets do not send. See `docs/primerica-sop.md` §4.1.
- **Primerica's compliance manual is the binding document, not this file.** `check_template.py` catches what a machine can catch. Home-office approval for a mass communication is Kenneth's to obtain, and the `compliance_approval` field must carry a real reference — placeholders are rejected.
- **Product interest ends this lane's involvement.** Hand it to a licensed upline and log `handed_to_licensed`. Do not keep the thread.
- No cold list ever enters this lane. If a contact is not someone Kenneth actually knows, it does not belong here.
- This command does not track task state or chase follow-ups — that's the cadence in the SOP, not a to-do list. JARVIS is not a task manager.
