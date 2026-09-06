---
description: Run the Primerica warm-network SOP — build the list, gate the template, send under the send gate; unlicensed means invite only, never solicit.
---

# /primerica [run | status | list <export.csv> | check <template> | unblock]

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

   Then render the paste queue for everyone with no email: `python bin/outbound/render_linkedin.py --outbox <linkedin-outbox.json>`. Those are pasted by hand, eight seconds each.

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

6. **Capture replies.** The conversations are on LinkedIn, so the reply record is the export's `messages.csv`, not IMAP:

   ```bash
   python bin/sop/capture_replies.py --messages <export>/messages.csv --me "Kenneth Lionel" \
     --scope areas/primerica/cohort-<batch>.csv
   ```

   Read the classification split out loud, including the `unclassified` count — those are Kenneth's to read, not the classifier's to guess at. **Route every shouted opt-out to `suppression.txt` the same day** — an ignored opt-out from someone who knows Kenneth is worse than a bounce.

7. **Log the conversation outcome**, not the booking:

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
