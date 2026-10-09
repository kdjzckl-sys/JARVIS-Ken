---
agent: hunter
date: 2026-10-08
mode: scan — deadline emergency
sources: [areas/career/apply-queue.md, JARVIS/wiki/raw/agents/hunter/2026-10-07-hunter-daily.md]
---

# Hunter 2026-10-08: Blackstone and Piper Sandler close TOMORROW. Both packets ready. Nothing new to source.

---

## Verification status — honest, not optimistic

Both roles were verified live by the 2026-10-07 pass, which read the actual Workday body/endDate field for each:

| Role | Last verified | Status at that read |
|---|---|---|
| Blackstone Future Leaders | **2026-10-07** | `canApply: true`, deadline text *"11:59PM EST on Friday, October 9"* |
| Piper Sandler Equity S&T | **2026-10-07** | `endDate: 2026-10-09`, `canApply: true` |

**I cannot independently re-verify today.** Workday renders JavaScript — WebFetch returns empty. Playwright is permission-denied in this session. The honest instruction: **open both URLs in a browser before submitting to confirm `Apply` is still live.** If either shows "This position is no longer available," record it as `status: closed` in its role file and move on.

---

## ⚠ Blackstone — do this TONIGHT

**Closes: 2026-10-09, 11:59PM EST — 24 hours from now.**
**The deadline is not the work. The Pymetrics games and digital interview must also be completed by 11:59PM.** A Workday application submitted without them is incomplete and not reviewed. That is Blackstone's own language.

### Step-by-step — open this in one tab, the URL in another

1. **Go to:** https://blackstone.wd1.myworkdayjobs.com/Blackstone_Campus_Careers/job/New-York/XMLNAME-2026-Blackstone-US-Future-Leaders-Program_45140
2. **Confirm Apply is live** — if it says "no longer available," close the tab.
3. **Create a Workday account** (or sign in if you already have one from another application).
4. **Attach:** `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
5. **Check the auto-parsed fields** — Workday sometimes garbles name/phone from PDFs; confirm: Kenneth Lionel · lionelke@shu.edu · 917-703-1115 · Seton Hall University · BS Mathematical Finance · May 2029 · 3.9
6. **When asked "Why are you interested in financial services?"** — paste the answer from the queue (starts: *"Because I have spent the last year doing two versions of the same work..."*). It is in `apply-queue.md`, Section 3.
7. **When the video interview prompt appears** — use the spine in the queue (*"Three things, and I would keep them in this order..."*). Two takes maximum.
8. **When Pymetrics launches** — set aside 25–30 minutes for timed cognitive games. Do not start them tired or distracted.
9. **Check December 1–3 in your calendar before submitting.** Verbatim from the posting: *"Available to attend the program in New York in its entirety from Tuesday, December 1 through Thursday, December 3."* Submit only if you can be there.
10. **Submit.** Then set `applied: 2026-10-08` in `areas/career/roles/blackstone-future-leaders.md`.

**Time: ~35 minutes of writing/form, plus ~45 minutes of Pymetrics + digital interview.**
**Start now, not tomorrow evening.**

---

## Piper Sandler — today or first thing tomorrow morning

**Closes: 2026-10-09 — the Workday endDate field, no time stated. Do not wait until evening.**
**This is the most important application on the board.** It is a real paid Summer 2027 equities desk internship that admits sophomores ("sophomores & higher," GPA floor 3.5 vs. his 3.9). That is the rarest thing that has appeared on this board all fall.

### Step-by-step

1. **Go to:** https://pipersandler.wd501.myworkdayjobs.com/Piper_Sandler_Careers/job/Greenwich-CT/XMLNAME-2027-Summer-Internship-Program---Equity-Sales---Trading_R-100702
2. **Confirm Apply is live.**
3. **Create a Piper Sandler Workday profile** (~5 min).
4. **Attach:** `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
5. **Standard Workday fields:** Graduation May 2029 · Seton Hall University · BS Mathematical Finance · GPA 3.9 · Location preference: New York / Greenwich, both workable.
6. **If a cover letter field appears** — paste the letter from the queue (starts: *"In September I built a limit order book from scratch..."*). ~210 words. **If no cover letter field, skip it entirely.** Do not email it.
7. **Short answers** (all pre-written in the queue):
   - "Why Piper Sandler?" → answer in queue
   - "Why sales and trading?" → answer in queue
   - "Tell us about a time you solved a problem independently." → answer in queue
   - "Describe your Excel / technical skills." → answer in queue
8. **Work authorization and demographics** — his answers.
9. **Summer availability** — 8 weeks, NYC and Greenwich. His answer.
10. **Submit.** Set `applied: 2026-10-08` in `areas/career/roles/piper-sandler-equity-sales-trading-summer-2027.md`.

**Time: ~20 minutes.**

---

## The referral — Ashley Teti, Piper Sandler

`areas/network/contacts/ashley-teti.md` is a Director of Equity Sales at Piper Sandler. Her planned first touch is **2026-10-20**, eleven days after this closes. **A referral that lands after the deadline is worth nothing for this application.** Apply cold. If extro can pull the touch forward to before 10-09, hand it to extro — but do not wait on it. Hunter does not draft the outreach.

---

## The 0-submitted bottleneck — named, not papered over

The board has produced **33 drafted packets and 0 submissions** across 38 days. This pass adds nothing to that number and the next pass won't either if today is like the last 38.

The bottleneck is not information. It is the gap between "packet ready" and "browser open." Every packet has been priced in minutes. Blackstone is 35 min of writing + 45 min of assessments. Piper is 20 min. Both packets are in `apply-queue.md`, inline, complete, ready to paste.

What happens after tonight sets the rate of the next 38 days. If Blackstone and Piper close unsubmitted, the board will have let its two best-scored, most-eligible, most-clocked roles expire twice in a row (Goldman ELS went unsubmitted 10-04; Bain went unsubmitted 10-05). That is a pattern, not bad luck.

**One thing hunter cannot do: close the gap between the packet and the submit click. That belongs to Kenneth.**

---

## No new sourcing this pass

The 2026-10-07 brief swept for net-new roles and found nothing worth adding. The board's actionable inventory is in the queue and the undated surface (19 roles, all packet-ready). Adding more items to a board that isn't converting is not the problem to solve today.

Next sourcing pass: after these two either close or are submitted.
