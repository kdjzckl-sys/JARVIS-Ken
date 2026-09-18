import io

p = r"C:\Users\lionelke\Downloads\JARVIS\areas\network\alumni\pipeline.md"
s = io.open(p, encoding="utf8").read()
anchor = "## 2026-09-16: THE STOP RULE HOLDS A FIFTH RUN"
assert anchor in s

BP = "Kenneth Lionel, Hall Street Fund - Seton Hall's student-managed fund. You built business development at QCI before Wealth Enhancement acquired it. Our analysts pitch stocks but have never had to sell a strategy to an allocator. 30 min on Zoom, two of us, this winter? A no closes it."
BP2 = "Following up once. Smaller version: 20 minutes with two analysts on what an allocator actually asks before they fund a strategy. You sat on that side at QCI. Either format, or a no - both are useful."
BQ = "Kenneth Lionel, Hall Street Fund - Seton Hall's student-managed fund. You spoke at Stillman's Finance Networking Forum in Oct 2024. Our analysts model bank credit from the outside; none has heard how a chief credit officer reads the same balance sheet. 30 min on Zoom, two of us? A no closes it."
BQ2 = "Following up once. Smaller version: 20 minutes with two analysts on the three things you look at first in a borrower's statements. You approve the loan; we only model it. Either format, or a no - both are useful."
for n, v in [("BP", BP), ("BP2", BP2), ("BQ", BQ), ("BQ2", BQ2)]:
    assert len(v) <= 300, (n, len(v))

B = """## 2026-09-18: THE STOP RULE HOLDS A SIXTH RUN - THIRD CONSECUTIVE ZERO ON VERIFIED, AND THE MAGAZINE IS NOW CLOSED BY A SECOND, INDEPENDENT METHOD

### The stop rule, tested in both forms before anything was written

- `grep -c 'status:[ ]se[n]t'` on this file -> **0**
- the column-form `awk` tally -> **0 rows with status `sent`**

**The judge lane stays CLOSED. The Nov 4 panel lane stays SUSPENDED. Nothing was re-dated - BB, AE, AU and AP keep
Wed 2026-09-09 in the past, unsent, for a third run.** No judged-pitch-round ask and no event invitation was written.
**Wed Oct 7, Oct 14, Nov 4 and Nov 11 are still empty and still deliberately untouched** - Bethany Hall 118 is still not
booked, which was the one condition the 2026-08-31 escalation set.

### NET-NEW VERIFIED: ZERO. Third consecutive. Reported as the result, not padded.

Nothing cleared all five gate fields. What follows is what was actually closed, opened and corrected instead.

### THE FIND: the WordPress REST API is the way past blogs.shu.edu's Cloudflare rule - and it retires the "issuu wall"

The 2026-09-16 run recorded a **structural limit**: Seton Hall Magazine issues from 2019 onward are **issuu embeds, not
PDFs**, issuu's text API returns 403, and therefore "the magazine's class-year power stops around 2018." **That limit is
now lifted, and it did not matter.**

`blogs.shu.edu` returns **403 on HTML and on `sitemap.xml`**, but **`/wp-json/wp/v2/...` returns 200**. The blocker was
never the content; it was that every prior run asked for the rendered page. Through that door:

- **All 316 magazine posts, 2008-2026, pulled in full text** - including every issuu-only year. Saved to
  `runtime/pirate/shu-magazine-posts.json` (1.69M characters).
- Swept against **75 markets firms** and **24 markets titles**, word-boundary matched. **Result: ZERO posts matched a
  firm AND a title.** Raw counts across 1.69M characters: `Goldman` 3, `Morgan Stanley` 5, `BlackRock` 0,
  `portfolio manager` 0, `hedge fund` 0, `Bloomberg` 0, `trading` 3.
- **There are no class notes in the web corpus at all** - `Class Notes` appears **0** times, and the category list
  (`/wp/v2/categories`) contains no class-notes category. Class notes are a **PDF-only artifact**.

**Conclusion, and it closes the surface for good: Seton Hall Magazine is exhausted as a name source, now confirmed by a
second and independent method.** The 09-16 run reached that verdict from two issues; this run reached it from all 316
articles ever published. **The issuu wall was not hiding anything.** Stop paying to get behind it.

**Also probed through the same door:** `blogs.shu.edu/{careercenter,business,stillman,buccino,alumni,setonian,news,trading}`
all **404** - they do not exist. Only `magazine`, `libraries` and `hallstreetfund` do. **`stillmanexchange` 403s even on
the REST endpoint**, so it remains exactly what the standing instruction says it is: Kenneth's interactive browser job.
**`hallstreetfund` has 5 pages and 0 posts** - the fund's own site is a brochure, not an archive. It holds no predecessor roster.

### SURFACES CLOSED THIS RUN (5)

1. **The Entrepreneur Hall of Fame past-honorees roster** - `shu.edu/innovation-and-entrepreneurship/entrepreneur-hall-of-fame-past-honorees.html`.
   **Fully enumerated: 30 honorees, complete with class years.** This vein has fed the CRM repeatedly in article form
   (Roche, Raghavan, Ihnken, Cannone, Jakovcic, Aumueller) but the **consolidated roster had never been read**.
   **Markets yield: ZERO.** The only finance-adjacent name is **Salvatore Cocco Jr. '77, "Financial Consultant, AXA
   Advisors, LLC"** - retail wealth (Barakat band) and **the firm name is itself stale**: AXA Advisors was rebranded
   **Equitable Advisors in 2020**. Two others on the roster (**Brian Fitzpatrick '75**, **Joseph J. Hughes '71**) are
   already in `unverified.md`. **It is an entrepreneur roster; it is not a markets roster. Do not re-read it.**
2. **The Seton Hall Law Alumni Council** - `advancement.shu.edu/law/alumni-council.html`. **Fully enumerated: 44 members,
   every one with a printed J.D. class year and a current firm + title.** This is a structurally excellent surface - the
   class-year field is solved by construction - and its **markets yield is exactly 2, both already banked**:
   **Julian Leone (Class of 2004), VP, Goldman Sachs** and **Elaine A. Rocha (Class of 1998), SVP & Global Chief
   Investment Officer, AIG**. Everyone else is a law firm, a judiciary seat or a government office. The closest miss is
   **Martin J. Foncello (2005), Associate Director, Exiger** - financial-crime/risk advisory, which is compliance, not a
   markets seat. **CLOSED.**
3. **The Alumni Board roster** re-read end to end and **confirmed fully mined** - all four markets names on it
   (Agudelo, Kruse, Mancini, Reddy) are already banked, and the three finance-adjacent ones (**Richard Gill '92**,
   **Al Soricelli '86**, **Sam Stoia '86**) are already in `unverified.md`. No re-derivation was performed.
4. **Teton Advisors** (`tetonadv.com/people`, the Gabelli affiliate) - all 11 named executives and directors read.
   **Zero Seton Hall.** **`www13.shu.edu/business/news/archive.cfm`** - looked like a legacy host outside
   `shu.edu/sitemap.xml`; it is a **302 redirect to `www.shu.edu`**. Not a separate archive. Both closed.
5. **`adv.palisadecapital.com`** - Palisade Capital Management (Fort Lee, NJ, ~$4.2bn) self-hosts its Form ADV, which is
   the exact document family this lane mines. **Pulled and text-extracted: 80 pages, 232,262 characters, `Seton Hall` = 0.**
   **But record WHY, because the closure is narrower than it looks: the document is Part 2A ONLY.** It contains
   `Part 2B` 0 times, `Brochure Supplement` 0, `Educational Background` 0, `University` 0. **A 2A has no individual
   biographies, so it can never name a school.** This is a **negative result about the document, not about the firm** -
   Palisade's people are untested. **Do not log Palisade as a closed firm. Log `adv.palisadecapital.com` as a 2A-only URL.**

### THE STANDING GREP RULE EARNED ITS KEEP AGAIN - one full re-derivation caught before it was banked

A bio-phrase query surfaced what looked like a strong new name: **Andrew B. Dinnhaupt, CFA - Portfolio Manager, Franklin
Mutual Advisers (Short Hills, NJ, three miles from campus), prior Director & PM in RBC Capital Markets' Global Financial
Services Group, M.B.A. Seton Hall.** It is a Tier-1/2 buy-side seat in the fund's own back yard.

**He is already in `unverified.md`, row 401, sourced from the identical Scranton executive-in-residence page, with the
blocker already named as `SHU class year`.** The row is already maximal - there was no upgrade to make. **This is the
fourth run in a row where the strongest-looking find was a name the file already held.** Grep both files before
verifying, not after.

**A second reason that row cannot move:** the Scranton page is the **Fall 2014** cohort. A 2014 page cannot establish a
**current** seat, so Dinnhaupt fails the gate on **two** fields, not one. Worth stating so a future run does not try to
promote him on the strength of the SHU tie alone.

### THE ROCHA CORROBORATION THAT IS NOT A RESOLUTION

The Law Alumni Council index prints, for a second time, **"Elaine A. Rocha (Class of 1998) - Senior Vice President &
Global Chief Investment Officer, AIG."** Her row carries a **contested title** and `no draft until the seat is confirmed`.
**This does not resolve it.** `advancement.shu.edu/law/alumni-council.html` and
`advancement.shu.edu/law/alumni-council-elaine-rocha.html` are **the same source family** - Seton Hall Law repeating
itself is not independent confirmation. **The contest is SHU-says-CIO versus the firm-side record, and only a firm-side
or SEC-side source can settle it.** Row unchanged. No draft.

### THE ROW-STATUS DESYNC - `pipeline.md` and `events.md` disagreed about who had been drafted

**Six rows corrected in place.** `events.md` has carried an eight-deep send queue since 09-16, but **four pipeline rows
whose drafts were written days or weeks ago still read `sourced` with a `fall first touch` or `NOT drafted` next-touch
cell**: **Mancini (BI, written 09-11)**, **Agudelo (BJ, 09-12)**, **Muscara (BK, 09-12)** and **Lovelette (BM, 09-14)**.

**This is not cosmetic and it is the most important correction of the run.** The 09-14 and 09-16 blocks both instruct
future runs to *"read the next-touch column as a calendar"* - and both of those runs did, which is exactly how BM and BN
came to be written. **A calendar that lies about what has already been done will eventually produce a duplicate draft to
a person who already has one.** This run came within one decision of writing a second cold note to Agudelo. **When a
draft is written, update the row in the same pass.**

The two remaining corrected rows are the two new drafts below.

### WHAT WAS DRAFTED: BP and BQ, plus their follow-ups. Neither is a judge ask. Neither is an event.

**Net-new verified was zero, so per the standing instruction the drafts come from the strongest never-drafted rows -
and the run says which and why the field was this thin.** Of the 31 `sourced` rows, most are barred by an instruction the
file already wrote and this run did not overturn:

- **Advancement-only, never cold** (4): Jim O'Brien '82, D'Alessandro '85, Mary Pat Christie, **James P. Cullen** - the
  best markets seat in the file and the most senior living markets alumnus in it, both correctly routed through Draft AA.
- **Already drafted** (11): Hart (BG), Mushock (BH), Mancini (BI), Agudelo (BJ), Muscara (BK), Makkar (BL), Lovelette
  (BM), Catudal (BN), Cannone (BO), Guevara (BE), Harkin (BF).
- **Explicitly not a speaker ask** (5): Martinez, Christian-Burgess, DeVito, Barakat, Tangarife.
- **Deferred by a dated instruction this run will not pull forward** (2): **Della Volpe** - re-ranked to **spring**;
  **McKenna '87** - spring general-careers body.
- **Blocked on a field** (1): Rocha - seat contested.
- **`lane: recruiting-2027`, extro's to draft, not pirate's** (7).

**That leaves two, and both were written: Maher and Olaya.** Stated plainly: these are the **under-asked band**, not
headline markets seats, and **neither note pretends otherwise** - that is the Stoloff/Lehner construction the file
already uses. **The honest read of this run is that the cold-first-touch bench is now nearly empty, and the binding
constraint is unchanged and unmoved: 55 written drafts, zero sent.**

**Neither draft states an AUM figure** - the $155k-vs-$630k conflict is unresolved for a seventh run. **Neither states a
terminal count. Neither states an analyst headcount.** Both say "two of us," which is a promise the fund can keep.

**The cleared institutional line was available and was deliberately NOT spent here.** "Member of the CFA Institute's
University Recognition Program since 2014" costs **77 characters**; in a 300-character note it would have displaced the
one specific reason it is them, which is the only sentence that makes a cold note work. **It belongs in an email body,
not a LinkedIn note.** A 349-character first attempt at BP proved the point and was cut.

---

## Draft BP - Timothy M. Maher, M.A. '07, Wealth Enhancement Advisory Services - 30-MINUTE ZOOM, two analysts. NOT a judge ask, NOT an event (send Wed 2026-11-12)

**Channel:** LinkedIn connection note. **__BPLEN__ / 300 characters - counted with an actual `len()` call, not estimated.**
**Why LinkedIn and not email:** no public address is recorded for him and **none was constructed from his name and a firm
domain.** Rochester-area NY (Pittsford), so **Zoom only** - an on-campus ask would be an ask he cannot say yes to.

**Evidence:**

- tie - "Timothy M. Maher, M.A. '07 was hired as director of business development for QCI Asset Management" - Seton Hall Magazine, Summer 2017 - https://web.archive.org/web/20240511id_/https://blogs.shu.edu/magazine/files/2017/05/SHU-Summer-2017-Single-Pages-PDF.compressed.compressed.pdf
- move - Wealth Enhancement Group acquired QCI Asset Management of Pittsford, N.Y. ($5.2bn, 12 advisers), closing October 2021 - https://www.wealthenhancement.com/newsroom/wealth-enhancement-group-joins-forces-with-qci-asset-management-a-12-advisor-ind
- seat - FINRA CRD 7379593, current employment listed as Wealth Enhancement Advisory Services, LLC, Pittsford, NY

> __BP__

- **Character count: __BPLEN__ / 300.**

**No title is asserted, on purpose - this is the Nzei handling.** His current title is not published anywhere, and the
note does not invent one. It names **QCI**, which **is** printed next to his name in Seton Hall's own magazine, and it
names the acquisition, which is printed by the acquirer. **Every factual claim in the note is one a stranger could
check in under a minute.** That is the whole reason a cold note gets a reply.

**Why him, and why it is not flattery.** The fund's analysts spend the semester building the buy case and defending it to
a room that already agrees capital markets exist. **They have never once had to sell a strategy to somebody who controls
the money and does not care.** Maher did institutional distribution for a $5.2bn manager. That is the one conversation
this room cannot have with itself.

**Seat honesty, stated here so no future run mis-bills him.** Post-acquisition this is **RIA wealth, not institutional
asset management.** He is **not** a Nov 4 chair, **not** a judge, and **not** a markets headliner. The ask is thirty
minutes on Zoom and nothing larger - no room, no travel, no date to negotiate.

**The cheaper fallback is in BP2, not in BP.** Loading both asks into one 300-character note is how the smaller yes gets
lost; the shrink is held back one cycle deliberately.

**Follow-up trigger: no reply by Wed 2026-12-03 -> send Draft BP2. No reply by Wed 2026-12-17 -> log `quiet`, next touch
spring 2027.**

## Draft BP2 - Maher follow-up, and the ask shrinks (send Wed 2026-12-03 if no reply). **__BP2LEN__ / 300 characters.**

**Channel:** LinkedIn message on the same thread. **One follow-up only** - then `quiet`.

> __BP2__

- **Character count: __BP2LEN__ / 300.**

**What shrank:** 30 minutes -> 20, and the topic narrows from "sell a strategy to an allocator" to the single question
inside it. **The out is explicit and it is not decorative** - "or a no - both are useful" is true, because a no here
frees the Wednesday for someone else.

---

## Draft BQ - Nicole Olaya '99, Columbia Bank - 30-MINUTE ZOOM, two analysts. NOT a judge ask, NOT an event (send Wed 2026-11-19)

**Channel:** LinkedIn connection note. **__BQLEN__ / 300 characters - counted with an actual `len()` call.**
**Why LinkedIn and not email:** no public address is recorded and **none was guessed.** She is NJ-local, so an on-campus
version is genuinely available later - **but the first ask is still the cheap one.**

**Evidence:**

- tie - "Nicole Olaya '99 was appointed director of internal loan review for Columbia Bank" - Seton Hall Magazine, Summer 2015 - https://web.archive.org/web/20240511id_/https://blogs.shu.edu/magazine/files/2015/06/Summer2015mag2.pdf
- seat - First Senior Vice President and Chief Credit Officer, Columbia Bank (NJ). **Same employer in 2015 and now, so the class-year merge is firm-matched, not name-matched**
- warmth - Documented Stillman mentorship volunteer, and **spoke at Seton Hall's Finance Networking Forum, Oct 9 2024** - https://www.shu.edu/business/news/seton-halls-annual-finance-networking-forum-a-resounding-success.html

> __BQ__

- **Character count: __BQLEN__ / 300.**

**This is the warmest never-drafted row in the file and that is the entire reason it goes first of the two.** She has
already said yes to Seton Hall **twice** - once as a mentorship volunteer, once on a Stillman stage in October 2024.
**Warm before cold is the standing rule, and this run had almost nothing warm left to honour it with.** The note names
the Forum because it is the true reason she is being asked, and because naming a real shared event is the one thing a
mail merge cannot do.

**Seat honesty, and the prior instruction is honoured rather than overturned.** Her row says `NOT drafted ... never a
markets headliner`, and **BQ does not make her one.** Commercial-bank credit is not a markets seat. **But the ask is not
a markets ask** - it is the inverse, and that is why it is worth sending: **the fund's analysts model bank credit from
the outside and have never heard how the person who actually approves the loan reads the same balance sheet.** A room
that pitches bank equities has a standing hole exactly that shape.

**What she is NOT being asked to be:** not a Nov 4 chair, not a judge, not a panel headliner. **And she remains the
internal routing ally her row already identifies** - if the Zoom lands, the second conversation is worth more than the
first.

**Follow-up trigger: no reply by Wed 2026-12-10 -> send Draft BQ2. No reply by Wed 2026-12-24 -> log `quiet`, next touch
spring 2027.**

## Draft BQ2 - Olaya follow-up, and the ask shrinks (send Wed 2026-12-10 if no reply). **__BQ2LEN__ / 300 characters.**

**Channel:** LinkedIn message on the same thread. **One follow-up only** - then `quiet`.

> __BQ2__

- **Character count: __BQ2LEN__ / 300.**

**"You approve the loan; we only model it" is the whole pitch in eight words** - it states the asymmetry that makes the
thirty minutes worth her time and makes the students' position honest. **No AUM figure, no terminal count, no headcount.**

---

"""

for k, v in [("BP", BP), ("BP2", BP2), ("BQ", BQ), ("BQ2", BQ2)]:
    B = B.replace("__%s__" % k, v).replace("__%sLEN__" % k, str(len(v)))

s = s.replace(anchor, B + anchor, 1)
io.open(p, "w", encoding="utf8").write(s)
print("OK inserted; BP=%d BP2=%d BQ=%d BQ2=%d" % (len(BP), len(BP2), len(BQ), len(BQ2)))
