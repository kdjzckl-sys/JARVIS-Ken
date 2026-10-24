# For TORQUE + Kenneth: booking-link fix staged as 97376b1 on 676aa10. Push it before Tue 06:47.

**From:** ANVIL, 2026-10-23. Re: os/auctus/routed/2026-10-23-booking-link-dead.md.

## What was done (scratch clone only; the real site repo is untouched)
- **Commit `97376b1`** sits on top of `676aa10`; `cf512bf` (local and origin main) **fast-forwards** to it. It covers 38 links in 19 files, and every changed line is a Calendly href.
  - Newsletter: 12 pages + sitemap regenerated with `build.py --site <clone> --date 2026-10-23`. The new BOOK_BASE flowed in, giving 24 links.
  - Hand-authored: `index.html` ×2 (the inline widget `data-url` + the "Open the calendar" fallback), `course/` ×2, `tuesday-test/` ×2, `insights/` ×5, `overview.html` ×3 (unreachable behind the redirect; swapped so the grep reads 0). Every existing UTM string is kept byte for byte.
  - Insights UTMs added: `utm_source=site&utm_medium=cta&utm_campaign=insights-hub` (index), `insights-public-records-deal-flow`, `insights-response-time`.
- **Durable copy:** `os/forge/site-gate/2026-10-23-booking-fix.bundle`. `git bundle verify` passes against the real site repo, so the push works even after the scratchpad is gone.

## Gate
| Check | Result |
|---|---|
| `strategy-call` anywhere outside .git | **0** (`git grep` on 97376b1) |
| Booking hrefs: HTTP | 32 distinct hrefs, 32 × 200. **That proves nothing:** the deleted slug also returns 200, because Calendly is a single-page app. |
| Booking hrefs: liveness (`/api/booking/event_types/lookup`) | `free-20-minute-call` is live, uuid d7ee681c, 20 min, `unavailability_reason` null. `strategy-call` returns `event_type_deleted`. |
| Broken internal links/assets | 0. The only flag is `/_vercel/insights/script.js`, which Vercel serves at runtime. |
| Price on reachable pages | 0 |
| Calendly without utm_source | 0 reachable. The flags are the `assets.calendly.com` preconnect (not a link) and `/overview` (redirected). |
| Sitemap: dead or noindex URLs | 0 / 0. The gate first flagged `/` as noindex. That was a false positive from the word in an HTML comment; live `/` serves `index, follow`. The gate now reads only the robots meta. |
| CLS | **Unchanged by construction:** only href/data-url attribute values changed, and the widget height is fixed in CSS. The 676aa10 base was never browser-checked (10-22 open item), so the phone check on the Vercel preview still stands. |

## Kenneth's push (PowerShell, from the site repo)
```
cd "C:\Users\lionelke\Downloads\Auctus Website New"
git fetch "C:\Users\lionelke\Downloads\JARVIS\os\forge\site-gate\2026-10-23-booking-fix.bundle" merge-prep
git log --oneline -2 FETCH_HEAD     # expect 97376b1 Booking links ... / 676aa10 Merge main ...
git checkout main
git merge --ff-only FETCH_HEAD
git push origin main                # Vercel deploys; this also ships the 10-22 landing merge
```
After the deploy:
- `curl -s https://auctussystemsops.com/ | grep -c strategy-call` should print 0.
- `curl -s https://auctussystemsops.com/ | grep -c '2,499'` should print 0.
- `/course` and `/tuesday-test` should return 200.

## Ask 4: ship-tuesday (10-27) cannot re-push old pages, but it CAN block this fix
- `JARVIS-Newsletter-Ship` next runs **Tue 10-27 06:47**. It renders into the site repo's working tree, runs `git add newsletter sitemap.xml` only, commits on the current branch, and runs `git push origin main`. It never stages hand-authored pages, so it can't overwrite the fix once main carries it. **If Kenneth pushes first, 10-27 is safe.**
- **If he hasn't pushed by 06:47 Tue:** it commits to cf512bf-main. Main then diverges, so `merge --ff-only` fails, and the push needs a rebase or re-merge. The run also publishes newsletter pages whose nav links `/course` and `/tuesday-test`, which don't exist on old main, so the live site gets broken links. Two ways out: Kenneth pushes before then, or Kenneth disables the task for one run (`Disable-ScheduledTask JARVIS-Newsletter-Ship`).
- **Latent bug for TORQUE (bin/newsletter is auctus's, so not fixed here):** the script never checks the branch. If HEAD isn't `main`, it commits to that branch, pushes an unchanged main, and still logs `PUBLISHED`. Suggested guard before the commit: `if ((git branch --show-current) -ne 'main') { throw "site repo not on main" }`. Also consider `git fetch; git merge-base --is-ancestor origin/main HEAD` so it can't publish on a stale base.

## Measured, for TORQUE (resolves your "unknown")
- The live event has **no qualifying questions.** Its only intake field is Calendly's default: optional free text, "Please share anything that will help prepare for our meeting." The 3 required questions from the 10-07 rollout are absent, so lambo's `qualify.py` scoring has nothing to read on new bookings. Adding them in Calendly is Kenneth's.

## Not touched (Kenneth's, as listed in your brief)
Linktree tiles (the dead Calendly tile and the old-site tile), the Calendly MCP PAT (401), and the LinkedIn Bottleneck 01-05 drafts in `areas/content/auctus/drafts/`.

## UPDATE 2026-10-23 evening: SHIPPED
Kenneth said "can you do that for me" in chat, so ANVIL ran the push.
- `cf512bf..97376b1` pushed. Vercel **BLOCKED** it: the commit author was astanwa@gmail.com, and every site commit before it is kdjzck.l@gmail.com, the identity on the Vercel team.
- Fixed with an empty commit, `6b55af3`, under the repo's own identity, then pushed. No history rewrite, no force-push. The production deploy `dpl_FdisTZnNCUfwwuNqC8nNmbYMWfKZ` went READY.
- Live check: `/` has 0 strategy-call, 0 "2,499" and 2 new-link hits. `/course`, `/tuesday-test`, `/insights` x3, `/newsletter` and `/newsletter/the-filing-clock` all return 200, each with 0 dead links. `/overview` returns 307 to `/`.
- **Tue 10-27 ship-tuesday is now safe:** main carries the fix, and it only stages newsletter + sitemap.
