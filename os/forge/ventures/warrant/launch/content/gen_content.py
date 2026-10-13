import pathlib
root = pathlib.Path("C:/Users/lionelke/Downloads/JARVIS/os/forge/ventures/warrant/launch/content")
(root / "linkedin").mkdir(exist_ok=True)
(root / "carousels").mkdir(exist_ok=True)

S_ART14 = "Regulation (EU) 2024/2847, Art. 14 and Art. 71 (https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng)"
S_SRP = "ENISA, Single Reporting Platform FAQ (https://www.enisa.europa.eu/topics/product-security/single-reporting-platform-srp/frequently-asked-questions)"
S_DBIR = "Verizon DBIR 2026, as quoted by Help Net Security and Dark Reading"
S_KEV = "CISA Known Exploited Vulnerabilities catalog (https://www.cisa.gov/known-exploited-vulnerabilities-catalog), 2025 additions counted by WARRANT research"
S_IA = "European Commission impact assessment SWD(2022) 282, Table 11 and section 5.1.1.3"

posts = {}

posts["01-why-in-public"] = f"""I'm building WARRANT in public, and here is exactly where it stands.

Concept stage. No customers. No team yet. Nothing for sale.

The idea: since 11 September 2026, makers that sell products with software into the EU have a legal clock for actively exploited vulnerabilities. Tools now track that clock. I think the hard part is what happens between the alert and the final report, and I want to work out whether that is a real business or just a real problem.

Here is what I'll post: the rule, the numbers behind it with a source on each, and what I get wrong along the way.

If you work in product security at a device or software maker, I'd like to hear where your process actually breaks. Corrections welcome.

Sources:
- {S_ART14}
"""

posts["02-the-clock"] = f"""Three deadlines, one clock.

Under Article 14 of the EU Cyber Resilience Act, once a maker becomes aware of an actively exploited vulnerability in its product:

24 hours: early warning.
72 hours: fuller notification.
14 days: final report, counted from when a fix or mitigation is available.

Reporting obligations have applied since 11 September 2026. The rest of the Regulation applies from 11 December 2027.

The part that surprised me while reading: the 24 hours starts at awareness, not at disclosure. Who in your company is "aware" at 2am on a Saturday is a process question before it is a tooling question.

Sources:
- {S_ART14}
"""

posts["03-zero-apis"] = f"""The reporting platform has no API.

The EU's Single Reporting Platform, run by ENISA, is where CRA vulnerability reports get filed. Per ENISA's own FAQ it has no API. Each report is entered by hand by a named representative, signed in with EU Login and multi-factor authentication. A maker can register one primary representative and up to 20 secondary ones.

What that means for anyone building in this space: nobody can promise to file for you, and nobody should. The people you name file the report. The software's job is the work before that: the call, the draft, the evidence.

That's the line I'm drawing for WARRANT. Your representatives file. We never do.

Sources:
- {S_SRP}
"""

posts["04-43-days"] = f"""43 days.

That's the median time from detection to full fix for a known-exploited vulnerability (CISA's KEV list) in Verizon's 2026 report, up from 32 days a year earlier. Verizon's authors put it as "almost two weeks longer than last year's 32 days."

Now put it next to the CRA's 14-day final report, which is counted from when a fix or mitigation is available. The clock does not start at 43 days. But the fix is plainly the slow step, and the final report needs proof behind it.

Detection is not where I think the gap is anymore. Fixing and proving it's fixed is.

One caution: I read this through Help Net Security and Dark Reading quoting the report, not the PDF itself, and it covers vulnerabilities organizations detected, not every product a maker ships.

Sources:
- {S_DBIR}
- {S_ART14}
"""

posts["05-exploited-in-your-build"] = f"""The hardest question in the first 24 hours: is it exploited, and is it in our build?

Most of a modern product is other people's code. A known-exploited vulnerability shows up in a component. Is your shipped version affected? Is the vulnerable function reachable? Has anyone exploited it in your product, or only in someone else's?

Regulators are not yet reading this identically. The Commission's FAQ, as quoted by a law firm, points to reporting when a third-party flaw is exploitable in and exploited in your own product. Ireland's national cyber agency says to report once you confirm your product is affected. I can't resolve that from here, and it changes how many reports a maker files.

If you've had to make this call, which reading did you use?

Sources:
- Kirkland & Ellis, "The EU Cyber Resilience Act" (September 2026), quoting the Commission FAQ
- NCSC Ireland, EU Cyber Resilience Act (https://ncsc.gov.ie/cra/)
"""

posts["06-standby-not-volume"] = f"""A hypothesis I'm testing, and I might be wrong: CRA reporting is a standby problem, not a volume problem.

The Commission's own impact assessment prices the recurring cost of CRA reporting at EUR 630 a year per manufacturer, across an estimated 615,272 manufacturers. It notes that count may be an overestimate.

That is a small number. If it's right, most makers file only a handful of reports a year. The pain is being ready at 2am for the one that matters, and having already worked out who decides.

That changes what's worth building. A tool built for thousands of alerts is a different product from one built to get a few calls right, fast, with a record of why.

What would prove me wrong: makers telling me they face dozens of judgment calls a year.

Sources:
- {S_IA}
"""

posts["07-245"] = f"""245 entries.

That's how many vulnerabilities CISA added to its Known Exploited Vulnerabilities catalog in 2025, across 99 vendors, by my own count of the public feed.

It's a useful reality check for anyone sizing the CRA problem, and I needed it. A typical maker is not drowning in actively exploited vulnerabilities in its own code. My read, not a measured fact: the hits that matter more often sit in components it ships, such as an embedded Linux, a web server or a crypto library.

So the daily question for a product security team is rarely "what's on fire." It's "does that fire touch our build?" Narrower. Answerable. And it carries a 24-hour clock.

Counting method and file are in my notes if you want to check my math.

Sources:
- {S_KEV}
"""

posts["08-the-drill"] = f"""A 24-hour drill I'd want every device maker to run once.

Pick one real, public, known-exploited vulnerability in a component you plausibly ship. Start a stopwatch when the alert lands. Stop it when a drafted early warning is in front of your named representative.

Questions it answers fast:
- Who got the alert, and who was supposed to?
- Could you say, from your records, whether the component is in the shipped build?
- Does your representative's EU Login and MFA actually work at 6am?

That's the design of the readiness review I'm planning. It uses a public vulnerability only, and we never take your files. Not running yet. Reviews open once our team is in place, and I'll say so loudly when they do.

Sources:
- {S_ART14}
- {S_SRP}
"""

posts["09-who-is-aware"] = f"""One line in the CRA changes how you staff for it: the clock runs from when you become aware.

So the real first step is a reporting chain, not a tool. Who are your named representatives on the EU platform? ENISA allows one primary and up to 20 secondary. Who gets paged when an exploited vulnerability touches a product? How long does it take that message to reach someone with login access?

I'd guess most small product teams have never written this chain down. I don't know that, and I can't prove it. One old data point: ETSI found in early 2022 that only about 20% of ICT and IoT companies had a public way to report a security issue to them at all.

If your chain is written down, you're ahead.

Sources:
- {S_SRP}
- {S_IA} (quoting ETSI, early 2022)
"""

posts["10-what-would-prove-me-wrong"] = f"""What would prove me wrong about WARRANT.

I'd rather publish this now than discover it later.

1. Makers tell me an inexpensive workflow tool plus an occasional consultant is enough. Then there's no business in the judgment-and-fix middle.
2. Nobody will put a price on it. Free interest counts for nothing; a signed commitment with a price does.
3. The people who could run it well don't want to. This needs real product-security experience that I don't have.
4. The rule gets read so narrowly that almost nobody has to file.

Concept stage. No customers. No team yet. If any of those four turns out true, I'll say so here.

Sources:
- {S_ART14}
"""

for k, v in posts.items():
    (root / "linkedin" / f"{k}.md").write_text(v, encoding="utf-8")

car = {}
car["A-the-cra-clock"] = f"""# Carousel A: The CRA clock (7 slides, 1080x1350)
Pillar: The Clock. Frame: dark ground, amber on the stop being discussed.

Slide 1 (cover): "24 hours to warn. 14 days to prove it's fixed."  Sub: "The EU CRA reporting clock, in 6 slides."
Slide 2: "Since 11 September 2026 it applies." Body: "Article 14 reporting obligations for makers of products with software sold into the EU." Source tag: Reg. (EU) 2024/2847, Art. 71.
Slide 3: "24 hours" Body: "Early warning, from when you become aware of an actively exploited vulnerability or severe incident." Source tag: Art. 14.
Slide 4: "72 hours" Body: "Fuller notification." Source tag: Art. 14.
Slide 5: "14 days" Body: "Final report for a vulnerability, counted from when a fix or mitigation is available." Source tag: Art. 14.
Slide 6: "The rest of the law lands 11 December 2027." Body: "Reporting came first. Full application follows." Source tag: Art. 71.
Slide 7 (close): "Concept stage. No customers yet." Body: "We write about the rule with a source on every number. Follow along." No link until site is published.

Caption: The three CRA deadlines in order, with sources. Concept stage, nothing for sale. Not legal advice.
Sources:
- {S_ART14}
"""

car["B-who-files"] = f"""# Carousel B: Who actually files? (6 slides, 1080x1350)
Pillar: The Clock.

Slide 1 (cover): "The CRA reporting platform has no API."  Sub: "So who files?"
Slide 2: "People do." Body: "Each report is entered by a named representative of the maker." Source tag: ENISA SRP FAQ.
Slide 3: "EU Login + MFA." Body: "Representatives sign in with EU Login and multi-factor authentication." Source tag: ENISA SRP FAQ.
Slide 4: "1 primary. Up to 20 secondary." Body: "A maker can name one primary representative and up to 20 secondary." Source tag: ENISA SRP FAQ.
Slide 5: "So write down your chain." Body: "Who is aware at 2am? How fast does that reach someone who can log in?" (Design prompt, not a legal requirement.)
Slide 6 (close): "Your representatives file. We never do." Body: "WARRANT is a concept: it is being built to prepare the call and the draft. It does not file for anyone."

Caption: Who files a CRA report, according to ENISA's own FAQ. Not legal advice.
Sources:
- {S_SRP}
"""

car["C-exploited-in-your-build"] = f"""# Carousel C: "Exploited, and in your build?" (7 slides, 1080x1350)
Pillar: The Hard Middle.

Slide 1 (cover): "The hardest question in the first 24 hours."  Sub: "Exploited, and in your build?"
Slide 2: "Most of your product is other people's code." Body: "Libraries, kernels, servers. A flaw there is a flaw in what you ship, or maybe not."
Slide 3: "Step 1: Is it exploited?" Body: "Check for reliable evidence of exploitation, such as CISA's Known Exploited Vulnerabilities catalog." Source tag: CISA KEV.
Slide 4: "Step 2: Is the component in the shipped build?" Body: "Match the flaw to the version and configuration you actually released."
Slide 5: "Step 3: Is it exploitable in your product?" Body: "Regulators are not reading this identically yet. The Commission FAQ (via a law firm) and Ireland's NCSC differ on what triggers a report." Source tag: Kirkland & Ellis, Sept 2026; NCSC Ireland.
Slide 6: "Step 4: A person confirms and decides." Body: "Software can draft the call. A person owns it."
Slide 7 (close): "This is the middle WARRANT is being built for." Body: "Concept stage. No customers yet."

Caption: A four-step way to think about the first-day call. A framework to discuss, not legal advice.
Sources:
- {S_KEV}
- Kirkland & Ellis, "The EU Cyber Resilience Act" (September 2026)
- NCSC Ireland, EU Cyber Resilience Act (https://ncsc.gov.ie/cra/)
"""

car["D-24-hour-drill"] = f"""# Carousel D: Run a 24-hour drill (7 slides, 1080x1350)
Pillar: Building WARRANT in public.

Slide 1 (cover): "Run a 24-hour drill this week."  Sub: "6 questions. 30 minutes. No tools."
Slide 2: "Pick a public vulnerability." Body: "One real, known-exploited, in a component you plausibly ship. Public information only." Source tag: CISA KEV.
Slide 3: "Start the stopwatch at the alert." Body: "Not at the meeting. At the alert."
Slide 4: "Who was supposed to see it?" Body: "Write down who actually did."
Slide 5: "Is the component in the shipped build?" Body: "Can you answer from your own records, without guessing?"
Slide 6: "Can your representative file at 6am?" Body: "EU Login and MFA working, access confirmed." Source tag: ENISA SRP FAQ.
Slide 7 (close): "Your time is the result." Body: "That's the gap. A drill like this is the design for WARRANT's future readiness review. It is not running yet."

Caption: A self-run drill for any maker that sells into the EU. We never take your files. Not legal advice.
Sources:
- {S_KEV}
- {S_SRP}
"""

for k, v in car.items():
    (root / "carousels" / f"{k}.md").write_text(v, encoding="utf-8")
print("written", len(posts), len(car))
