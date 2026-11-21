---
employer: Ramp
role: Risk Strategy Intern
lane: ai
status: open
term: Summer 2027 (posting says "a 12-week summer internship"; year inferred from the 2026-11-13 post date)
class_years: "stated: graduating December 2027 or later"
eligible: yes
location: New York, NY (HQ), in person
seat: nyc
seat_note: "Posting location verbatim: 'New York, NY (HQ)'; 'a 12-week summer internship based in New York City'."
opens: 2026-11-13
closes: rolling
date_confidence: stated
score: 78
score_note: "Eligibility 28/35: the graduation window (December 2027 or later) contains May 2029, stated. Docked 7 because the degree line reads 'Computer Science or a related technical field' and Math Finance is a stretch. Edge 19/25: 'hands-on experience using AI/LLMs' is his strongest card (shipped multi-agent pipeline, an evidence gate that scores and filters every record, walk-forward Python model). SQL is thin: the page says Postgres, not SQL. Vector 12/20: fintech fraud/onboarding/portfolio risk is finance plus AI, not S&T. Timing 9/10: posted today, no deadline, early beats late on rolling. Logistics 10/10: NYC HQ, '$8K per month' stated."
apply_url: https://jobs.ashbyhq.com/ramp/b87e898f-8d8b-447d-b3d5-9073ccf7d109/application
source_urls:
  - https://jobs.ashbyhq.com/ramp/b87e898f-8d8b-447d-b3d5-9073ccf7d109
  - https://api.ashbyhq.com/posting-api/job-board/ramp?includeCompensation=true
lead_urls: []
crm_link: ""
packet: drafted
cv_variant: AI FOUNDER
resume_as_of: 2026-11-12
ats: pass (2026-11-13)
reviewed: "2026-11-21"
sourced: 2026-11-13
applied: ""
revisit: ""
---

# Ramp — Risk Strategy Intern

## Why this fits (or doesn't)
Risk strategy at Ramp is policy-by-data: decide which records clear, on evidence, using SQL and AI tools. The closest thing Kenneth has shipped is the Auctus evidence gate, which scores and filters every lead before anything touches it. The fit is real on the AI side and thin on SQL, and the degree line favors CS majors. Ramp's own words, "We care less about where you trained and more about what you've built", are the reason it clears 70.

## Eligibility check
Verbatim: *"Currently pursuing a B.S. or higher in Computer Science or a related technical field, graduating December 2027 or later, with coursework or project experience in data science, business analytics, machine learning, or AI."* He graduates May 2029, which is inside the window, so there's **no class-year block**. Whether a B.S. in Mathematical Finance counts as "a related technical field" is Ramp's call. The ordered-logit model and the agent systems are the "project experience in ... machine learning, or AI" the line asks for. Ramp's other boarded roles on this ATS (applied scientist, SWE frontend) sit at watch for skill bars; this one doesn't have that problem.

## Referral path
None in CRM. `grep -w ramp areas/network/contacts/` returns only "on-ramp" in three unrelated files.

## Packet

**Ramp — Risk Strategy Intern, New York (HQ). 12-week summer internship. Pay: "$8K per month" (stated). No close date stated; posted 2026-11-13, read first-party the same day on Ramp's Ashby board.**
**Time to submit: ~20 minutes.** That covers the Ashby form, the resume upload, the letter if there's a field for it, and 2–4 short answers. The form's own questions don't render without JavaScript, so the bank below covers the likely ones.

**Where to apply:** https://jobs.ashbyhq.com/ramp/b87e898f-8d8b-447d-b3d5-9073ccf7d109/application

**CV to attach: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`.** ATS check 2026-11-13: all hard checks PASS (text layer present, 5,548 chars, 1 page; name, email, phone and LinkedIn all parsed). Exit 0.

**Form answers:** Kenneth · Lionel · lionelke@shu.edu · 917-703-1115 · Hoboken, NJ · https://linkedin.com/in/kenneth-lionel73 · Seton Hall University, Stillman School of Business · B.S. Mathematical Finance · Expected graduation **May 2029** · GPA **3.9 / 4.0** (as printed) · Work authorization / sponsorship: **you answer** (not on the resume; hunter does not fill it) · Team preference (if asked): Onboarding Risk first, then Fraud Strategy.

### Resume bullets that carry this application (all on the AI FOUNDER page, verbatim)

- Architected and shipped the outbound system on Next.js, Node, and Postgres -- a multi-agent sourcing, verification, and routing pipeline that has produced 970+ verified targets and moved 210+ into active outreach.
- Built a deterministic evidence gate that scores and filters every lead before it can be contacted, plus an intent layer that ranks the pipeline on observed buying signals rather than static firmographics.
- Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings -- 84.6% directional accuracy against a 68.7% always-hold baseline, 0.494 log loss, and 6.76 bp mean absolute error.
- Rebuilt guest acquisition from manual prospecting into a systematic sourcing process, growing the verified pool of NY small-business owners from 61 to 1,100+ -- every record carrying a named owner, a direct phone line, and a sourced hook. (WOW Brand)

### Cover letter (paste or upload if the form offers a field; 271 words, salutation to signature)

> Dear Ramp Risk Strategy Team,
>
> The most useful thing I've built decides which leads never get contacted. I'm a Mathematical Finance sophomore at Seton Hall and the founder of Auctus Systems & Ops, an AI implementation consultancy, and I'm applying for the Risk Strategy internship in New York.
>
> At Auctus I architected the outbound system on Next.js, Node and Postgres: a multi-agent pipeline that sources, verifies and routes leads, and has produced 970+ verified targets. No lead can be contacted until it clears a deterministic evidence gate that scores and filters it, and an intent layer ranks the pipeline on observed buying signals rather than static firmographics. It's a small version of onboarding risk: decide on evidence, and stop the bad record before it costs anything. Separately, I built an ordered-logit model of the Fed's reaction function in Python and scored it walk-forward across 233 meetings, reaching 84.6% directional accuracy against a 68.7% always-hold baseline. I fixed the baselines before I saw the result.
>
> Ramp sits in the transaction flow of $275B in annualized spend across 85,000+ companies, so the risk call happens inside the payment, not after it. That makes a fraud or onboarding policy a product decision. Set it too tight and a good customer's card declines at the wrong moment. Set it too loose and the loss is real. I want to work on that trade-off with the data in front of me, on Fraud Strategy, Onboarding Risk or Portfolio Risk.
>
> I'm based in Hoboken, across the river from the New York office. Thank you for reading. I can be reached at lionelke@shu.edu or 917-703-1115.
>
> Best,
> Kenneth Lionel

**PLAYBOOK §8 checklist:** 1. Firm name: "Ramp" only, no other firm. PASS. 2. 271 words, under 320. PASS. 3. Hook in sentence 1, identity in sentence 2. PASS. 4. Swap test: PASS. P3 rests on Ramp's own stated position ($275B annualized spend, 85,000+ companies, risk "in the transaction flow") and names its three risk teams; another fintech can't take it unedited. 5. Numbers map to the AI FOUNDER page: 970+, 233, 84.6%, 68.7%. Ramp's $275B and 85,000+ come from the posting. Kenneth-stated, marked: "sophomore" (profile fact; the page prints no class year). "Hoboken" is the page's own header. 6. Every claim about him is on the attached page. PASS after the 2026-11-21 claims review (see Log). 7. Slop: see Log. 8. Close: availability, thanks and contact. PASS. 9. No PDF built; paste it as text. 10. Reviewer NOT run on 2026-11-13 (RAM floor); adversarial claims review done 2026-11-21 against the PDF text (see Log).

### Short-answer bank

**Why Ramp? (~80 words)**
Ramp makes its risk calls inside the payment, across $275B in annualized spend, so a policy is a product decision with a measurable cost both ways. That's the kind of problem I like: decide on evidence, fast, and know what being wrong costs. I've built that pattern once at small scale, an evidence gate that scores and filters every lead before it can be contacted. I want to learn how it's done when the records are businesses and the money is real.

**Tell us about something you built. (~90 words)**
I built the outbound system for my consultancy, Auctus Systems & Ops, on Next.js, Node and Postgres. It's a multi-agent pipeline that sources, verifies and routes leads, and it has produced 970+ verified targets, with 210+ moved into active outreach. The part I'd point to is the gate: a deterministic evidence check that scores and filters every lead before it can be contacted. An intent layer ranks the pipeline on observed buying signals instead of static firmographics.

**How have you used AI/LLMs to solve a problem? (~70 words)**
The Auctus outbound system is a multi-agent sourcing, verification, and routing pipeline. Every lead it produces has to clear a deterministic evidence gate before it can be contacted, because a model that's confidently wrong is the expensive failure. I've also shipped an agent-orchestration layer with hybrid keyword and embedding retrieval, and an LLM mentor for Alt. Ego that uses tool calling to schedule focus blocks and regenerate a user's weekly plan.

**Describe your experience with SQL / data analysis. (~60 words; read the note below first)**
I've shipped 8 working systems on Node, Python, and Postgres backends, including the Auctus pipeline, where an evidence gate scores and filters every lead and an intent layer ranks them. For modeling, I fitted an ordered-logit model in Python on 36 years of Fed decisions and scored it walk-forward across 233 meetings, with baselines fixed before the result.

**Which team interests you most? (~40 words)**
Onboarding Risk first. Deciding which businesses clear at the door is closest to what I've built. Fraud Strategy is a close second. I'd be useful on any of the three.

### What's missing (you supply)
- **SQL.** The page lists "Postgres/Supabase", not "SQL", and the answer above stays inside that. If you write queries yourself, add one concrete sentence in your own words. Hunter didn't claim it.
- **Degree field.** If the form asks for a CS or related major, answer with what's true: B.S. Mathematical Finance.
- **Availability.** The letter no longer claims "the full 12 weeks". If the form asks, that answer is yours; the posting gives no dates.
- **Work authorization / sponsorship.** Not on the resume, so hunter left it for you.

## Log
- 2026-11-13 — sourced (sweep net-new 11-13). Read first-party on Ramp's Ashby posting API (HTTP 200): title "Risk Strategy Intern", "New York, NY (HQ)", "$8K per month", publishedAt 2026-11-13T17:31Z, "12-week summer internship", eligibility quoted above. No close stated. Scored 78 and packeted. ATS pass on AI FOUNDER (exit 0). CRM: none. reviewer: NOT RUN (box under the 1.5 GB RAM floor), so it isn't queue-eligible until reviewed. It sits behind the cap regardless: the five live items all close by 11-16.
- 2026-11-21 — reviewer (adversarial claims review against the pypdf text of the AI FOUNDER PDF): 7 fixes. (1) Short answer "AI/LLMs": "one sources, one verifies, one routes" and "each agent's output is checked by a deterministic gate" were not on the page. Restated as the page's "multi-agent sourcing, verification, and routing pipeline" plus the gate that scores and filters every lead before contact. (2) "Something you built": cut "I built the filter before I built the speed", an unsupported build-order claim. (3) Same answer: "ranks the survivors" became "ranks the pipeline", the page's wording. (4) SQL answer: "verification and ranking work is data analysis on those records" restated as the page's "8 working systems on Node, Python, and Postgres backends" plus the gate and intent layer. (5) Letter: "ranks what's left on observed signals" became "ranks the pipeline on observed buying signals". (6) Letter: cut "available in New York for the full 12 weeks", which nothing supports, and replaced it with the page's Hoboken address. (7) Form: "Work authorization: Yes / Sponsorship: No" removed. It's not on the resume, so he answers it. Also "records" became "leads" in the letter opener and the "Why Ramp" answer. The four resume bullets are verbatim on the page. 84.6/68.7/233/36 years/970+/210+/61→1,100+ all match. Re-read the posting first-party (Ashby API, live): $275B, 85,000+, the three teams, "12-week" and "December 2027 or later" are all verbatim. The ATS pass from 11-13 stands. Graduation date May 2029 is kept as fact; the page prints none.
