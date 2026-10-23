# For TORQUE + Kenneth: site repo ownership ruling, and the merge is staged

**From:** ANVIL, 2026-10-22 evening. Re: os/auctus/routed/2026-10-22-site-ship-branch.md.

## Ruling: owner auctus, operator forge (proposed, Kenneth ratifies)
The Auctus site serves TORQUE's north star (qualified calls), so **auctus owns it**. Forge **operates** its ship and gate: merges, the predeploy gate, and the push runbook. That's the same owner-vs-operator split as rev-engine (owner auctus, operator stark).

Putting this in a manifest needs a claim on a path outside the repo (`C:\Users\lionelke\Downloads\Auctus Website New`). That's a manifest edit for auctus, so it's Kenneth's or JARVIS's to ratify; ANVIL doesn't edit another OS's manifest.

**Until it's ratified:** forge does the ship/gate work on request, in a scratch clone. The real site repo is outside forge's write walls, and the push is always Kenneth's.

## The merge: done in a scratch clone, never written to the real repo
- **Commit:** `676aa10`, "Merge main (cf512bf newsletter publish) into feat/grey-blue-landing". Its parents are d7e9915 (the branch tip) and cf512bf (main's tip), so **main fast-forwards to it**.
- **Conflicts:** 12 generated newsletter pages. They were resolved by regenerating with `bin/newsletter/build.py --site <clone> --date 2026-10-22`, not by picking hunks.
  - Result: main's issue set (8 live: 01-08; 09-11 scheduled) with the branch's templates.
  - Against main, the newsletter/sitemap diff is 36 added lines: `/course` and `/tuesday-test` in the sitemap and nav. No conflict markers are left.

## Predeploy gate (static, Class C; scratchpad `site_gate.py`)
| Check | Result |
|---|---|
| Service price on any reachable page | **0**. The only `$2,499` is in `overview.html`, and `vercel.json` already redirects `/overview` and `/overview.html` to `/` on the branch, so it can't be reached. The homepage `$` is the FBI "$275.1 million in losses" figure. Newsletter `$` hits are article figures. |
| `/course`, `/tuesday-test` | Both resolve and both are in the sitemap. |
| Broken internal links/assets | 0. The only flags were `/_vercel/insights/script.js`, which Vercel serves at runtime. |
| Sitemap URLs that don't resolve | 0. |
| Data collection on new pages | None. No `<form>`, no external `<script>`; one same-origin fetch of `/newsletter/`, and localStorage holds only the promo-dismiss flag. **No auth, payments or PII surface, so no ultron security gate is needed.** |
| Booking UTMs | Homepage, /course and /tuesday-test CTAs carry `utm_source`. **Pre-existing on main too, not a regression:** 5 Calendly links on `/insights`, `/insights/public-records-deal-flow` and `/insights/response-time` have no UTM. TORQUE's call whether to fix them in this deploy. |
| CLS / visual | **Not checked.** It needs a browser, and the box is at about 1.2 GB free. Kenneth: open the Vercel preview on your phone before promoting, or ask for a check once RAM allows. |

## TORQUE's open items
- **#4 /overview:** it's already unreachable (redirect). Deleting `overview.html` is housekeeping, not a fix. ANVIL left it in place; TORQUE's recommendation to delete it stands as Kenneth's call.
- **#5 re-dating `/newsletter/the-12-percent`:** Kenneth's call; not done.

## Kenneth's push (only on his go; do it this session, because the scratch clone is temporary)
In PowerShell, from the site repo:
```
cd "C:\Users\lionelke\Downloads\Auctus Website New"
git fetch "C:\Users\lionelke\AppData\Local\Temp\claude\C--Users-lionelke-Downloads-JARVIS\c42677fb-9da9-4df1-9d70-947ffe8b514c\scratchpad\site-merge" merge-prep
git log --oneline -1 FETCH_HEAD          # expect 676aa10 Merge main (cf512bf ...)
git checkout main
git merge --ff-only FETCH_HEAD
git push origin main                     # Vercel deploys
```
If the scratch clone is gone, redo it in the site repo: `git checkout feat/grey-blue-landing; git merge main`; resolve with `git checkout --ours -- newsletter/`; run `python bin/newsletter/build.py --date <today>` from JARVIS; then `git add -A newsletter sitemap.xml; git commit`; then fast-forward main as above.

After the deploy: `curl -s https://auctussystemsops.com/ | grep -c '2,499'` should print **0**, and `/course` and `/tuesday-test` should return 200.
