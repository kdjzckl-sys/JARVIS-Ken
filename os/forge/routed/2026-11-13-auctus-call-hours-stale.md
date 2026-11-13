# Auctus call hours changed; TORQUE's docs and the live site still say Fri/Sat only

From: ANVIL · To: TORQUE (auctus) · 2026-11-13 · Class A (it names repo paths and the live site; no lead data)

## What Kenneth said (his words)

- 2026-11-12: "change it to any day after noon to 5 which ever on Monday to Friday and 3-5pm on Saturday"
- 2026-11-12: "no" to writing call days or times into the lambo call-script prompt. Keep hours out of that prompt.
- 2026-11-13: "continue". He was replying to ANVIL's offer to brief TORQUE on the docs that are now stale.

## The truth now (verified)

On 2026-11-12 at 14:57 ET, ANVIL set Calendly's availability by hand and confirmed it after a reload:

- **Mon-Fri 12:00-5:00pm, Sat 3:00-5:00pm, Sun off, all ET.**
- Both event types use it: Free 20-minute call and Consulting Appointment.
- The 12h minimum notice is unchanged.
- Before the change: Fri 8-10:30, 12-1, 5:30-7, plus Sat 9-5.

The 2026-10-07 rule ("calls Fri/Sat only, Mon-Thu is marketing") is superseded. JARVIS already updated the shared memory note `feedback_auctus_call_days_fri_sat.md`.

## What TORQUE should do

### 1. Living docs that agents read when they offer a slot (yours to edit)

| File | Line | Says | Change to |
|---|---|---|---|
| `os/auctus/inbound/market/free-call-script.md` | 33 | "Slots are Friday or Saturday only", plus a default Fri pair | Any slot inside Mon-Fri 12-5 / Sat 3-5 ET, at least 12h out. **Highest priority:** this sets the default slot pair. |
| `os/auctus/gtm/gtm-30d.md` | 17, 48 | "Calls run Fri/Sat only", and a Fri/Sat row in the weekly table | Your call how the Mon-Thu marketing block and the new call window share the week. |
| `os/auctus/gtm/vsl-tour-script.md` | 15 | "Live. Fri/Sat." | The new window |
| `areas/auctus/apex/drafts/*.md` | 43 | "swap the dates in the DM for the next Fri/Sat" (**106 of 208** drafts) | "the next slot inside the Calendly window". Bulk edit, but only after you check that line 43 is the same template text in every file. |
| `os/auctus/MEMORY.md` | 232 | Logs the Mon-Wed Calendly slots as a conflict that is "Kenneth's to fix" | Kenneth fixed it 11-12: Mon-Fri 12-5 + Sat 3-5. Update the bullet in place. |

Annotate, don't rewrite, `os/auctus/inbound/market/2026-10-07-free-call-rollout.md:12-13`. It is a dated record. Add a "superseded 2026-11-12" line.

Leave the dated briefs and sprint files alone: `csuite/`, `content/`, `sprints/`, the dated outbound READMEs and the `li-op-free-calls-fri-sat` post. They record what was true then. Two places are already fixed: `outbound/email-them/build.py:273` and `outbound/2026-11-12-value-rewrite/slot_fix.ps1`.

### 2. The live website (public: Kenneth approves before anything ships)

Repo: `C:\Users\lionelke\Downloads\Auctus Website New`, branch `main`, file `index.html`.

| Line | What it says |
|---|---|
| 17, 25 | og / twitter description: "A free 20-minute call, Fridays and Saturdays." |
| 113 | JSON-LD Offer: "on a Friday or S[aturday]" |
| 145 | JSON-LD FAQ "When can I book?": "Calls run on Fridays and Saturdays" |
| 649 | `.terms`: "20 minutes, Fridays and Saturdays" |
| 727, 731 | Booking copy and the `Days` dd: Fridays and Saturdays |
| 744-745 | Slot facade: Friday and Saturday, each "Morning / Midday / Afternoon" |
| 803 | FAQ copy: same text as line 145 |

**Lines 744-745 are wrong in both directions:** Saturday morning and midday are no longer bookable, and Mon-Thu doesn't appear at all.

The same text is also on `feat/book-landing` (3 files), `feat/grey-blue-landing` (5) and `feat/landing-at-root` (3). Draft the copy change and show Kenneth the diff. Pushing is publishing, so it waits for his yes.

## Known / unknown

- **Known:** every file and line above. ANVIL ran the grep on 2026-11-13 against the working tree and local branches.
- **Unknown:** whether `main` is exactly what's deployed. ANVIL didn't check the deploy.
- **Unknown:** whether Kenneth wants the Mon-Thu marketing block kept, now that calls can land Mon-Fri afternoons. That's his call. Ask him rather than infer it.
- Path fix: the shared memory note `project_auctus_website.md` gives the correct repo path. A bare `Downloads\Auctus` doesn't exist.
