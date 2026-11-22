# Services-firm rewrite of the "What I install" section (DRAFT, 2026-11-21)

Kenneth, 11-21: "we want to do the work with ai but we are a 'services' firm consultancy". This rewrites the site section he pasted (`Auctus Website New/index.html`, `#services`, lines 952-987 at 50248ad) so Auctus reads as the firm that does the work, with AI as the way the work gets done. It doesn't read as a vendor that installs software.

- **Unchanged:** the structure, the three "Moves ..." labels and the HTML classes. Only the words change.
- **No new claims:** no clients, team size, results or prices.
- **Not applied to the site repo.** The edit and the push are Kenneth's (ANVIL ships).

## What changed and why

| Spot | Now | Rewrite | Why |
|---|---|---|---|
| Heading | Three things I install, and the number each one moves. | Three kinds of work I take off your plate, and the number each one moves. | "Install" sells a product; this sells the work. |
| Intro | Every install is tied to a number... | You hire Auctus to get work done, not to buy software... | Says the service model first. |
| Card titles | AI workflows / Automations / Proprietary software | Inquiries and follow-up / Back-office hand-offs / Custom tools | Names the work, not the technology. Each fits one line at desktop width (checked in the 11-21 preview). |
| Stance | I build what I recommend. | I do the work myself. | The consultancy line: the person who scopes it also does it. One line, like the original. |

## Drop-in HTML (replaces lines 955-985)

```html
    <div class="head reveal">
      <h2 id="what-h" class="serif">Three kinds of work I take off your plate, and the number each one moves.</h2>
      <p>You hire Auctus to get work done, not to buy software. I take on the work that eats your team's week and do it with AI, with a person on your side approving what matters. Every engagement is tied to a number you already track: hours, cost per job or revenue per lead. If it won't move one of them, I won't take it on.</p>
    </div>
    <div class="install">
      <article class="card reveal">
        <p class="moves">Moves time</p>
        <h3>Inquiries and follow-up</h3>
        <p>I take over the writing your team does by hand: answering new inquiries, drafting follow-ups and preparing documents. AI does the first pass and someone on your team approves what matters. The routine stops eating the week.</p>
        <p class="eg">Inquiries answered in minutes. Documents ready for your review.</p>
      </article>
      <article class="card reveal">
        <p class="moves">Moves cost</p>
        <h3>Back-office hand-offs</h3>
        <p>I find the steps where your people copy, chase and re-key between tools, and take that work off them: records updated, documents requested, reports assembled. Fewer errors and less overhead on every job.</p>
        <p class="eg">The Monday report is done before Monday. Nobody chases paperwork.</p>
      </article>
      <article class="card reveal">
        <p class="moves">Moves revenue</p>
        <h3>Custom tools</h3>
        <p>When off-the-shelf doesn't fit, I build what your business runs on, such as lead scoring, pricing, a pipeline or a client portal, and I keep it running. You own it outright.</p>
        <p class="eg">The right leads first. Faster quotes. A process competitors can't buy.</p>
      </article>
    </div>
    <div class="stance reveal">
      <h3>I do the work myself.</h3>
      <div>
        <p>Most consultants hand you a strategy deck and leave. I start from one number, such as hours per week or revenue per lead, do the work that moves it inside the tools you already use, and measure that same number again once it's running.</p>
        <p>Any industry qualifies. If the same work repeats every week, or leads go cold before anyone answers, there is work I can take off your plate.</p>
      </div>
    </div>
```

## Before this goes live (Kenneth's calls)

1. **The ongoing commitment.** "I keep it running" and "I take over the writing" promise ongoing work: the optional Managed stage on the site. If Auctus only builds and hands over, drop "and I keep it running" and change "I take over" to "I set up".
2. **"I" vs "we".** The page says "I" everywhere and the "Who you'll talk to" section says the founder builds every system himself. If "services firm" should read as a firm, it's a page-wide switch to "we", not just this section.
3. **"Install" appears in 9 more places on the page.** For one consistent services-firm voice, they need the same pass:
   - the meta description (line 87);
   - the JSON-LD service and FAQ text (lines 118, 151);
   - the nav and footer "What we install" (lines 577, 1191);
   - the How-it-works steps (lines 1013, 1019);
   - the "Who you'll talk to" section (line 1112: "the person who installs your system and runs it");
   - the FAQ answer (line 1163).

   Line 1112 already says the services model well ("installs your system and runs it after it ships"). A full-page pass is a small follow-up if you want it.
