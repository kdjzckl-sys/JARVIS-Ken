# Masterpiece pass: copy and conversion review (2026-10-18)

**Scope:** the visible copy on the branch worktree `C:/Users/lionelke/Downloads/auctus-site-preview`: `/`, `/course`, `/tuesday-test` and `/newsletter/`. Findings only; nothing was edited. Every NEW line below was run through `bin/slop/score.py` and scores **0.0 clean** (scratch file `cr_newlines.txt`).

## 1. The 5-second test (hero only)

What a Tri-State owner takes away today, from eyebrow, H1 and subhead:
- "Someone who saves me time and grows revenue." The H1 does its job.
- They don't learn **what** he does or **how**. The subhead's specifics are jargon: "growth operator", "proprietary software", "where your time and margin leak".
- The eyebrow, "Service-as-a-Software", is vendor jargon. The Buyer advisor flagged it as a hang-up for the brokerage owner.

**Option A (recommended).** Keep the H1, which is short, finance-literate and Kenneth's voice. Make the subhead concrete.
- Eyebrow: `AI that does the work · Tri-State first, nationwide`
- H1: `Take back the hours. Grow the top line.` (unchanged)
- Subhead: `I put AI to work on the jobs that eat your week, like answering new leads and building the Monday report. Each install is tied to a number you already track, so you can see whether it worked.`

**Option B.** Lead with the mechanism.
- H1: `AI that does the work you keep doing by hand.`
- Subhead: `For owner-run businesses in any industry. I find the job that costs you the most hours or the most leads, then install the fix inside the tools you already use.`

**Recommendation: A.** The H1 already carries the outcome. Most of the gain is in the subhead, which names two jobs every owner recognises and says how they'll know it worked. It also retires "I stay accountable for the number they move" (see §4).

## 2. Line edits, ranked by conversion impact

| # | Page / section | OLD | NEW |
|---|---|---|---|
| 1 | / hero eyebrow | Service-as-a-Software · Tri-State first, nationwide | AI that does the work · Tri-State first, nationwide |
| 2 | / hero subhead | Auctus is a growth operator for owner-run businesses in any industry. I install AI workflows and proprietary software where your time and margin leak, and I stay accountable for the number they move. | I put AI to work on the jobs that eat your week, like answering new leads and building the Monday report. Each install is tied to a number you already track, so you can see whether it worked. |
| 3 | / What we install H2 | Three tools. Two outcomes. | Three things I install. Each one moves a number. |
| 4 | / Who you'll talk to | You'll talk to Kenneth Lionel, the founder. He builds every system himself and studies mathematical finance at Seton Hall, which is why the work starts from your numbers. | You'll talk to me, Kenneth Lionel, the founder. I build every system myself. I'm also studying mathematical finance at Seton Hall, so the work starts from your numbers. |
| 5 | / FAQ question | Do you work outside New York and New Jersey? | Do you work outside the Tri-State area? |
| 6 | /course hero meta | Lessons arriving weekly · Modules 1 and 2 first | Lessons are being recorded now · Modules 1 and 2 first |
| 7 | /tuesday-test "Do it yourself" | …Lessons are arriving weekly. | …The lessons are being recorded now. |
| 8 | / Who, "No hand-offs" card | Nothing gets passed to someone you've never met. The call, the build and the run sit with one person. | Nothing gets passed to someone you've never met. From the first call to the running system, it's one person. |
| 9 | / Who, "Easy to work with" card | You sign the agreement, pay by card and approve each piece of work in one client portal. Sign-in is a one-time email link. | You sign and pay in one client portal, then approve each piece of work there. Sign-in is a one-time email link. |
| 10 | / Who, "Fixed fees" card | Every step is scoped before it starts and approved by you. Never hourly, never open-ended. | Every step is scoped and approved by you before it starts. Never hourly. |
| 11 | / FAQ "When can I book?" | Calls run on Fridays and Saturdays, booked at least 12 hours ahead. | Calls run on Fridays and Saturdays. Book at least 12 hours ahead. |
| 12 | / newsletter list | three bare "→" glyph lines after each issue | drop the glyphs from the text, or mark them `aria-hidden`. They are the page's only slop hit (emoji_bullets 3.0) |
| 13 | / Book, no-JS placeholder | The calendar loads here. | Loading the calendar. |
| 14 | /course "Rather have it done?" body | The course is for doing it yourself. If you'd rather hand it off, I do free 20-minute calls on Fridays and Saturdays. Bring the list from the Tuesday Test and I'll tell you which step is worth handing off first. If none of them are, I'll say that too. | The course is for doing it yourself. Rather hand it off? Bring the list from the Tuesday Test to a free 20-minute call, and I'll tell you which step is worth handing off first. If none of them are, I'll say that too. |
| 15 | /newsletter/ hub intro (`bin/newsletter/build.py`) | …gives you a way to check it in your own shop that week — without hiring anyone. | …gives you a way to check it in your own shop that week, without hiring anyone. |
| 16 | /newsletter/ hub (build.py) | No gated PDFs, no lead magnets, no drip sequence. | Nothing is gated, and there's no drip sequence. |
| 17 | /newsletter/ hub (build.py) | I add you by hand — no list-broker, no third party, no resale. | I add you by hand. Your address never goes to a list broker or anyone else. |
| 18 | /newsletter/ issue blurbs (build.py ISSUES) | em dashes in issues 05, 06, 03 and others | swap each " — " for a comma or a full stop. The hub's em-dash rate is 18.5/1k against a 3.0 limit, and that is the whole 58.6 slop score |

**Keep as is (strong):**
- H1 "Take back the hours. Grow the top line."
- "An operator, not a vendor." and its body.
- "Four steps, each agreed before it starts. You can stop after any of them."
- "Find the hours and the revenue worth going after first."
- "If there's nothing worth fixing, I'll say so, and that still counts as a good call."
- The whole Tuesday Test body.
- The course hero line "Every one of them drafts. None of them sends."

## 3. CTA audit

| Page | Label | Destination | Role |
|---|---|---|---|
| / | Book a call (nav) | `#book` (on-page Calendly) | primary |
| / | Book a free 20-min call → (hero) | `#book` | **primary** |
| / | Read The Bottleneck (hero, ghost) | `#newsletter` | secondary |
| / | Subscribe by email → | `mailto:kenneth@…` (no form backend) | secondary |
| / | All issues → | `/newsletter/` | tertiary |
| / | Open the calendar | Calendly `strategy-call`, `utm_campaign=site-book` | fallback |
| / | Book a free 20-min call → (close) | `#book` | primary |
| /course | Book a call (nav) | Calendly, `utm_campaign=course` (external, unlike `/`'s `#book`) | primary for the business |
| /course | Start with the Tuesday Test → | `/tuesday-test` | **page primary** (top of funnel; correct) |
| /course | Download the starter folder ×2 | `/course/operators-stack-starter.zip` | secondary |
| /course | Book a free 20-min call → | Calendly | closing ask |
| /course | Subscribe by email / Read the issues | mailto / `/newsletter/` | secondary |
| /tuesday-test | Book a free 20-min call | Calendly, `utm_campaign=course-tuesday-test` | **primary** |
| /tuesday-test | See the course | `/course` | secondary |

**Verdict.** Each page has one clear primary action, and the ghost/solid hierarchy is right.

**The biggest conversion leak isn't copy.** Every booking CTA lands on Calendly slug `kenneth-lionel73/strategy-call`, which opens a page titled "Consulting Appointment". The page promises a "free 20-min call", so the promise and the landing page disagree at the moment of commitment. Fix: create the free 20-minute event, update `bin/auctus/booking.py BOOK_BASE`, and regenerate the links. That's Kenneth's step. The copy can't fix it.

## 4. Honesty audit

1. **"I stay accountable for the number they move"** (hero subhead). It's vague enough to read as pay-on-results, the same Buyer flag that was fixed on "stays on until it does". Replaced in edit #2. If an accountability line is wanted anywhere: `I report on the number they move, every month the system runs.` (slop-clean)
2. **"Lessons arriving weekly"** (/course, /tuesday-test). No lesson is recorded yet; recording starts the week of 10-26. That's a cadence promise the page can't keep today. Edits #6 and #7.
3. **"No … lead magnets"** (/newsletter/ hub). The same week, the LinkedIn post runs a "comment TUESDAY and I'll DM it" mechanic for the Tuesday Test. Edit #16 removes the contradiction.
4. **"The first three clients get the Diagnostic at 50% off"** (/ FAQ). True today, but it's a counted offer. The line has to come off the site the day the third is used. Track it, per MEMORY 10-18.
5. **"which is why the work starts from your numbers"** (Who). A soft causal claim from studying finance to the work. Acceptable, and edit #4 softens it to "so".
6. **Clean:**
   - No client, testimonial or result claims anywhere.
   - Capability lines ("Inquiries answered in minutes", "The Monday report builds itself") describe what an install does, not results claimed.
   - No price figures in visible text.
   - No "website" and no "automation agency".

## 5. Consistency across `/`, `/course`, `/tuesday-test`

**Voice.**
- `/` mixes third person ("Auctus is…", "He builds…") with first person ("I install", "I'll say so").
- `/course` and `/tuesday-test` are consistently first person.
- Fix: edits #2 and #4 make `/` first person throughout.

**Positioning.**
- All three agree on owner-run, any industry, Tri-State first, and the free 20-minute Fri/Sat call.
- Only `/` carries the "Service-as-a-Software" eyebrow. Edit #1 aligns it with the "AI that does the work" line now used in the posts.

**Nav.**
- `/`: What we install · How it works · Where we work · Newsletter · Book a call. No Course.
- `/course`: What we install · How it works · Course · Newsletter · Book a call. No Where we work.
- `/newsletter/` (built file on the branch): still the OLD nav, Services · How it works · **Pricing** · Operator · Insights. build.py's 10-17 change fixes it on the next rebuild.
- Recommend one nav everywhere: **What we install · How it works · Course · Newsletter · Book a call**.

**Footer.**
- Course sits after Newsletter on `/` and after How it works on `/course`.
- Pick one order: Services · How it works · Course · Insights · Newsletter · Contact · Client login.

**Offer.**
- The 50% first-three line is only in `/`'s FAQ. That's right; per the charter it lives in the FAQ only.
- The call description is identical across pages.

**Booking UTM.**
- `/` books on-page (`#book`), while `/course` and `/tuesday-test` link out to Calendly.
- Fine. Each carries its own campaign tag, so attribution holds.

## 6. Slop scores (visible text, `bin/slop/score.py`)

| Page | Score | Driver |
|---|---|---|
| `/` | **45.0 [slop]** | emoji_bullets 3.0 vs 2.0, all from the three bare "→" glyph lines in the newsletter list. Wordiness reported, not scored: "there is" ×2, "your office" |
| `/course` | **0.0 clean** | n/a |
| `/tuesday-test` | **0.0 clean** | wordiness reported only: "it is" ×2, "lands" |
| `/newsletter/` | **58.6 [slop]** | em_dash_rate 18.5/1k vs 3.0. The intro, the subscribe note and most issue blurbs come from `bin/newsletter/build.py` ISSUES, so the fix goes in build.py, not the HTML |

Every proposed NEW line, 22 lines scored together, comes out at **0.0 clean**.

## The 5 copy changes that most move it toward masterpiece

1. **Hero subhead (edit #2).** Make it concrete and first-person: "I put AI to work on the jobs that eat your week…". It retires the jargon and the pay-on-results whiff in one line.
2. **Eyebrow (edit #1).** "AI that does the work". Drop "Service-as-a-Software" from the public page.
3. **Who you'll talk to (edit #4).** Make it first person, which fixes the voice split across the page and answers the look-him-up moment plainly.
4. **Course cadence (edits #6 and #7).** "Lessons are being recorded now". Don't promise a weekly cadence before the first lesson exists.
5. **Newsletter hub (edits #15-18, in build.py).** Strip the em dashes and the "no lead magnets" line. It's the worst-scoring page in the set, and the first one the hero's secondary CTA sends people to.

**Outside copy, but bigger than any line above:** the booking link opens "Consulting Appointment". Until the free-call event exists, every CTA on every page lands on the wrong promise.
