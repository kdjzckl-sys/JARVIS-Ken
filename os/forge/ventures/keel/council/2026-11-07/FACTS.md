# Keel re-pitch: fact pack (CLERK, round 1, 2026-11-07)

This file holds facts only, with no opinion and no vote. `W` means a web page the clerk read on 2026-11-07. `R` means a repo file. "via R" means a source cited inside a repo file that the clerk didn't re-read. Any line with no primary source is marked `UNSOURCED`. The source list is at the end.

---

## 1. Who already ships an assistant you program in plain language or by voice

| Product | Setup | Changing a rule | Reaches beyond mail | Price | Source |
|---|---|---|---|---|---|
| **Claude Duet** (Anthropic) | **Voice or text.** The page says you message it "through text or voice with no prompts or setup". No settings screen is described. | Voice or text. You "steer it" by messaging. | Yes: "more than 6,000 connectors and plugins", among them Stripe, Slack, QuickBooks, HubSpot, Shopify and Notion | No separate price. Included in Pro, Max and Ultra. US only, research preview, waitlist. Pro is $20/mo per a secondary source (via R12). | W1 |
| **April** (YC) | **Voice.** It manages "your email and calendar handsfree". The page doesn't say whether you can set rules by voice. | Not stated | None mentioned | Not listed. Launched on Product Hunt 2025-08-19. | W2 |
| **Superhuman** | **Text.** Custom Auto Labels come from "short AI prompts" (Business and Enterprise plans). **Voice** exists only as "Write with Voice" on mobile ("Tap and speak"), which drafts messages. It isn't described as a way to set rules. | Text. One 2025 report says existing prompts can't be edited; Superhuman hasn't confirmed this. | Calendar, plus Connectors and Mail MCP, with the connected apps not named | $25–40/user/mo (costbench, 2026-07-12, via R13). The pricing page didn't render. | W3, W4 |
| **Shortwave** | **Text.** AI filters are "scripts you write in plain English", and memory is set by asking it to remember. No voice mentioned. | Text | Calendar, MCP integrations, CRM auto-BCC, and Tasklet ("3,000+ apps") | Business $30, Premier $45, Max $120 per seat/mo | W5, W6 |
| **Lindy** | **Text.** "Hand me your first job"; reports are "built from a sentence". Voice is not an input: phone calls are something Lindy makes, not how you instruct it. | Text, or @mention in Slack | "1,500+ integrations" and MCP. Named: Slack, iMessage, Calendar, Drive, Notion, HubSpot, Stripe, phone, browser | Free tier: $50 in credits for 7 days. Team: from $29.99/mo for 3,000 credits, in bundles up to $9,999.50. Enterprise: custom. On 11-06 the repo recorded flat tiers of $29.99/$99.99/$199.99 (via R13); today's page is credit-based. | W7, W8 |
| **Cora** (Every) | **Text.** "Talk to Cora like your chief of staff over chat or email". It also learns from your email patterns. No voice mentioned. | Text, by chat or email | **No.** Gmail and Google Workspace only; Outlook isn't supported | $20/mo or $240/yr (2 accounts); $39/mo unlimited; or the $20/mo Every bundle | W9 |
| **Fyxer** | **Neither.** It "learns from your corrections". You choose which categories stay in the inbox, and Pro has an editable profile. The pricing page shows no typed rules and no voice. | Re-categorize mail, or edit the profile | Slack, Teams, browser, MCP to "Claude, ChatGPT and your own tools", API on Enterprise | Free. Pro $37 (billed annually) or $49 (monthly). Team $64 / $99. Enterprise custom. | W10 |
| **Town** | **Mostly automatic.** It "Learns how you work". There is also a typed "Describe your own" routine box. Voice is output only: the morning briefing has an audio version. | The maker says on Product Hunt to "just ask your Townie" | Google Calendar, Outlook, Slack, iMessage, Docs, Notion, Drive, HubSpot, Salesforce, Linear, GitHub, QuickBooks, Ramp, "any MCP" | No price shown. 14-day trial. $55M Series A from a16z (Fortune, 2026-06-03, search title only). $108M Series B at $1B on 2026-10-19 (via R11). | W11, W12, W13 |
| **Gemini in Gmail / Spark** | **Opt in, then pick which apps it connects to.** Google's post phrases tasks as direct requests but doesn't name the input method. Gemini Live (voice) is in the Gemini app and isn't tied to Spark. Gmail's "Help me write" took voice prompts on mobile from 2024 (Workspace, secondary source); that is drafting, not rules. | Daily Brief: thumbs up or down | Spark: Gmail, Docs, Slides, MCP (Canva, OpenTable, Instacart) | AI Plus $4.99, Pro $19.99, Ultra from $99.99 (via R12) | W14, W15 |
| **ChatGPT Work / agent** | **Text.** "Give ChatGPT Work a goal", including recurring work. Voice is a separate ChatGPT feature and isn't stated for Work. Custom GPTs are built in a builder conversation; one blog claims they also work by voice (SINGLE source; OpenAI's help pages returned 403). | Text | "more than 1,400 plugins", apps, files, browser | Desktop on all plans; web and mobile on Plus, Pro, Business, Enterprise and Edu. Plus is $20 (secondary). It "checks in when judgment or approval matters". | W16, W17 |

Microsoft's Autopilot also takes instructions: "Give it a name, a role and a goal". It is in private preview and billed by usage (via R12).

**Summary:**
- Duet's page is the only one of the ten that names voice as a way to instruct the assistant.
- April is voice-first for commands.
- Superhuman uses voice for drafting only.
- No product among those checked was found turning a spoken setup monologue into a list of rules the user can read and edit. Not finding one doesn't prove there is none.

**What users do with no product.** Desk quotes from 11-06 (via R11): "Right now I just use Gmail and copy paste into ChatGPT"; "Some solos even use Claude to draft follow-up emails". No count of what founders use exists (`UNSOURCED`).

## 2. Where setup audio goes

| Path | Audio leaves the device? | Who receives it | Source |
|---|---|---|---|
| Chrome Web Speech, default | **Yes.** "On some browsers, like Chrome… Your audio is sent to a web service for recognition processing" (MDN, modified 2026-11-06). | Google, per a former Brave privacy lead on Brave's community forum (secondary). No Google primary was found: the Chrome privacy notice URL says it is "no longer available". | W18, W19 |
| Chrome or Edge with `processLocally = true` | **No**, once a one-time language pack is installed: "neither the audio nor the transcribed speech are sent to a third-party service" (MDN, modified 2026-08-31). | Nobody | W20 |
| (status of the above) | Chrome posted its intent to ship on 2025-01-06, with desktop milestone 135. The Chrome stable version that actually ships it wasn't found (`UNSOURCED`). Edge's local model needs Canary or Dev 150+ and covers 6 languages. | — | W21, W22 |
| Safari Web Speech | Recognition is powered by "the same speech engine as Siri", and Siri must be on (WebKit, 2021). Apple has published nothing on Safari's web-API audio specifically, and a 2021 Apple forum question about it got no answer (`UNSOURCED`). | Apple (inferred from the Siri engine) | W23, W25 |
| iOS keyboard dictation | On-device if the device says so. "Otherwise, the things you say are sent to and processed by Apple". Audio isn't stored unless you opt in to "Improve Siri and Dictation" (page dated 2026-10-26). | Device or Apple | W24 |
| Android keyboard (Gboard) | The vendor blog says classic voice typing sends audio to Google, while Pixel 6+ and offline mode stay on the device. The source is Yaps, a competing keyboard; no Google primary was found. | Google or device | W26 |
| Server speech-to-text | **Yes.** Audio goes to Keel's server and then to the speech-to-text vendor. | The STT vendor | clerk note |
| Typed ("Or type it") | No audio at all | — | R9 |

- **Anthropic's API takes no audio today.** The Messages API lists these content types: text, image, document, search_result, thinking, the tool_use and tool_result blocks, the server-tool result blocks, and container_upload. None of them is audio. The page read was truncated at 100k of 1.3M characters (W27). From that list, a server STT path for Keel would need a provider other than Anthropic's API (clerk inference).
- **The Claude mobile app does dictation, but that is a consumer feature, not the API.** "After converting your speech input to text, we will delete your audio recording" (W28).
- **The promise in the repo.** "Anthropic models (Class A: user mail never leaves Anthropic)" (R17); and Class A "never leaves Anthropic" (R18).
- **Keyboard dictation reaches a web page as typed text** (`UNSOURCED`, general platform behavior).

## 3. What "its whole job" costs in connectors

**Google**
- `gmail.readonly` is **Restricted** under Google's own table. So are `gmail.metadata`, `gmail.compose` and `gmail.modify`. `gmail.send` is Sensitive (W29).
- The Calendar page lists `calendar.readonly` ("See and download any calendar you can access") with no classification (W30). Its classification wasn't found (`UNSOURCED`).
- **Verification.** Restricted scopes need verification unless an exception applies. A security assessment is required "If you store or transmit restricted scope data on servers". It is done by "an independent, third-party assessor that is approved by Google" and repeated "at least every 12 months". Verification "can potentially take several weeks"; brand verification takes 2–3 business days (W31).
  - The exceptions are: personal use or a few users known to you; development, testing or staging; a service account reading only its own data; and internal-only apps (W31).
  - Google's page states no cost, and the CASA page doesn't either (W31, W39).
  - Reported costs: $15,000–75,000/yr (The Register, 2019) and $540 for a Tier 2 pass (one indie developer, Jan 2026), both via R3. No current primary price was found (`UNSOURCED`).
- **Testing mode.** Refresh tokens expire "in 7 days" (W32). The cap is "up to 100 test users" (support.google.com/cloud/answer/15549945, checked in R14).
- v1.3 is hosted on Vercel and Neon (R7). That is the "store or transmit on servers" case once it leaves Testing mode (clerk mapping of W31).

**Stripe** (the prototype chip reads "Read only: invoices", and its sheet says it "could not charge a card, issue a refund or email a customer"; R9)
- Connect OAuth has two scopes, `read_write` and `read_only`. "**read_only** can only be specified for extensions". There is no per-resource OAuth scope (W33, W34).
- "You can no longer build new Connect extensions"; Stripe Apps replaces them. With `read_only`, "you can make most `GET` requests in Stripe's API", charges and customer details included (W35).
- Stripe Apps permissions are per object. `invoice_read`: "Read access lets you list and retrieve invoice details". Expanding an object (for example the customer) needs that object's permission too, such as `customer_read`. Users accept the listed permissions when they install (W36).
- Whether a Stripe App needs Marketplace review before other accounts can install it wasn't checked (`UNSOURCED`).

**Slack** (the chip reads "Read only: #support (channels:history)"; R9)
- `channels:history` lets an app "View messages and other content in public channels that your Slack app has been added to". It unlocks `conversations.history` and `conversations.replies`. Bot, User and Legacy Bot tokens are listed under one description, and the page doesn't separate them. Private channels and DMs aren't in its description (W37).
- From 2025-05-29, commercially distributed apps not approved for the Slack Marketplace are limited to **1 request per minute and 15 objects per request** on those two methods. Internal apps and Marketplace apps are exempt (W38).

## 4. Market size (re-read or carried forward)

- The 10-29 bottom-up stands unchanged: 100,000–200,000 founders without an EA (`UNSOURCED`) × $240–600/yr = $24M–120M/yr at 100% penetration (R3).
- BLS median wage for executive assistants: **$76,590** (May 2025 data, page modified 2026-08-27). This replaces 10-29's $70,310. Athena charges $3,000/mo after a 90-day commitment. Both via R11.
- Fyxer realizes about $7.9/user/mo against $30–50 list prices (R3). Cora's inference cost fell from $25–35 to under $5 per user/mo (Every, 2025-02-04, via R10).
- Solo founders made up 36.3% of new Carta startups in H1 2025 (secondary, via R11).
- No primary count of the pitched buyer exists (`UNSOURCED`). The cost of speech-to-text per user wasn't priced (`UNSOURCED`).

## 5. Closest failed attempts

- The 10-29 list stands (R3):
  - Pragmatic "Jamie": $12/mo; too few users paid and stayed active.
  - Notion Mail: shut 2026-09-22.
  - Astra: two clients; buyers were reluctant to share data.
  - Clockwise: acquihired.
  - x.ai: no stated reason found.
  - Keel's own title-agency gate: 0 of 12 on 2026-09-14.
- New: **Ollie**, a privacy-first texting assistant. It took a $7.5M Khosla seed and shut on 2026-11-06, eight weeks later. Its CEO pointed to Muse and Instinct (runtimewire, 2026-10-30, via R10).
- No failed voice-programmed assistant was found (`UNSOURCED`).

## 6. Timing: what changed in the last 24 months

- **On-device speech in the browser:**
  - 2025-01-06: Chrome posts its intent to ship (W21).
  - MDN documents `processLocally` (W20).
  - Edge's local model is in Canary/Dev only (W22).
- **Platforms take voice or plain-language instructions:**
  - 2026-10-21: Claude Duet accepts "text or voice" (W1, R12).
  - Gemini Live is built into chat (W14).
  - Superhuman added Write with Voice (W3).
  - Microsoft's Autopilot takes "a name, a role and a goal" (via R12).
- **Connector rules got tighter:**
  - 2025-05-29: Slack limits non-Marketplace apps (W38).
  - Stripe closed Connect extensions to new builds (date not on the page) (W35).
  - Google's 12-month assessment is unchanged since 2019 (W31, via R3).
- PITCH.md (v1): "Why now. UNKNOWN." (R1)

## 7. The founder (repo files only)

**Bets and how compass ranks them**
- compass: "Alt. Ego (the biggest bet), Auctus (the cashflow engine), a 4.0 sophomore year, and a high-performance body". Keel is not named. The refresh was due 2026-09-18 (R6). Chairman on 11-07: "50+ days overdue" (R15).
- Chairman, 11-07 (R15):
  - **Auctus:** 0 qualified calls/wk against 15, the "13th consecutive miss". Funnel: 1,428 tracked, 250 contacted, 0 meetings, 0 won. A $35–50k/mo commercial-lending deal is "unnamed, unscoped, no deposit".
  - **Alt. Ego:** "HALTED Day 99", 0 reach. The raise window closed on Nov 1 and was missed. The backend has had 0 users ever.
  - **Career:** 4 applications submitted all-time (Nov 2–5). Evercore ISI and Standard Chartered close on 11-15.
  - **Self:** gym 16 days unconfirmed (P1), reading 12 days unconfirmed.
- Fleet: 10 loops need attention and 364 inbox items are pending (R16).
- Registry (R5):
  - Kill checks: Keel 11-28, Auctus 12-01, WARRANT 12-15 (council KILL 0-7 on 11-04), Holdfast 12-15.
  - Alt. Ego council: KILL 1-6 (10-08).
  - Auctus: "Zero paying clients".
- 08-28: "Decided against a third company". 10-29: Keel moved to forge as its own venture (R3).
- Hours per week for Keel: `UNKNOWN` (R1). School: Seton Hall BS Mathematical Finance, sophomore. Internships, clubs and training as on 10-29 (R3).

**Keel's own record**
- 10-29: KILL 0-7. Kenneth held it on 11-01 to run a 10-founder test, then the same day unfroze v1 for a drafts-only build (R4).
- **Founder test 0/10.** The TEST.md log has 10 blank rows and a blank score (R8).
- Registry 11-07: "founder-test target moved to 10 calls by 11-24". Kill check **2026-11-28**: fewer than 3 of 10 named founders with no EA ask to keep using it, ask to run it on their own inbox, or offer $20+/mo (R5).
- **v1.3** (registry, 2026-11-07):
  - A phone-first PWA. tsc 0, vitest 312/312, 186/186 mutants caught, phone E2E 142/142 on 4 emulated devices.
  - "Nothing deployed or pushed". On-device checks (iOS install, push, Gmail hand-off) weren't runnable on this box.
  - Per PITCH it has no voice, no editable rules, and only Gmail and Calendar (R1, R5).
- **11-07 ultron gate:** SHIP-WITH-FIXES, 0 P0/P1, 1 P2, 4 P3 (R7).
  - The P2: publish-repo's remote check isn't anchored to the host, and its secret rules miss keel-prod.env, .dev.vars, .wrangler/ and GOCSPX-.
  - Not resolved: real devices, APNs/FCM, and the Gmail hand-off.
  - Its closing line: "A hosted build is not demand."
- **Channel record** (R3):
  - JARVIS: 1 of 43 daily notes had human writing; it costs about $1,970/mo for one user.
  - Auctus calls: 53 connects, 0 booked.
  - Cold email: 0/66. LinkedIn-opened conversations: 89/213 (S&T, not founders).
  - WARRANT/MUSTER founder launch: 0 rows. Registry 11-04: NO-READ (R5).
- **decisions/**: 0 files mention Keel (grep, 2026-11-07; R19). The kill check lives in the registry and in VERDICT.md.

## 8. The prototype

> **Chair's note (2026-11-07, not a clerk fact):** this section describes the first build of the prototype (rules, the recruiter change, the Ines Halvorsen card). PITCH v2 is judged on the v2 revision, which has Pipeline's charter, the assistant roster, the activity strip and the quiet-lead follow-up. It is frozen as `PROTOTYPE-SNAPSHOT.html` in this run directory. Where this section and the snapshot disagree, judge the snapshot.

Path: `os/forge/ventures/keel/prototype/voice/index.html`. One file with inline CSS and JS. No network calls, no storage, no microphone, no speech API. Every name is invented and uses `.example` addresses (R9).

1. **Top bar:** "Prototype. No microphone, every name is invented, and nothing on this page sends."
2. **First screen:** "Tell Keel how you work." There is a large **Hold to talk** button. Holding it plays a scripted 2:35 setup from "Rae Calder", a founder raising a seed round, at 8x speed (about 19 s). A short tap plays it hands-free. "Show it all at once" skips ahead. An **Or type it** box sorts what you type by keyword into a group, and the page says it "doesn't read for meaning". The transcript shows timestamps and lines such as "Wrote 3 rules under Ignore."
3. **Result: "The rules Keel wrote"**:
   - A locked rule, "Nothing goes out until you approve it." ("This one can't be edited").
   - 15 rules in four groups: Urgent 3, Ignore 4, How drafts sound 5, Also watch 3. Each rule has an **Edit** button for its text.
   - Under Also watch:
     - The invoice rule shows "Waiting on Stripe. This rule stays off until you connect it." with a **Connect Stripe** chip ("Read only: invoices").
     - The board-meeting rule shows "Uses Google Calendar, already connected, read only."
     - The Slack #support rule has a chip reading "Read only: #support (channels:history)".
     - The connect sheets say "Connecting isn't part of this prototype".
4. **Change a rule:** holding the button plays "Stop showing me recruiters." The recruiter rule then shows Before ("don't push them. Save them for a Friday roundup") and Now ("don't show them at all. Leave them unread in Gmail, and don't draft replies"), with Undo. A typed change adds a new rule, sorted by keyword.
5. **Queue card:** "Reply to Ines Halvorsen", a partner at Fabrikam Capital.
   - It shows "Why it's here", "Your rule:", a drafted reply, and "Kept out of this queue": 6 newsletters, 2 cold pitches, 1 conference invite and 1 recruiter email. The recruiter line changes after the voice change.
   - It also says "Invoice nudges are off until Stripe is connected."
   - Buttons: **Approve** ("opens it in your mail app to send"), **Hold** (until tomorrow at 8:00 am), **Kill**. Then Undo and Start over.

Not shown: real speech capture; how the transcript becomes rules (only the keyword sort exists); accuracy; connecting any tool; pricing; more than one queue card.

## 9. Open unknowns

- **UNKNOWN in PITCH.md:**
  - What users do today (beyond desk quotes).
  - Why now.
  - Whether JARVIS transfers to other founders.
  - Hours per week (R1).
- **Not found:**
  - What happens to Safari Web Speech audio.
  - A Google primary source for Gboard.
  - Which Chrome stable version ships `processLocally`.
  - The classification of `calendar.readonly`.
  - A current CASA price.
  - Whether a Stripe App needs review to be installed.
  - OpenAI's own docs on custom GPTs and voice (403).
  - Superhuman's pricing page.
  - Town's price.
  - Speech-to-text cost per user.
  - Any founder reaction to either prototype: 0 calls are logged (R8).

---

## Sources

**Web, read 2026-11-07**
W1 https://claude.com/product/claude-duet · W2 https://www.producthunt.com/products/april/launches · W3 https://superhuman.com/ai · W4 https://blog.superhuman.com/superhuman-ai-feature-showcase/ · W5 https://www.shortwave.com/pricing · W6 https://www.shortwave.com/ · W7 https://www.lindy.ai/pricing · W8 https://www.lindy.ai · W9 https://cora.computer · W10 https://www.fyxer.com/pricing · W11 https://town.com/ · W12 https://www.producthunt.com/products/town · W13 https://fortune.com/2026/06/03/towns-ai-assistants-andreessen-horowitz-forerunner-55-million/ (search title only) · W14 https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/ · W15 https://www.androidauthority.com/gmail-help-me-write-voice-prompts-instant-polish-3432525 (search summary) · W16 https://chatgpt.com/features/agent/ · W17 https://beginnersinai.org/chatgpt-custom-gpts/ (secondary) · W18 https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition · W19 https://community.brave.com/t/years-of-brave-failing-google-voice-search-with-no-internet-connection-error/395749/2 (secondary) · W20 https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API · W21 https://groups.google.com/a/chromium.org/g/blink-dev/c/VNOok2dbmHM · W22 https://learn.microsoft.com/en-us/microsoft-edge/web-platform/speech-recognition-api · W23 https://webkit.org/blog/11648/new-webkit-features-in-safari-14-1/ · W24 https://www.apple.com/legal/privacy/data/en/ask-siri-dictation/ · W25 https://developer.apple.com/forums/thread/690575 · W26 https://www.yaps.ai/blog/is-voice-typing-private (vendor, secondary) · W27 https://platform.claude.com/docs/en/api/messages · W28 https://support.claude.com/en/articles/10065434-use-dictation-on-claude-mobile · W29 https://developers.google.com/workspace/gmail/api/auth/scopes · W30 https://developers.google.com/workspace/calendar/api/auth · W31 https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification · W32 https://developers.google.com/identity/protocols/oauth2 · W33 https://docs.stripe.com/connect/oauth-reference · W34 https://docs.stripe.com/connect/oauth-changes-for-standard-platforms · W35 https://docs.stripe.com/building-extensions · W36 https://docs.stripe.com/stripe-apps/reference/permissions · W37 https://docs.slack.dev/reference/scopes/channels.history · W38 https://docs.slack.dev/changelog/2025/05/29/rate-limit-changes-for-non-marketplace-apps · W39 https://appdefensealliance.dev/casa

**Repo**
R1 `council/2026-11-07/PITCH.md` (v1 text when §1–9 were written; now v2) · R2 `council/2026-11-07/RUN.md` · R3 `council/2026-10-29/FACTS.md` · R4 `council/2026-10-29/VERDICT.md` · R5 `os/forge/ventures/registry.json` (keel status 2026-11-07) · R6 `compass.md` · R7 `os/forge/audits/2026-11-07-keel-phone-deploy-gate.md` · R8 `keel/founder-test/TEST.md` · R9 `keel/prototype/voice/index.html` · R10 `keel/marketing/research/competitor-gtm.md` · R11 `keel/marketing/research/voice-of-customer.md` · R12 `keel/competitors/2026-11-06-bundled.md` · R13 `keel/competitors/2026-11-06-startups.md` · R14 `keel/marketing/REVIEW.md` · R15 `JARVIS/wiki/raw/agents/chairman/2026-11-07-executive-brief.md` · R16 `journal/daily/2026-11-07.md` · R17 `keel/workflows/keel-webapp-brand-build.js` (line 15) · R18 `CLAUDE.md` §8 · R19 `decisions/` (grep "keel": 0 files) · R20 `os/forge/ventures/council/council.json`

These are the distinct UNSOURCED claims:
1. What founders use instead, by count.
2. The Chrome stable version that ships `processLocally`.
3. Safari's web-API audio destination.
4. Keyboard dictation reaching a page as text.
5. The `calendar.readonly` classification. This one now has a secondary source; see A3.
6. A current CASA price.
7. Stripe App install review.
8. The 100K–200K buyer segment.
9. A primary count of the buyer.
10. Speech-to-text cost per user.
11. A failed voice-programmed assistant.

Sources (§1–9): 59 cited, 11 UNSOURCED.

---

## Addendum, PITCH v2 (2026-11-07)

This addendum was read against PITCH.md v2 (R1) and USE-CASES.md (R21). New web sources are N1–N22, all read 2026-11-07. It holds facts only.

### A1. Products where you build your own assistant by conversation

| Product | Setup by voice? | Mail and calendar | Acts alone, or drafts | Several at once | Price | Source |
|---|---|---|---|---|---|---|
| **ChatGPT GPT Builder / custom GPTs** | The builder runs as a chat conversation (secondary). OpenAI hasn't confirmed voice setup; its help pages returned 403 (`UNSOURCED`). | Gmail, Google Calendar and Contacts connectors reported from 2025-08 (secondary). One source says a GPT can't use both Actions and Apps. | ChatGPT Work runs scheduled and triggered tasks and "checks in when judgment or approval matters" (W16). Whether sends need approval is "inconsistent across sources" (via R12). | Yes, there is a "My GPTs" list (secondary) | The builder needs a paid plan. Plus is $20 (secondary). | W16, W17, N4 |
| **Gemini Gems** | No. You click "New Gem" and enter "a name and instructions", with optional Knowledge files. | The page names Drive files only. Gmail and Calendar aren't mentioned (`UNSOURCED`). | Chat only, as the page describes it | Yes, a "My Gems" list | The page doesn't say which plans. AI Plus $4.99, Pro $19.99, Ultra $99.99+ (via R12). The page also says "Gems will soon transition to skills" and that from November 2026 Gems "will go away on personal Google accounts". | N1 |
| **Claude Projects + instructions** | Setup is typed instructions plus knowledge files. Voice mode is on every plan but isn't described as a way to set up a project. | Connectors are on every plan; the pricing page doesn't name Gmail or Calendar. The Gmail connector can draft and send behind approval (competitor blogs, via R12). | Chat. Sending needs approval by default (via R12). | Yes. Free allows up to 5 projects; paid plans state no limit. | Free. Pro $20/mo ($17 annual). Max $100. Ultra $200. Team $20–25 per seat. | N2, N3 |
| **Claude Duet** | **Yes**: "through text or voice" (W1) | Gmail, Calendar, Slack and 6,000+ connectors | It watches on its own. Before it "sends a message, makes a payment, signs a document, or deletes anything", it waits for approval (via R12). | Not stated (`UNSOURCED`) | Included in Pro, Max and Ultra; US waitlist | W1, R12 |
| **Lindy** | Text: "Describe what you need in a conversation". No voice setup. | Gmail, Calendar and 1,500+ integrations | Routines run "on a schedule or when something happens". "Anything with outside impact waits for your OK", and once trusted it can run a job end to end (via R10). | Not stated (`UNSOURCED`) | Free with $50 in credits; Team from $29.99 | N5, W7, W8, R10 |

### A2. Tools that already run the Pipeline job on their own

| Tool | What runs without a tap | Price | Source |
|---|---|---|---|
| **HubSpot Sales Hub** | **Sequences:** an automated email step will "Automatically send an email to the contact enrolled", after a delay of up to 90 business days. Contacts are unenrolled by default when they reply or book. A manual email task "will not be sent automatically". Sequences need Professional or Enterprise. **AI:** the Customer Agent answers "across every channel". The Prospecting Agent "delivers personalized outreach strategies"; the page doesn't say it sends. | Free (2 users). Starter $7. Professional $90 (+$1,500 onboarding). Enterprise $150 (+$3,500). Per seat/mo. | N10, N11 |
| **Apollo** | Each step is either "Automatic email" or "Manual email". Automatic steps send without a per-email action by the rep. That detail comes from a help-center search summary (the page fetch returned 403) plus secondary sources. The pricing page says it can "Run agents that work in the background". | Basic $49 annual / $59 monthly. Professional $79 / $99 per user/mo. Both from secondary sources; Apollo's own page shows no prices. | N12, N13, N14 |
| **Outreach** | AI agents "automate follow-ups and pipeline updates" (Plus plan). Sequences start at Core. | Not public: "Request pricing" | N15 |
| **Attio** | Sequences are on Pro ("Personalized outreach at scale"). Whether steps send on their own isn't stated (`UNSOURCED`). Workflows and agents run on credits. | Free (3 seats). Plus $35 annual / $44. Pro $79 / $99. Per seat/mo. | N16 |
| **Clay** | It enriches data and pushes it to CRMs and sequencers. It can also "Send emails via Clay or integrations" through a "Clay Sequencer". Scheduled enrichment starts on Launch. | Free. Launch from $54 annual / $60. Growth from $185 / $205. The page contradicts itself: its FAQ gives $185 and $495. | N17 |
| **Pipedrive** | Sequence email steps have a "Send automatically" toggle: "emails that Pipedrive sends on your behalf without requiring manual action". With it off, the step is a draft. The article doesn't say a reply stops a sequence. Growth plan and up. | Lite $14, Growth ~$39, Premium $49–59, Ultimate $79, per seat/mo annual. Secondary sources conflict, and the pricing page returned 403. | N18, N19 |
| **Reclaim** | It automatically defends Focus Time, places Habits and buffers. Smart Meetings agents "automatically monitor, prioritize, and resolve scheduling conflicts". Auto-decline is optional. Attendees of meetings booked through links get email reminders. Whether Smart Meeting invites go to attendees without a tap isn't stated (`UNSOURCED`). | Lite free. Starter $10 annual / $12. Business $15 / $18. Enterprise $22. Per seat/mo. | N20 |
| **Motion** | "Auto-plan your day with smart scheduling", auto-scheduled Gantt charts and automatic meeting notes. Emailing other people isn't mentioned (`UNSOURCED`). | Pro AI $19, Business AI $29 per seat/mo. Both cards say "This plan is not available". | N21 |
| **Calendly** | Reminders go out "automatically before meetings" (Standard and up). Callie, a beta add-on, can "coordinate replies, and book the meeting" when CC'd. | Free. Standard $10. Teams $16 per seat/mo. Enterprise from $15k/yr. | N22 |

Howie, also CC-based, "sends invites and follow-ups itself" (via R10).

### A3. Permissions

- **`calendar.events` is Sensitive, not Restricted.** Google describes it as "See and edit events on all your calendars".
  - The classification comes from the Nylas guide (N9, secondary). The same guide lists `calendar` and `calendar.readonly` as Sensitive, which gives the open §3 line a secondary source.
  - Google lists "reading events stored in Google Calendar" as an example of a sensitive scope, and says sensitive verification "can take up to 10 days" (N8).
  - Per Nylas, sensitive scopes need verification but no security assessment (N9).
- **Events created with it can notify attendees.**
  - `events.insert` accepts any one of `calendar`, `calendar.events`, `calendar.app.created` or `calendar.events.owned` (N6).
  - Its `sendUpdates` parameter takes three values. "all": "Notifications are sent to all guests". "externalOnly": only guests not on Google Calendar. "none": "No notifications are sent", with a warning of "significant adverse effects".
  - The default is false, and the page warns "some emails might still be sent" (N6).
  - Whether a hold with no attendees ever emails anyone isn't stated (`UNSOURCED`).
- **Labelling or archiving needs `gmail.modify` or broader.**
  - Both go through `users.messages.modify`, which needs one of `https://mail.google.com/`, `gmail.modify` or `gmail.modify.restricted`. `gmail.labels` isn't on that list (N7).
  - `gmail.modify` is Restricted, and Google describes it as "Read, compose, and send emails" (W29).
  - `gmail.modify.restricted` didn't appear in the scope table read for §3 (W29).
- v1.3 holds `gmail.readonly` and `calendar.readonly` (R21).

**Addendum sources**
N1 https://support.google.com/gemini/answer/15146780 · N2 https://support.claude.com/en/articles/9517075-what-are-projects · N3 https://claude.com/pricing · N4 https://betanews.com/2025/08/14/chatgpt-now-integrates-with-gmail-google-calendar-and-contacts/ (search summary, secondary) · N5 https://docs.lindy.ai/ · N6 https://developers.google.com/workspace/calendar/api/v3/reference/events/insert · N7 https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/modify · N8 https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification · N9 https://developer.nylas.com/docs/provider-guides/google/google-verification-security-assessment-guide/ (secondary) · N10 https://www.hubspot.com/pricing/sales · N11 https://knowledge.hubspot.com/sequences/create-and-edit-sequences · N12 https://www.apollo.io/pricing · N13 https://knowledge.apollo.io/hc/en-us/articles/4409231193101-Create-a-Sequence (search summary; fetch 403) · N14 https://www.landbase.com/blog/apollo-pricing (search summary, secondary) · N15 https://www.outreach.ai/pricing · N16 https://attio.com/pricing · N17 https://www.clay.com/pricing · N18 https://support.pipedrive.com/en/article/sequences · N19 https://zeeg.me/post/pipedrive-pricing (search summary, secondary) · N20 https://reclaim.ai/pricing · N21 https://www.usemotion.com/pricing · N22 https://calendly.com/pricing · R21 `council/2026-11-07/USE-CASES.md`

These are the addendum's UNSOURCED claims:
1. Voice setup for custom GPTs.
2. Gems reaching mail and calendar.
3. Duet running several assistants at once.
4. Lindy running several agents at once.
5. Attio auto-sending sequence steps.
6. Reclaim sending Smart Meeting invites on its own.
7. Motion emailing other people.
8. A calendar hold with no attendees sending no email.

Sources: 82 cited, 18 UNSOURCED. The addendum added 23 new sources and 8 new UNSOURCED claims, and the §3 `calendar.readonly` line is now sourced (secondary).
