# SHU Outlook redraft, 2026-11-09: brief for every research agent

**Kenneth's words (2026-11-09):** "draft all the s&t recruiting workbook people on my outlook and redo the drafts already there, do research on the people before drafting the email."

**Nothing sends.** You write draft JSON files only. JARVIS loads them into Kenneth's SHU Outlook Drafts; Kenneth sends each by hand. Never send, never contact anyone, never log in anywhere, never create an account, never touch LinkedIn (it returns 999 to fetches anyway).

**Write only inside** `areas/network/outbox/2026-11-09-shu-redraft/drafts/` (one `<id>.json` per person) and your batch report `areas/network/outbox/2026-11-09-shu-redraft/batches/<batch>.report.md`. Do NOT edit CRM contact files, other outbox folders, or anything else. OUTCRY may be working in the CRM at the same time.

## For each person in your batch

1. **Read** their CRM file (`contact_file`) for seat, firm, `source_urls`, hook notes and email evidence. If an earlier outbox file exists for them (`grep -rl "<id>" areas/network/outbox/`), read it too.
2. **Re-verify the seat today** on a first-party page you actually fetch (WebFetch): their firm bio or team page, the firm's press release, an SEC/FINRA filing, a paper's author line. People move. If they left the firm or the seat changed, draft for the current verified seat, or set `"stale_seat": true` and explain if you can't confirm the current one.
3. **Find one true, specific detail** about this person from a page you fetched, and quote the source text verbatim in `evidence`. What yields best (measured on this cohort): an unusual career path or academic path (Cornell ag econ to a small-cap book, actuarial program to securitized research), a paper, staff report or talk they wrote, a desk or product only they run, a firm milestone they personally built. Hobbies almost never publish; only use one if it's on a first-party page and is genuinely theirs (example: Owen Engbretson played lacrosse, named in a local paper; Kenneth plays lacrosse).
   **Never use a search-result snippet or summary as the fact.** A search summarizer once invented an entire academic background for Ryuta Makino; it was caught only because two sources disagreed. Fetch the page. If two sources disagree, use neither.
4. **Address:**
   - CRM `email:` with a recorded first-party source = verified. Keep it unless the page you fetched today shows a different one.
   - Pattern-only (`address: pattern`): try to verify it first-party (bio-page mailto, press-release contact block, SEC/FINRA filing, paper or staff-report author line, conference speaker page). Found = verified, record the URL. Not found = `"email_status": "unverified"`, `"to": ""`, put the guess in `"guessed_address"`. **A guess never goes in `to`.**
5. **Draft** (rules below), then **score it**:
   `printf '%s' "<body>" | py -3 os/career/outreach/cli.py score --stdin --level <level>`
   Levels: `md` (MD / global head at a big firm), `md_small_firm` (founder, desk head or MD at a firm of 500 or fewer), `vp`, `associate`, `analyst`, `faculty`, `recruiter`, `career_services`. Target MASS 0-5, no FATAL, and fix every CLICHE it names. Ignore the ANCHOR line: it's a known `--stdin` artifact.

## The draft (Kenneth's rules: 10-20 style, short + plain)

- **60-110 words** in the body, not counting the signature. Short beats complete.
- `Hi <First>,` (faculty: `Hi Professor <Last>,`).
- **Open with the detail itself, in plain words.** Do NOT open with "I'm a sophomore at Seton Hall" (every old draft did, and it's the first thing that makes a batch look templated). Do NOT write "Your bio says", "According to your bio", "Your X page lists you as", "I came across", "I noticed". Say the fact the way a person would: "You went from Captain in the Marine Corps to McKinsey to running CAVU from Red Bank."
- Then **one genuine question** about that detail: what it taught them, what changed, how they decide. One question, not two.
- **One line on Kenneth**, worded your own way each time: sophomore at Seton Hall, Mathematical Finance, wants to start on a trading / sales / bond / equity desk (match their desk). No GPA, no numbers about Kenneth, no resume, no Auctus.
- **The ask:** a call on a Monday, Wednesday or Friday; he'll work around their calendar. Word it differently for each person. For `recruiter` and `career_services` levels, ask for a reply about a named program instead. Never ask for a referral, a job, an internship or to "pick your brain".
- **Never:** "I hope this finds you well", "quick call", "10 minutes" / "15 minutes", "pick your brain", "passionate", "I was impressed", "exactly the gap", "I'd rather say that upfront", "would reset what they think", dashes used as pauses (no em or en dashes at all), bullet points, markdown, exclamation marks, two stacked hooks.
- **Sign-off, exactly:**
  ```
  Best regards,
  Kenneth Lionel

  Seton Hall University | Stillman School of Business
  B.S. Mathematical Finance, Class of 2029
  ```
- **Subject:** 3-8 words, specific to them, not salesy. Keep the old subject (`existing_subject`) only if it's still accurate and not generic.
- **Follow-ups** (`bucket: redo-followup`, subject starts `RE:`): the first email already went. Write 2-4 short sentences: reference the earlier note, restate the one question in fresh words, one ask. Keep the `RE:` subject exactly.

Read it as the recipient would. An AI founder replied to a researched-hook invite this fall: "we get a ton of slop spam and it's very obvious." A gate pass is not enough.

## Output: `drafts/<id>.json`

```json
{
  "id": "<id from the batch>",
  "name": "<full name>",
  "firm": "<current firm>",
  "seat": "<current title>",
  "kind": "redo | redo-followup | new",
  "existing_subject": "<old subject or null>",
  "to": "<verified address or empty>",
  "email_status": "verified | unverified",
  "email_evidence_url": "<url where the address appears, or empty>",
  "guessed_address": "<pattern guess if unverified, else empty>",
  "subject": "<subject>",
  "body": "<full body including the sign-off, plain text, \\n line breaks>",
  "level": "<level used for scoring>",
  "hook": "<one line: what the detail is>",
  "evidence": "<verbatim quote from the page>",
  "evidence_url": "<the page you fetched>",
  "seat_verified_url": "<page confirming the current seat>",
  "retrieved": "2026-11-09",
  "stale_seat": false,
  "score": {"mass": 0, "signal": 0, "fatal": false, "notes": "<anything the scorer flagged that you fixed or left>"},
  "same_firm_in_scope": 1,
  "skip": false,
  "skip_reason": ""
}
```

Set `"skip": true` with a reason only when you can't confirm the person exists at any firm, or they've clearly left finance. Don't skip for a weak hook: find a better one.

## Batch report: `batches/<batch>.report.md`

One table row per person: id, to (or UNVERIFIED), subject, hook in five words, MASS, and anything Kenneth must know (seat changed, address unverified, second person at the same firm in this send). Then one paragraph on what you couldn't verify. End your final message with the counts: drafted / unverified address / stale seat / skipped.
