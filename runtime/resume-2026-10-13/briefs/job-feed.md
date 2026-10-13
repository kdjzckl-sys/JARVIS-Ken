subagent_type: bugatti
description: Build job feed v0 postings

# RESUME RUN -- read this block first

This task was started earlier on 2026-10-13 by an in-session agent. The machine REBOOTED at 16:17 ET and killed it mid-task.
JARVIS (session jarvis-1e) is restarting it at ~16:40 ET on Kenneth's instruction: "continue the thread of the overnight threads,
the threads we were working on today, the prism thread today, etc in parallel. You have permission to work on your own."
That instruction covers resuming this task. It grants nothing the original brief below did not already grant.

## Resume rules
1. FIRST inventory the partial work listed under "What survived" below. Continue from it. Do not redo finished steps.
   Do not delete or overwrite a partial file before reading it.
2. Keep a progress file at `runtime/resume-2026-10-13/progress/job-feed.md`. Line 1 is `STATUS: RUNNING`, `STATUS: DONE`
   or `STATUS: BLOCKED - <reason>`. Below it, append one line per finished step (time, what, file). Create it before
   any other work and update it as you go, so a second restart can pick up from it.
3. Box state now: C: has ~11 GB free (the reboot reclaimed space; any "1.4 GB" figure in the brief below is stale,
   but still check before writes over 500 MB). RAM is the tight resource: about 2.5 GB free with up to 7 sibling
   agents running. Before any heavy process (Remotion render, faster-whisper, a browser, proxy.py, large pandas,
   parallel downloads), check free RAM with
   `powershell -NoProfile -Command "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB"` and run it
   only at 1200 MB or more. If lower, wait 2 minutes and re-check, up to 3 times, then do the light work
   and note what was skipped. One heavy process at a time, and never leave one running when you finish.
4. Heavy siblings running right now: anvil reel-studio (Remotion renders), stark FRIDAY (faster-whisper),
   berkshire (price pulls), two ferrari lanes (yt-dlp, keep to one process each). Do not touch their files.
5. When finished, set line 1 of the progress file to `STATUS: DONE` (or BLOCKED with the reason), then report back
   to JARVIS as the brief below asks.

## What survived
- `os/altego/job-feed/` exists but is EMPTY. Start fresh.
- This was a PRISM (altego OS) dispatch. PRISM's seat died in the reboot, so report back to JARVIS, which relays to PRISM. 'Return to PRISM' below means 'return to JARVIS'.

---

# ORIGINAL BRIEF (verbatim from the run that died)

PRISM dispatch, 2026-10-13. Kenneth approved this. Research only: you write two files and touch nothing else. The app repo at C:/Users/lionelke/Downloads/Alt.-Ego- is read-only to you. No wiki brief this run; the two files below are the deliverable.

## Context
Alt. Ego is adding a job + internship feed to Higher-Self (spec: JARVIS/Alt. Ego Notebook/02 Features.md, entry "Job + internship postings, tailored by archetype and stage"). It filters by career STAGE, never by age. Stages: student, first-job, established, changing-careers, coming-back. Kenneth decided today that the older-user target is 25-40 career changers, so the feed has to serve them as well as the current 18-24 users.

The app already maps archetypes to career areas (ARCHETYPE_CAREER_TRACKS in alt-ego-app.html). Tag every posting with these exact area strings:
sovereign: leadership, operations, strategy | sage: research, analysis, consulting | warrior: execution, sales, operations | creator: design, product, craft | magician: strategy, systems, technology | lover: relationships, client-work, community | explorer: startups, field-research, ventures | rebel: founding, disruption, activism | caregiver: health, education, mentorship | hero: competitive, sales, sports | innocent: service, community, ethics | jester: creative, communication, culture

## Task A: postings-v0.json (target 40 real, live postings)
- About 12 student internships (summer 2027 or rolling), stage "student".
- About 8 programs for 25-40 people changing careers or returning after a break: returnships, paid apprenticeships for career changers, mid-career fellowships. Stage "coming-back" or "changing-careers". Open now, or with a published next-cohort date.
- About 20 jobs that a 25-40 career changer could realistically get: entry to mid level, open to transferable experience. Stage "first-job", "changing-careers" or "established".
- Coverage: every one of the 12 archetypes must reach at least 3 postings through its areas.
- Location: US only. Prefer remote, NYC metro or NJ.
- Sources: only the employer's own careers page or its ATS board (Greenhouse, Lever, Ashby, Workday, SmartRecruiters), or USAJobs. No LinkedIn, Indeed, Glassdoor or Handshake listings, no staffing agencies, no unpaid roles, nothing commission-only or MLM. Drop any posting with age-coded language ("digital native", "young and energetic", a maximum years-of-experience cap).
- VERIFY EVERY ONE: fetch the URL and confirm it is open (not "no longer accepting applications" and not a redirect to a generic careers page). If you can't fetch it, drop it. Never invent a posting, a URL, a salary or a deadline. A short list reported honestly is the right result; padding is a failure.
- Schema, one object per posting: {"id","employer","title","url","source":"greenhouse|lever|ashby|workday|smartrecruiters|careers-page|usajobs","stage","areas":[],"archetypes":[],"location","remote":true|false,"pay": string or null (only if posted),"deadline": "YYYY-MM-DD" or null (only if posted),"checked_at":"2026-10-13"}
- Write to: C:/Users/lionelke/Downloads/JARVIS/os/altego/job-feed/postings-v0.json

## Task B: verify the sourcing claims the notebook makes
For each, give the endpoint, auth requirement, rate limit, whether commercial use in a consumer app is allowed, any attribution requirement, and the primary-source URL you read:
1. Greenhouse Job Board API (public, no key?)
2. Lever Postings API (public, no key?)
3. Ashby public job board API
4. USAJobs Search API (free key?)
5. Adzuna API (free tier? commercial use? attribution?)
6. O*NET Web Services and the O*NET database: registration, license (CC BY 4.0?), and whether occupation RIASEC interest profiles are available.
Mark anything you could not confirm from a primary source as UNVERIFIED.

Write Task B and the run notes (fetched / kept / dropped and why, archetype coverage table, stage counts) to C:/Users/lionelke/Downloads/JARVIS/os/altego/job-feed/SOURCES.md.

## Return to PRISM (short)
Postings kept per stage, archetype coverage (any archetype under 3), how many you dropped and the top reasons, and any sourcing claim that turned out wrong.
