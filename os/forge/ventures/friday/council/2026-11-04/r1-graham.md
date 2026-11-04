# Paul Graham lens — round 1

**Restatement:** FRIDAY is a Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call, answers on a keypress through Claude (a fast tool-free lane, plus a slow lane that reaches Kenneth's calendar and vault), and writes a transcript and decision recap when the call ends. It is pitched as a product for people who run back-to-back calls across several roles.

## Through this lens

**1. Organic or sitcom?** The pain is organic: the README's "Why it exists" is Kenneth's own week (Auctus calls, Alt. Ego, clubs, class). The product shape is copied, not noticed: the README opens "Same idea as Cluely" (jarvis-friday/README.md L4). Per "How to Get Startup Ideas", the test of an organic idea is that the founder wants it badly enough to use it. Here the founder hasn't. A ratified decision records "FRIDAY has never been run" (decisions/2026-09-01-voice-lane-egress-and-guard-reach.md L146), and FACTS.md §5 found no real-meeting session since then. When Kenneth did state a want (os/auctus/routed/2026-10-21-friday-web-vercel.md L7), it was for post-call context for follow-ups, on "any device". That is a notetaker, not a live answer overlay.

**2. Who is the user, exactly, and is the want urgent?** PITCH.md L7 names "people who run back-to-back calls across several roles" and marks the paying segment UNKNOWN. That describes nearly every knowledge worker and no one in particular. The only group in FACTS.md that showed urgent pull for a *hidden* overlay is the interview and exam crowd: Cluely's 70k launch-week signups under "Cheat on Everything", plus interview copilots and free clones marketed against Interview Coder (FACTS.md §1 rows 1, 7, 8). Cluely has since walked away from that positioning, and Google and McKinsey brought back in-person rounds to counter it (FACTS.md §3, §4). Kenneth can't build for that group, least of all while he recruits for S&T.

**3. What do they use today, and why switch?** For recaps: Otter ($100M+ ARR), Fireflies, Granola ($1.5B valuation, now with an MCP server), and Zoom AI Companion at no extra cost on paid licenses (FACTS.md §1, §4). For live answers: Cluely at $19.99/mo, free MIT/GPL clones (FACTS.md §1), and live sales copilots such as Convo from $22.49/mo, SalesEcho at $29/mo and Aircall AI Assist Pro (https://www.itsconvo.com/index.md, https://ai-cmo.net/tools/sales-echo, https://aircall.io/products/ai-assist-pro/). The one stated reason to switch is reach into Kenneth's connector fleet, and PITCH.md L17 itself marks it UNKNOWN whether that survives outside his setup. To run it today you need Windows 10 2004+, a Stereo Mix or VB-Cable loopback, the jarvis-voice venv and a logged-in `claude` CLI. There is no installer, auth, billing or macOS build (FACTS.md §6).

**4. Is there a schlep that scares others off?** No. The hard parts Kenneth solved (loopback audio, capture exclusion, egress gating) were solved for his own box, and Cluely plus several open-source clones have already solved them in public (FACTS.md §1 row 8). The schleps left are consent law and per-user Claude-subscription terms (FACTS.md §7). Those are risks a newcomer takes on. They don't keep competitors out.

**5. Can he get the first 10 users by hand in two weeks? Name the route.** No route is named. FACTS.md §5 says "No channel to outside meeting-copilot users exists for FRIDAY", and his other channels have produced 0 paying Auctus clients, 6 Alt. Ego completes in 7 days, and 0/10 on Keel's founder test. User #1 isn't served either. Kenneth's Auctus calls are dialed by hand from his own handset (os/auctus/csuite/2026-10-17-cro.md L63; os/auctus/2026-10-12-ig-saves-report.md L71). A Windows loopback overlay can't hear a cellphone call, which is presumably why he asked for "any device". Real-meeting use is also still flagged: inbox.md L207 carries the P0 "Do NOT run FRIDAY in a real meeting until fixed."

**6. What weekly growth metric would show it's working?** Real meeting sessions per week that end in a recap the user acted on, counted by distinct users. Today that number is 0 for Kenneth and 0 for everyone else (FACTS.md §5), so per "Startup = Growth" there is no rate to measure yet.

**Instant-PASS patterns hit:** "everyone needs this" with no one needing it badly (Q2), no named first 10 and no route (Q5), and a crowded category where the leader retreated from its pull segment and Vowel died after raising $17.8M (FACTS.md §3). The pitch gives no new reason this attempt would be different.

## The deciding reason

"How to Get Startup Ideas" says to look for a few people who want something urgently. FRIDAY has zero, and that includes its founder. Months after the build he hasn't used it in a real meeting. His most common calls (handset cold calls) are ones the build can't hear, and what he actually asked for, call context for follow-ups, is the commodity part that Otter, Fireflies, Granola and Zoom already provide. The only group with demonstrated urgency for a hidden overlay is interview cheaters, and Kenneth can't serve them. With no user, no reason to switch and no route to ten people, there's nothing yet for him to put time into.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "A Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call, answers on a keypress through Claude (fast tool-free lane plus a slow lane into Kenneth's calendar/vault connectors) and writes a transcript and recap at the end, proposed as a product for people who run back-to-back calls across several roles.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "decisions/2026-09-01-voice-lane-egress-and-guard-reach.md L146: 'FRIDAY has never been run'; FACTS.md §5: 'No repo evidence of a real-meeting session was found.'",
    "PITCH.md L7: outside segment that would pay is UNKNOWN; PITCH.md L17: whether the connector edge survives outside his setup is UNKNOWN",
    "FACTS.md §5: 'No channel to outside meeting-copilot users exists for FRIDAY'; Auctus 0 paying clients, Keel 0/10",
    "os/auctus/routed/2026-10-21-friday-web-vercel.md L7: Kenneth's stated want is post-call context for follow-ups 'on any device', i.e. a recap, not a live overlay",
    "os/auctus/csuite/2026-10-17-cro.md L63: Auctus calls are dialed by hand from Kenneth's own handset, which a Windows loopback overlay cannot hear",
    "FACTS.md §1/§3/§4: recaps are bundled free (Zoom AI Companion) or sold by Otter/Fireflies/Granola; hidden-overlay pull was the interview/exam segment Cluely retreated from; free MIT/GPL clones exist",
    "prototype: requires Windows 10 2004+, Stereo Mix/VB-Cable, jarvis-voice venv and a logged-in claude CLI; no installer, auth, billing or macOS (FACTS.md §6; jarvis-friday/README.md L164-182)",
    "inbox.md L207: open Ultron P0 'Do NOT run FRIDAY in a real meeting until fixed'",
    "https://www.itsconvo.com/index.md and https://ai-cmo.net/tools/sales-echo: live in-call sales copilots already sell at $22.49-$29/mo"
  ],
  "falsifier": "Kenneth runs FRIDAY in at least 5 real meetings of his own and uses the recaps or live answers to change what he does, AND at least 3 of 10 named outside people in one specific segment ask to keep it after a hand-installed trial (or one pays). Separately, evidence of a narrow legitimate segment already paying for a hidden overlay (for example Cluely's $149.99 undetectable tier) for non-cheating use, with a reason those buyers would switch to FRIDAY.",
  "kill_condition": "By 2026-11-18, fewer than 3 real-meeting FRIDAY sessions by Kenneth himself (recap files on disk) and no named outside person asking for it: the product idea is dead, and FRIDAY stays a personal tool at most.",
  "test": "14 days, after Ultron clears the inbox.md L207 P0 for real-meeting use. (a) Kenneth runs FRIDAY on every desktop video call he takes. Pass: at least 5 real sessions, with at least 2 recaps actually used in a follow-up. (b) He hand-installs it for 10 named people who run back-to-back Windows video calls (found through his own network, such as the Acquisition Network team or E-Club founders), sits with each through setup, and asks after 7 days. Pass: at least 3 of 10 ask to keep using it or ask when it ships. Fail (a) and the test stops there.",
  "changed": false,
  "new_evidence": ""
}
```
