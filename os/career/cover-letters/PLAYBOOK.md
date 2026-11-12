# Cover letter playbook

Built 2026-11-11 from published guidance and the few real data points that exist (sources at the bottom). Kenneth asked: "learn from the ones on the internet how to write one and phrase one." Every cover letter JARVIS, OUTCRY or hunter drafts follows this file. Change it here, not in a packet.

---

## 1. Who reads it, and what that does to the letter

The resume is the screen. A former Goldman campus recruiter (Peter Su, quoted in eFinancialCareers, 2025) said he spent 10–30 seconds per resume. Candidates with a high GPA and strong experience went straight to tier one on the resume alone. For the tier below, the cover letter was "a key differentiator": he read it to find "something extra, something special that I missed."

**A Seton Hall sophomore applying to S&T is in that second tier.** For Kenneth, the letter matters more than the average advice implies, not less.

S&T interviewers often read the letter during market hours, between up to ten interviews, and most only glance at it (salesandtrading.org). So it has to work for a skimmer: short, a lot of white space, and the strongest fact in the first two lines.

**Tailoring pays, and a generic letter still beats no letter.** ResumeGo ran a field experiment: 7,287 applications sent to real job-board postings from 2019 to 2020, with the letter randomized. Callback rates were 16.4% with a tailored letter, 12.5% with a generic one and 10.7% with none, so tailored letters ran about 31% ahead of generic ones. Caveats: these were general job-board roles, not banks, and these figures come from secondary write-ups because the original report could not be fetched. The widely quoted "53%" figure compares tailored letters with *no* letter, not with generic ones. Don't repeat it as a tailoring number.

**Rule:** when a letter is optional, send one. When time is short, tailor only paragraph 3 (§3). A per-firm paragraph on a solid template is the move that pays.

---

## 2. Length and format

| | Default | Notes |
|---|---|---|
| Words | **250–320** | Never over 400. Goldman's cap is 300 words and it's enforced: "people have been put aside for less" (eFC). Paste boxes and statements of interest: 150–200. |
| Paragraphs | 4 (range 3–6) | No paragraph over ~5 lines. No wall of text anywhere. |
| Page | One page, visible white space | "Short enough that there's significant white space on the page" (salesandtrading.org). |
| Type | Same font and size as the attached resume (11–12pt) | Match the resume's style (Jeff Su via eFC). The resume generator uses Garamond. |
| Salutation | Named person > "Dear [Firm] Recruiting Team," > "To Whom It May Concern:" | Career-office samples (Wharton, Vanderbilt, Kellogg) all name the addressee. salesandtrading.org accepts TWIMC for S&T. The middle option is JARVIS's call, not a source's. |
| Contact | Name, school email and phone at the bottom | "In case the cover letter gets separated from your resume" (Wharton). |
| File | PDF, named `Lionel, Kenneth Cover Letter - <Firm>.pdf` | Build it, don't hand-make it: `python os/career/cover-letters/build_pdf.py <role-slug>`. It reads the letter from the role file, uses the resume's Garamond and contact line, fits the type to one page, archives any older PDF, and writes a PNG preview to `resume-2026-08/previews/`. Look at the preview. |

---

## 3. The four paragraphs

Every serious source converges on the same shape: M&I, eFinancialCareers (with ex-Goldman and ex-BofA recruiters), Wharton, Vanderbilt and salesandtrading.org. Who you are and the hook, then evidence, then why this firm, then a short close.

**P1: Hook plus identity (2–3 sentences).**
An HBR-cited recruiter wanted the letter to open with "the punch line": why this job, and what you bring. Every career-office template puts who you are in the first lines. Do both: lead with the strongest specific fact, and get *Mathematical Finance sophomore at Seton Hall* in by sentence two at the latest. A skimmer who reads two lines should know who you are and why you're worth the next ten seconds. If you've met someone at the firm, P1 is where their name goes (Wharton, Vanderbilt, eFC), but only with their permission and only if the conversation happened.

**P2: Evidence (one paragraph, or two short ones).**
Specific, quantified, and *with the reasoning behind it*. Mai Le, a former Goldman IB associate who ran CoverLetterLibrary: "Many successful trading cover letters feature the candidate's trading return profile and their rationales for their success or failure." From Wharton: "Do not just make broad generalizations about your skill set... do not simply restate what is on your resume." Alison Green (Ask a Manager) makes the same point: a letter that summarizes the resume "isn't accomplishing anything." **The resume says what you did. The letter says why it mattered, what you learned, and what it says about how you'll work.** Pick one or two pieces of evidence and go deep. Never list five.

**P3: Why this firm. This is the paragraph that gets tailored every time.**
Use the **swap test**: if you could paste another firm's name in and the sentence still works, it isn't a reason. Two failure modes are named directly. Copying the firm's website ("170 locations across 90 cities" was called "obviously very poor" by Victoria McLean, ex-Goldman and BofA recruiter). And flattery: "Telling Goldman or Citi you want to work for them because they are the best is not going to impress anyone." What works is where the firm is going (investor letters, earnings calls, its own research), how it differs from peers, the people you met, and the link between what the firm does and the work you've already done. Pull the facts from `os/career/firm-intel/firms/<firm>/DOSSIER.md` and `facts.json` when they exist, and cite nothing that isn't in them or in the posting.

**P4: Close (1–2 sentences).**
Thanks, availability, contact. This is the one generic paragraph, by design (McLean). Name the next step: "I'd welcome the chance to talk about [one specific thing]." Don't re-pitch.

---

## 4. S&T-specific rules

1. **Name an asset class, not a product, on a rotational summer analyst application.** "Rates" or "equities", not "equity derivatives" or "interest-rate swaps", unless the posting is for that desk. Over-specifying reads as presumptuous, and the reader may sit on a different desk (salesandtrading.org).
2. **Show you get how S&T works:** market making, desk structure, rotational vs. fixed placement. Say which one the program is and why that suits you. That signal does more than polish.
3. **Trading letters carry a result and its reasoning, losses included.** Sales letters carry evidence of selling. This is why the FOMC "lost to the futures strip" line works (see `bin/loops/lessons/career-pipeline.md`, les-00018): the unflattering number is the credible one.
4. **Check the firm name in the final file every time.** "You'd be surprised how many cover letters at Goldman express the candidate's interest in working at JPM" (salesandtrading.org).

---

## 5. Phrasing

### Openers: four patterns that do work

Each pattern below has a source behind it. The bracketed parts take real facts only.

- **Result first.** Kenneth's own Graham line is the model: *"In September I built a model of the Federal Reserve's reaction function, then published the test it failed."* A concrete action, a date, and a twist that makes the reader want sentence two.
- **Conversation first** (only if it happened): *"After talking with [Name] on your [asset class] desk about [the specific thing], I [what you did about it]."*
- **The firm's own distinctive fact first:** *"[Firm] runs [specific strategy or business line] alongside [the other one], and my own work sits on the line between them."* It has to pass the swap test.
- **Identity plus a claim** (the conservative version): *"I'm a Mathematical Finance sophomore at Seton Hall, and most of what I've learned about markets came from building [thing] and testing it against [benchmark]."*

### Openers to kill

- *"I am writing to apply for the [X] position."* The reader already knows that. It spends the one sentence a skimmer reads on nothing. Older career-office templates still open this way ("Please accept my attached resume..."), so it isn't fatal. It's just wasted.
- *"My name is Kenneth Lionel and..."* Your name is in the signature.
- Anything that opens with an adjective about yourself.

### Body: phrases that cost credibility

These come straight from the sources' rules: no empty statements (Mai Le, "never, ever"), no flattery (McLean), back every assertion with an example (Wharton). Most are also on the slop lexicon.

| Cut | Why | Replace with |
|---|---|---|
| "highly motivated", "detail-oriented", "strong analytical and quantitative abilities", "passionate about markets" | An adjective with no fact under it. Every applicant writes it. | The fact that would make a reader think the adjective. |
| "storied", "esteemed", "world-class", "the best platform" | Flattery. "Not going to impress anyone." | What the firm does that connects to your work. |
| "I believe I would be a great fit" / "I am confident that I possess" | The reader's conclusion to draw, not yours. | The evidence that makes them draw it. |
| "leverage my skills", "make an immediate impact", "add value" | Corporate filler, and a high-frequency AI tell. | What you would actually do in the seat. |
| "I am thrilled / excited to apply" | Enthusiasm without content reads as desperation. HBR/Gallo: "enthusiasm without desperation." | Show interest through specificity. |
| Restating a resume bullet word for word | "If your cover letter basically summarizes the information in your resume, it's not accomplishing anything" (Green). | The why or the lesson behind that bullet. |

### Closers

- *"I'd welcome the chance to talk about [one specific: the model, the desk, the program]. I'm reachable at [phone] or [school email]. Thank you for your time."*
- Sign with first and last name. "Sincerely," and "Best," both work. Don't add a P.S.

---

## 6. AI-tell risk

Hiring-manager surveys conflict, and they're vendor-run, so take them as direction rather than precision. TopResume (May 2025, about 600 U.S. hiring managers) found roughly 1 in 5 would reject a letter they judged AI-written, and 52% accept AI help for drafting and proofreading. A CV Genius survey of 625 hiring managers had 57% "far less likely to hire" and 74% claiming they can spot AI use. In TopResume's own test, managers correctly spotted AI-written resumes only 33.5% of the time. **The real failure is generic writing.** A letter built on specific, checkable facts in Kenneth's cadence isn't what gets flagged.

So, before any letter ships:
- `python bin/slop/score.py <letter.md>` (deterministic, $0, no model). Fix every hit, or name why it stays.
- Keep the typography plain: few em-dashes, no triads of adjectives, no "not just X, but Y" constructions.
- Read it aloud once. If a sentence isn't something Kenneth would say to a trader across a desk, rewrite it.

---

## 7. Honesty gates (JARVIS standing rules)

These rules outrank everything in §5.

1. **Every number traces to a file.** FOMC figures come from `fomc-engine/README.md`, the order-book simulator's from its `docs/realism-report.md`, pipeline counts from `deals.json` (re-count first). GPA comes from the *current* resume build: it has shifted 3.9 → 3.8 and MASTER prints 3.7, so read it, never recall it.
2. **Never claim a client was signed** (none has been, per Kenneth on 09-02). Never call the Unity club chartered. HSF stays "Co-Vice President" with "alongside the Presidents".
3. **Never name a person Kenneth hasn't spoken to, or a conversation that didn't happen.** Name someone only with their permission.
4. **The letter must not cite anything the attached resume can't back up.** If the letter leads with a project, that project has to be on the variant being attached (see `cv_route.py claims` for the bullet-level version of this check).
5. **Kenneth-stated facts are allowed and get marked as such in the packet.** They are never upgraded into sourced facts.

---

## 8. Pre-ship checklist (hunter and OUTCRY run this, Kenneth sees the result)

1. Firm name is correct everywhere, and no other firm's name appears anywhere in the file.
2. Word count is under the posting's cap (or under 320 by default).
3. Identity appears by sentence two. Hook is in sentence one.
4. P3 passes the swap test.
5. Every number maps to a source file; Kenneth-stated facts are marked.
6. Every claim is visible on the attached resume variant.
7. Slop score is clean.
8. The close carries thanks, availability and contact.
9. One page, same font as the resume, white space visible. Rasterize the PDF and look at it (the resume system's lesson: text checks miss layout defects).
10. Before high-stakes letters, someone who knows Kenneth reads it once (Gallo: "we're not good judges of our own writing").

---

## 9. Applied once: the Graham Capital draft (2026-11-11)

Checked the draft text in `areas/career/drafts/graham-capital-summer-internship-2027.md` against this file. The hook, the evidence and the why-them all pass. It's one of the stronger letters the sources would recognize: a result with its reasoning, a loss stated plainly, and a P3 that fails the swap test for every firm except Graham. Three gaps:

1. **Identity sits in the last paragraph.** A skimmer reading 10–30 seconds won't learn he's a Seton Hall sophomore until the bottom. Move it to sentence two.
2. **No salutation and no close.** The draft goes hook → sign-off with no thanks, availability or contact line.
3. **No person named.** That's correct if he hasn't spoken to anyone at Graham. Don't add one that didn't happen.

**Fixed the same night.** On Kenneth's "redo them," every live letter was rebuilt to this file (16 rewritten in place). Three were already submitted (both Gemini roles, Kalshi), so they were left exactly as sent and tagged, because interview prep has to match what the reader saw. The rebuild caught three claims no file backs: a "carried a quota in door-to-door field sales" line (Loop Taxable), Alt. Ego "on Supabase" (it moved to Neon on 08-17, Auctor), and "in-person" Primerica appointments (Rilla). **Re-verifying claims is part of a rewrite, not a separate job.**

---

## Sources

Read in full (fetched 2026-11-11):
- [salesandtrading.org: Sales and Trading Cover Letter: Example and Tips](https://salesandtrading.org/blogs/st/sales-and-trading-cover-letter). S&T format, the asset-class-not-desk rule, rotational vs. fixed, the wrong-bank warning, sample letter.
- [eFinancialCareers: The cover letter that will get you a job in a bank (2025)](https://www.efinancialcareers.com/news/finance/cover-letter-template-will-get-job-banking). Quotes from Peter Su (ex-Goldman campus recruiting), Victoria McLean (ex-Goldman/BofA recruiter, CityCV), Mai Le (ex-Goldman IB, CoverLetterLibrary), Mark Hatz (ex-Goldman/PWP M&A), Kenji Farré; the Goldman 300-word cap.
- [Wharton MBA Career Management: Cover Letter Samples](https://students.mbacareers.wharton.upenn.edu/wp-content/uploads/2014/11/clsamples06.pdf). Paragraph-by-paragraph template and finance/S&T samples.
- [Vanderbilt Career Center: Finance cover letter sample](https://cdn.vanderbilt.edu/vu-wp0/wp-content/uploads/sites/205/2017/08/16134610/financeCoverLetter.pdf).
- [Kellogg: Investment Banking Cover Letter sample](https://www.kellogg.northwestern.edu/alumni/career-development/articles-videos-and-career-guides/article-investment-banking-cover-letter.aspx).

From search summaries only (the full pages block automated reads, so these points are second-hand):
- [Ask a Manager (Alison Green): how to write a cover letter that will get you a job](https://www.askamanager.org/2023/07/this-is-how-to-write-a-cover-letter-that-will-get-you-a-job.html) and [what your cover letter doesn't need to do](https://www.askamanager.org/2013/12/something-your-cover-letter-does-not-need-to-do.html). Don't restate the resume; cover the top 3–5 requirements, not all of them.
- [Mergers & Inquisitions: Investment Banking Cover Letter Template](https://mergersandinquisitions.com/investment-banking-cover-letter-template/). Template structure; the exact paragraph text was not reached.
- HBR / Amy Gallo on cover letters, via secondary summaries ([UVA Economics](https://economics.virginia.edu/node/694631)). Punch line first, look forward, get one outside read.
- ResumeGo tailored vs. generic vs. no-letter field experiment, via [ResumeOptimizerPro](https://resumeoptimizerpro.com/blog/do-you-need-a-cover-letter-2026) and [coverlettercopilot](https://coverlettercopilot.ai/blog/should-i-write-a-cover-letter-for-every-job). The original report was not reached.
- AI-use surveys: [TopResume (2025)](https://topresume.com/career-advice/ai-in-hiring-survey); the CV Genius and Resume Now figures came via secondary summaries. Vendor-run, and they conflict.

Not yet read, worth a pass when the box has headroom: the M&I template text itself, and Ask a Manager's real before-and-after letters (2014, 2019 posts).
