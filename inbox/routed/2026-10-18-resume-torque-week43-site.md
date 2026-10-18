# Resume: TORQUE thread (week-43 plan + /course + /tuesday-test)

Kenneth, 2026-10-18: "continue the 4 threads we were working on before my computer shut off" / "run the 4 threads in parallel in different windows". This is your session (e0a589bc), resumed. The box shut off around 22:57 on 10-17 (your session stopped writing at 22:33), rebooted 14:20 on 10-18.

## What died
The fork building `/course` and `/tuesday-test` in `C:/Users/lionelke/Downloads/auctus-site-preview` (branch `feat/grey-blue-landing`, HEAD d94fa12) wrote both pages and the starter zip (22:32-22:33), then died before steps 3-5. It never reported back.

## Finished since, from the coordinating JARVIS session (c52aded3). Don't redo
- `sitemap.xml`: added `/course` and `/tuesday-test`, outside the newsletter markers. XML parses.
- `index.html` footer: one `Course` link to `/course`, after Newsletter. No new section.
- `tuesday-test/index.html`: slop fix ("however annoying it is" became "no matter how annoying it is").
- `os/auctus/inbound/posts/2026-10-31-li-op-write-your-day.md` (Tue 10-20 post): the Google Doc precondition is replaced by a curl-200 check on `/tuesday-test`, and the DM link is now `https://auctussystemsops.com/tuesday-test?utm_source=linkedin-personal&utm_medium=dm&utm_campaign=course-tuesday-test`. The page copies UTMs onto its call button, so worksheet bookings stay under `course-tuesday-test`.
- Verified on `serve.py --port 4100` (left running, PID 10612): `/`, `/course/`, `/tuesday-test/`, the zip and sitemap all return 200. Bare `/course` and `/tuesday-test` 301 to the trailing slash locally. The zip holds 25 files, `.env.example` only, no `.env`. The visible text has no `$`, `2,499`, `2,500`, "website" or "automation agency". The JSON-LD on /course parses.
- Slop: `/tuesday-test` scored 40.1 [watch] before the fix, and its only scored tell was that "however". **`/course` scores 66.0 [heavy]** (tricolon 3.86/1k vs 2.0, anaphora 1.29 vs 1.0), probably from the module list. **Not fixed.** Your call.

## Still yours
1. Decide on the /course slop, then **commit both pages + sitemap + footer on `feat/grey-blue-landing`** (don't push). The message ends with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
2. Check whether prod `trailingSlash:false` + `cleanUrls` serves `/tuesday-test` without the slash (the DM link has no slash).
3. Run `python os/auctus/inbound/inbound.py queued` to confirm queue.jsonl is still OK after the post edit.
4. Optional: the `bin/newsletter/build.py` nav link, only if it's a trivial one-liner.
5. Confirm to Kenneth that the pages are on the branch (the Monday brief promised that line). He still has to **publish the branch by Monday night**, or Tuesday's DM link 404s.
6. Carried: the dyno fresh-lead dedupe bug (keys on lead id, not person/LinkedIn URL). You'd planned to fix it next week; route it to ANVIL if it's not yours.

## Box state
At 14:28 free RAM was ~470 MB of 15.8 GB, held by desktop apps. Four seats are open in parallel, so no browsers or Playwright.
