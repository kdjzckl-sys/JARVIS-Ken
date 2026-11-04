# FRIDAY: fact pack (Pitch Council clerk, round 1, 2026-11-04)

Facts only. No opinion, no vote. Each line carries its source. `UNSOURCED` marks a line with no primary source.
Searches were about the market and named competitors, never the pitch text.

---

## 1. Competitors and substitutes

| # | Product | What it does | Price (public) | Funding / scale (public) |
|---|---|---|---|---|
| 1 | **Cluely** ([cluely.com](https://cluely.com/pricing)) | Desktop app that watches screen content and audio in a virtual meeting and suggests answers in an overlay built to be invisible during screen share. Also has a mobile app that works as a notetaker ([Wikipedia](https://en.wikipedia.org/wiki/Cluely)). FRIDAY's README calls it "the same idea" (jarvis-friday/README.md L4). | Starter free (limited responses); **Pro $19.99/mo**; **Pro + Undetectability $149.99/mo**, the only tier listed as "completely hidden to meeting screen sharing software." No enterprise tier listed ([cluely.com/pricing](https://cluely.com/pricing)). | $5.3M seed (Apr 2025) plus a $15M Series A led by a16z (Jun 2025), $20.3M total. 70,000 signups in launch week. Headcount 16 in 2025 ([Wikipedia](https://en.wikipedia.org/wiki/Cluely)). The CEO's "$7M ARR" claim from summer 2025 was false, and he posted $5.2M ([TechCrunch, 2026-03-05](https://techcrunch.com/2026/03/05/cluely-ceo-roy-lee-admits-to-publicly-lying-about-revenue-numbers-last-year/)). |
| 2 | **Otter.ai** | Meeting notetaker (it can join a call as a bot) plus "AI Meeting Agents" ([BusinessWire, 2025-03-25](https://www.businesswire.com/news/home/20250325249430/en)). | Not fetched | $100M+ ARR, 35M+ users, 1B+ meetings processed (company claim, [BusinessWire, 2025-12-22](https://www.businesswire.com/news/home/20251222704206/en/)). Sacra estimates $81M ARR at end-2024 ([Sacra](https://sacra.com/research/otter-at-100m-arr/)). |
| 3 | **Fireflies.ai** | Meeting notetaker. Partnered with Perplexity for real-time web search inside meetings ([BusinessWire, 2025-06-12](https://www.businesswire.com/news/home/20250612531860/en)). | Not fetched | $1B+ valuation through an employee tender offer. Says it has been profitable since 2023 and raised no new capital since 2021. Claims 20M+ users and 500k+ organizations (company claim, same source). |
| 4 | **Granola** | AI notepad for meetings. Moving into team workspaces ("Spaces"), personal and enterprise APIs, and an MCP server for AI-tool integrations ([TNW, 2026-03-25](https://thenextweb.com/news/granola-series-c-meeting-ai-enterprise-context)). | Not fetched | $125M Series C at a $1.5B valuation (Mar 2026), led by Index Ventures. Prior round: $43M Series B at $250M (May 2025) (same source). |
| 5 | **Zoom AI Companion** | Bundled meeting AI: summaries, in-meeting questions, drafting. | Included at no extra cost with paid Zoom licenses. Custom AI Companion add-on (connects your own knowledge sources) is $12/user/mo ([zoom.com compare](https://www.zoom.com/de/compare/zoom-vs-other-ai-tools); [ComputerWeekly](https://www.computerweekly.com/news/366631736/Zoom-includes-AI-at-no-extra-cost-to-crack-enterprise-adoption-puzzle)). | Not searched |
| 6 | **Microsoft Teams Copilot / Google Gemini in Meet** | Bundled in-meeting AI inside the platforms people already use. | `UNSOURCED` (not searched) | `UNSOURCED` |
| 7 | **Interview copilots**: Final Round AI, LockedIn AI | Live, stealth answer overlays aimed at job interviews ([weekday.works review](https://www.weekday.works/post/final-round-ai-review)). | Final Round's listed prices conflict across sites, $24.99 to $149.99/mo (same review). LockedIn: $49.99/mo, $29.99/mo billed quarterly, or $1,499.25 lifetime, per a competitor's blog ([finalroundai.com](https://www.finalroundai.com/blog/what-is-lockedin-ai)). | Final Round: $6.88M seed, Jan 2025 ([Hermiston Herald / release](https://hermistonherald.com/2025/01/30/final-round-ai-secures-6-88m-in-oversubscribed-seed-funding-to-transform-the-job-search-journey)). LockedIn: not found. |
| 8 | **Free open-source Cluely clones**: Pluely (MIT), Glass by Pickle (GPL-3.0, a fork of "CheatingDaddy"), Natively | Same overlay pattern, free, self-hosted. | Free | Pluely about 1.9k GitHub stars in one aggregator snapshot ([gittrend](https://gittrend.io/repo/iamsrikanthnani/pluely)). Glass about 4.0k stars in one snapshot ([ossinsight](https://ossinsight.io/analyze/pickle-com/glass)). Natively bills itself as a free alternative to Cluely, Final Round, LockedIn and Interview Coder ([GitHub](https://github.com/BrdgAI/Natively)). |

**What people do today with no product:**
- **Kenneth's own case:** today a follow-up after an Auctus call either goes out without the call's context or waits on a manual "lambo log note." His standing rule is "no context-free follow-ups" (os/auctus/routed/2026-10-21-friday-web-vercel.md L7, L31).
- **Everyone else:** manual notes, the meeting platform's native recording, prep before the call, and side-chat with a colleague. `UNSOURCED` (no survey found).

---

## 2. Market size

- **Top-down (category: AI meeting assistants, 2025):**
  - $3.47B, growing to $21.48B by 2033 at a 25.8% CAGR ([Grand View Research](https://www.marketresearch.com/Grand-View-Research-v4060/AI-Meeting-Assistant-44621361/)).
  - $3.50B, growing to $27.29B by 2034 ([Market Research Future](https://www.marketresearchfuture.com/reports/ai-meeting-assistants-market-12218)).
  - These are paid analyst reports. Their methods were not reviewed.
- **Observed spend by named players** (company-reported):
  - Otter: $100M+ ARR on 35M+ users ([BusinessWire](https://www.businesswire.com/news/home/20251222704206/en/)), about $2.86 per user per year (arithmetic on those two numbers).
  - Cluely: $5.2M ARR (corrected figure, summer 2025) ([TechCrunch](https://techcrunch.com/2026/03/05/cluely-ceo-roy-lee-admits-to-publicly-lying-about-revenue-numbers-last-year/)). This is the only disclosed revenue number for the hidden-overlay sub-segment found.
  - Fireflies and Granola: revenue undisclosed.
- **Bottom-up for FRIDAY's stated segment** ("people who run back-to-back calls across several roles", PITCH.md L7):
  - Count of such buyers: `UNSOURCED`.
  - Price: none named (PITCH.md L15).
  - Reference arithmetic only, not a market size: at Cluely's $19.99/mo, $1M ARR takes about 4,170 paying users. At $149.99/mo it takes about 556.

---

## 3. Closest failed attempt

- **No death of a hidden-overlay live copilot was found.** The category leader did retreat:
  - Cluely dropped its "Cheat on Everything" exam and interview positioning from its site by late April 2025.
  - By November 2025 it presented itself as a standard AI meeting assistant competing with Otter.
  - Independent testers reported 5 to 90 s response delays and generic suggestions at launch ([Wikipedia](https://en.wikipedia.org/wiki/Cluely)).
- **Vowel** (meeting platform with real-time transcription and AI summaries):
  - Raised $17.8M in total ([TechCrunch, 2021](https://techcrunch.com/2021/09/07/virtual-meeting-platform-vowel-raises-13-5m-aims-to-cure-meeting-fatigue/embed/)).
  - Shut down in July 2023. Stated reason, from the company's farewell letter: a VC firm that had signed a term sheet "decided they did not want to proceed" ([FeisWorld, quoting the letter](https://www.feisworld.com/blog/vowel-ai-gets-cancelled-farewell)).
  - A secondary review says Zapier later took the team ([summarizemeeting](https://summarizemeeting.com/en/tool/vowel)). That rests on one source only.
- **Limitless (formerly Rewind)** (personal-context capture: recorded the desktop, meetings and conversations):
  - Acquired by Meta on 2025-12-05. Pendant sales to new customers ended, and the Rewind desktop app and the recording features are being wound down ([Neowin](https://www.neowin.net/news/meta-acquires-ai-startup-limitless-ending-sales-of-its-popular-pendant-wearable)).
  - This was an acquisition, not a stated failure.

---

## 4. Timing: what changed in the last 24 months

- **Not new:** the capture-hiding API. `WDA_EXCLUDEFROMCAPTURE` has been supported since Windows 10 version 2004 (2020). Microsoft states it is not a security feature and does not stop a photo of the screen ([Microsoft Learn](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowdisplayaffinity)).
- **New, 2025 to 2026:**
  - Cluely launched in April 2025 and drew 70k signups in its first week ([Wikipedia](https://en.wikipedia.org/wiki/Cluely)).
  - Otter shipped "AI Meeting Agents" in Mar 2025 ([BusinessWire](https://www.businesswire.com/news/home/20250325249430/en)).
  - Fireflies added real-time web search inside meetings in Jun 2025 ([BusinessWire](https://www.businesswire.com/news/home/20250612531860/en)).
  - Granola shipped an MCP server and APIs in Mar 2026 ([TNW](https://thenextweb.com/news/granola-series-c-meeting-ai-enterprise-context)), so incumbents now also connect meeting AI to outside tools and context.
  - Zoom bundles in-meeting AI questions into paid plans at no extra cost ([ComputerWeekly](https://www.computerweekly.com/news/366631736/Zoom-includes-AI-at-no-extra-cost-to-crack-enterprise-adoption-puzzle)).
  - The Model Context Protocol, the connector standard FRIDAY's deep lane uses, dates from late 2024. `UNSOURCED` (not searched).
- **Measured on Kenneth's box:** a persistent Haiku process answers with a first token in 1.1 to 1.2 s and a full answer in 1.3 to 1.6 s. A cold `claude -p` takes 22 to 67 s (jarvis-friday/README.md L60-61).
- **Moves against the category, 2025 to 2026:**
  - Google and McKinsey require at least one in-person interview round, attributed to AI cheating (WSJ, Aug 2025, via [Entrepreneur](https://www.entrepreneur.com/business-news/google-mckinsey-reintroduce-in-person-interviews-due-to-ai/496041)).
  - A proposed federal class action against Otter (filed 2025-08-15, N.D. Cal.) alleges that recording meeting participants who never consented violates the ECPA and California law ([NPR](https://www.npr.org/2025/08/15/g-s1-83087/otter-ai-transcription-class-action-lawsuit)). Its status was not found.
  - Cluely's CEO admitted the false ARR on 2026-03-05 ([TechCrunch](https://techcrunch.com/2026/03/05/cluely-ceo-roy-lee-admits-to-publicly-lying-about-revenue-numbers-last-year/)).

---

## 5. The founder (repo files only)

**Live bets and how compass ranks them:**
- The bet: "Alt. Ego (the biggest bet), Auctus (the cashflow engine), a 4.0 sophomore year, and a high-performance body" (compass.md L7). FRIDAY doesn't appear in compass.md.
- Success by Dec 2027:
  - Auctus at $100k MRR
  - Alt. Ego at 10M beta users
  - a 4.0 GPA
  - an S&T internship at JPM
  - a multi-sport athlete (compass.md L10-15)
- The 90-day test: not burned out; Auctus on its ramp toward 15 qualified calls/week AND Alt. Ego Instagram reach climbing; protected time held every week (compass.md L31-34).
- Compass is overdue for refresh: last refreshed 2026-06-20, next due 2026-09-18 (compass.md L3-4).

**State of those bets:**
- **Auctus:** "Zero paying clients. Stanton lost" (2026-10-07). Kill check 2026-12-01: after 10 held free calls, fewer than 2 buy the Diagnostic (registry.json, auctus entry).
- **Alt. Ego:**
  - Friends beta; 7-day funnel of 42 views, 15 starts, 6 completes (registry.json, alt-ego entry).
  - Council KILL 1-6 on 2026-10-08. Kill check 2026-11-06 (os/forge/2026-11-04-all-ideas-council.md L24).
- **Keel** (another forge venture, an EA product): council KILL 0-7. Founder test at 0/10; kill check 2026-11-28 (registry.json, keel entry).

**Time commitments:**
- **Non-negotiables:** 8+ hours of sleep, gym at least 4 days/week, reading at least 15 min/day, and quality time with friends and family (compass.md L23-29).
- **Roles:** Mathematical Finance student; Investment Banking Intern at Acquisition Network; career target S&T (CLAUDE.md §1).
- **School:**
  - CLAUDE.md §1 says "Currently on semester break, so no coursework load."
  - os/self/reading-queue.md L22 refers to a current Business Ethics course.
  - The repo doesn't settle his current course load.
- **Hours per week for FRIDAY:** `UNKNOWN` (PITCH.md L19).

**Track record relevant to this venture:**
- **The build:**
  - Registry status, dated 2026-08-04 and now stale: "Built locally… 84 credential-free selftest checks. No outside users" (registry.json, friday entry).
  - Today the README reports 239 offline checks green (jarvis-friday/README.md L8), and Ultron re-verified 239 passed on 2026-10-15 (JARVIS/wiki/raw/agents/ultron/2026-10-15-jarvis-friday-warm-lane.md L32).
  - The 2026-10-13 fix pass was run by the **stark** agent, which logged 155/155 selftests and e2e runs on synthetic WAV fixtures (runtime/resume-2026-10-13/progress/friday.md L3, L16).
- **Real-call usage:**
  - The pitch says "He built it and runs it on his own calls" (PITCH.md L17).
  - A ratified decision on 2026-09-01 recorded: "FRIDAY has never been run (`jarvis-friday/sessions/` is empty)" (decisions/2026-09-01-voice-lane-egress-and-guard-reach.md L146).
  - Today: `sessions/` exists. The file-search tools list no files in it, but the folder is gitignored (jarvis-friday/.gitignore L3), so that isn't conclusive.
  - `inbox.md` holds no "Meeting recap" line. FRIDAY appends one for every closed session (jarvis-friday/friday/session.py L677-685), but `/morning` may route such lines away.
  - **No repo evidence of a real-meeting session was found.**
- **Open safety items:**
  - inbox.md L207 still carries the Ultron P0 from 2026-10-14: "Do NOT run FRIDAY in a real meeting until fixed."
  - inbox.md L217 carries the warm-lane P1 from 2026-10-15.
  - Ultron's 2026-10-15 re-verify marks P1-1 and P2-1 closed and the warm lane PASS. Remaining items:
    - the deep-lane tool allowlist (P2-1, denylist half)
    - P3-2
    - P3-4 (JARVIS/wiki/raw/agents/ultron/2026-10-15-jarvis-friday-warm-lane.md L15-40)
  - The README still says "Not Ultron-gated yet… Gate it before it runs unattended" (jarvis-friday/README.md L306-309).
- **Internal pull:**
  - On 2026-10-21 Kenneth asked, through TORQUE, for FRIDAY to run "with no errors" and be put on Vercel "so i can use it on any device", in order to get call context for Auctus follow-ups (os/auctus/routed/2026-10-21-friday-web-vercel.md L7).
  - The recap.json seam for that is STAGED, not applied (os/forge/friday-recap/REPORT.md L4). `jarvis-friday/friday/recap_json.py` doesn't exist.
  - The hosted version "isn't started" and needs an Ultron audit, provider ratification and a consent rule (os/forge/friday-recap/REPORT.md L42-47).
- **Channels Kenneth has worked** (other ventures, from the registry):
  - Auctus outbound: 0 paying clients as of 2026-10-07.
  - Alt. Ego Instagram/friends beta: 6 completes in 7 days.
  - Keel named-founder test: 0/10 so far (registry.json).
  - No channel to outside meeting-copilot users exists for FRIDAY.

**Ratified kill check on this venture:** none. The registry has `"kill_check": null` and `"council": null` for friday. The only decision that mentions FRIDAY is decisions/2026-09-01-voice-lane-egress-and-guard-reach.md, and it is about egress, not a kill.

**What this verdict can do:** friday is forge-owned at stage `prototype` with no ratified decision, so a KILL parks it and a GREENLIGHT moves it to validating (os/forge/2026-11-04-all-ideas-council.md L13).

---

## 6. The prototype

The prototype is `jarvis-friday/`: a Windows desktop app in Python, not an HTML page. It isn't deployed or packaged. Seats read it and don't run it.

- **What the user sees:**
  - One borderless, always-on-top HUD window, 460 px wide, anchored top-right, 94% opacity, hidden until a meeting is armed (jarvis-friday/config.yaml L7-21).
  - From top to bottom (jarvis-friday/friday/overlay.py L58-98):
    - a header with a status dot, the state label ("idle" or armed), and a meta line naming the answer lane, e.g. `warm (boot 6.1s)` or `warm DOWN → deep`
    - an orange banner for degraded states, such as mic-only or WARM LANE DOWN
    - the answer pane
    - a one-line live transcript tail in monospace
    - a footer
  - The window is excluded from screen capture through `SetWindowDisplayAffinity`, and the boot line reports `capture-excluded=True/False` (README L210-219).
- **Arming:** say "start meeting", press Ctrl+Alt+M, let a calendar event starting within 2 minutes trigger it, or `POST 127.0.0.1:8360/arm` (README L195-206).
- **The action:** Ctrl+Alt+Space.
  - The warm lane (pinned `claude-haiku-5-5`, no tools) paints a complete answer in about 1.3 to 1.6 s.
  - If the answer turns on a real record, it replies "unverified — hit deep" and the HUD shows "checking" while the deep lane answers (claude -p plus calendar and vault, 22 to 67 s).
  - Ctrl+Alt+D forces the deep lane (README L56-62, L134-146).
- **The result:** Ctrl+Alt+X ends the session and writes three files to `sessions/`:
  - `.transcript.md`
  - `.recap.md`, with sections for what happened, decisions, commitments, open questions and next action, and `- none` for an empty section
  - `.meta.json`
  
  It also appends one line to `inbox.md` (README L283-289).
- **Requirements to run:**
  - Windows 10 2004 or later
  - a loopback input such as Stereo Mix or VB-Cable to hear the other side (otherwise it runs mic-only and says so)
  - the `jarvis-voice` venv
  - a `claude` CLI logged in on subscription auth (README L164-168, L221-237; config.yaml L4-5)
- **Not built:** installer, multi-user setup, auth, billing, macOS support, screen reading/OCR (Cluely has it), speaker diarization (README L295-301).
- **Deliberately absent:** any send or write verb (README L302-305).

---

## 7. Open unknowns

**Marked `UNKNOWN` in PITCH.md:**
- which outside segment would pay (L7)
- what that segment does today (L9)
- why now (L13)
- how it makes money and at what price (L15)
- whether the connector-fleet edge survives outside Kenneth's setup (L17)
- hours per week (L19)

**Not found by the clerk:**
- Any record of FRIDAY being used in a real meeting. The pitch asserts it; the repo shows none (§5).
- Prices for Otter, Fireflies and Granola (not fetched).
- Pricing for Microsoft Teams Copilot and Google Gemini in Meet (not searched).
- Cluely's 2026 revenue or user count.
- Procedural status of the Otter class action.
- Whether Anthropic's terms allow a product that runs on each end user's own Claude subscription through `claude -p` (not checked).
- The size of the "back-to-back calls across several roles" segment.
- Recording-consent rules by state. The TORQUE brief says NJ is one-party consent and names CA, PA and FL as all-party; this wasn't independently verified (os/auctus/routed/2026-10-21-friday-web-vercel.md L27).

---

Sources: 42 cited (25 URLs, 17 repo files), 5 UNSOURCED.
