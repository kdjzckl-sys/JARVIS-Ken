# Primerica SOP — warm network to a held conversation

**Owner:** Kenneth (personal lane — not Auctus, not Alt. Ego)
**Created:** 2026-09-05
**Applies to:** every Primerica outreach message that goes to more than one person.
**Runs as:** `/primerica` · **Instrument:** `python bin/sop/measure.py primerica-warm-outreach`
**North star:** conversations **held** per week. Not messages sent, not conversations booked.

Kenneth is **not licensed**. That single fact shapes every rule below. This lane invites people to a conversation; it does not sell insurance, and it structurally cannot.

---

## 0. Read this first: the list is the constraint, not the sending

The ask was "I don't want to manually send messages and be on top of it." Fair. But the thing standing between here and that is not a sender.

Measured 2026-09-05 on `areas/network/contacts/` — 163 files:

| | |
|---|---:|
| `entry: sourced` (never met) | **162** |
| `entry: known` | **0** |
| carrying an actual `email:` field | **1** |
| `network: s-and-t` | 83 |
| `network: auctus` (live pipeline) | 40 |
| `network: alt-ego` / `college` / `faculty` | 15 / 14 / 10 |

**Kenneth's warm network is not in this repo.** What is in the repo is 162 people Extro *sourced* from public surfaces — 83 S&T professionals being cultivated for a JP Morgan internship, 40 Auctus prospects mid-sequence, 10 faculty. That store is the wrong list twice over: it would burn the career network the compass names as a primary bet, and it could not run anyway on one deliverable address.

The real warm list is **Kenneth's LinkedIn connections**, plus an existing sheet of people he has already reached out to. So **step one of this SOP is a list import, not a send.**

### 0.1 Which creates the actual problem

A Math Finance sophomore recruiting for S&T has a connection graph made largely of bankers, traders, recruiters and professors. **The warm list and the career network are substantially the same people.** A Primerica pitch into that graph is aimed at the audience the compass's primary career bet depends on — and unlike email, LinkedIn activity is semi-public and people talk.

So the importer does not just import. It sorts into four buckets:

| Bucket | What it is | What happens |
|---|---|---|
| **contacts** | safe, has an email | Automated SMTP lane |
| **linkedin_only** | safe, no email in the export | Drafted, pasted by hand |
| **review** | career-adjacent — bank, fund, recruiter, Seton Hall | **Never auto-sends.** Kenneth reads these one by one |
| **firewalled** | in the network CRM, alumni pipeline, or Auctus store | Excluded, no flag to disable |

The review bucket is matched off the export's own `Company` and `Position` columns against a list of banks, funds, trading firms, recruiting titles and faculty titles. It is a routing decision, not a verdict — whether a given Goldman analyst is a friend first is Kenneth's call, not a regex's.

**Note on the export:** LinkedIn includes an email address only where that connection allowed it, so most rows arrive with none. That is the export behaving normally, and it is why the paste lane exists rather than being a fallback.

---

## 1. You do not need a headless browser

The request was to drive `kenneth.lionel73@gmail.com` through a headless browser. That instinct came from a real limitation: **no connector here reaches that account.** Verified 2026-09-05 — the Drive connector returns files owned by `kdjzck.l@gmail.com` and finds nothing matching "Business Center" or "Primerica", and the mail connector reads a different mailbox than the one that sends. But that is a *connector* limitation, not a *mailbox* one.

`bin/outbound/send_gmail.py` already sends **as `kenneth.lionel73@gmail.com`** over Gmail SMTP with an app password — unattended, 20-second spacing, `.sent.json` receipts so a re-run never double-sends. The same credential reads the same mailbox over IMAP for replies.

| | UI automation | SMTP + app password |
|---|---|---|
| Reaches `kenneth.lionel73@` | yes | **yes** |
| Google's posture | the pattern consumer accounts get suspended for | supported, documented |
| Breaks when Gmail's DOM changes | silently, mid-batch | n/a |
| Receipt if it dies halfway | none — you cannot tell who got what | `.sent.json`, resume-safe |
| Passes `send_gate.py` checks | **bypasses all of them** | required |

That account is the recovery address for the rest of the stack. **One suspension takes the whole thing.** The browser buys nothing here and costs that.

---

## 2. What "unattended" actually means

Not "no human ever." The research is unambiguous that gating everything turns a reviewer into a rubber stamp — you gate by *consequence*, once, at the point where a mistake becomes irreversible.

For this lane that point is **the first batch of ten**. A warm network is finite and non-renewable; a template flaw that reaches 10 people is a story you tell, and one that reaches 200 is a network you no longer have. So: Kenneth reads ten fully-rendered bodies, once. After that, the remainder runs on its own — send, reply capture, opt-out routing, follow-up cadence — with no further approvals.

Everything else is machine-gated: `check_template.py` for content, `import_warm_list.py` for who, `send_gate.py` for delivery.

---

## 3. What "not licensed" permits, and what it forbids

Not a style guide. These change what is legal.

**Permitted:** telling people you know that you have started with a financial services firm; describing what you are learning; asking for 15 minutes to explain the business side; asking them to introduce you to someone.

**Forbidden until licensed:**

| Forbidden | Why |
|---|---|
| Naming a product — term life, whole life, IUL | Solicitation of insurance requires a license in the prospect's state |
| Describing premiums, coverage, death benefit, policy mechanics | Same |
| Naming a securities product — annuity, mutual fund, IRA, 401(k) rollover | Requires securities registration, a separate bar from a life license |
| Quoting a price or inviting an application | Solicitation |
| Running a Financial Needs Analysis | A licensed activity |
| Any income figure or opportunity claim without the Income Disclosure Statement | FTC substantiation; the IDS is the substantiation |

`check_template.py` enforces every row mechanically and refuses to queue a template that trips one. It caught nine blockers on a first-draft example message that reads exactly like standard warm-market copy.

**Two things it cannot check.** Primerica supervises rep communications, and a mass message using the Primerica name generally needs home-office approval *before use* — the manual is the binding document and Kenneth has to work it, not this file. And if PFS Investments securities products ever enter scope, **FINRA Rule 2210** makes a retail communication to more than **25 retail investors in any 30-day period** subject to principal pre-approval. That is per 30 days, not per day; an automated sequence crosses it in week one.

The gate therefore requires a `compliance_approval` reference in every template's front matter and rejects placeholders — `PENDING`, `TODO`, `TBD`, `N/A`. It cannot verify the approval. It can refuse to let the field be quietly empty.

---

## 3.1 The list is other people's data

The warm list is names and email addresses of Kenneth's friends, family and classmates, plus a record of who replied. That is Class A under CLAUDE.md §8 and it stays on the box.

This repo has a GitHub remote and an auto-commit Stop hook that commits the working tree **every turn**. Without an explicit rule, the first import would have pushed a personal contact list to `origin` before anyone thought about it. The repo is private, so this was never an exposure — but git history is not something you cleanly undo, and the last time something sensitive reached it (`project_autocommit_stop_hook`) the fix was a history scrub.

Ignored, as of 2026-09-05: `warm-list.json`, `outbox/`, `replies.jsonl`, `conversations.jsonl`, `paste/`, and any `*.csv` dropped into `areas/primerica/`. **Templates and their `.cleared.json` receipts stay tracked** — they carry the message and the compliance reference and no third-party data, and they are exactly what should be reviewable later.

**Done means:** `git check-ignore areas/primerica/warm-list.json` exits 0 before the first import.

---

## 3.2 Getting the prior-contact sheet out of `kenneth.lionel73@`

The sheet ("Kenneth's Business Center") lives in the `kenneth.lionel73@` Google account. Verified 2026-09-05: the Drive connector here reaches a different account — a title search for "Business Center" and a full-text search for "Primerica" both return nothing. Same identity wall as the mailbox.

Two ways through, both cheap:

1. **Share it** with the account the connector runs as, once. Then the sheet can be re-read on every run with no further action — which is the right shape for something that keeps changing.
2. **Export it** — File → Download → CSV — and pass the path to `--already-contacted`. Fifteen seconds, nothing shared, but it has to be redone whenever the sheet changes.

Do **not** use "Publish to web" to make it fetchable. That creates a public URL for a document listing real people by name.

---

## 4. The firewall

`import_warm_list.py` excludes, by construction and without a flag to turn it off:

- everyone in `areas/network/contacts/` — matched on address *and* on name, letters-only
- everyone in `areas/network/alumni/` — the Hall Street Fund institutional lane
- every address in the Auctus deal store
- role mailboxes (`info@`, `sales@`, `careers@`, …) — not a person you know
- Kenneth's own addresses

A rule written in prose holds until someone is in a hurry. This one is code, and the import prints the count it blocked.

**Done means:** the import's FIREWALL count is read and understood, not skipped.

### 4.1 The firewall and the send gate were in direct contradiction

Found 2026-09-06, before anything queued.

`send_gate.py` proves provenance by requiring a recipient to already exist in a store, and it had exactly one: `areas/auctus/lambo/deals.json`. The Primerica lane read the same store. But §4 above is the importer *excluding* every address in that store, on purpose.

So the two rules met in the middle and cancelled: **every recipient the importer was willing to produce was one the gate would deny for "no provenance."** The lane could not have sent a single message. Nothing had queued yet, so nothing had hit it — the failure was waiting at step 6 of a ten-step procedure.

The fix is per-lane provenance, not a merged store:

| Lane | Provenance store | What it proves |
|---|---|---|
| `auctus` | `areas/auctus/lambo/deals.json` | a verified business lead |
| `primerica` | `areas/primerica/warm-list.json` → `contacts[]` **only** | someone Kenneth actually knows |

Unioning them would have "fixed" provenance by undoing the firewall — a Primerica message could then reach a live Auctus prospect mid-sequence. That is the wrong half to give up.

The Primerica lane reads `contacts[]` and nothing else. `review`, `linkedin_only` and `prior_contact` are not sendable, and an address appearing in *both* `contacts` and `review` is treated as a copy-not-move hand edit and denied rather than resolved — the whole point of the review bucket is that nothing crosses it by default. Pinned by 19 tests in `bin/outbound/test_send_gate_lanes.py`.

### 4.2 The queueing step was a name in a manifest

Same date, same shape of finding. `bin/sop/manifest/primerica-warm-outreach.json` names `build_outbox` as the owner of the "Queued to outbox" stage. There was no such script — the lane had an importer, a template gate, a send gate and a transmitter, and nothing joining a cleared template to a list.

`bin/outbound/build_outbox.py` is that step and only that step. It writes a JSON file and never opens a socket. It refuses an ungated template, refuses a receipt whose body hash no longer matches, refuses a null `physical_address`, and takes its recipient set from `send_gate.load_verified_recipients("primerica")` rather than re-reading the warm list — one source, so it cannot queue someone the gate then denies. It also runs the gate's own `check_message` on every rendered body before writing, so a row the gate would refuse surfaces at build time instead of mid-batch. 25 tests in `bin/outbound/test_build_outbox.py`.

---

## 5. The procedure

| # | Step | Owner | Done means |
|---|---|---|---|
| 1 | Request the LinkedIn Connections export | Kenneth | `Connections.csv` on disk. Settings > Data privacy > Get a copy of your data. |
| 2 | Import, firewall and sort, with the prior-contact sheet passed in | `import_warm_list.py` | `warm-list.json` exists; firewall and review counts stated. |
| 2b | Read the **review** bucket | **Kenneth** | Each career-adjacent row explicitly kept or dropped. Nothing moves to `contacts` by default. |
| 2c | Render the paste queue for `linkedin_only` | `render_linkedin.py` | A 300-char-checked sheet Kenneth pastes by hand. |
| 2d | Paste the queue, logging each one as it goes | **Kenneth**, recorded by `log_sent.py` | A row per message in `sent.jsonl`. Rendered is not sent; this is the only thing that says otherwise. |
| 3 | Write the first-touch template | Kenneth | `templates/first-touch.md` with all three front-matter fields real. |
| 4 | Gate the template | `check_template.py` | A `.cleared.json` receipt carrying the body hash. |
| 5 | Build the batch | `build_outbox.py` | `outbox/<date>-touch1.json`, every body rendered and gate-clean. |
| 5b | Render and review the first 10 | **Kenneth, once** | Ten real bodies read and cleared. |
| 6 | Authorize the batch | `send_gate.py --lane primerica` | An `ALLOW` row with `live:true`. |
| 7 | Transmit | `send_gmail.py` | A `.sent.json` receipt. |
| 8 | Capture replies | `capture_replies.py` | Rows in `replies.jsonl`, classified or honestly `unclassified`. |
| 9 | Route opt-outs **same day** | Kenneth, from step 8's shouted list | The address in `suppression.txt`. |
| 10 | Log the outcome | `log_conversation.py` | `held` / `no_show` / `handed_to_licensed` in `conversations.jsonl`. |

Step 4 re-runs on every send. Editing a template after clearance invalidates its receipt by hash — otherwise "we checked that template" quietly means "we checked an earlier version of it."

---

## 6. Cadence and volume

The daily cap stays at **25**. On a consumer Gmail account with no throwaway domain absorbing reputation risk, 25/day of genuinely personalized mail reads as a person working a list; 200/day reads as a tool. Gmail's own quota (~500/day) is not the binding constraint — the complaint rate that suspends the account is.

A LinkedIn export shrinks hard, and in a specific order: most rows carry no email at all (LinkedIn only includes one where the connection allowed it), then the firewall removes the CRM and Auctus overlap, then the career-adjacent rows go to review. **Expect the automated email lane to be the smallest of the three buckets.** That is not a failure of the import; it is the honest shape of a student's connection graph, and it is why the paste lane carries most of the volume.

The prior-contact sheet is a first-class input, not a nicety. Anyone on it is marked `prior_contact` and is excluded from the first-touch batch — re-sending touch one to someone who already got it is the fastest way to look automated to a person who knows you.

**Do not import the cold benchmarks from `docs/outreach-sop.md` §7.** Those are for strangers. Warm-network response is materially higher and I am not going to invent a figure for it — measure it from the first batch and let `measure.py` hold the number.

**Follow-up:** at most two, spaced several days, and the second one closes the loop rather than asking again. These are people Kenneth has to see at Thanksgiving. The cost of over-following-up is not a spam complaint; it is a relationship.

---

## 7. Report held, not sent

Messages sent measures effort. Conversations booked overstates by the no-show rate. **Held** is the only number that means anything, and `conversations.jsonl` exists to hold it.

A fourth outcome matters as much: **`handed_to_licensed`**. When someone wants a product conversation, this lane's job ends and a licensed upline takes it. That hand-off is a stage in the instrument, not an afterthought — if it never fires while conversations are being held, either nobody is interested or Kenneth is having conversations he is not licensed to have.

### 7.1 The capture layer, built 2026-09-06

§0.2 measured the gap; this closes it. Two scripts, both Class C — no model, no keys, no network, no send path.

**`capture_replies.py`** reads the LinkedIn export's `messages.csv` and writes `replies.jsonl`. The manifest had always named that store and pointed its owner at an "imap poll", which was the wrong instrument: these conversations happened on LinkedIn and IMAP cannot see them.

A reply is defined deterministically — within one conversation, a message from the other party timestamped *after* Kenneth's first message in that thread. A thread they opened is not a reply to anything, and a message that predates the first touch answers nothing. Both are counted separately rather than folded in.

Classification is **triage, not truth.** Keyword rules sort a reply into the four buckets §5 names; anything that does not match cleanly is written `unclassified` and stays Kenneth's to read. A confident wrong label on someone he knows is worse than an unlabeled row. `opt_out` is the one bucket tuned for recall over precision — a false positive costs one un-sent message, a false negative sends touch two to somebody who asked him to stop.

**`log_conversation.py`** is the append-only ledger behind `conversations.jsonl`. A correction is a new row that supersedes; `booked → no_show → held` is three rows and that history *is* the useful part, because collapsing it to `held` destroys the show rate that makes booked and held separate stages in the first place. `--funnel` reads both stores together and flags the two things that matter: replies with no logged outcome, and conversations held with nothing ever handed to a licensed upline.

### 7.2 The send log, built 2026-09-16

The capture layer above can score a reply. It cannot score a *send*, and the manifest said so in writing: the `paste_queue` stage carried the note "there is no instrument for 'pasted' — the checkbox is in Kenneth's head and the markdown."

That is the reason the August run can be described but never properly scored. 99 messages went out between 8/9 and 8/15 and the only record of when is a column in a spreadsheet Primerica handed him. Three numbers downstream depend on a t-zero this lane owns:

- a reply is defined as their message **after** his first in the thread — with no first-touch timestamp of our own, that definition leans entirely on the export;
- **"gone quiet"** in the setter queue is an age, and an age needs a start;
- **cadence** is a rate, and a rate needs a dated denominator.

**`log_sent.py`** closes it. Class C, stdlib only, and its own tests pin that it imports no transport library and no `subprocess` — this file records that Kenneth sent something and can never send anything itself. `--run` walks a batch one message at a time, prints the body to paste, and appends a row on confirmation; it refuses to run without a terminal, because there is no unattended version of a step whose whole point is that a human does it.

Two refusals carry the discipline. A name that is **not in the named batch** is rejected rather than appended — the roster comes from the outbox JSON, the same provenance rule the send gate applies, and a name that joins to no queued message is a typo or a message nobody drafted. A **second row for the same person in the same batch** is rejected without `--again`, because on LinkedIn a duplicate is not a spreadsheet nit, it is a second DM to somebody who already got one.

The run loop stops at **10 messages an hour**. The cap is on the loop and never on the ledger — a message already pasted always gets recorded. A burst of near-identical DMs is what trips LinkedIn's automation detection, and a restriction takes apex, extro, pirate and hunter down with the lane.

One thing got more honest as a side effect. `build_linkedin_outbox.py` blocks a new batch while the old one is unpasted, and before this it inferred "unpasted" from the absence of a reply or an outcome. That proxy cannot tell *pasted, still silent* from *never pasted*, so a fully-pasted batch kept blocking the next one until people answered — the one variable Kenneth does not control. It now reads `sent.jsonl` directly, with the reply and outcome sets kept in the union so August's threads still count as done.

**Backfill result, the August cohort (133 people, 99 sends):**

| | |
|---|---:|
| Replies never captured anywhere | **41** |
| — read as interested | 19 |
| — asked a question | 9 |
| — matched no rule, Kenneth's to read | 13 |
| Opt-outs in the cohort | **0** |
| Appointment statuses the sheet recorded | 14 |
| Outcomes logged | **1** |

**41 people replied and the tracking sheet knew about 14.** Twenty-seven replies — nineteen of them reading as interested — sat unread by anything that counts, for three weeks. That is the cost of a funnel with no back half, and it is why volume was not the next move.

Tests: `python bin/sop/test_outcome_capture.py` (27).

---

## 8. Failure modes

| Failure | Looks like | Fix |
|---|---|---|
| **The wrong list** | S&T contacts and live Auctus prospects receive a Primerica pitch | Firewall in `import_warm_list.py`, not adjustable. §4 |
| **The template goes out 200 times before anyone reads it twice** | One flaw, whole network | `check_template.py` + the first-10 review. §2 |
| **Unlicensed solicitation** | A message that names a product or quotes a price | Nine block patterns, enforced every run. §3 |
| **Income claim with no IDS** | "six figures", "financial freedom", a dollar figure | BLOCK unless the IDS is referenced. §3 |
| **A placeholder approval field** | `compliance_approval: PENDING` reads as done in every skim | Placeholder values rejected explicitly. §3 |
| **Opt-out ignored** | Someone who knows Kenneth asked to stop and got touch 2 | Same-day routing to `suppression.txt`. §5 |
| **UI automation on Gmail** | Works until the account is suspended | SMTP only. §1 |
| **Reporting sends** | A number that measures effort | Report held. §7 |

---

## 9. Pre-flight checklist

- [ ] `python bin/sop/measure.py primerica-warm-outreach` exits 0
- [ ] `git check-ignore areas/primerica/warm-list.json` exits 0 — the list never reaches the remote
- [ ] Warm list built from the LinkedIn export — firewall AND review counts read, not skipped
- [ ] Every `review` row explicitly kept or dropped by Kenneth; none moved by default
- [ ] `compliance_approval` carries a real reference from Primerica, not a placeholder
- [ ] Template passes `check_template.py` with zero BLOCK findings
- [ ] First 10 rendered bodies read and cleared, once
- [ ] `physical_address` set — CAN-SPAM applies even to people you know
- [ ] Gmail app password set; SMTP send and IMAP reply capture both proven
- [ ] Opt-out routing tested end to end before batch 2
- [ ] A licensed upline is actually available to take hand-offs
- [ ] The weekly number reported is **held**

---

## Related

`.claude/commands/primerica.md` · `bin/sop/import_warm_list.py` · `bin/sop/check_template.py` · `bin/sop/measure.py` · `bin/outbound/build_outbox.py` · `bin/outbound/send_gate.py` · `bin/outbound/README.md` · `docs/outreach-sop.md` (the Auctus lane — different rules, shared gate, **separate provenance store**)

Tests: `python bin/outbound/test_send_gate_lanes.py` (19) · `python bin/outbound/test_build_outbox.py` (25). Both Class C — stdlib only, no network, no send path.

_Repo figures measured 2026-09-05 and reproducible with `measure.py`. Licensing and communication rules stated here are the general shape and are not legal advice; Primerica's compliance manual and Kenneth's state insurance regulator govern, and the FINRA 25-retail-investor threshold applies only if PFS Investments securities products are in scope._
