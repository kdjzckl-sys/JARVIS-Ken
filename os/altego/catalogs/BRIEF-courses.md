# Brief (PRISM -> bugatti): the Alt. Ego Courses catalog

**Kenneth's words (2026-10-04):** "The databases for the hobbies, gym, courses tabs should be on google sheets basically storing every possible thing that fits each tab on there. (1 sheet for each tab)"

## What to produce
One CSV: `os/altego/catalogs/courses-research.csv` (UTF-8, header row, RFC-4180 quoting).
Target **150-250 real courses** that fit the Alt. Ego Higher-Self "Courses" tab: free or free-to-audit online courses a 17-40 year old self-improver can actually finish, ideally with a credential they can put on a resume or LinkedIn.

Cover these areas (roughly even, more where the supply is good):
business & entrepreneurship · finance & investing · marketing & sales · leadership & management · communication & public speaking · career skills & job simulations (Forage etc.) · programming & CS · data & AI · cybersecurity & cloud · design & creative · writing · psychology & behavior · philosophy & ethics · health, fitness, nutrition & sleep science · learning how to learn · math & statistics · personal finance.

Good sources: Coursera (free audit), edX, MIT OpenCourseWare, MIT Open Learning Library, Harvard CS50 family, Khan Academy, freeCodeCamp, Google Skillshop / Google Digital Garage, HubSpot Academy, IBM SkillsBuild, Cisco Networking Academy (Skills for All), Microsoft Learn, AWS Skill Builder, Saylor Academy, OpenLearn, Alison, HP LIFE, Forage, Stanford Online free, Yale/Open Yale Courses, Great Learning Academy, Kaggle Learn, fast.ai, Duolingo is NOT a course.

## Hard rules
- **No fabrication.** Every row must be a real course you opened. `url` must be the course's OWN page (not a search page or a platform home page). If you can't confirm the page exists, leave the course out.
- Fill `last_verified_at` with today's date (2026-10-13) only for rows whose page you actually fetched.
- Don't copy course descriptions verbatim; write one plain sentence (max ~25 words) in your own words. No em dashes.
- Public information only (Class B-safe). No Alt. Ego source, no user data.

## Columns (exact order)
`id,platform,platform_name,title,url,description,estimated_hours,credential_type,credential_issuer,credential_strength,cost,exam_required,prerequisites,archetype_fit,chart_section_fit,tags,category,last_verified_at`

- `id`: lowercase slug, unique, e.g. `coursera_learning_how_to_learn`
- `platform`: short lowercase id (reuse: saylor, openlearn, hp_life, ibm_skills, cisco, hubspot, great_learning, simplilearn, fcc, forage, skillshop, oracle, cs50, mit_ocw, mit_oll, mitx, coursera, edx, alison; new ones fine: khan, ms_learn, aws, kaggle, stanford, yale, google, fastai ...)
- `credential_type`: verified_cert | digital_badge | employer_branded_sim | none
- `credential_strength`: resume_grade | signaling | completion_only
- `cost`: free | free_with_paid_cert | paid
- `exam_required`: true | false
- `archetype_fit`: 1-3 of sovereign sage warrior creator magician lover explorer rebel caregiver hero innocent jester, separated by `|`
- `chart_section_fit`: one of mind body skill execution emotion purpose
- `tags`: 1-4 lowercase tags separated by `|` (reuse existing: tech rigor business identity python foundations marketing data finance reflection cybersecurity careers simulation communication thinking programming cs psychology presence learning_skills ai analytics web_dev math resilience leadership networking seo sales content ml management design cloud economics operations; add new ones only when needed)
- `category`: one of the areas listed above, as plain words

When done, report: row count, rows per category, and any platform you could not verify.
