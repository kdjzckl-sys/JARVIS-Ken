---
agent: aston
query: HPD registration lapse opener for NYC managing agents, made ship-ready (address path, calendar-checked slots, zero-blocker phone + LinkedIn lane) (iteration 2 of 5)
date: 2026-10-02
platform: Email (cold outbound, conservative + assertive) + LinkedIn (post + connection note) + Phone (cold call + voicemail)
audience: Principal or ops head at a NYC managing agent of record running 10-99 buildings, already pitched a GoHighLevel AI receptionist, tracking HPD registration in a spreadsheet
offer: Free per-firm Lapse List (door-opener); NYC Compliance Calendar (HPD registration watch + January notice run), $2,500 fixed first cycle
cta: Conservative, reply "yes" for the firm's Lapse List. Assertive, pick one of two calendar-checked 20-minute slots. LinkedIn post, comment LAPSE. Phone, "is someone already tracking those, or would the list help?"
angle_picked: Today (Fri Oct 2), phone to Carollo and TKR plus the LinkedIn note to Jordan Platt, no blockers. Tue Oct 6, Angle 1 conservative email to Kaled / Jordan Platt once the PO box is live.
angle_alternates: Angle 2 (assertive) for double-digit lapsed firms once a DM email exists, or as the switch arm if Angle 1 trips the kill metric; Angle 3 (LinkedIn post) the week of the first sends; objection reply for "Buildium already has AI"
source_gap: Mercedes 2026-09-21-njny-pm-beachhead Gap 2 (HPD registration currency / MDL §325 rent-bar watch), Lapse List recommendation
---

# HPD lapse opener, ship-ready: NYC managing agents

Platform: Email (two variants) + LinkedIn + Phone
CTA: Reply for the Lapse List (conservative); pick a named slot (assertive); comment LAPSE (post); one question on the phone
Offer: Free Lapse List, then NYC Compliance Calendar at $2,500 fixed first cycle

**What changed from iteration 1 (2026-10-01, 17/20).** The two actionability holes are closed concretely. (1) The `[physical address]` placeholder is now one labelled merge token, `{mailing_address}`, with a named, priced, same-weekend path to a real address (South Orange PO box) that goes in the Gmail signature only, never in `gate.config.json`. (2) Every assertive slot is checked against Kenneth's readable calendar (verified 2026-10-02) and laid out per send date. New: a phone and LinkedIn lane that needs no address and can run today, and a fresh HPD rerun (Kaled 3/3 confirmed, TKR 16 confirmed, Carollo now 24, up from 23).

**Picked gap: Mercedes Gap 2, HPD registration currency / §325 rent-bar watch.** Unchanged and still right for October: the only gap where per-firm proof exists today. The public file names the firm, the buildings, the registration IDs and the end dates, and the prospect can check all of it on data.cityofnewyork.us before replying. Gap 8 (December bed-bug filing) is contested by BedbugOps; Gap 1 (January notice cycle) rides in as the second line of the assertive pitch.

## Audience

Jordan Platt is the shape: VP of Operations at Kaled Management Corporation, a managing agent HPD lists on 53 NYC buildings. He is the human HPD names as agent contact on Kaled's registrations, and the one BMW verified an email for on 2026-09-29. He's 40-60, reads email at 7:30am before the supers start calling and again after 6pm. His software is a PMS (Buildium Essential at $62 a month or AppFolio Core is the in-band norm); his registration calendar is a spreadsheet plus whoever remembers. The pitch already in his inbox this year came from a GoHighLevel agency (Ascent Digital is a confirmed NJ/NY partner): an AI receptionist for the leasing line.

What's on his mind in October is not leads. 36 of Kaled's 53 registrations ended September 1 and still read unrenewed in the public file, and three more have been lapsed since September 30, 2024: 58 Third Avenue, 64 Third Avenue, 82-15 141st Street (re-confirmed 2026-10-02, below). He may know exactly why (sold, refiled under a new agent), or he may not.

Anthony Carollo (Carollo Management, Glendale + Whitestone, 89 buildings) and Howard Mandel (TKR Property Services, Brooklyn, 91 buildings) are the same buyer with a bigger number, and no email on file. They pick up the main line or a receptionist does.

Dominant emotion: low-grade dread about a statutory clock tracked by hand. Avoidance game. Frame: the phone was never what stopped the rent; the registration file is, and GoHighLevel has no data for it.

## Send today, no blockers (Fri Oct 2)

CAN-SPAM governs commercial **email** (FTC: "Your message must include your valid physical postal address"). A phone call and a LinkedIn connection note are not email, so nothing below waits on the PO box. Calls are manual dials to published business main lines; scrub against the pipeline's own DNC marks first (none on either firm in deals.json today).

**Call window today.** Business hours, 9:30-10:45am or 1:00-4:30pm ET. The readable calendar was verified for Oct 5-16 only; if the MWF MATH1511 block runs today too, 11:00-12:15 is out.

### Phone numbers (checked in areas/auctus/lambo/deals.json, 2026-10-02)

| Firm | Ask for | Number | What the file says about it |
|---|---|---|---|
| Carollo Management | Anthony Carollo, Founder & Owner | **718-366-6636** | `channels.phone`, source `bmw:2026-07-14-njny-residential-pm-frontdesk`, `phone_confidence: main-line`. BMW resolved it by search after carollomanagement.com reset twice. No `phone-verified` row in log.csv, so it is a real published main line, not a confirmed direct dial. |
| TKR Property Services | Howard L. Mandel, President (HPD contact on filings: Jordan Kurs) | **(718) 788-7900** | `channels.phone`, source `bmw:2026-09-29-nyc-residential-pm`, `phone_confidence: main-line`. Notes carry a second office line, (718) 788-7880. No `phone-verified` row in log.csv. |

Both numbers exist and are sourced; neither is a verified direct line. Expect a receptionist (55% of connects on Kenneth's recovered tape died at a gatekeeper, per maverick), so the gatekeeper line matters as much as the opener.

### Cold-call opener, Carollo (51 words)

```
Anthony, Kenneth Lionel with Auctus. HPD's public file still lists Carollo as managing agent on 24 buildings with expired registrations, six of them since September 2025, like 71-10 Kessel Street. Until those refile, the owner can't bring a nonpayment case. Is somebody already tracking those, or would the address list help?
```

### Voicemail, Carollo (48 words)

```
Anthony, Kenneth Lionel with Auctus, {callback_number}. HPD still lists Carollo as agent on 24 buildings with expired registrations, including 71-10 Kessel Street. Some may be sold. Any that aren't can't go to housing court for nonpayment until they refile. Call or text and I'll send the list. {callback_number}.
```

### Cold-call opener, TKR (52 words)

```
Howard, Kenneth Lionel with Auctus. HPD's public file still lists TKR as managing agent on 16 buildings with expired registrations, including 53 Boerum Place and 3178 Nostrand, both ended September 2025. Until those refile, the owner can't bring a nonpayment case. Is someone already on that, or would the address list help?
```

### Voicemail, TKR (53 words)

```
Howard, Kenneth Lionel with Auctus, {callback_number}. HPD still lists TKR as agent on 16 buildings with expired registrations, 53 Boerum Place and 3178 Nostrand Avenue among them. Some may have changed hands. Any that haven't can't go to court for nonpayment until they refile. Call or text and I'll send the list. {callback_number}.
```

### Gatekeeper line, both firms (20 words)

```
It's about HPD registrations on a few buildings you manage. Who handles those, and is he or she in today?
```

`{callback_number}` = Kenneth's own handset (the /dial console runs on it, Twilio is off the table), said slowly, twice. It is not written into this file on purpose. If the gatekeeper says "send an email," take the address and log it as `gatekeeper` with the email in the note; that email waits for the PO box like every other.

If Anthony or Howard says yes to the list, the list is a reply to their request. Send it after the PO box exists anyway, with the same signature, so nothing commercial leaves without the footer.

### Logging the calls (log.csv, same shape as the /dial rows)

Use /dial if it's up: it writes the row and sets `next_touch` from the disposition. By hand, append exactly this shape (format mirrors log.csv line 1021, `2026-08-28,The Agency Rutherford,call,contacted,,,...,[no-answer] t=21:00 No answer · via /dial`; dispositions and stage moves from `jarvis-ui/apps/web/lib/dialer.ts`):

```
2026-10-02,Carollo Management,call,sourced,contacted,,bmw:2026-07-14-njny-residential-pm-frontdesk,[voicemail] t=10:05 hpd-lapse-call-v1; HPD 24 lapsed of 89 (rerun 2026-10-02); vm main line 718-366-6636
2026-10-02,"TKR Property Services, Inc.",call,sourced,contacted,,bmw:2026-09-29-nyc-residential-pm,[gatekeeper] t=10:20 hpd-lapse-call-v1; asked for Howard Mandel; HPD 16 lapsed of 91; main line (718) 788-7900
```

Disposition → stage, per dialer.ts: `no-answer` none (retry +2d), `voicemail` contacted (+4d), `gatekeeper` contacted (+3d), `conversation` contacted (+7d), `meeting` meeting, `callback` contacted (+5d), `not-interested` lost, `bad-number` none, `dnc` lost + disqualify. For `no-answer` leave `to_stage` blank. The `hpd-lapse-call-v1` key in the note is what keeps phone results separable from the email arms.

### LinkedIn connection note, Jordan Platt (243 characters, no address needed)

```
Jordan, I pulled HPD's registration file for NYC managing agents. It still lists Kaled on three buildings expired since Sept 2024: 58 and 64 Third Ave, 82-15 141st St. Could be sold or stale. Happy to send the full 53-building list if useful.
```

human_voice.py check_voice: PASS (run as a body for dash/slop/phrase tells; LinkedIn has no gate). No LinkedIn URL for Jordan Platt is on file (BMW's 09-29 `linkedin_url` column is empty), so search "Jordan Platt Kaled" on LinkedIn and confirm the employer before sending. Manual send only, per CLAUDE.md §6. If he accepts before Tuesday, do not also send Angle 1 cold; reply in LinkedIn with the list offer instead.

## Fixing the address (manual Gmail sends only)

**The rule that shapes this fix.** `bin/outbound/gate.config.json` `physical_address` stays `null`. inbox.md carries Ultron's P0 "do NOT set physical_address before the fix" (brief `JARVIS/wiki/raw/agents/ultron/2026-09-28-auctus-autosend-cdp.md`). That brief's own same-day re-audit marks the forged-authorization P0-1 closed, but still lists four things that must be true before anyone sets the field (N-1 `--disable-extensions`, N-2 Chrome leak, N-4 `allow_abbrev`/PowerShell guard, R-1 OS-user split or written risk acceptance) plus a supervised dry-fire. Either reading lands in the same place: setting the field arms auto-send, and nobody has cleared it. So the address goes **in the Gmail signature of kenneth.lionel73@gmail.com only.**

**What counts.** FTC: the address "can be your current street address, a post office box you've registered with the U.S. Postal Service, or a private mailbox you've registered with a commercial mail receiving agency established under Postal Service regulations." No B2B exception. Up to $53,088 per violating email.

### Options checked 2026-10-02

| Option | Address | Price | Time to live | Confirmed? |
|---|---|---|---|---|
| **USPS PO Box, South Orange Post Office** | PO Box (number assigned at reservation), South Orange, NJ 07079. Office at 31 Vose Ave, 973-762-2872. Retail Mon-Fri 8:00-4:30, Sat 8:00-1:00; PO Box Online available at this office | **Not confirmed for this office.** USPS publishes no per-office price on its static pages; the location page is JS-rendered and returned nothing. National 2026 range for a Size 1 box (secondary source, The Letter Pilot): $21-$98 for 3 months, $31-$170 for 6 months. Call the office or read the price on the reservation screen | Reserve and pay online at usps.com/poboxes today. Then one visit "within 30 days," with the printed application and "2 forms of ID," to get keys. The box number exists at reservation; the box is registered when the counter activates it. Walkable from campus: live **Sat Oct 3 (8:00-1:00)** or Mon Oct 5 | Process: USPS primary. Hours/phone: USPS location listing via search. Price: no |
| Anytime Mailbox, South Orange | 4 S Orange Ave, South Orange, NJ 07079 (street address + box) | "Starting: $12.99/month" on the NJ locations page | Notarized USPS Form 1583 + 2 IDs, then AM screening, then the local operator approves. Online notary through Proof: "$25 notarization fee," connected "in seconds." **No published approval timeframe** | Price and notary fee: provider pages. Approval time: no |
| iPostal1 | NJ locations exist; no South Orange/Newark listing confirmed | From $9.99/month (Green, 30 items), $14.99 business address, higher for Select/Premium addresses | Form 1583 required; timing not confirmed | ipostal1.com returned 403; prices are third-party (Capterra, Shoeboxed reviews). Treat as unconfirmed |
| Earth Class Mail | Not checked this run | Not priced | Not checked | No |

**Recommendation: the USPS PO box at 31 Vose Ave.** It is the only option whose path to live is fully under Kenneth's control by Monday (reserve online today, walk over Saturday morning), while the virtual mailbox hangs on an operator approval with no stated clock; a 3-month Size 1 box also costs about what two or three months of the cheapest virtual plan does. Put "Auctus Systems & Ops" on the box application as a name receiving mail. If the counter visit can't happen before Tuesday, the conservative send moves, the phone lane doesn't.

**What `{mailing_address}` becomes.** Exactly one line, no street prefix, no "Box #":

```
PO Box <number>, South Orange, NJ 07079
```

**Gmail signature (Settings > General > Signature, kenneth.lionel73@gmail.com), four lines:**

```
Kenneth Lionel
Auctus Systems & Ops
PO Box <number>, South Orange, NJ 07079
Reply stop and I won't email again.
```

With that signature on, type each body below down to the ask and stop; Gmail appends the four lines. Don't type them twice. Replies in thread keep the signature (set "Insert signature before quoted text"), which is fine. If later sends go through the auto-send gate, the gate denies any body that does not contain the exact `physical_address` string, so the signature line and the config value must match character for character when that day comes.

## Angle 1: Conservative cold email (the free list)

Worked example, merge fields filled for Kaled. Merge fields: `{first_name}` Jordan, `{firm}` Kaled, `{count_word}` three, `{addresses}` 58 and 64 Third Avenue and 82-15 141st Street, `{end_clause}` all ending September 30, 2024, `{total}` 53, `{mailing_address}` the PO box line above.

**Subject:** three Kaled registrations HPD shows lapsed

```
Jordan,

A GoHighLevel agency answers your leasing line; we watch the HPD file, where 49,561 NYC buildings have been lapsed over a year and §325 bars rent recovery.

HPD still lists Kaled as managing agent on three of them: 58 and 64 Third Avenue and 82-15 141st Street, all ending September 30, 2024. Some may have been sold or renewed under another agent, and if so, ignore this.

If not, I'll send the list for all 53 buildings under Kaled, with registration IDs and end dates. Free, no call attached. Want it?

Kenneth Lionel
Auctus Systems & Ops
{mailing_address}
Reply stop and I won't email again.
```

*93 words body before the signature. CTA: reply "yes." human_voice.py CLI: PASS (run 2026-10-02, token footer). check_voice with a filled address and the gate's footer strip: PASS.*

### Follow-up 1 (reply in thread, +3 business days)

```
Jordan,

One more thing from the same file. 36 of the 53 Kaled registrations ended September 1 and still show unrenewed in HPD's public data. Most of those are likely sitting in HPD's processing queue, which is normal a month after the deadline. The list separates them from the three on Third Avenue and 141st Street that are a year past.

Want it?

Kenneth
```

*64 words. 36 re-confirmed 2026-10-02. human_voice: PASS.*

### Follow-up 2 (reply in thread, +5 business days after FU1)

```
Jordan,

Last note from me. The lead and window guard annual notices go out January 1 to 16 and are due back February 15; every unit that doesn't return one needs a visit. At 53 buildings that is the busiest six weeks of the year for whoever runs compliance.

The lapse list offer stands. Reply list and it's yours.

Kenneth
```

*60 words. human_voice: PASS.*

## Angle 2: Assertive cold email (the consequence + the price + two checked slots)

Same merge fields plus `{slot_1}` / `{slot_2}` from the slot table below. Best fit: firms with a double-digit lapsed count, where the stale-agent excuse covers less of the list.

**Subject:** rent on 64 Third Avenue

```
Jordan,

A GoHighLevel agency answers your leasing line; we watch the HPD file, where 49,561 NYC buildings have been lapsed over a year and §325 bars rent recovery.

Three of those list Kaled as managing agent: 58 and 64 Third Avenue and 82-15 141st Street, expired since September 30, 2024. Until each re-registers, the owner can't bring a nonpayment case or certify a violation.

I run a registration watch for NYC agents with 10 to 99 buildings, plus the January lead and window guard notice run. First cycle is $2,500 fixed.

Thursday October 8 at 10am or Friday October 9 at 2pm, 20 minutes?

Kenneth Lionel
Auctus Systems & Ops
{mailing_address}
Reply stop and I won't email again.
```

*107 words body before the signature. Slots shown are the Tue Oct 6 row. human_voice.py CLI: PASS. All four slot-row variants re-run through check_voice: PASS (115-116 words counted by the gate, cap 120).*

### Slot table (calendar verified 2026-10-02)

Source: Google Calendar connector, kdjzck.l@gmail.com primary, the only readable calendar. Committed blocks Oct 5-16, ET: Mon/Wed/Fri MATH1511 11:00-12:15; Mon/Wed PHYS1001 14:00-15:15; Tue/Thu ECON1403 12:30-13:45 and BITM2701 14:00-15:15; Tue PHIL1125 17:00-19:30; Oct 12-13 Fall Break, no classes; BITM Exam 1 week of Oct 5, tentative, date unknown. Nothing else. Every slot is a 20-minute call.

| Send date (7:45am ET) | `{slot_1}` | `{slot_2}` | FU1 goes (+3 bd) | FU1 slot | Check against blocks |
|---|---|---|---|---|---|
| **Tue Oct 6** | Thursday October 8 at 10am | Friday October 9 at 2pm | Fri Oct 9 | Tuesday October 13 at 10am | Thu first block 12:30. Fri only 11:00-12:15. Oct 13 fall break. Free |
| Wed Oct 7 | Friday October 9 at 2pm | Tuesday October 13 at 10am | Tue Oct 13 (skips Columbus Day) | Thursday October 15 at 10am | Fri only 11:00-12:15; Oct 13 fall break; Thu first block 12:30. Free |
| Thu Oct 8 | Tuesday October 13 at 10am | Wednesday October 14 at 9:30am | Tue Oct 13 | Thursday October 15 at 10am | Thu first block 12:30. Free |
| Fri Oct 9 | Tuesday October 13 at 10am | Wednesday October 14 at 9:30am | Wed Oct 14 | Friday October 16 at 2pm | Fri only 11:00-12:15. Free |
| Tue Oct 13 | Thursday October 15 at 10am | Friday October 16 at 2pm | Fri Oct 16 | re-check: Oct 19+ is outside the verified window | Free |

Two calls I made against the suggested pairs. Monday October 12 is Columbus Day: Kenneth is free, but a managing agent's principal may not be, so no slot or send lands on it; Wed Oct 7 and Thu Oct 8 use Tue Oct 13 instead, and the Mon Oct 12 send row became Tue Oct 13. The BITM exam, if it's in class time, sits Tue/Thu 14:00-15:15 and touches no slot; if it's scheduled outside class, the Thu Oct 8 10am slot is the one to watch.

**Caveat, 10 seconds, not a blocker:** the business calendar (kenneth.lionel73@gmail.com) and Calendly are not connected (Calendly API returns 401), so glance at the business calendar before sending. When a prospect takes a slot, strike it from every later row.

### Follow-up 1 (reply in thread, +3 business days; rerun the query that morning first)

```
Jordan,

I reran the HPD file this morning. 58 and 64 Third Avenue and 82-15 141st Street still show Kaled as agent and still show expired. If they've changed hands, tell me and I'll take them off. If they're still yours, that's rent nobody can sue for right now.

Tuesday October 13 at 10am, 20 minutes?

Kenneth
```

*58 words. human_voice: PASS. The first sentence is only true if the rerun happened; it takes 60 seconds with the one-shot command below.*

### Follow-up 2 (reply in thread, +5 business days after FU1)

```
Jordan,

Last one. January 1 to 16 your team mails lead and window guard notices to every unit across 53 buildings, and every one not back by February 15 becomes a unit visit. The $2,500 first cycle covers that run and the registration watch.

If the timing is wrong, say when and I'll come back then.

Kenneth
```

*58 words. human_voice: PASS.*

## Angle 3: LinkedIn post (ship-ready, unchanged)

```
49,561 NYC apartment buildings have gone more than a year without a valid HPD registration.

On every one of them, the owner can't take a tenant to court for nonpayment or certify a violation as fixed. Multiple Dwelling Law §325 holds up rent recovery until the filing lands.

Most managing agents running 10 to 99 buildings track registration in a spreadsheet and somebody's memory. It slips when a building changes hands, a contact leaves, or the September 1 renewal gets pushed to next week.

GoHighLevel agencies are selling these same firms an AI receptionist for the leasing line. The leasing line was never what stopped the rent.

The registration file is public. For any firm listed as managing agent, it shows every building, its registration ID, and the date it ran out.

I pulled it for a handful of agencies. One still shows three buildings lapsed since September 2024. Another shows one from November 2020, either a sale the file never caught up with or a building nobody refiled.

If you manage buildings in the city, comment LAPSE and I'll send your firm's list. Addresses, end dates, registration IDs. Free.
```

*191 words. Truncated preview cuts inside paragraph two, after the number and the consequence have both landed. No prospect named or identifiable. 49,561 is still a floor: today's pull returns 49,637 buildings ending on or before 2025-09-01.*

## Why these work

- **Angle 1: verifiability + loss aversion, then a concession (liking).** The opener contrasts a phone line with a government file; sentence two turns 49,561 into his three addresses, checkable on a .gov site in ninety seconds. "Some may have been sold... ignore this" names the borderline status out loud (les-00018), so it reads as a check with judgment. The ask is free and itemised (les-00008).
- **Angle 2: consequence as fact + price anchoring + choice framing.** No nonpayment case, no certification; $2,500 up front to qualify out shoppers; two named slots that now exist on a calendar.
- **Phone lane: the same proof, said in under 60 words, ending on a fork question.** "Is somebody already tracking those, or would the list help?" gives the principal a way to say yes without conceding a problem. The gatekeeper line names a topic (HPD registrations), not a pitch, which is what gets a receptionist to route rather than deflect to email.
- **Angle 3: authority borrowed from the statute + a reply token that self-filters.** "Comment LAPSE" echoes the post's own vocabulary (les-00009); every comment is a named firm Kenneth can pull with the query below.
- **Follow-ups add new evidence, not "bumping"** (les-00011).

## Recommended pick

**Today: the phone lane.** Carollo first (24 lapsed, the biggest number in the band), then TKR, then the LinkedIn note to Jordan Platt. Zero dependencies, and every call is logged under its own key so it can't muddy the email arms.

**Tuesday Oct 6, 7:45am: Angle 1, conservative, to Kaled.** Kaled's count is three; on a small count the stale-agent risk is a large share of the claim, so the variant that concedes it protects credibility, and the free list is the door Mercedes recommends: proof before price. Same morning, Gumley Haft, Matthew Adam and Blue Owl with their rotated openers, 10+ minutes apart.

**Alternate-use:**
- **Angle 2 (assertive):** lead variant for Carollo and TKR once bosch verifies a DM email or a call yields one. Also the switch arm if Angle 1 trips the kill metric.
- **Angle 3 (LinkedIn post):** Tuesday or Wednesday 7:30-8:30am ET, the week of the first sends.
- **Objection reply:** when a prospect answers "we're on Buildium, it already has AI" (below).

## Constraints that shaped the draft

- **Address lives in the signature, not the gate.** See "Fixing the address." This file never touches `gate.config.json`.
- **One merge token, one line.** `{mailing_address}` is the only unresolved token in either email body. `{callback_number}` in the voicemail is deliberately left as a token: Kenneth's handset number does not belong in a wiki file.
- **Batch sameness is a real gate failure.** Angle 1 sent word for word to four firms fails human_voice.py (59-71% shared 5-grams, max 30%). With openers rotated per firm, 4/4 PASS (re-run 2026-10-02). Angle 1 and Angle 2 to the same firm share 34% (re-measured today), so never send both to one firm.
- **Copy says "HPD still lists," never "you have lapsed buildings."** On an expired row the named agent is the agent as of that filing.
- **Carollo's count moved from 23 to 24** between the 10-01 and 10-02 pulls (spelling-variant consolidation across 9 variants, plus file updates). The phone script uses 24 because that is what he'll see if he checks today. Half of Carollo's 24 ended 2021 or earlier, so the scripts lead with a 2025 address (71-10 Kessel Street), where "sold" is the weaker excuse.
- **§325 phrased as a bar on recovery**, not a forfeiture; consequence lines quote HPD's own page.
- **No em or en dashes in any copy line.**
- **Lessons ledger.** les-00018, -00011, -00009, -00008 applied. les-00017 (open second-person with loss + cause) is not followed in the email opener because the GHL one-liner leads; the phone openers do follow it (second sentence is the loss).

## Rotated openers (one per firm, same distinction, gate-tested as a batch)

Required for any send beyond the first. Tested 2026-10-02 as a 4-message batch with the `{mailing_address}` footer: 4/4 PASS.

| Firm / DM / verified email (BMW 2026-09-29) | Opening line | HPD fact used in sentence two |
|---|---|---|
| Kaled Management Corp / Jordan Platt / jordan@kaled.com | A GoHighLevel agency answers your leasing line; we watch the HPD file, where 49,561 NYC buildings have been lapsed over a year and §325 bars rent recovery. | 3 of 53: 58 + 64 Third Ave, 82-15 141st St, ended 2024-09-30 |
| Gumley Haft / Daniel Wollman / dwollman@gumleyhaft.com | The GoHighLevel shops sell managing agents a receptionist for the leasing phone; my work is the HPD registration file, which shows 49,561 city buildings expired more than a year, each one barred from collecting rent under §325. | 2 of 61: 78 Leonard St (ended 2020-11-01), 325 East 72nd St (ended 2025-09-01) |
| Matthew Adam Properties / Ira Meister / imeister@matthewadam.com | You've probably been offered a GoHighLevel bot that books showings. I track something it has no data for: HPD registrations, where 49,561 NYC buildings sit over a year expired and §325 stops rent recovery until they're refiled. | 1 of 58: 12 West 18th St, ended 2023-09-01 |
| Blue Owl Management / Dion Fotopoulos / dion@blueowlglobal.com | GoHighLevel resellers pitch the front desk. I look at the statutory clock behind it, starting with HPD's file of 49,561 buildings more than a year past registration, where §325 holds up rent until the owner refiles. | 1 of 47: 49 West 24th St, ended 2024-09-30 |

Bodies (signature block from Gmail as above):

**Gumley Haft. Subject:** 78 Leonard Street on the HPD file
```
Daniel,

The GoHighLevel shops sell managing agents a receptionist for the leasing phone; my work is the HPD registration file, which shows 49,561 city buildings expired more than a year, each one barred from collecting rent under §325.

Two of them still name Gumley Haft as agent. 78 Leonard Street ended November 1, 2020, and 325 East 72nd Street ended September 1, 2025. Either could be a sale the file never caught up with.

I pulled every registration under your name, 61 buildings. Happy to email it over as a spreadsheet, no strings. Should I?
```

**Matthew Adam. Subject:** 12 West 18th Street registration
```
Ira,

You've probably been offered a GoHighLevel bot that books showings. I track something it has no data for: HPD registrations, where 49,561 NYC buildings sit over a year expired and §325 stops rent recovery until they're refiled.

One building on that list names Matthew Adam as managing agent, 12 West 18th Street, ended September 1, 2023. If it left your portfolio, the file is just stale.

The other 57 buildings under your name are clean or in this year's renewal queue. I can send the breakdown by address if that's useful. Interested?
```

**Blue Owl. Subject:** 49 West 24th Street
```
Dion,

GoHighLevel resellers pitch the front desk. I look at the statutory clock behind it, starting with HPD's file of 49,561 buildings more than a year past registration, where §325 holds up rent until the owner refiles.

Blue Owl shows as agent on one: 49 West 24th Street, ended September 30, 2024. Could be a building you no longer run.

Your other 46 are listed too, with end dates. If you'd like the sheet, reply and I'll send it today.
```

Gumley Haft, Matthew Adam and Blue Owl counts are from the 10-01 pull; rerun each the morning of send.

## Objection reply: "Buildium already has AI"

```
Fair, and at $62 a month Essential does include Buildium's AI Assistant. The Open API sits at Premium, $400 a month, and nothing on Buildium's pricing page mentions HPD registration.

What I'd hand you is narrower: the three Kaled buildings HPD still shows lapsed, then a watch on all 53 so the next one gets caught before September 1. It runs next to Buildium, not instead of it.

Want the list either way?

Kenneth
```

*74 words. human_voice: PASS (10-01). AppFolio Core swap for sentence two: "AppFolio Core excludes Realm-X and the API entirely; read-only access starts at Plus."*

## The Lapse List: real firms, real counts

Counts are buildings where HPD's Registration Contacts file names the firm as `Agent`, joined to Multiple Dwelling Registrations on `registrationid`, consolidated across spelling variants. "Lapsed >1 yr" = `registrationenddate` on or before 2025-09-01. "Ended 9/1" = ended 2026-09-01, not yet renewed in the public file (mostly processing backlog; never quote as delinquency).

| Firm (HPD agent contact) | Buildings | Lapsed >1 yr | Ended 9/1, unrenewed | Current | Pulled | Channel today |
|---|---|---|---|---|---|---|
| Carollo Management (Anthony Carollo) | 89 reg IDs | **24** | 44 | 22 | 2026-10-02 | phone, 718-366-6636 |
| TKR Property Services (Jordan Kurs / Howard Mandel, Brooklyn) | 91 | **16** | 3 | 72 | 2026-10-02 | phone, (718) 788-7900 |
| Turf Company (Evan Touhey, Brooklyn) | 63 | **6** | 31 | 26 | 2026-10-01 | not in pipeline |
| EWC Property Management (Kevin Swetsky, Staten Island) | 41 | **5** | 18 | 18 | 2026-10-01 | phone only |
| Kaled Management Corp (Jordan Platt) | 53 | **3** | 36 | 14 | 2026-10-02 | **verified email** + LinkedIn note |
| Gateway Arms Realty (Robert Fitzsimmons, Staten Island) | 72 | **3** | 19 | 50 | 2026-10-01 | phone + LinkedIn |
| Gumley Haft (Peter Mettham per HPD; DM Daniel Wollman per BMW) | 61 | **2** | 58 | 1 | 2026-10-01 | **verified email** |
| Matthew Adam Properties (Ira Meister, Manhattan) | 58 | **1** | 18 | 39 | 2026-10-01 | **verified email** |
| Blue Owl Management (Victor Holguin / Dion Fotopoulos, Astoria) | 47 | **1** | 44 | 2 | 2026-10-01 | **verified email** |

**Rerun result, 2026-10-02.** KALED: 53 registration IDs; lapsed rows are exactly 136898 (58 3 Avenue, Manhattan 10003), 141592 (64 3 Avenue, Manhattan 10003), 416283 (82-15 141 Street, Queens 11435), all ending 2024-09-30. Distribution 3 / 36 / 14, identical to 10-01. TKR: 16 lapsed (1 in 2015, 2 in 2022, 10 in 2023, 3 in 2025: 53 Boerum Place 378887, 75 Poplar Street 376339, 3178 Nostrand Avenue 365550). CAROLLO: 89 IDs across 9 spelling variants, 90 building rows; 24 lapsed, of which 6 ended 2025-09-01 (including 71-10 Kessel Street 926565, 10-45 115 Street 413418, 1912 Pilgrim Avenue 715710). Citywide floor: 49,637 rows ending on or before 2025-09-01.

**Rerun for any firm.** Replace `KALED` with a distinctive fragment of the firm name. The contacts endpoint throws intermittent 503s; retry.

Step 1, the firm's registration IDs:
`https://data.cityofnewyork.us/resource/feu5-w2e2.json?$select=registrationid&$where=type='Agent' AND upper(corporationname) like '%KALED%'&$limit=5000`

Step 2, which of those are lapsed over a year (paste the IDs, comma-separated, unquoted):
`https://data.cityofnewyork.us/resource/tesw-yqqr.json?$select=registrationid,boro,housenumber,streetname,zip,registrationenddate&$where=registrationid in(<ids>) AND registrationenddate<='2025-09-01T00:00:00'&$order=registrationenddate`

Both steps in one shot (Git Bash):
```
FIRM="KALED"; IDS=$(curl -s -G "https://data.cityofnewyork.us/resource/feu5-w2e2.json" --data-urlencode "\$select=registrationid" --data-urlencode "\$where=type='Agent' AND upper(corporationname) like '%${FIRM}%'" --data-urlencode "\$limit=5000" | python -c "import sys,json;print(','.join(sorted({r['registrationid'] for r in json.load(sys.stdin)})))"); curl -s -G "https://data.cityofnewyork.us/resource/tesw-yqqr.json" --data-urlencode "\$select=registrationid,boro,housenumber,streetname,zip,registrationenddate" --data-urlencode "\$where=registrationid in($IDS) AND registrationenddate<='2025-09-01T00:00:00'" --data-urlencode "\$order=registrationenddate"
```

## Date check: February 15 (carried from 10-01, settled at the primary)

The NYC DOH Annual Notice for use as of January 1, 2026 says "Deadline for return: February 15, 2026." HPD's ABCs of Housing p.21: "February 15: Deadline to Receive Annual Notice from Tenants." The tenant-facing "by February 16th" on HPD's lead page is one day of slack. Owner-facing copy says February 15.

## Ship checklist

Top to bottom. Kenneth owns every step; nothing here sends itself.

| # | Step | Owner | Time | Done when |
|---|---|---|---|---|
| 1 | Call Carollo, 718-366-6636, opener or voicemail above; gatekeeper line if a receptionist answers | Kenneth | 5 min, today 9:30-10:45 or 1:00-4:30 | Row appended to log.csv (or /dial logged it) with `hpd-lapse-call-v1` |
| 2 | Call TKR, (718) 788-7900, ask for Howard Mandel (fallback: Jordan Kurs); second line (718) 788-7880 | Kenneth | 5 min, today | Row in log.csv |
| 3 | Find Jordan Platt on LinkedIn, confirm Kaled as employer, send the 243-character note | Kenneth | 3 min, today | Request shows Pending |
| 4 | Reserve and pay for a Size 1 PO box at South Orange PO (31 Vose Ave) on usps.com/poboxes; note the price shown; print the application | Kenneth | 10 min, today | Confirmation email with box number |
| 5 | Walk to 31 Vose Ave with the printout + 2 IDs, get keys | Kenneth | 20 min, Sat Oct 3 8:00-1:00 or Mon Oct 5 | Keys in hand, box active |
| 6 | Set the 4-line Gmail signature on kenneth.lionel73@gmail.com with `PO Box <number>, South Orange, NJ 07079`. Leave gate.config.json null | Kenneth | 2 min | Test draft to yourself shows all four lines |
| 7 | Morning of send: rerun the KALED query; the three addresses still show | Kenneth | 1 min, Tue Oct 6 7:30am | Three rows returned |
| 8 | Glance at the business calendar for Oct 8 10am / Oct 9 2pm (and Oct 13 10am for FU1) | Kenneth | 10 sec | No conflict, or swap to the next row of the slot table |
| 9 | Send Angle 1 to jordan@kaled.com; then Gumley Haft, Matthew Adam, Blue Owl rotated bodies, 10+ min apart | Kenneth | 15 min, Tue Oct 6 from 7:45am | Four in Sent |
| 10 | Log each send: `2026-10-06,Kaled Management Corporation,email-sent,sourced,contacted,,bmw:2026-09-29-nyc-residential-pm,manual gmail; to=jordan@kaled.com; template=hpd-lapse-cons-v1; regs=136898/141592/416283` (same shape per firm); deals.json stage via lambo, not a hand edit | Kenneth / lambo | 5 min | Four rows in log.csv; stages read `contacted` |
| 11 | FU1 on Fri Oct 9, FU2 on Fri Oct 16, in thread, stop on any reply | Kenneth | 5 min each | Sent or thread handed to lambo |
| 12 | Post Angle 3 on LinkedIn | Kenneth | 2 min, Tue Oct 6 or Wed Oct 7, 7:30-8:30am | Live; LAPSE commenters queued for the query |
| 13 | Read the kill metric at 20 conservative sends | Kenneth / lambo | 5 min | Fewer than 2 replies → new sends switch to Angle 2 |

Kill metric (judgment thresholds, not benchmarks): at 20 conservative sends, fewer than 2 replies switches new sends to Angle 2; at 40 per arm, both under 5% retires the opener. Overriding all of it: bounce over 3%, any spam complaint, or 0 replies after 200 sends (`decisions/2026-09-28-auctus-email-auto-send.md`, check 2026-10-26).

## Remaining blockers

Only true blockers. The calendar is no longer one (checked, with a 10-second glance at step 8), and the phone and LinkedIn lane has none.

1. **Email cannot go until a registered mailing address exists. Owner: Kenneth.** Fix: steps 4-6 above (USPS PO box at 31 Vose Ave, keys Sat Oct 3 or Mon Oct 5, address in the Gmail signature). gate.config.json stays null until Ultron's preconditions (N-1, N-2, N-4, R-1, supervised dry-fire) are done.
2. **Verified DM emails exist for only 4 in-band firms; 20 conservative sends needs more. Owner: bosch.** Fix: enrich Carollo, TKR, EWC, Turf, Gateway Arms from HPD contact name + business address, writing to `areas/auctus/enrich/channels.json`. Today's calls can also produce an email; log it in the call note.

## Sources

Accessed 2026-10-02 unless marked.

1. **NYC HPD, Registration Contacts (`feu5-w2e2`).** https://data.cityofnewyork.us/Housing-Development/Registration-Contacts/feu5-w2e2. Rerun today for KALED (53 IDs), TKR PROP (91), CAROLLO (89).
2. **NYC HPD, Multiple Dwelling Registrations (`tesw-yqqr`).** https://data.cityofnewyork.us/Housing-Development/Multiple-Dwelling-Registrations/tesw-yqqr. Rerun today; citywide 49,637 rows ending on or before 2025-09-01.
3. **FTC, CAN-SPAM Act: A Compliance Guide for Business.** https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business. Address requirement (street, registered PO box, or CMRA box), no B2B exception, up to $53,088 per email.
4. **USPS, PO Boxes.** https://www.usps.com/manage/po-boxes.htm. Reserve and pay online; visit "within 30 days" with "2 forms of ID" for keys; "Prices differ depending on your location."
5. **USPS location listing, South Orange Post Office** (via search; the JS page returned no data to fetch). https://tools.usps.com/locations/details/1382226. 31 Vose Ave, South Orange NJ 07079-9998; 973-762-2872; retail Mon-Fri 8:00-4:30, Sat 8:00-1:00; PO Box Online available.
6. **The Letter Pilot, PO box costs 2026** (secondary). https://theletterpilot.com/guides/po-box-costs-2026. Size 1: $21-$98 (3 mo), $31-$170 (6 mo), $62-$340 (12 mo).
7. **Anytime Mailbox, New Jersey locations.** https://www.anytimemailbox.com/l/usa/new-jersey. South Orange, 4 S Orange Ave, "Starting: $12.99/month."
8. **Anytime Mailbox, application process.** https://service.anytimemailbox.com/support/solutions/articles/36000112638-how-does-the-application-process-work-. Notarized Form 1583 + 2 IDs, screening, operator approval; no timeframe stated.
9. **Proof (formerly Notarize), Anytime Mailbox.** https://www.proof.com/customers/anytime-mailbox. "$25 notarization fee"; notary "in seconds."
10. **iPostal1 pricing** (ipostal1.com returned 403; third-party only). https://www.capterra.com/p/234112/iPostal1/reviews, https://register.shoeboxed.com/blog/ipostal1-review. From $9.99/mo; business address from $14.99.
11. **Calendar, verified 2026-10-02 by JARVIS.** Google Calendar connector, kdjzck.l@gmail.com primary. Business calendar and Calendly not connected (Calendly 401).
12. **Ultron, Auctus auto-send CDP audit + re-audit.** `JARVIS/wiki/raw/agents/ultron/2026-09-28-auctus-autosend-cdp.md`; inbox.md P0 line. Why gate.config.json stays null.
13. **Auctus send gate.** `bin/outbound/human_voice.py` (CLI run today: conservative 1/1, assertive 1/1, 4-firm rotated batch 4/4 PASS), `bin/outbound/gate.config.json` (`physical_address: null`, untouched).
14. **Auctus pipeline.** `areas/auctus/lambo/deals.json` (Carollo 718-366-6636, TKR (718) 788-7900, Kaled 516-876-4800 + jordan@kaled.com), `areas/auctus/lambo/log.csv` (call row format, line 1021), `jarvis-ui/apps/web/lib/dialer.ts` (dispositions).
15. **BMW.** `JARVIS/wiki/raw/agents/bmw/2026-07-14-njny-residential-pm-frontdesk.csv` (Carollo, main-line); `JARVIS/wiki/raw/agents/bmw/2026-09-29-nyc-residential-pm.csv` (TKR, Kaled; no LinkedIn URL for Jordan Platt).
16. **NYC HPD, Register Your Property.** https://www.nyc.gov/site/hpd/services-and-information/register-your-property.page (via 10-01 run). Consequence language.
17. **NYC DOH Annual Notice; HPD ABCs of Housing.** https://www.nyc.gov/assets/doh/downloads/pdf/lead/lead-annual-notice.pdf, https://www.nyc.gov/assets/hpd/downloads/pdfs/services/abcs-of-housing-owners.pdf (via 10-01 run). February 15.
18. **NY Multiple Dwelling Law §325.** https://codes.findlaw.com/ny/multiple-dwelling-law/mdw-sect-325/ (via Mercedes 2026-09-21; not re-pulled).
19. **Buildium pricing.** https://www.buildium.com/pricing/ (live 10-01). **AppFolio pricing.** https://www.appfolio.com/pricing (via Mercedes).
20. **Mercedes, NJ/NY PM beachhead.** `JARVIS/wiki/raw/agents/mercedes/2026-09-21-njny-pm-beachhead.md`. Gap 2.
21. **Spotter, Sureflow diff + GoHighLevel decode.** `JARVIS/wiki/raw/agents/spotter/2026-09-28-sureflow-diff-gohighlevel-decode.md`. Ascent Digital as NJ/NY GHL partner.
22. **Aston, iteration 1.** `JARVIS/wiki/raw/agents/aston/2026-09-30-ghl-distinction-one-liner.md` (left unchanged).
