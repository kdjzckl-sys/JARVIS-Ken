# Alt. Ego: what PRISM and Kenneth did, 2026-10-03 to 10-04

Live: https://www.alt-ego.org   (app: /app)   [Render; old URL altego-backend.onrender.com still serves but sign-in there now fails]
Branch: beta/friends-2026-10-05 (Alt.-Ego- repo). Render service: altego-backend.

## Shipped

- **Deployed for real.** Prod Neon migrated and seeded (12 tables, 12 courses). Google OAuth client (identity scopes only, Published). Render blueprint on Starter. Live smoke: sign-in 18/18, browser 14/14.
- **Sign-in is Google only.** Email/magic link is off (no mail provider); the sign-in screen hides the email box automatically.
- **No AI key, $0.** Mentor and readings use the built-in scripted/rule-based fallback. Scoring is deterministic and never needed AI. A free third-party LLM was declined: Mentor input is user data (Class A) and privacy.html promises Anthropic. Path later = Anthropic startup credits, or a ratified decision + no-train provider + privacy rewrite.
- **One logo everywhere.** The leaping figure + ALT. EGO on landing (nav, hero, footer) and app (sign-in, entry, nav, mentor, error screen). Apple clarity pass: wordmark caps 30% -> 44% of the mark (readable at nav size), heavier small-size mark, "Chasing Greatness" as real text. Files: assets/brand/logo-compact.svg, logo-mark-small.svg.
- **Landing fixes.** Removed the false "email, no password" claim, the pre-beta waitlist (button was clipped on phones), the old "A Universe of Becoming" tagline. Contrast failures 13 -> 0. Ending is now "The first wave is open" + Begin.
- **Dev controls hidden.** "Restart Demo" (wipes the phone + signs out) and the "Events" debug pill no longer show to users. Add ?debug=1 to the URL to see them.
- **Copy de-slopped.** Landing (a1da410) and the whole friend path (39c2690): 0 em dashes, CTA "Start free". Two false strings fixed: "Chart source: mock" and "Stored locally on this device only".
- **Readable on phones** (d71513c). Every step of the test checked at 360/375/414 px + iPhone engine: ~100 findings per phone -> 0.
- **No fake data for real users** (2dfa4ba, live 19:24). New users start at Phase 1 with no invented to-dos, commitments or names. The Power Hexagon is seeded from their archetype. The full Origin Report shows on the report screen and stays readable any time under Astra -> Origin Report. Developer "Settings" tab hidden.

## Verified

- Full journey automated end to end (entry -> birth -> chart -> 8 prompts -> dilemmas -> reveal -> all 4 worlds), Chrome + iPhone engine, 0 errors.
- On the LIVE site with a throwaway signed-in user: profile saves to the database, and signing in from a second device restores it ("Welcome back"). Test user deleted after.
- Heavy headline font in the iPhone test = a Windows test-tool bug (ignores variable font weights). Real iPhones render it light.

## Still yours

1. Send the link to friends (by hand).
2. DONE 10-04: Render Auto-Deploy is On Commit; pushes to the beta branch go live on their own.
3. DONE 10-04: AUTH_SESSION_SECRET, ADMIN_TOKEN, Neon password all rotated.
4. After launch: create the read-only metrics role (MONDAY-CHECKLIST step 8), then daily `npm run metrics:beta`.
5. Entity (staged, not filed): Delaware C-corp + 83(b) within 30 days of founder stock, at the FIRST of: a program says yes / any money / any paying user. Questions for a CPA: os/altego/entity/formation-questions.md. Do you already have an entity? Tell PRISM.

## Where things live

- Landing learning layer: os/altego/landing-lab/ (probe.mjs, readout.mjs = live funnel, LEDGER.md findings L-01..L-09)
- Logo work: os/altego/brand-lab/ (refine.js, review sheet)
- End-to-end test: os/altego/beta-launch/e2e-intake.mjs (local, or E2E_PROD=1 against live)
- Open landing items: show the real product (reveal screenshot in a phone frame), page length. Brotherhood screens still carry a few em dashes (deeper world copy not de-slopped yet).
