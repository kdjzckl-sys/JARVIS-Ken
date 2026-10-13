---
tags: [alt-ego, notebook]
---

# Features

Status: `idea` → `scoped` → `building` → `shipped` · or `killed`
New feature: `Alt+T` → **Feature**. Newest on top under its world.

← [[00 Home|Home]]

---

## Astra — Know Yourself



## Higher-Self — Build Yourself

### Job + internship postings, tailored by archetype and stage
- **World:** Higher-Self
- **Status:** idea
- **Problem:** The reveal tells someone who they are, then Higher-Self hands them a course list. Nothing points at a real opening they could apply to this month, so "builds your life around it" stops short of their actual life.
- **The feature:** Live postings under the Career-outlook block on Courses. Archetype picks the fields, career stage picks the level (internship or job), location narrows it. Every card says why it's there ("Sage: research, analysis, consulting") and links to the employer's own posting.
- **Already built:** `ARCHETYPE_CAREER_TRACKS` in alt-ego-app.html maps all 12 archetypes to 3 career areas each, and `careerOutlookForArchetype()` already ranks the course catalog against it. Postings reuse the same map. The 4 Forage job simulations are the bridge: do the JPMorgan sim, see JPMorgan's open internships.
- **Stage, not age:** The filter is one tap: Student · First job · Established · Changing careers · Coming back. Not age, for three reasons:
	- The app has no age field. Birth date is the only signal, and it's optional now.
	- Age-targeted job ads are legal risk. The ADEA protects 40+ and bars job ads that signal an age preference, and Facebook settled in 2019 and pulled age targeting from job ads over exactly this. A user choosing "internships" is fine. Us hiding roles from a 45-year-old is not. Get a lawyer's read before age touches ranking.
	- Age only does eligibility: 16 and 17 year olds (Terms allow 16+) see only postings open to minors.
- **For 25–40 (the target, decided 10-13):** "Internship" means returnships and paid career-changer apprenticeships, not campus programs. Those sit under the Coming back and Changing careers stages. Bugatti is pulling the first ~40 verified postings into os/altego/job-feed/.
- **Archetype caveat:** The engine's primary is right about half the time on synthetic users (46–54%), the secondary about 21%. Rank on the fit-check-confirmed primary when there is one, give the secondary a small weight, and always show a "change track" control.
- **Sourcing, cheapest first:**
	1. Hand-picked postings in a JSON file, tagged with the existing area tags + stage. An agent refreshes it weekly and I approve.
	2. Public APIs once people click: Greenhouse and Lever company job boards (no key), USAJobs, Adzuna. No LinkedIn or Indeed scraping.
	3. Later: ground the archetype-to-field map in O*NET's RIASEC interest codes (public Dept. of Labor data) instead of a hand-written 12-row table.
- **Why it matters for beta:** First thing in the app that pays off outside the app, a reason to come back weekly, and the strongest hook for older users (Platform entry below). Gives Higher-Self a number: posting clicks per active user.
- **Smallest version that proves it:** ~40 hand-picked postings (20 internships, 20 jobs) plus the stage tap, rendered under Career-outlook. Two weeks of clicks. Proposed kill line: under 10% of users who reach Higher-Self click one.
- **Open:** Link out only, or ever apply through us? Link out for now. Handling applications moves us toward being an employment agency, which is a different legal posture.
- **Added:** 2026-10-13 · drafted by PRISM from Kenneth's ask



## Brotherhood — Prove Yourself



## Platform — spans worlds

Onboarding, accounts, profile, mobile, anything that isn't one world's.

### Getting older users onto the web app
- **World:** Platform. The channel half lives in [[03 Marketing|Marketing]].
- **Status:** idea
- **Problem:** Every way in is built for 18–24: Instagram reels, gym-split memes, a dark cinematic UI. The person who most needs "who am I, and what next" (stuck in the wrong career, after a divorce, kids gone, retiring) never sees it. If they do land, it doesn't read as made for them.
- **Target, decided 2026-10-13: 25–40.** Career changers: phone-first, on LinkedIn and Instagram, want the job feed. 45+ (Facebook, laptop, email, meaning over jobs) is parked until this cohort shows up in the numbers.
- **Product side:**
	- The stage tap from the job feed also changes copy and examples. "Changing careers" and "Coming back" get work and family examples, not campus and the gym.
	- Readable mode: light theme and larger type. Career-card meta is 10px uppercase with wide letter-spacing today, the first thing a 50-year-old on a laptop can't read.
	- Keep the time promise. The landing says about 10 minutes, the measured intake was ~25. Cut it or change the claim; an older user won't forgive the gap.
	- Birth chart stays optional and after the reveal (already on the GTM ship branch). Astrology up front costs credibility with a skeptical 40-year-old.
	- Web stays a full product. Nothing on desktop pushes "download the app."
- **Channel side:** LinkedIn company page (kit built 10-07, page still not created as of 10-10), career-change communities (r/careerguidance, r/findapath), podcast guest spots, and a "send this to the friend who hates their job" share after the reveal so the users we have recruit the 25–40 ones. Ferrari is mapping this channel by channel (os/altego/marketing/2026-10-13-career-changers-25-40.md). Lead with the job feed: "find work that fits who you are" lands at 35. "Discover your archetype" alone doesn't.
- **Why it matters for beta:** 10M web users by Dec 2027 doesn't come from one age band, and older users are the ones the job feed helps most.
- **Smallest version that proves it:** Add an age band (not birth date) and the stage tap to signup analytics so we can see who comes in today. privacy.html needs a line covering it first. Then one LinkedIn post and one Instagram post with career-change copy pointing at the web app, and compare completion rate for 25–40 against under-25.
- **Added:** 2026-10-13 · drafted by PRISM from Kenneth's ask



---

## Killed

Ideas you dropped and why, so you don't have them again in three months.

- 
