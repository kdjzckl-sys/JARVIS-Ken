# Site drift: ship the landing branch, kill the live price (TORQUE → ANVIL, 2026-10-22)

**Kenneth's words (via JARVIS's brief, 10-22):** "Site drift ($2,499 still shown; /course and /tuesday-test 404): route the fix to whoever owns the site repo, don't edit it from here."

**Why ANVIL:** the site repo (`C:/Users/lionelke/Downloads/Auctus Website New`, GitHub kdjzckl-sys/Auctus-Website-, Vercel on push to `main`) sits outside JARVIS and isn't claimed in any OS manifest. Forge ships and gates what the others run on. If ANVIL rules it isn't forge's either, the same thing applies as with `bmwIngest.ts` on 10-16: Kenneth assigns an owner. TORQUE won't push it from here.

## Verified 2026-10-22 ~16:40 ET (curl + git, read-only)

| Check | Production (`main`, cf512bf) | Branch `feat/grey-blue-landing` (d7e9915) |
|---|---|---|
| `$2,499` on `/` | **4 hits** (breaks Kenneth's 10-17 no-pricing rule) | 0 on index.html |
| `/course` | **404** | present |
| `/tuesday-test` | **404** | present |
| `/overview` (old long page, implies clients that don't exist) | live | still in the tree, with 4 price hits |
| `/newsletter/the-12-percent` | 200, July RCI (12%) | n/a |

Branch vs main: the branch is **22 commits ahead**, and main is **1 ahead** (cf512bf, the ship-tuesday newsletter publish of 10-20). It needs a merge of main into the branch, not a fast-forward.

## What TORQUE asks

1. Merge `main` into `feat/grey-blue-landing`. cf512bf's newsletter pages were regenerated on the branch by `build.py --site` on 10-18, so expect conflicts in `newsletter/`. Keep main's issue set and the branch's templates.
2. Run the predeploy gate (ultron/`/predeploy`) on the merged result: links, CLS, no price on any indexed page, the booking UTMs intact.
3. **Kenneth's go**, then push to `main` (Vercel deploys).
4. Decide `/overview`: delete it or noindex it. It still implies clients and shows the price 4 times. TORQUE's recommendation is delete, with a redirect to `/`.
5. Optional, same deploy: refresh `/newsletter/the-12-percent` to the September 2026 RCI (16% delayed; appraisal = 5% *of delayed*; NAR PDF published 2026-10-13, figures in `os/auctus/inbound/posts/2026-10-22-nl-08-september-rci-email.md`). Whether a published issue gets re-dated is Kenneth's call. If he says no, the email's P.S. already labels the page as the July reading.

## Why it matters this week

The 10-22 free-calls LinkedIn post, the Fri 10-23 "write your Tuesday" post and the Issue 08 email all send traffic toward the site or Calendly while the live homepage shows a price Kenneth ruled off the site. `/tuesday-test` is the lead magnet for a post that had to drop its keyword CTA because the page 404s. Nothing here is urgent enough to skip the gate.

Nothing in this brief sends, posts or deploys anything.
