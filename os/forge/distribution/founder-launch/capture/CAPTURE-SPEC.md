# Demand capture spec: one no-code form per venture

Authority: `decisions/2026-10-13-warrant-muster-distribution-first.md` §4 (a no-code capture point and per-platform tagged links per venture), with the GO/KILL gates in berkshire's two 2026-10-13 demand-backtest briefs (`JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md`, `...-warrant-demand-backtest.md`). No product code. Kenneth creates and owns everything below, under **kenneth.lionel73@gmail.com**. Nothing has been created, signed up for or published by an agent.

## The call

| Question | Answer |
|---|---|
| Tool | **Tally** (tally.so), free plan. Checked 13 Oct 2026 on tally.so/pricing: free = "Unlimited forms", "Unlimited submissions" (fair-use), "Redirect on completion", "Self email notifications", "Conditional logic". tally.so/help/hidden-fields: "Hidden fields are available for **free** to all Tally users", passed as URL query parameters and shown in the Submissions tab. Hidden fields are what make channel attribution work, which is why Tally and not Google Forms (no hidden fields; a prefilled source question is visible and editable). |
| Unverified | Whether Tally's free plan shows a **form view count**. Drop-off analytics are listed under Pro. Check the form's summary tab on day 1. If there is no view count, MEASURE.md uses the summed tagged link clicks as the form-view proxy and says so on the scorecard. |
| Landing page per venture | **The Tally form itself.** One hop from post to signup. |
| Should an existing static site be the landing page? | **No, neither, as they stand.** WARRANT site v4 (`ventures/warrant/launch/site/index.html`) uses "Request a readiness review" in the nav, the hero and the form button, and the decision bars that capture (the capture is "get notified", not "request a review"). Its form also asks "The last time a vulnerability report landed on your desk, what happened next?", which invites the vulnerability details the hard stop says WARRANT must never receive. MUSTER's site (`ventures/defense-intel/site/index.html`) offers "Daily CSV and API ... Access is by request", a product that does not exist, and its tape links point at `../prototype/`, which 404s if the site folder is published alone. Neither publish step is staged. Fix both before they carry traffic, after the 14-day read. |
| What IS staged | A one-page founder hub, `capture/hub/index.html`, only because X allows one website link and this one account carries two ventures. It holds two buttons (one per form) and passes the platform tag through. Publish steps are in section 5. Not run. |
| Capture promise | MUSTER: **"Get the weekly tape."** WARRANT: **"Get notified."** Never "request a readiness review", never "book", never "apply". |

## Field budget, and the one deviation

The launch brief caps each form at name, email, role, company and one qualifying question. Berkshire's gates need three more facts: seat type, the "already pays" or "faced a reporting decision" answer, and (WARRANT only) firm size. So:
- **Role is a single-choice seat list** (with "Other, type it"), not free text. It is still the role field, and it makes the qualified-signup call mechanical.
- **The qualifying question is berkshire's own question, verbatim**, with its options.
- **WARRANT adds one field, `Company size`**, a single choice. This is the only deviation from the five-field cap. WARRANT's GO rule needs "≥ 3 QS in the 50-1,000-staff core segment" and its QS rule needs "10+ staff". A self-reported band beats looking headcount up, which fails for most private device makers. Kenneth's call: if he wants five fields, delete it and look size up on the company's public page during the daily log.

## 1. MUSTER form

- **Form title:** `MUSTER: get the weekly tape`
- **Description block (paste as is):**
  > MUSTER maps US defense contract dollars to the public companies that receive them, with a source on every line. It is a prototype on public data, and that data runs about 90 days behind. Sign up and you get the first weekly tape when it ships, then one email a week. Commentary on public records, not investment advice. Your details are used for this list only; reply "remove" to any email and they are deleted.
- **Fields, in order (all required):**
  1. `Name` (Short answer)
  2. `Email` (Email block)
  3. `Role` (Multiple choice, one answer):
     - `Buy-side: analyst, PM or research at a fund or family office` (QS, payer role)
     - `Sell-side: equity research or S&T covering A&D, industrials or government services` (QS, payer role)
     - `Alt-data or data sourcing at a fund` (QS, payer role)
     - `Defense-tech VC, PE or growth investor` (QS)
     - `Corporate development or strategy at a defense contractor` (QS)
     - `Student` (not QS)
     - `Individual investor` (not QS; logged as RETAIL)
     - `Journalist` (not QS)
     - `Other` (Tally's "Other" option with free text)
  4. `Company` (Short answer). Placeholder: `Firm name`
  5. `How do you track DoD contract awards by ticker today?` (Multiple choice, one answer; berkshire's wording):
     - `Not at all`
     - `defense.gov or press releases, by hand`
     - `A terminal (Bloomberg, BGOV, FactSet)` (payer signal)
     - `A paid feed or tool` as Tally's "Other" option, labelled `A paid feed or tool (name it)` (payer signal)
     - `Our own scraper or analyst` (payer signal)
- **Hidden fields:** `src`, `p` (add a "Hidden fields" block; names exactly lowercase).
- **Button text:** `Get the weekly tape`
- **Thank-you text:** `You're on the list. The first tape arrives when it ships. MUSTER is a prototype on public data; nothing in it is investment advice.`

## 2. WARRANT form

- **Form title:** `WARRANT: get notified`
- **Description block (paste as is):**
  > WARRANT is a concept for makers on the EU Cyber Resilience Act clock: the call on whether an exploited vulnerability is in your build, the fix, and the proof it's closed. Concept stage, no customers yet. Sign up and you get one email when there is something to show, plus build notes at most twice a month. We never ask for your files or vulnerability data. Not legal advice. Your details are used for this list only; reply "remove" to any email and they are deleted.
- **Fields, in order (all required):**
  1. `Name` (Short answer)
  2. `Email` (Email block)
  3. `Role` (Multiple choice, one answer):
     - `Product security or PSIRT lead` (QS)
     - `AppSec or vulnerability-management lead` (QS)
     - `CTO, VP or head of engineering` (QS)
     - `Product compliance or regulatory lead` (QS)
     - `Counsel, consultant, notified body or auditor` (INFLUENCER, never QS)
     - `Security vendor` (INFLUENCER, never QS)
     - `Student` (not QS)
     - `Other` (Tally's "Other" with free text)
  4. `Company` (Short answer). Placeholder: `Company name`
  5. `Company size` (Multiple choice): `1-9` / `10-49` / `50-249` / `250-1,000` / `More than 1,000`. QS needs 10+; the core segment is 50-1,000.
  6. `Since 11 September 2026, has your team had to decide whether an actively exploited vulnerability affects a product you sell in the EU?` (Multiple choice, one answer; berkshire's wording):
     - `Yes, more than once`
     - `Yes, once`
     - `Not yet`
     - `Not sure we're in scope`
- **Hidden fields:** `src`, `p`
- **Button text:** `Get notified`
- **Thank-you text:** `Thanks. One email when there's something to show. WARRANT never files reports for anyone and never asks for your files.`
- **Deliberately absent:** any free-text box about incidents or products. Every answer that touches security is multiple choice, so nobody can type vulnerability details in (10-04 hard stop: never receive customer SBOM or vulnerability data). A "yes" on question 6 is a past-tense event with no product, CVE or detail attached.

## 3. Settings for both forms (Kenneth, about 10 minutes for the pair)

1. Sign in to tally.so with kenneth.lionel73@gmail.com.
2. Settings > Notifications > **Self email notifications ON**, to kenneth.lionel73@gmail.com.
3. Leave "Partial submissions" off (Pro feature; it would also keep half-typed rows).
4. Publish. Copy each form's id: the part after `tally.so/r/`.
5. Run once, from any folder (it rewrites placeholders in this kit's own files only):
   `py -I C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/founder-launch/capture/set_form_ids.py <MUSTER_ID> <WARRANT_ID>`
6. Open one tagged link per form in a private window and submit a test row with `Name = TEST`. Confirm `src` and `p` show in the Submissions tab, then delete the test row. Note whether the form shows a view count (MEASURE.md asks).

## 4. Tagged links (attribution)

Two hidden fields, always both:

| Param | Values | Meaning |
|---|---|---|
| `src` | `x`, `li`, `ig`, `web` | the platform the click came from (`web` = the hub opened without a tag) |
| `p` | `bio`, `pin`, `d01`..`d14` | the placement: profile link, X pinned thread, or that day's post |

Pattern: `https://tally.so/r/MUSTER_FORM_ID?src=x&p=d01`. The full set is in `../links.md`, and each day pack carries its own links. Where each link goes:
- **X:** never in the post body. Put it in a reply to your own post (the day pack has the reply text).
- **LinkedIn:** first comment under your own post.
- **Instagram:** captions don't hyperlink. Profile links (Instagram allows up to five; Edit profile > Links) carry `src=ig&p=bio`. Optional per day: share the post to your Story with a link sticker carrying `src=ig&p=dNN`.

A signup with an empty `src` came from a link copied without its tail. Log it as `direct`.

## 5. Founder hub (STAGED, not published)

Only the X website field needs it. Instagram uses its own multi-link list; LinkedIn uses Featured (two links).

- File: `capture/hub/index.html`. Static, no trackers, no external requests. Its one script copies `src` from its own URL onto the two buttons and adds `p=bio`.
- Contact on the page: kenneth.lionel73@gmail.com.
- Publish (Kenneth, about 5 minutes, after section 3 step 5 has filled the form ids):
  1. Go to app.netlify.com/drop and sign up with kenneth.lionel73@gmail.com. Netlify's docs (checked 13 Oct 2026) say Drop can publish without an account; a logged-in drop is what keeps the site under your control and editable.
  2. Drag the folder `C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/founder-launch/capture/hub/` onto the drop zone.
  3. Site settings: change the site name (e.g. `kennethlionel`; availability unknown until you try).
  4. X website field: `https://<your-site>.netlify.app/?src=x`. LinkedIn contact-info website: `?src=li`.
  5. Re-run `set_form_ids.py <MUSTER_ID> <WARRANT_ID> --hub https://<your-site>.netlify.app/` so `links.md` and the X kit show the real URL.
- If you skip the hub: set the X website field to the MUSTER form with `?src=x&p=bio` and rely on the pinned thread for WARRANT. That biases X attribution toward MUSTER; note it on the scorecard.

## 6. Who counts (the gate's definitions, applied to these fields)

Berkshire's rules, fixed before any data, are quoted in full in `../MEASURE.md`. In short: a **qualified signup (QS)** picked a QS role, named a company that is "checkable on a public page", was not personally asked by Kenneth, is not a pre-test personal contact, and does not work for a competitor. Kenneth checks by looking only and never contacts a signup to qualify them. Test rows and duplicate emails never count.
