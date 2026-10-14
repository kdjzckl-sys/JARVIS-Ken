# Handoff: Higher-Self catalogs → Google Sheets (2026-10-13, PRISM)

**Start here (parked 10-13 night):**
1. Free C: to at least 2 GB (a reboot shrinks the pagefile). That unblocks the e2e run in "Next steps" and opening ANVIL.
2. Publish the 3 Sheets as CSV and paste the URLs into Alt.-Ego-/server/data/catalog-sources.json `url`, then `npm run import:catalogs`.
3. Deploy feat/catalog-sheets (ba5322a, 5b9ea5d, 5ae624d; unpushed) + Render Manual Deploy.
4. Usage: the ANVIL brief at os/altego/routed/2026-10-13-usage-score-cwd-and-fire-guard.md is written but not opened. Cadence cuts were declined "for now".

Kenneth's ask (10-04): "The databases for the hobbies, gym, courses tabs should be on google sheets basically storing every possible thing that fits each tab on there. (1 sheet for each tab)"

Session paused by Kenneth mid-test (C: drive near full; JARVIS resource alert: before any build/npm/render/download check C: free >= 2 GB and RAM >= 1200 MB; no new subagents).

## Done (uncommitted, branch `feat/catalog-sheets` in Alt.-Ego-, cut from `feat/birth-optional`)
- Catalog data built (Class C scripts in os/altego/catalogs/):
  - `build_hobbies.py` -> `hobbies.csv`: 540 hobbies, 27 categories; cols hobby, category, hexagon_axis, practice_target, first_milestone, solo_social, setting, cost, archetype_fit.
  - `build_gym.py` -> `gym.csv`: 308 exercises, 10 focus groups; cols exercise, focus, movement_pattern, primary_muscles, equipment, level, cns_load, prescription, goal_fit, coaching_cue.
  - `build_courses.py` -> `courses.csv`: existing 54 (round-trip verified 0 field diffs via diff_courses.py) + bugatti rows when they land; checks new URLs live, drops dead.
- Repo (Alt.-Ego-):
  - `server/scripts/import-catalogs.mjs` + `npm run import:catalogs` (fail-closed validator; reads published-CSV URLs from `server/data/catalog-sources.json`, falls back to `server/data/catalog-seed/*.csv`). Writes `assets/data/catalogs/{hobbies,gym}.json` and `server/data/external-courses.json`. Already run: hobbies 540, gym 308, courses 54.
  - `alt-ego-app.html` (patch: os/altego/beta-launch/patches/2026-10-13-catalogs.py + hand edits):
    - aeLoadCatalog/aeCatalogItems/aeHobbyMeta: loads catalogs, cached under aecache.* (not synced).
    - Hobbies: datalist from sheet; addHobby uses sheet practice target/milestone/axis; check-in moves the hexagon axis (verified Skill 71→75).
    - Gym: Level + Equipment selects; attachGymExercises() fills every training day (keyless plans, LLM plans, template blocks); session list UI (#hs-gym-sessions). Slot rules now use movement patterns (_P_PRESS etc.) — THIS LAST EDIT IS UNTESTED.
    - Bug fixes: submitPrompt double-tap skipped a prompt (guard: submit only for the on-screen prompt; renderPrompt returns if past end). Seeded demo hobbies (Writing 12-day streak, Guitar 5-day) removed + purge for existing profiles (state.hobbyDemoPurged).
- bugatti dispatched (background) to research ~150-250 verified courses -> os/altego/catalogs/courses-research.csv (brief: catalogs/BRIEF-courses.md). Result not yet received.

## bugatti result (landed after pause)
- `os/altego/catalogs/courses-research.csv`: 249 courses, every page fetched 2026-10-13, no dupes by id/url vs existing 54. 46 rows have estimated hours (list: %TEMP%/bugatti-scripts/estimated_ids.txt).
- Its audit: **29 of the existing 54 course URLs are broken or wrong** (14 dead incl. all 4 Forage; HP LIFE ids 19/22/26 now point to other courses, leadership moved to 13; 3 IBM + Alison + HubSpot SEO redirect away; 5 Saylor + Simplilearn + edX Python are landing pages). Fix these rows before importing.
- Scratch to delete once consumed: %TEMP%/bugatti-pages/ and %TEMP%/bugatti-scripts/ (disk is tight).

## Progress after Kenneth's "go" (10-13 evening)
- DONE course links: build_courses.py now FIX_URL (11 repaired), ALIAS (17 retired ids kept, re-pointed at verified same-topic courses because native course modules / prod DB seed reference them), DROP (5). Categories normalized. Catalog = 280 courses, imported; check_native_refs.py: 0 missing refs (native-courses, course-seeds, seed SQL).
- DONE in-app APPROVED_COURSES regenerated from the catalog (patches/2026-10-13-approved-courses.py): 47 rewritten, 5 removed. Syntax 0 errors.
- DONE bugatti scratch deleted; local server on 3077 stopped.
- BLOCKED on resource gate at 19:xx: C: 0.82 GB, RAM 436 MB. e2e (gym pattern fix + double-tap guard) NOT yet re-run.

- DONE commit ba5322a on feat/catalog-sheets (not pushed).
- DONE Google Sheets (owner kdjzck.l@gmail.com), verified exact via verify_sheet.py:
  - Gym: https://docs.google.com/spreadsheets/d/1hhOXV1aia1ZZUUhB4dJMyrT1h0JeaAPeN_Urj6whC-A/edit (309 rows)
  - Hobbies: https://docs.google.com/spreadsheets/d/1Uy6OcPXizvz_fxoPSeYqdD8R5b-_E47y0zlS74kz_fs/edit (541 rows)
  - Courses: https://docs.google.com/spreadsheets/d/1kZz2S1Ul1Xud8fvlxMXNhYWLkZpkJak2rBmnR0c5-I4/edit (281 rows; 0 diffs; Sheets shows true/false as TRUE/FALSE, importer lowercases)
- DONE 5b9ea5d (retired-course notes name the course they replace) + 5ae624d (sheet links in catalog-sources.json `sheet`). All on feat/catalog-sheets, NOT pushed.
- STILL BLOCKED 10-13 ~20:35: C: 0.35 GB, RAM 948 MB. e2e not re-run; gym movement-pattern slots + double-tap guard remain untested in a browser. Syntax 0 errors; native refs 0 missing.

## Next steps (in order; check resources first)
1. `node os/altego/beta-launch/check-app-syntax.mjs` (last run before pattern edit: 0 errors).
2. Local server: `cd Alt.-Ego-/server; DATABASE_URL= NODE_ENV=development SERVE_STATIC=1 PORT=3077 node server.js` (slow start, wait ~10 s), then `node os/altego/beta-launch/e2e-intake.mjs http://localhost:3077 chromium` — check CATALOGS block: plans coherent (no curls in pull slot on push day), 0 page errors.
3. When courses-research.csv exists: `python os/altego/catalogs/build_courses.py` → copy courses.csv to Alt.-Ego-/server/data/catalog-seed/ → `npm run import:catalogs -- --only courses`.
4. Create 3 Google Sheets via Google Drive connector (create_file, contentMimeType text/csv → converts to Sheets): "Alt. Ego · Hobbies catalog", "Alt. Ego · Gym catalog", "Alt. Ego · Courses catalog". Put sheet links in catalog-sources.json `sheet`. Kenneth publishes each as CSV (File > Share > Publish to web > CSV) and pastes URL into `url`.
5. Commit on feat/catalog-sheets (do NOT push to beta/friends; deploy is Kenneth's: root-level files need Render Manual Deploy).
6. Log to os/altego/MEMORY.md; kill local server on 3077; delete os/altego/catalogs/.server3077.log.
