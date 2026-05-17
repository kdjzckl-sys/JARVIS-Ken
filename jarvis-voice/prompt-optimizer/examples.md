# Examples

Before/after pairs showing how Prompt Optimizer OS compresses rough requests.

---

## 1. Messy coding request

**Before:**
> So I have this React app and I want to like add a dark mode toggle thing to it, you know the usual stuff where it remembers your choice when you come back, and also it should not flash white when the page loads because that's annoying. Make it look clean. Use whatever works.

**After — Optimized Prompt:**
Add a dark mode toggle to the React app.
- Persist choice in `localStorage` under key `theme`.
- Apply theme on initial HTML render to prevent FOUC (inline script in `index.html`).
- Toggle button in top-right of layout; uses Tailwind `dark:` classes.
- Files to edit: `index.html`, `src/App.tsx`, `src/components/ThemeToggle.tsx` (new).
- Acceptance: refresh preserves theme; no white flash; toggle switches instantly.

**Ultra-Compressed:**
Add dark mode toggle to React app. Persist in localStorage `theme`. Inline script in `index.html` to prevent FOUC. Tailwind `dark:`. New `ThemeToggle.tsx`.

---

## 2. Business strategy request

**Before:**
> I want to figure out how my SaaS startup can grow faster, we're stuck at like 20k MRR and I think there's something we're missing about acquisition or maybe pricing or onboarding. Help me think through it.

**After — Optimized Prompt:**
Diagnose growth bottleneck for B2B SaaS stuck at $20k MRR. Analyze acquisition, pricing, and onboarding as candidate blockers. Output:
1. Top 3 likely bottlenecks ranked by impact.
2. One 30-day test per bottleneck (hypothesis, metric, success threshold).
3. Recommended sequencing.
Tone: senior operator. Max 400 words.

**Ultra-Compressed:**
B2B SaaS at $20k MRR. Rank top 3 growth blockers (acquisition/pricing/onboarding). Give one 30-day test each + sequencing. <400 words.

---

## 3. PRD request

**Before:**
> Write me a PRD for a new feature where users can like share their workout with friends and friends can react and stuff, you know like a feed but for fitness people.

**After — Optimized Prompt:**
Write a PRD for a workout-sharing social feed in a fitness app.
Sections:
- Problem & user
- Goals + non-goals
- User flow (post → feed → reactions → comments)
- Core features (post composer, reactions, comments, privacy controls)
- Data model (Post, Reaction, Comment, FriendEdge)
- API surface (endpoints + auth)
- Acceptance criteria
- Out of scope
Length: 1.5–2 pages. Tone: senior PM.

**Ultra-Compressed:**
PRD: workout-sharing social feed. Cover: problem, goals/non-goals, user flow, features (post/reactions/comments/privacy), data model, API, acceptance, out-of-scope. ~2 pages, senior PM tone.

---

## 4. Essay/writing request

**Before:**
> I need to write something about why discipline matters more than motivation for my newsletter, my audience is young entrepreneurs, make it punchy and not boring, like it should feel personal but also smart.

**After — Optimized Prompt:**
Write a newsletter essay: "Why discipline beats motivation."
- Audience: young entrepreneurs (20–30).
- Tone: personal, punchy, sharp.
- Structure: hook → core argument → 2 short anecdotes → 3 actionable habits → 1-line close.
- Length: 500–650 words.
- No clichés ("hustle harder", "grind", "no excuses").

**Ultra-Compressed:**
Newsletter essay "Discipline > motivation" for young entrepreneurs. Personal/punchy. Hook → argument → 2 anecdotes → 3 habits → close. 500–650 words. No hustle clichés.

---

## 5. Research request

**Before:**
> Can you research the AI agent market for me, I want to know who the main players are and what they're doing differently, also size of the market and where it's going.

**After — Optimized Prompt:**
Research the AI agent market.
Deliver:
1. Top 8 players + 1-line differentiator each.
2. Market size (current) and 3-year projection with sources.
3. 3 directional trends with evidence.
Source rules: cite primary or tier-1 sources only (Gartner, a16z, company filings, founder posts). Include URLs. Flag any estimate vs. confirmed figure. Max 600 words.

**Ultra-Compressed:**
Research AI agent market. Top 8 players + differentiator, market size + 3yr projection, 3 trends. Tier-1 sources only with URLs. Flag estimates. <600 words.
