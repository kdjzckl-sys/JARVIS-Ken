# Firm email-format evidence

Feeds the per-firm pattern-confidence ledger. Each row is a **published address of a
named person other than the CRM contact**, seen on a first-party page or filing that was
actually fetched. A row here is evidence about a firm's *schema*. It is never evidence
about a specific contact, and it never upgrades an `email_pattern` to `email:`.

Admissible sources: SEC/EDGAR, CFTC/NFA, the firm's own press releases, IR or contact
pages, research author lines, staff reports. Inadmissible: data brokers, email-format
sites, people-search, search-engine snippets that weren't fetched, SMTP probing.

## 2026-10-05 — S&T pattern-tier retrieval pass (OUTCRY brief, extro)

Scope: the 30 highest-ranked `s-and-t` contacts with `email_pattern` set and `email` empty,
including the 13 HOLD rows in `areas/network/outbox/2026-10-05-resend-plan.md`.
Result: **0 of 30 found a current first-party personal address.** The table below is
what the pass produced instead.

### Schema conflicts and domain warnings (read these first)

| Firm / domain | Finding | Effect on the pattern |
|---|---|---|
| **JPMorgan**: jpmorgan.com + jpmchase.com | **Two schemas on one domain.** first.last@ (Melchiorre, Sorensen, Compertore) AND first.middleinitial.last@ (Dewal, Little, Goetschius, Fong, O'Neal). **Two domains as well:** Kent Weber (MD) is @jpmchase.com in the same filing where his JPMAM colleagues are @jpmorgan.com; the corporate press contact is @jpmchase.com. | Every `first.last@jpmorgan.com` pattern is plausible, not safe. Downgrade from "medium". Affects Thayyar, Clancy, J. Bracco, Mullen, Sing. |
| **WisdomTree**: wisdomtree.com | **Two schemas on one page:** jzaloom@, nramsammy@ (flast, media relations) and Jeremy.Campbell@ (First.Last, head of IR). | kflanagan@ is not "high confidence". |
| **Blaylock Van**: brv-llc.com vs blaylockvan.com | Every staff address the firm publishes is **@brv-llc.com**. None at @blaylockvan.com was seen. brv-llc.com redirects to blaylockvan.com. | The held `opayne@blaylockvan.com` is probably the **wrong domain**, not just unverified. |
| **Belle Haven**: bellehaven.com | No named-person address exists on any first-party page, only service@, preclear@ and compliance@. The lastname+initial claim traces only to broker snippets. | `gimeneza@` has no admissible basis. It is a guess, not a pattern. |
| **Point72**: point72.com | This pass confirmed no point72.com personal address on any fetched doc. A prior pass cited three from SEC exhibits; those were not re-verified here. | Hold the pattern at its prior basis. Nothing new. |
| **NYC Comptroller**: comptroller.nyc.gov | flast confirmed (tcullen@, devers@). Possible **6-char surname truncation** (binjesk@ = Injeski, 2016; tayodel@). This is an inference; the office publishes no such rule. | No effect on "corson" (6 letters). Matters for longer surnames. |
| **Santander US Capital Markets** | Domain settled: **santander.us**, first.last only. sancap.com has 0 EDGAR hits. | The domain is right for Kramer and Zobkiw; the local part is still unobserved. |

### Rows

| Domain | Person (title) | Address as printed | Source URL | Doc date |
|---|---|---|---|---|
| jpmorgan.com | Andrew Melchiorre (MD, JPM IM) | andrew.melchiorre@jpmorgan.com | https://www.sec.gov/Archives/edgar/data/2083125/000121390026004139/ea025482806ex10-16_presidio.htm | 2026-01-14 |
| jpmorgan.com | Ashley Sorensen (VP) | ashley.sorensen@jpmorgan.com | same | 2026-01-14 |
| jpmorgan.com | Jaden O'Neal (Associate) | jaden.j.oneal@jpmorgan.com | same | 2026-01-14 |
| jpmchase.com | Kent Weber (MD) | kent.weber@jpmchase.com | same | 2026-01-14 |
| jpmorgan.com | Stephanie Little | stephanie.y.little@jpmorgan.com | https://www.sec.gov/Archives/edgar/data/740260/000110465924025713/tm246101d5_ex1-1.htm | 2024-02-21 |
| jpmorgan.com | Sanjeet Dewal | sanjeet.s.dewal@jpmorgan.com | same; also https://www.sec.gov/Archives/edgar/data/1307748/000130774826000045/ivtp1231202510-kexh11.htm | 2024-02-21 / 2026-02-12 |
| jpmorgan.com | Allyson Goetschius | allyson.l.goetschius@jpmorgan.com | https://www.sec.gov/Archives/edgar/data/1823587/000143774926001099/ex_906370.htm | 2026-01-12 |
| jpmorgan.com | Janice Fong | janice.r.fong@jpmorgan.com | same | 2026-01-12 |
| jpmorgan.com | Cameron Compertore | cameron.compertore@jpmorgan.com | same | 2026-01-12 |
| jpmchase.com | Jamie Braverman (press contact) | jamie.braverman@jpmchase.com | https://www.sec.gov/Archives/edgar/data/1893262/000095017025099913/ck0001893262-ex99_1.htm | 2025-07-30 |
| blackrock.com | Patrick Scanlan (Media Relations) | patrick.scanlan@blackrock.com | https://ir.blackrock.com/news-and-events/press-releases/press-releases-details/2026/BlackRock-to-Report-Second-Quarter-2026-Earnings-on-July-15th/default.aspx | 2026-07-01 |
| blackrock.com | Caroline Rodda (IR) | caroline.rodda@blackrock.com | same | 2026-07-01 |
| blackrock.com | Violet Osterberg | Violet.Osterberg@blackrock.com | https://www.sec.gov/Archives/edgar/data/356309/000114036124046008/ef20037522_ex4-1.htm | 2024-11-12 |
| blackrock.com | David Birnbaum | David.Birnbaum@blackrock.com | same | 2024-11-12 |
| blackrock.com | Matteo Guarino | Matteo.Guarino@blackrock.com | same | 2024-11-12 |
| blackrock.com | David Dulski | David.Dulski@Blackrock.com | https://www.sec.gov/Archives/edgar/data/1749723/000174972324000116/transactionsupportagreem.htm | 2024-11-12 |
| blackrock.com | Jonathan Graves | Jonathan.Graves@BlackRock.com | same | 2024-11-12 |
| santander.us | Ryan Kelley (MD, Kramer's co-signer) | ryan.kelley@santander.us | https://www.sec.gov/Archives/edgar/data/2081909/000110465925092178/none-20250922xex10d3.htm | 2025-09-22 |
| santander.us | Leo Cha (ED) | leo.cha@santander.us | https://www.sec.gov/Archives/edgar/data/891478/000089147826000062/primary_doc.xml | 2026-07-14 |
| santander.us | David Arthur Hazell (CCO) | david.hazell@santander.us | same | 2026-07-14 |
| santander.us | Andrew Simonelli | andrew.simonelli@santander.us | https://www.sec.gov/Archives/edgar/data/811830/000081183024000036/shusajune2024pressrelease.htm | 2024-06-28 |
| santander.us | (desk mailboxes, not people) | DCMAmericas@, equity-syndicate@, SanCapSyndicate@santander.us | EDGAR debt/equity agreements | 2023–2026 |
| silvercrestgroup.com | Richard Hough (Chairman/CEO) | rhough@silvercrestgroup.com | https://www.sec.gov/Archives/edgar/data/1549966/000119312526106666/samg-ex99_1.htm | 2026-03-16 |
| silvercrestgroup.com | D. Campbell | dcampbell@silvercrestgroup.com | SAMG DEFA14A (EDGAR) | 2020-05-21 |
| royceinvest.com | Bruno Lavion | blavion@royceinvest.com | https://www.sec.gov/Archives/edgar/data/1169057/000199937124006042/ex99-a9a.htm | 2024-05-14 |
| royceinvest.com | John E. Denneen | jdenneen@royceinvest.com | same | 2024-05-14 |
| mergerfund.com | Jody Harris-Stern | jharris-stern@mergerfund.com (reversed/obfuscated on page) | https://www.westchestercapitalmanagement.com/contact-us | live, 2026-10-05 |
| mergerfund.com | Roy Behren | RBehren@mergerfund.com | https://www.sec.gov/Archives/edgar/data/883237/000088323721000075/virtus12312020ex-24.htm | 2021-02-26 |
| mergerfund.com | Michael Shannon | MShannon@mergerfund.com | same | 2021-02-26 |
| ny.frb.org | Richard Crump | richard.crump@ny.frb.org | newyorkfed.org staff report sr1150 | 2025-04 |
| ny.frb.org | Todd Keister | todd.keister@ny.frb.org | newyorkfed.org staff report sr1160 | 2025-08 |
| ny.frb.org | Ellen Correia Golay | ellen.correia.golay@ny.frb.org | newyorkfed.org staff report sr1170 | 2025-11 |
| ny.frb.org | Michael Fleming | michael.fleming@ny.frb.org | sr1170 | 2025-11 |
| ny.frb.org | Or Shachar | or.shachar@ny.frb.org | sr1170 | 2025-11 |
| comptroller.nyc.gov | Terence Cullen (press) | tcullen@comptroller.nyc.gov | https://comptroller.nyc.gov/newsroom/comptroller-levine-unveils-2026-edition-of-the-employer-violations-dashboard-tracking-companies-violating-key-labor-laws/ | 2026-09-04 |
| comptroller.nyc.gov | Derek Evers (press) | devers@comptroller.nyc.gov | same | 2026-09-04 |
| comptroller.nyc.gov | Bre Injeski | binjesk@comptroller.nyc.gov | NYC COIB Agency Ethics Liaisons List PDF (nyc.gov) | 2016-11-03 (stale) |
| miaxglobal.com | James D. Krause (Assoc. Counsel, MIAX Futures) | jkrause@miaxglobal.com | https://www.cftc.gov/filings/orgrules/rules09292630363.pdf (also 0601264925, 07152610293, 08142616986) | 2026-06 to 2026-09 |
| brv-llc.com | Evan Beller (SVP Equity S&T) | ebeller@brv-llc.com | https://blaylockvan.com/contact-us/ | modified 2025-08-21 |
| brv-llc.com | Earl L. Manns (SVP Equity S&T) | emanns@brv-llc.com | same | modified 2025-08-21 |
| palcap.com | Chris Henderson (MD) | chenderson@palcap.com | https://palisadecapital.com/contact | live, 2026-10-05 |
| palcap.com | Allison J. Chase (SVP) | achase@palcap.com | same | live |
| palcap.com | Catherine Carpenter (VP) | ccarpenter@palcap.com | same | live |
| palcap.com | Lorraine R. Salvo (MD) | lsalvo@palcap.com | same | live |
| Nasdaq.com | David Lurie (Media Relations) | David.Lurie@Nasdaq.com | https://www.mfn.se/one/a/nasdaq/nasdaq-to-hold-third-quarter-2025-investor-conference-call-a9525e96.iframe | 2025-09-29 |
| Nasdaq.com | Ato Garrett (IR) | Ato.Garrett@Nasdaq.com | same | 2025-09-29 |
| bofa.com | Lee McEntire (Investors) | lee.mcentire@bofa.com | https://newsroom.bankofamerica.com/content/newsroom/press-releases/2025/10/bank-of-america-reports-third-quarter-2025-financial-results.html | 2025-10-15 |
| bofa.com | Jonathan G. Blum (Investors, FI) | jonathan.blum@bofa.com | same | 2025-10-15 |
| bofa.com | Jocelyn Seidenfeld (Reporters) | jocelyn.seidenfeld@bofa.com | same | 2025-10-15 |
| tdsecurities.com | Bradford Limpert | Bradford.Limpert@tdsecurities.com | https://www.sec.gov/Archives/edgar/data/74208/000007420826000027/udr-20260220xex1d1.htm | 2026-02-20 |
| tdsecurities.com | Manasi Sabnis (Toronto) | Manasi.Sabnis@tdsecurities.com | https://www.sec.gov/Archives/edgar/data/1067701/000110465925057336/tm2517267d1_ex10-1.htm | 2025-06-06 |
| wisdomtree.com | Jessica Zaloom (Media) | jzaloom@wisdomtree.com | https://www.sec.gov/Archives/edgar/data/880631/000121465925014468/ex99_1.htm | 2025-10-02 |
| wisdomtree.com | Natasha Ramsammy (Media) | nramsammy@wisdomtree.com | same | 2025-10-02 |
| wisdomtree.com | Jeremy Campbell (IR) | Jeremy.Campbell@wisdomtree.com | same | 2025-10-02 |
| argusresearch.com | Angus Kelleher | akelleher@argusresearch.com | https://www.sec.gov/Archives/edgar/data/1283630/000128363021000113/q22021supp-final.htm | 2021-07-27 |
| mackayshields.com | Young Lee | Young.Lee@mackayshields.com | https://www.sec.gov/Archives/edgar/data/874499/000121390023095758/ea190053ex1-1_gulfport.htm | 2023-12-14 |
| mackayshields.com | Dohyun Cha | Dohyun.cha@mackayshields.com | https://www.sec.gov/Archives/edgar/data/1724965/000119312520057844/d872402dex42.htm | 2020-03-02 |
| sidoti.com | Marc Riddick, CFA (analyst) | mriddick@sidoti.com | https://www.sec.gov/Archives/edgar/data/40570/000147793222001543/job_ex991.htm | 2022-03-21 |
| sidoti.com | (unnamed, Syndicate) | hfischer@sidoti.com (decoded cfemail) | https://www.sidoti.com/contact | live, 2026-10-05 |

### Not admitted (leads only, so no confidence weight)

- pgim.com: Ben.Jaffe@, Joanna.Drew@ and others appear in search snippets only. pgim.com is JS-only or returns 403 to fetch.
- statestreet.com: mkingsley@ and ewarfield@ appear in Business Wire snippets only (403 on fetch). No named-person statestreet.com or ssga.com address was confirmed.
- brv-llc.com: jhough@, jly@ and pkutch@ come from a Broward County RFP snippet; the PDF returned 404.
- cmu.edu: reha@cmu.edu (Tutuncu's own former-faculty page) is first-party but belongs to a **former employer**. It is the right person at the wrong seat, so it is not a current channel.

## 2026-10-06 — second retrieval pass on the 13 HOLD + 10 DO-NOT-FOLLOW-UP rows (OUTCRY brief, extro)

New source types only: journal author lines (via DOI → pm-research.com), arXiv/Crossref author
search, firm author blocks and team-member pages, speaker pages, CFTC/EDGAR filings, press
contacts. **Result: 4 of 23 resolved** — 3 confirmed exact, 1 corrected. Those four are
person-level evidence and are written to the contact files' `email:`. The rows below are schema
evidence about *other* people, as before.

### What changed and why it matters

| Firm / domain | Finding | Effect |
|---|---|---|
| **Silvercrest**: silvercrestgroup.com | The firm's **/team-members/<slug>/** pages and research author blocks carry a raw `mailto:`. The **/team/** pages the 10-05 pass read do not. | Teeter and Barker confirmed (flast@). Check /team-members/ first for any future Silvercrest contact. |
| **LongTail Alpha**: longtailalpha.com | Schema is **initials only**: vb@, jh@, lc@, mj@ (four authors, JPM 49(8) and 50(4)). | The constructed `vbhansali@` was **wrong**, not just unverified. `email_patterns.py` has no initials rule, so it would build the same wrong guess again for this firm. |
| **Nasdaq**: nasdaq.com | Mackintosh's own author line prints `phil.mackintosh@`, which settles the phil-vs-philip question from his file. | It confirms what the 10-05 bounce data already implied: Google's "Message rejected" was not evidence about the address. |
| **PEAK6**: peak6.com | `rojeda@` got "address not found" on 2026-10-05. That is real negative evidence. The flast schema rests only on 2016–17 observations. | Treat the peak6 flast schema as stale until a post-2023 sample is seen. |
| Journal author lines | pm-research.com (JPM, Journal of Investing) prints corresponding emails in `citation_author_email`-style meta even though the article is paywalled. | Cheapest path for any contact who publishes in PMR journals. |

### Rows

| Domain | Person (title) | Address as printed | Source URL | Doc date |
|---|---|---|---|---|
| nasdaq.com | Robert Jankiewicz (Sr Mgr, Nasdaq Index Group) | robert.jankiewicz@nasdaq.com | https://www.pm-research.com/content/iijinvest/33/1/122 | 2024-01-02 |
| nasdaq.com | Eugenio Piazza | eugenio.piazza@nasdaq.com | same | 2024-01-02 |
| nasdaq.com | Shiyun Song | shiyun.song@nasdaq.com | same | 2024-01-02 |
| nasdaq.com | Nicole Torskiy | nicole.torskiy@nasdaq.com | same | 2024-01-02 |
| longtailalpha.com | Jeremie Holdom | jh@longtailalpha.com | https://www.pm-research.com/content/iijpormgmt/50/4/75 | 2024-02-01 |
| longtailalpha.com | Linda Chang | lc@longtailalpha.com | same | 2024-02-01 |
| longtailalpha.com | Matthew Johnson | mj@longtailalpha.com | same; also https://www.pm-research.com/content/iijpormgmt/49/8/52 | 2024-02-01 |
| lazard.com | Judi Frost Mackey (Media contact) | judi.mackey@lazard.com | https://lazard.com/news-announcements/lazard-asset-management-launches-us-convertibles-fund/ | 2023-01-12 |
| lazard.com | Zoe Butt (Media contact, London) | zoe.butt@lazard.com | same | 2023-01-12 |
| santander.us | (desk mailbox, re-seen) | DCMAmericas@santander.us | Zobkiw-signed underwriting agreement, https://www.sec.gov/Archives/edgar/data/891478/000119312526365115/d120143dex11.htm | 2026-08-25 |

### Surfaces checked and empty (do not re-run)

- blaylockvan.com: the WP REST `leadership` collection (67 entries, including Payne's 2026-05-08 entry) has no address. Only /contact prints addresses, and those are @brv-llc.com.
- MIAX: the 10-K, S-1, 424B4 and exhibit 10.20, plus seven more MIAX Futures CFTC filings (rules08122616425, 09292630374, 07142610160, 08142617061, 08142617068, 07152610300 and 07152610273). Every one prints only jkrause@.
- EDGAR full-text returned 0 for each token: molly.kramer, richard.zobkiw, thayyar, vina.reddy, opayne, andreassian, stephen.liberatore, michael.porcaro, rory.cummings, phil.mackintosh, rteeter, reha.tutuncu, rojeda, anthony.rizzo, scorson, vbhansali and dirk.willer. Note that a 0 for an address token says nothing about whether the address is valid; see les-00018.
- arXiv author search and the Crossref author API. Tutuncu's only author-line papers are from 2013 and earlier. Willer has a 2020 Wiley book with no address. Parthasarathy has a 2025 SSRN item, but SSRN returns 403.
- PGIM bios (two variants), the Nuveen profile, FIASI (which prints only nauser@fiasi.org), the FIX Americas 2026 speakers page, provablemarkets.com (info@ only), SHU alumni-board (alumniboard@ only), the AS/COA Willer speaker page and the CMU MSCF speaker page. None prints an address for the target.
- SSRN, cfany.org and quspeakerseries all return 403 to fetch. They were not checked.

## 2026-10-06: BBVA Global Markets sourcing pass (OUTCRY brief, extro)

Source: BBVA's own Global Market Strategy team page, which prints a mailto for every member
(https://www.bbvamarketstrategy.com/who-we-are/, Team tab, retrieved 2026-10-06 via a real
browser; curl and WebFetch both get a 403 WAF page on bbvamarketstrategy.com and bbvacib.com).
48 named addresses. The rows below are a sample of people who are **not** CRM contacts.
Seven CRM contacts from this pass have their own address on the same page and carry
`email:` in their files.

### Schema finding (read first)

| Firm / domain | Finding | Effect on the pattern |
|---|---|---|
| **BBVA**: bbva.com | **MIXED.** first.last is the majority, but the same page prints concatenated compound first names (claramay., joseluis., josemaria.garcia.plaza, ankitkumar., elenaisabel., diegoamauri., miguelangel.), concatenated surnames (pablo.ramacuriel), initial forms (f.chavez, r.ortega, r.gonzalez17), flast (pzaragoza), numeric suffixes (pedro.uriz2, mauricio.hernandez.1), second-surname forms (susana.flores.alvarez, andrea.pena.delgado, carlos.lopez.ramos), surname+initial (angel.menesesq) and one opaque form (gilberto.ahgomez). Some addresses also drop the second surname (fernando.paez for Fernando Paez Gonzalez). | Every constructed bbva.com address is a HOLD. It is plausible for a single-surname US hire (all three New York-linked strategists print first.last: alejandro.cuadrado, david.fritz, william.snead) and unsafe for anyone with a Spanish compound name. `email_patterns.py` has no rule for concatenated compound names, so it would build the wrong guess for Clara May Bradbury and Pablo Rama Curiel. |
| **BBVA Securities Inc.** | US desk mailbox: ny.dcmoriginationus.group@bbva.com (US Debt Capital Markets), in a 2026-08-11 Honda Finance 10-Q exhibit. The same exhibit puts BSI at **Two Manhattan West, 375 9th Avenue, New York 10001**, not 1345 Avenue of the Americas. | A group mailbox, not a schema sample. Address correction for the brief. |
| **Staleness** | William Snead (Fixed Income Strategist) is still on the team page, but his author page returns 404. Raquel Morales and Jose Luis Samblas have no byline since January 2022. | The team page alone does not prove someone is current. Use only people with a 2026 byline. |

### Rows

| Domain | Person (title) | Address as printed | Source URL | Doc date |
|---|---|---|---|---|
| bbva.com | Ankit Kumar Gheedia (Head of QIS research) | ankitkumar.gheedia@bbva.com | https://www.bbvamarketstrategy.com/author/ankit-kumar-gheedia/ | 2026-10-06 |
| bbva.com | Roberto Cobo (Head of G10 FX Strategy) | roberto.cobo@bbva.com | https://www.bbvamarketstrategy.com/who-we-are/ | 2026-10-06 |
| bbva.com | Ana Munera (Director Global Markets Strategy) | ana.munera@bbva.com | same | 2026-10-06 |
| bbva.com | Carlos Lopez Ramos (Head of Equity Strategy) | carlos.lopez.ramos@bbva.com | same | 2026-10-06 |
| bbva.com | Pablo Zaragoza (Head of European Macro and Rates Flow Strategy) | pzaragoza@bbva.com | same | 2026-10-06 |
| bbva.com | Francisco Chavez (Analyst) | f.chavez@bbva.com | same | 2026-10-06 |
| bbva.com | Rodrigo Ortega (Director of Equity LatAm) | r.ortega@bbva.com | same | 2026-10-06 |
| bbva.com | Roberto Gonzalez Robledo (Analyst) | r.gonzalez17@bbva.com | same | 2026-10-06 |
| bbva.com | Jose Luis Samblas (Analyst) | joseluis.samblas@bbva.com | same | 2026-10-06 |
| bbva.com | Jose Maria Garcia Plaza (Senior Structuring analyst) | josemaria.garcia.plaza@bbva.com | same | 2026-10-06 |
| bbva.com | Pedro Uriz Borras (Mexico Macro Strategist) | pedro.uriz2@bbva.com | same | 2026-10-06 |
| bbva.com | Mauricio Hernandez Prida (Chief Analyst Consumer Staples) | mauricio.hernandez.1@bbva.com | same | 2026-10-06 |
| bbva.com | Angel Meneses de Quevedo (G10 FX Strategist) | angel.menesesq@bbva.com | same | 2026-10-06 |
| bbva.com | Miguel Iturribarria (Mexico FX and Rates Strategist) | miguelangel.iturribarria@bbva.com | same | 2026-10-06 |
| bbva.com | Susana Flores Alvarez (Mexico Macro Analyst) | susana.flores.alvarez@bbva.com | same | 2026-10-06 |
| bbva.com | William Snead (Fixed Income Strategist; author page 404) | william.snead@bbva.com | same | 2026-10-06 |
| bbva.com | (US DCM group mailbox) | ny.dcmoriginationus.group@bbva.com | https://www.sec.gov/Archives/edgar/data/864270/000086427026000010/ahfc-06302026ex12.htm | 2026-08-11 |

### Surfaces checked and empty (do not re-run)

- bbvacib.com press releases for Nagirner (2024-11-08), Han (2025-09-08), Shiyani/Schiller/Burke (2025-04-23), Swammy (2025-02-26), Campos (2025-10-06): none prints a personal address. The site WAF blocks curl/WebFetch, so use a browser.
- bbvacib.com QIS Team page: bios are carried in `data-full-description`. No addresses.
- EDGAR full-text 2024-2026: "Shiyani" BBVA = 0; "Sang Han" BBVA = 5 unrelated N-PX; "Nagirner" = 1 (Barclays-era 2023 signature block, no email).
- No named BBVA US campus recruiter on any public surface (consistent with les-00039). The only BBVA careers address seen is disabilityaccessjobs.us@bbva.com (accessibility line, not recruiting).
