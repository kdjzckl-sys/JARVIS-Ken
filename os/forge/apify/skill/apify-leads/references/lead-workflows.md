# Lead workflows (from Apify's guides, mapped to what JARVIS allows)

Each pipeline names its upstream source in `vendor/.../references/workflows/`. Only three aliases exist: `maps`, `contacts` and `site-crawl`. Anything else is a free path (WebSearch, WebFetch, a public JSON API) or it is out.

## 1. Local business leads with contacts

Upstream: `lead-generation.md`, "Local business leads with email enrichment".

1. **`maps`**: `{"searchStringsArray": ["accounting firm"], "locationQuery": "Hoboken, NJ", "maxCrawledPlacesPerSearch": 20}`.
   - From `fields.jsonl` take `name, phone, address, website`.
   - Use 1-3 phrasings per run (at most 3 search strings, 40 places each).
   - Turn on `scrapePlaceDetailPage` only if you need fields the list view lacks.
2. **`contacts`**: take the `website` values (root domains, no `linktr.ee`), then `plan`, then run with `{"startUrls": ["https://firm.example"], "maxDepth": 1}`.
   - From `fields.jsonl` take `emails, phones`.
3. **bmw's gate:** a named decision-maker plus a direct phone, both verified.
   - A Maps main line is a switchboard, not a direct line.
   - Find the decision-maker through the firm's own team page (`site-crawl`) or WebSearch. Never through LinkedIn.

Upstream's step 2 actor (`compass/enrich-google-maps-dataset-with-contacts`) is not pinned. `contacts` does the same job.

## 2. Niche-keyword company discovery

Upstream: `lead-generation.md`, "SERP-based B2B prospect discovery".

1. **WebSearch** (free) for the niche keywords. Upstream uses `apify/google-search-scraper`, which is not pinned.
2. Reduce the results to company **root domains**. Drop blog posts, directories and any LinkedIn URL.
3. **`site-crawl`**: `{"startUrls": ["https://firm.example"], "maxCrawlDepth": 1, "maxCrawlPages": 5}`.
   - Read `pages.md` for the ICP facts (what they do, size signals, the named team).

## 3. Contact extraction from a website list

Upstream: `contact-enrichment.md`, "Website contact extraction from a URL list".

- **`contacts`** with up to 50 root domains per run.
- Upstream's step 2 is out: `apify/social-media-leads-analyzer` extracts LinkedIn and social profiles.
- Dedupe by domain in your own step.

## 4. Company research before a call

Upstream: `company-research.md`, "Company intelligence profiling".

- **`site-crawl`** on the firm's about, team, services and news pages, using `includeUrlGlobs` such as `[{"glob": "https://firm.example/{about,team,news}/**"}]`.
- Recent news comes from **WebSearch**.
- Upstream's LinkedIn firmographics step is out.

## 5. PE platforms and add-on acquisitions (the Auctus brief)

- **`site-crawl`** on a PE firm's `/portfolio` and `/news` or `/press` pages:
  - `includeUrlGlobs` such as `[{"glob": "https://pefirm.example/portfolio/**"}]`;
  - `maxCrawlPages` 25-50.
- From `pages.md`, pull: portfolio company names, deal dates, and "add-on" / "acquired" / "platform" announcements.
- Each portfolio company becomes a pipeline 2 or 3 target.

## 6. Hiring as a pain signal (no Apify)

Upstream: `job-market-and-recruitment.md`. It runs entirely on LinkedIn job actors, so all of it is out.

Use the boards' own public JSON with **WebFetch**:

| ATS | Endpoint | Probed 2026-11-15 |
|---|---|---|
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/<board>/jobs` | 200 JSON |
| Lever | `https://api.lever.co/v0/postings/<company>?mode=json` | 200 JSON |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/<board>` | 200 JSON |
| Workable | `https://apply.workable.com/api/v1/widget/accounts/<account>` | UNVERIFIED (404 on the guessed account name) |

- The board or company name is usually in the firm's careers-page link.
- Ops, admin, back-office and data-entry roles are the Auctus signal.

## 7. SEC Form D (no Apify)

- **WebFetch** `https://efts.sec.gov/LATEST/search-index?q="<firm or keyword>"&forms=D` (200 JSON, probed 2026-11-15).
- SEC fair-access policy asks for a descriptive User-Agent with a contact.

## Out, and why

| Upstream pipeline | Why it is out |
|---|---|
| B2B prospect discovery via LinkedIn; Sales Navigator bulk extraction; LinkedIn post-comment warm leads; LinkedIn firmographics; candidate sourcing | Hard rule: no LinkedIn actors. Sales Navigator also needs Kenneth's logged-in session. |
| `apify/social-media-leads-analyzer`; Maps social-profile and lead enrichment add-ons | They extract LinkedIn and social profiles. The runner forces them off. |
| Reddit community lead mining | Not pinned, and upstream itself says there's no contact path. |
| Apollo export + AI icebreakers | Only the `site-crawl` half is allowed (pipeline 2 step 3). Drafting stays in bmw's sequence step, and nothing sends. |
| n8n / webhook / scheduled flows | Nothing runs unattended against Apify. Apify Schedules always inject an unscoped token. |
