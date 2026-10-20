# S&T new targets: 2026-10-12 overnight batch (status: for-kenneth-review)

> **Superseded 2026-10-20 for 15 of these 21.** Kenneth's short, about-them style replaced the drafts below for
> McCloskey, Collazo, Hasty, Dunn, Parker, Kiselica, Masterson, Raymond, Matsuda, Yelensky, Smith, Jaglowski,
> Koelewyn, Gonzalez and Pilecki. Send from `2026-10-20-shu/`, not from here. The 6 MDs (Harding, Price, McLaverty,
> Mingione, Billups, Kirshenbaum) are held until a headcount is on file (see `2026-10-20-shu/README.md`).

**Nothing here is queued or sent.** These join the ~100 S&T and E-Club drafts already waiting for your review.
This batch has no path to a mailbox by design:

- The 21 contact files carry the draft under `## Proposed draft (for Kenneth's review: NOT queued)` and have **no**
  `headline:`. `bin/network/st_line.py queue` only picks up a `## Draft` heading plus a headline, and its output
  (`st-emails.json`) is what the SHU Outlook auto-send path reads. Checked: `py -3 bin/network/st_line.py queue --dry-run`
  would queue 52 existing contacts and **0 of these 21** (re-checked after all 21 were built).
- **To approve one:** in its contact file, rename the heading to `## Draft`, add the `headline:` line the file names,
  and run the normal queue. One at a time is fine.

## What the batch is

- **21 verified (target 20).** Every address is printed on the person's own employer page and was re-fetched and
  matched tonight (`work/network/verify_emails.py`). None was guessed. Two are Cloudflare-protected and were decoded from the page's own bytes.
- **Sourcing reality:** 11 research passes, ~500 firm sites. Boutique sell-side bios now mostly print a phone, a
  web form or `info@`, and almost never a person's address. ETF issuers print only desk aliases. The surface that still yields is **small and mid-size
  buy-side managers** (13 of 21) plus a few regional dealers (8 of 21). Few of these are in NY/NJ. Northeast firms
  with printed emails were either already in your CRM or don't print them. Per-surface blockers are in
  `runtime/overnight/2026-10-12/work/network/st-*-blocked.md`.
- **Seniority mix:** 3 analyst, 3 associate, 4 VP, 5 director, 6 MD. Juniors are dated first because they reply
  more. MDs get a question and no meeting ask (your 09-29 hybrid rule). Non-MDs get a 15-minute ask with two named
  weekdays one week after the proposed send.
- **Gates:** `bin/outbound/human_voice.py` 21/21 pass. `os/career/outreach/gate.py` 21/21 cleared (boilerplate 0–12%).
  Three drafts were first held on ANCHOR (no firm-specific fact) and fixed by naming the firm. Masterson's firm name
  ("Bradley, Foster & Sargent") trips a false positive on the word "Foster", so his note anchors on "Hartford".
- **Dates:** Nov 10 → Dec 18, then Jan 5–6 2027. One new note per weekday, only on days already carrying ≤2 S&T
  touches. Skipped: Nov 4 (The Journey), Nov 13 (Baruch conference), Nov 25–27 (Thanksgiving), Christmas week. No
  offered call day falls on a holiday. October is full (6–9 S&T touches a day through 10-29). If a send slips,
  re-date the two weekdays inside the note.
- **Held, not drafted:** Jim McCourt (Meeder). The printed title is "Director, Advisory Services", and trading is one
  duty in his bio, so it isn't a trading seat. Near misses with an email but no bio, or a bio but no email, are in the
  brief (`JARVIS/wiki/raw/agents/extro/2026-10-12-rooms-list.md` §4) if you want to relax a gate yourself.
- **One door per house** is held throughout. Same-firm alternates are named in each contact file's Notes and were not sourced.

## The drafts (in proposed send order)

### 1. Kiernan McCloskey — Research Analyst & Trader (Fixed Income), Chartwell Investment Partners (Berwyn, PA) (analyst, priority high)

- **To:** Kiernan.M.McCloskey@chartwellip.com (printed on https://www.chartwellip.com/about-us/investment-professionals/bio?_=Kiernan.M.McCloskey)
- **Proposed send:** 2026-11-10 · **Hook:** "Kiernan is a Research Analyst and Trader for Chartwell's Fixed Income strategies. She joined the firm in 2021. Previously, Kiernan was an analyst in the real estate advisory group at Duff & Phelps."
- **Subject:** Duff & Phelps to a bond desk · **Words:** 90

```
Hi Kiernan,

You moved from real estate advisory at Duff & Phelps to a Chartwell seat that is half research analyst, half fixed income trader. I haven't seen many roles that combine the two.

I'm studying Mathematical Finance at Seton Hall, second year, and the line between research and trading is the part of the job I can't see from campus.

Does doing both make you a better trader, or does one side end up taking over? Would 15 minutes Tuesday 11/17 or Wednesday 11/18 work?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Kiernan,

Resending this once in case it slipped. A one-line answer on whether research makes the trading better would be plenty.

Kenneth
```

### 2. Kyle Collazo — Junior Trader, Tocqueville Asset Management L.P. (analyst, priority high)

- **To:** kyle.collazo@tocqueville.com (printed on https://tocqueville.com/people/)
- **Proposed send:** 2026-11-11 · **Hook:** "Kyle Collazo is a Junior Trader at Tocqueville Asset Management. He joined the firm in 2026 following his graduation from Rollins College where he majored in Business Management with a concentration in Finance."
- **Subject:** Rollins to Tocqueville's trading desk · **Words:** 78

```
Hi Kyle,

Your Tocqueville bio says you joined the trading desk in 2026, right after Rollins, with a business management degree and a finance concentration. That's the jump I'm working toward.

I'm a Math Finance sophomore at Seton Hall.

What did getting a buy-side trading seat actually involve from your side: who did you talk to, and how early? If you're up for it, 15 minutes Wednesday 11/18 or Thursday 11/19 would be great.

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Kyle,

Bumping this once. Even two lines on how the Tocqueville seat came together would help a lot.

Kenneth
```

### 3. Nico Hasty — Equity Trader, Crossmark Global Investments (Houston) (analyst, priority high)

- **To:** nhasty@crossmarkglobal.com (printed on https://www.crossmarkglobal.com/about/)
- **Proposed send:** 2026-11-18 · **Hook:** "Nico Hasty joined Crossmark in May 2025 as an Equity Trader. Before joining Crossmark, Nico worked at Citibank in New York City, serving as an E2C (Execution to Custody) Product Analyst and most recently as a Securities "
- **Subject:** Citi securities lending to Crossmark · **Words:** 85

```
Hi Nico,

Your Crossmark bio goes from Citi in New York, first as an execution-to-custody product analyst and then a securities lending trader, to buy-side equity trading in Houston. Securities lending is the desk I know least about.

I'm a Seton Hall sophomore, Mathematical Finance, aiming for a trading seat in summer 2028.

What did the sec lending seat teach you that equity execution now relies on? Happy to take 15 minutes Monday 11/30 or Tuesday 12/1 if you have them.

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Nico,

Circling back once. A line on what securities lending taught you about execution would be plenty.

Kenneth
```

### 4. Matt Dunn — Assistant Vice President, Sales & Trading, Ziegler (B.C. Ziegler and Company), Capital Markets (associate, priority high)

- **To:** mdunn@ziegler.com (printed on https://www.ziegler.com/what-we-do/capital-markets/our-team/)
- **Proposed send:** 2026-11-20 · **Hook:** "Prior to joining Ziegler, Matt worked at Raymond James contributing to the development of both retail and 401(k) assets, as well as RBC where he worked on their proprietary municipal trading desk."
- **Subject:** Journalism degree to the RBC muni desk · **Words:** 89

```
Hi Matt,

Political science and journalism at Richmond, then RBC's proprietary municipal trading desk, then sales and trading at Ziegler. That route is the one I can't map from a campus.

I'm a Mathematical Finance sophomore at Seton Hall and help run our student-managed fund, which holds equities, so munis are the market I understand least.

What did the RBC prop desk teach you that the sales side at Ziegler still uses? Could you spare 15 minutes Monday 11/30 or Tuesday 12/1, after 4pm ET?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Matt,

Bumping this once. If a call is too much, one line on what the RBC prop desk taught you would be plenty.

Kenneth
```

### 5. Justin Parker — Associate Vice President, Davenport & Company LLC (Fixed Income Department) (associate, priority high)

- **To:** jparker@investdavenport.com (printed on https://www.investdavenport.com/capital-markets/fixed-income/professionals/)
- **Proposed send:** 2026-11-23 · **Hook:** "Prior to joining Davenport, he began his career at MicroVentures, a venture capital and private equity startup in Austin, TX."
- **Subject:** MicroVentures to the Davenport muni desk · **Words:** 80

```
Hi Justin,

Your path runs from MicroVentures, a venture startup in Austin, to trading and underwriting municipal bonds at Davenport. I'm curious what pulled you from early-stage deals to a bond desk, because I'm at a similar fork: I've started two small companies and I'm aiming for a sales and trading seat.

I study Mathematical Finance at Seton Hall, class of 2029.

Would 15 minutes work Monday 11/30 or Tuesday 12/1, any time after 3pm ET?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Justin,

Floating this back up once. If a call doesn't fit, a sentence on why you left venture for the muni desk would be just as useful.

Kenneth
```

### 6. Matthew Kiselica — International Equity Trader, Thompson, Siegel & Walmsley LLC (TSW) (associate, priority medium)

- **To:** mkiselica@tswinvest.com (printed on https://www.tswinvest.com/ourteam/all)
- **Proposed send:** 2026-11-24 · **Hook:** "Matthew is a graduate of the Rutgers University. He previously was employed at Capital Institutional Services and managed the international desk."
- **Subject:** Rutgers to TSW's international equity desk · **Words:** 81

```
Hi Matthew,

Your TSW bio has you running the international desk at Capital Institutional Services before trading international equities for TSW's own portfolio managers. The Rutgers line caught a New Jersey student's eye too.

I'm a Seton Hall sophomore in Mathematical Finance aiming at trading.

What changed most when you moved from the broker side to executing for your own PMs? A line back works, or 15 minutes Tuesday 12/1 or Wednesday 12/2 if you'd rather talk.

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Matthew,

One follow-up on this. A sentence on what changed moving from the broker side to the buy side would be plenty.

Kenneth
```

### 7. John B. Masterson — Securities Trader, Bradley, Foster & Sargent, Inc. (Hartford, CT) (vp, priority medium)

- **To:** jmasterson@bfsinvest.com (printed on https://www.bfsinvest.com/team/john-b-masterson)
- **Proposed send:** 2026-11-30 · **Hook:** "Breck joined the firm from Professional Planning Group, where he was Director of Research. Earlier, he worked at JP Morgan as a Risk Fund Accounting Manager."
- **Subject:** Director of research to securities trader · **Words:** 62

```
Mr. Masterson,

Your bio runs from fund accounting at JP Morgan to director of research at Professional Planning Group, then to the trading seat in Hartford. Research into execution is a direction I rarely see.

I'm a Mathematical Finance sophomore at Seton Hall, aiming at trading.

What does a research background change about how you work an order?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Mr. Masterson,

A quick follow-up. Even a sentence on what research changed about your trading would be useful to me.

Kenneth
```

### 8. Amy Raymond — Senior Fixed Income Trader (bio: 'VP and Senior Fixed Income Trader'), Cumberland Advisors (vp, priority medium)

- **To:** Amy.Raymond@Cumber.com (printed on https://www.cumber.com/team/amy-raymond)
- **Proposed send:** 2026-12-02 · **Hook:** "Amy also works with broker-dealers to structure customized new-issue maturities.  She joined the firm in 2000 and has over two decades of industry experience."
- **Subject:** Custom new-issue maturities · **Words:** 82

```
Hi Amy,

Your Cumberland bio mentions working with broker-dealers to structure customized new-issue maturities. I didn't know a buy-side desk could shape a new issue at all, and I'd like to understand how that conversation starts.

I'm a sophomore at Seton Hall studying Mathematical Finance, aiming at fixed income trading.

When you ask a dealer for a custom maturity, what makes them say yes? A line back would be great, or 15 minutes Wednesday 12/9 or Thursday 12/10.

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Amy,

Following up once. The question stands: what gets a dealer to agree to a custom maturity? A line is plenty.

Kenneth
```

### 9. Gracie C. Matsuda — Fixed Income Trader, Clifford Swan Investment Counsel (Pasadena, CA) (vp, priority medium)

- **To:** gmatsuda@cliffordswan.com (printed on https://cliffordswan.com/people/gracie-c-matsuda/)
- **Proposed send:** 2026-12-03 · **Hook:** "Gracie joined Clifford Swan in 2006 and serves as a Fixed Income Trader. Prior to this role, she gained extensive experience in the financial industry at Bank of America Capital Management, Security Pacific Investments, "
- **Subject:** Bateman Eichler to Clifford Swan · **Words:** 80

```
Hi Gracie,

Your Clifford Swan bio traces a fixed income career through Bateman Eichler, Security Pacific, City National and Bank of America Capital Management before twenty years on Clifford Swan's trading desk, and it doesn't run through the finance-degree pipeline most students assume is required.

I'm a Seton Hall sophomore in Mathematical Finance, at a school banks rarely recruit from.

What taught you the bond market most: a particular desk, a mentor, or the trades themselves?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Gracie,

Following up once. Even a sentence on what taught you the bond market would mean a lot.

Kenneth
```

### 10. Alex Yelensky — Director of Global Trading, A.G.P./Alliance Global Partners (director, priority medium)

- **To:** ayelensky@allianceg.com (printed on https://allianceg.com/our-firm/team/alex-yelensky)
- **Proposed send:** 2026-12-04 · **Hook:** "Since 1992, Mr. Yelensky has held various roles, starting as a financial advisor with Gruntal & Co. in the early 90s to transitioning into institutional Sales & Trading in the 2000s."
- **Subject:** Gruntal advisor to Director of Global Trading · **Words:** 76

```
Hi Alex,

Your Alliance Global Partners bio starts as a financial advisor at Gruntal in the early '90s and moves into institutional sales and trading in the 2000s. That direction is the one I care about, because I'm aiming at the institutional side from a school banks don't recruit at.

I'm a Seton Hall sophomore studying Mathematical Finance.

What made that move possible for you, and does the same door exist today?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Alex,

Bringing this up once more. If you have a minute, I'd value a line on what made the jump from advisor to institutional desk possible.

Kenneth
```

### 11. Jonathan D. Smith — the firm's equity trader (bio body: 'Jonathan serves as the firm's equity trader'), Buckhead Capital Management, LLC (Atlanta) (director, priority medium)

- **To:** jsmith@buckheadcapital.com (printed on https://www.buckheadcapital.com/team/jonathan-smith)
- **Proposed send:** 2026-12-07 · **Hook:** "Prior to joining Buckhead Capital, he was a senior trader in the Managed Accounts group for Invesco Capital Management. Previously, Jonathan was a Corporate Reorganization Analyst for Deutsche Bank and a Performance Anal"
- **Subject:** Invesco managed accounts to Buckhead · **Words:** 71

```
Hi Jonathan,

Your Buckhead bio starts in corporate reorganization at Deutsche Bank, runs through senior trader in Invesco's managed accounts group, and now has you as the firm's equity trader.

I'm a Mathematical Finance sophomore at Seton Hall, working toward trading.

Moving from a large manager's desk to trading for a boutique, what did you have to learn that the bigger desk had been doing for you?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Jonathan,

One follow-up. A sentence on what changed moving from Invesco's desk to a boutique's would answer it.

Kenneth
```

### 12. Tyler Jaglowski — Director, Becker Capital Management, Inc. (Portland, OR) (director, priority medium)

- **To:** tjaglowski@beckercap.com (printed on https://www.beckercap.com/about/people/tyler-jaglowski/)
- **Proposed send:** 2026-12-08 · **Hook:** "Tyler is a fixed income trader and analyst, working closely with the investment team. Prior to his role at Becker Capital, he was a credit trader at a specialty fixed income investment firm."
- **Subject:** Credit trader to Becker's bond desk · **Words:** 88

```
Hi Tyler,

Your Becker bio says you trade and analyze fixed income alongside the investment team, after credit trading at a specialty fixed income firm. Both halves in one seat is the setup I'd like to understand.

I'm studying Mathematical Finance at Seton Hall, class of 2029, and aiming at fixed income.

What's the biggest difference between trading credit for a specialist shop and running bonds for an investment adviser's clients? A short reply is plenty, or 15 minutes Tuesday 12/15 or Wednesday 12/16.

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Tyler,

Bumping this once. A line on how the specialist credit seat differs from the Becker seat would be plenty.

Kenneth
```

### 13. Rush "Buddy" Harding IV — Senior VP, Managing Director, Carty, Harding & Hearn, Inc. (Memphis, TN; fixed income broker-dealer) (md, priority medium)

- **To:** BHarding@cartyco.com (printed on https://cartyco.com/about-us/meet-our-team/)
- **Proposed send:** 2026-12-09 · **Hook:** "After playing basketball on scholarship at the University of Arkansas Little Rock, Buddy received his BS degree in health sciences and began his successful tenure at Crews and Associates where he was a consistent top 5 p"
- **Subject:** From UALR basketball to fixed income sales · **Words:** 71

```
Hi Buddy,

Your Carty bio goes from a basketball scholarship at UALR and a health sciences degree straight to being a consistent top-five producer at Crews. I play basketball and study Mathematical Finance at Seton Hall, so that jump stood out.

One question: what did selling bonds reward that the health sciences degree never trained?

Even a line back would help me aim my next two summers.

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Buddy,

Resending once in case this got buried. The question stands: what did the bond business reward that the degree never trained?

Kenneth
```

### 14. Phillip Price — Trader, Government, Austin, SAMCO Capital Markets, Inc. (md, priority medium)

- **To:** pprice@samcocapital.com (printed on https://www.samcocapital.com/team-members/phillip-price)
- **Proposed send:** 2026-12-10 · **Hook:** "Mr. Price began his career working in the back office operations at Republic Bank Texas in Dallas."
- **Subject:** Republic Bank back office to MBS trading · **Words:** 73

```
Hi Phillip,

You started in back-office operations at Republic Bank Texas, joined SAMCO in 1991, and now trade mostly mortgage-backed securities. Few traders start on the operations side.

I'm a sophomore at Seton Hall's Stillman School, majoring in Mathematical Finance, and I'm aiming at a trading seat.

Does knowing how a trade settles still change how you price MBS, or did that edge fade after the first few years?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Phillip,

One nudge on this. A one-line answer on whether the operations background still matters on the MBS desk would be plenty.

Kenneth
```

### 15. Kevin McLaverty — Managing Director, Global Equity Trading, Penserra Securities (Penserra Financial Ventures LLC) (md, priority medium)

- **To:** kevin.mclaverty@penserra.com (printed on https://penserra.com/services/equity-trading/)
- **Proposed send:** 2026-12-11 · **Hook:** "Prior to joining Penserra, he worked at Selia Securities and Susquehanna International Group. In those roles, he specialized in special situations and structured products."
- **Subject:** SIG special situations to agency-only trading · **Words:** 69

```
Hi Kevin,

You went from special situations and structured products at Susquehanna to running global equity and sales trading at Penserra, an agency-only shop. From outside those look like opposite jobs: one takes risk, the other is paid never to.

Seton Hall, Mathematical Finance, second year. I'm working toward an equity trading seat.

What carried over from Susquehanna that you still lean on at Penserra?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Kevin,

One follow-up. Same question: what from Susquehanna still shows up on Penserra's desk? A line is plenty.

Kenneth
```

### 16. Bill Mingione — Managing Director, Capital Markets, Bancroft Capital LLC (md, priority medium)

- **To:** BMingione@Bancroft4Vets.com (printed on https://www.bancroft4vets.com/team-member/bill-mingione/)
- **Proposed send:** 2026-12-14 · **Hook:** "He moved to Fidelity Investments and quickly ascended to Vice President of the Equity Trading division."
- **Subject:** Fidelity's equity trading desk to Bancroft · **Words:** 81

```
Hi Bill,

Your Bancroft bio moves from Vice President on Fidelity's equity trading desk to institutional sales trading, then research sales at Drexel Hamilton, where you came to oversee the equity group. That is buy side, sell side and research sales in one career.

Math Finance at Seton Hall, class of 2029; I'm aiming for equity sales and trading.

Having sat on the buy-side desk first, what do sales traders most often get wrong about the client?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Bill,

One more try on this. A one-line answer on what sales traders get wrong about the buy-side client would be worth a lot to me.

Kenneth
```

### 17. Pete Koelewyn — Trading Supervisor, Navellier & Associates, Inc. (Reno, NV) (director, priority low)

- **To:** petek@navellier.com (printed on https://navellier.com/meet-the-team/)
- **Proposed send:** 2026-12-15 · **Hook:** "Pete Koelewyn joined Navellier in 1996 and has over 20 years of experience in the securities industry. Mr. Koelewyn is Navellier's trading supervisor. He is also responsible for executing all trades for the Large Cap Gro"
- **Subject:** Thirty years on one trading desk · **Words:** 66

```
Hi Pete,

You've been at Navellier since 1996, and you execute every trade for its Large Cap Growth strategy. Thirty years on one desk is rare.

I'm a Seton Hall sophomore studying Mathematical Finance and aiming for a trading seat.

When a strategy's buys and sells arrive from the investment team, how much discretion does the trader keep on timing and size?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Pete,

Following up once. Even a short answer on how much timing discretion the trader keeps would help me.

Kenneth
```

### 18. Keener Billups — Managing Director, Municipal Bond Department, Wiley Bros.-Aintree Capital (a division of &Partners, LLC), Nashville, TN (md, priority low)

- **To:** kbillups@wileybros.com (printed on https://www.wileybros.com/municipal-bonds/contact-municipal-bond-team/)
- **Proposed send:** 2026-12-16 · **Hook:** "Wiley Bros.-Aintree Capital is well known for its municipal underwriting as well as it's secondary market trading. ... Our Firm is among only a handful of Tennessee-based underwriting firms still in existence."
- **Subject:** A regional desk against the national dealers · **Words:** 76

```
Hi Keener,

Wiley Bros.-Aintree describes itself as one of only a handful of Tennessee-based underwriting firms still in existence, and you're a managing director in its municipal bond department.

I'm at Seton Hall studying Mathematical Finance, in my sophomore year, and I'm trying to understand how the muni market actually clears.

How does a regional desk win secondary flow against the national dealers: relationships, local credit knowledge, or something I'm not seeing?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Keener,

One follow-up. Even a sentence on how a regional desk competes for secondary flow would answer what I couldn't find in print.

Kenneth
```

### 19. Selena Gonzalez — Head Trader, Eagle Global Advisors (Houston) (director, priority medium)

- **To:** sgonzalez@eagleglobal.com (printed on https://www.eagleglobal.com/about-us/)
- **Proposed send:** 2026-12-18 · **Hook:** "Prior to joining Eagle, she was employed at Piedra Capital and Enron Corp. as an equity trader."
- **Subject:** Running trading and settlement together · **Words:** 60

```
Hi Selena,

Your Eagle bio has you leading both the trading and the trade settlement teams, after equity trading at Piedra Capital and Enron. From campus, I only ever see the execution half.

I'm a Seton Hall sophomore studying Mathematical Finance, aiming for a trading seat.

What does owning settlement change about how your desk executes?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Selena,

One follow-up. A line on how running settlement changes the trading side would answer it.

Kenneth
```

### 20. Kory Kirshenbaum — Managing Director, Head of Research and Trading, Mesirow (Mesirow Currency Management) (md, priority medium)

- **To:** kory.kirshenbaum@mesirow.com (printed on https://www.mesirow.com/bio/kory-kirshenbaum)
- **Proposed send:** 2027-01-05 · **Hook:** "Kory earned a Bachelor of Arts in Finance from the University of Washington and a Master of Information and Data Science from the University of California, Berkeley, where he was part of the team that received the Hal R."
- **Subject:** Data science on the currency desk · **Words:** 80

```
Hi Kory,

Your Mesirow bio pairs a University of Washington finance degree with a Berkeley data science master's, where your capstone team built deep learning models for ground-level nitrogen dioxide estimates, and runs from currency trading at Russell to leading research and trading at Mesirow Currency.

I'm a Mathematical Finance sophomore at Seton Hall aiming at trading.

Where do models earn their keep on an FX execution desk, and where does the trader still overrule them?

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Kory,

One follow-up. Even a line on where the trader still overrules the model would be worth a lot.

Kenneth
```

### 21. Chris Pilecki, CFA — Portfolio Manager, Trader and Quantitative Analyst, Gator Capital Management (Tampa) (vp, priority medium)

- **To:** cp@gatorcapital.com (printed on https://www.gatorcapital.com/about)
- **Proposed send:** 2027-01-06 · **Hook:** "Prior to joining the firm, Chris was a Trader at Chesapeake Capital Corporation, where he traded equity index, fixed income, foreign currency (FX), and commodity futures on global exchanges and contributed to trading sys"
- **Subject:** Chesapeake futures to Gator · **Words:** 86

```
Hi Chris,

Your Gator bio runs from civil engineering at UVA to six years trading futures across equity indices, fixed income, FX and commodities at Chesapeake, then trading and quant work on Gator's financials-focused book.

I study Mathematical Finance at Seton Hall, class of 2029, so the systematic side is where my coursework points.

What carried over from Chesapeake's trading systems into how you execute at Gator? A line back is plenty, or 15 minutes Wednesday 1/13 or Thursday 1/14 if easier.

Best regards,
Kenneth Lionel
```

Follow-up (+10 days, once):

```
Hi Chris,

Raising this once more. A sentence on what carried over from Chesapeake's systems would be plenty.

Kenneth
```
