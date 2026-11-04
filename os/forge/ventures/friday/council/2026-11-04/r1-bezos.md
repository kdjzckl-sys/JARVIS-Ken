# Bezos lens — round 1

**Restatement:** FRIDAY is a Windows desktop heads-up overlay, hidden from screen share, that transcribes both sides of a live call, answers on a keypress (a 1.5 s tool-free lane, or a 22-67 s lane that reaches the user's calendar and notes) and writes a decisions recap when the call ends. It is pitched as a product for people who run back-to-back calls across several roles.

## Through this lens

**1. The press release, in the customer's words.** Working backwards (per *Working Backwards*, Bryar and Carr, 2021, the PR/FAQ chapter), the only customer I can quote is Kenneth, from his own instruction on 2026-10-21: "i dont want to do followups behind but if you do it there needs to be context" (os/auctus/routed/2026-10-21-friday-web-vercel.md L7). So the honest first paragraph reads: *"I run sales calls, club meetings and class in the same week. FRIDAY writes down what was decided, so my follow-up never goes out without the call's context."* The benefit a customer feels is that recap sentence. The parts of the build it is proud of are the features: the 1.3-1.6 s warm lane, capture exclusion, the trimmed MCP config, the egress gate and 239 selftests (README L8-14, L56-67). The felt benefit is already sold to tens of millions of users (Otter 35M+, Fireflies 20M+) and comes bundled at no extra cost with paid Zoom (FACTS §1 rows 2, 3, 5). The benefit only FRIDAY offers, "it reaches the connector fleet" (PITCH L17), only makes sense to someone who already runs Kenneth's JARVIS fleet. That matches an instant-PASS pattern: the release only makes sense to the founder.

**The FAQ fails before the release does.** The first questions an executive asks in a PR/FAQ review are who the customer is, what they use today, what it costs and whether anyone has used it. The pitch answers UNKNOWN (PITCH L7), UNKNOWN (L9) and UNKNOWN (L15). For the last one, a ratified decision says it has "never been run" (decisions/2026-09-01-voice-lane-egress-and-guard-reach.md L146), and the clerk found no evidence of a real-meeting session (FACTS §5). The prototype backs this up. The HUD's meta line shows plumbing like `warm (boot 6.1s)` and `warm DOWN → deep` (FACTS §6, overlay.py L58-67). The install FAQ answer is "Nothing to install. It reuses `jarvis-voice/.venv`" (README L166), and it needs Stereo Mix or VB-Cable plus a logged-in `claude` CLI (FACTS §6). That screen and that setup only work for the person who built it.

**2. What need won't change in 10 years?** Two needs are durable: not losing what a meeting decided, and having your own facts at hand mid-call (per the 2012 re:Invent fireside chat on building around what won't change). But needs that durable and universal get absorbed by the platforms: Zoom bundles them (FACTS §1 row 5), Teams and Meet ship their own (row 6), and Granola raised $125M to add the context layer through MCP and APIs (FACTS §4 L67). The part only FRIDAY and Cluely have is the hidden answer. It rests on an API Microsoft says is "not a security feature" (FACTS §4 L62). It also rests on a stealth norm that is moving the other way: Google and McKinsey brought back in-person rounds, and Cluely dropped "Cheat on Everything" (FACTS §3, §4 L72). That matches the instant-PASS pattern "the benefit depends on a trend that may not last."

**3. Customer-obsessed or competitor-obsessed?** It is defined by a competitor. The README's first paragraph is "Same idea as Cluely" (README L4), its differentiation section is titled "What makes it different from a standalone Cluely clone" (L40), and the pitch's only answer to "what do they do today" is Cluely (PITCH L9). It isn't mostly about what Cluely does wrong, so it doesn't fully match that instant-PASS pattern. But the "Day 1" letter (2016) asks for a customer's day as the starting point, and no outside customer's day appears anywhere in the file.

**4. The flywheel.** There is a real loop for one user: each recap lands in `inbox.md` and the vault, so next meeting the deep lane can answer "what did we decide last time" (README L145, L283-289). That helps keep a user, but it doesn't compound across customers. Class A forbids pooling meeting data. Every new customer has to bring their own Windows box, loopback driver, Claude subscription and connector config (FACTS §6). No acquisition channel exists (FACTS §5 L134). Warm-lane cost per question grows with meeting length (README L256-258). So every customer costs the same to get and to serve, which matches the instant-PASS pattern "no compounding loop." Read against the flywheel (after Collins, *Good to Great*), nothing here lowers the next customer's cost.

**5. One-way or two-way door?** Per the 2015 letter, the step itself is a two-way door: a one-page PR/FAQ in front of ten people costs a week and nothing else. The ask is different. "Turn FRIDAY into a product for other people" (PITCH L21) means an installer, macOS, multi-user auth and billing, none of which is built (FACTS §6). It also means a consent-disclosure rule across one-party and all-party states (FACTS §7) and putting Kenneth's name on a tool that records people who haven't consented, the same theory now being litigated against Otter (FACTS §4 L73). That's reversible but expensive, so it sets a high bar. The PR/FAQ test sets a low one.

**What this seat asks Kenneth directly: who is the customer quoted in the release?** Today it is Kenneth. He is asking for post-call context, not a hidden live answer, and he hasn't run FRIDAY on a real call yet. Hours per week: UNKNOWN (PITCH L21).

## The deciding reason

Working backwards, there is no customer to quote except the founder, and his recorded need is post-call context for Auctus follow-ups. Otter, Fireflies, Granola and Zoom's bundled AI already deliver that, and FRIDAY has never delivered it to him on a real call. What is unique to FRIDAY is either the connector fleet, which only exists on Kenneth's box, or the hidden overlay, which rests on a stealth norm the market is retreating from. Nothing in it compounds from one customer to the next. The PR/FAQ doesn't survive its first FAQ, and the burden is on the pitch.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "FRIDAY is a Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call, answers on a keypress using the user's calendar and notes, and writes a decisions recap afterward, pitched as a product for people who run back-to-back calls across several roles.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md L7, L9, L15: the paying segment, what they do today and the price are all UNKNOWN, so the press release has no customer to quote",
    "os/auctus/routed/2026-10-21-friday-web-vercel.md L7: the founder's own stated need is context for follow-ups, a post-call recap, not a hidden live answer",
    "FACTS.md §5: decisions/2026-09-01 L146 says FRIDAY has never been run, and no repo evidence of a real-meeting session was found",
    "FACTS.md §1 row 5: Zoom AI Companion bundles meeting summaries and in-meeting questions at no extra cost with paid licenses; Otter has 35M+ users",
    "FACTS.md §4 L67: Granola shipped an MCP server and APIs in Mar 2026, so connecting meeting AI to outside context is not unique",
    "FACTS.md §3 and §4 L62, L72: Cluely dropped its stealth positioning, Google and McKinsey brought back in-person rounds, and Microsoft says capture exclusion is not a security feature",
    "prototype: the HUD meta line shows internal lane state (warm (boot 6.1s), warm DOWN to deep) and the install path reuses jarvis-voice/.venv plus a logged-in claude CLI and Stereo Mix, a setup only the founder has (README L166, FACTS.md §6)",
    "FACTS.md §6: no installer, multi-user, auth, billing or macOS; FACTS.md §5 L134: no channel to outside users"
  ],
  "falsifier": "At least 4 of 10 people from one named outside segment who are not JARVIS users read a one-page PR/FAQ and say, unprompted, that they would pay or switch, name the tool they would stop using, and cite the in-call context or hidden-answer benefit rather than the recap alone (which they can already get free inside Zoom).",
  "kill_condition": "By 2026-11-18, if fewer than 4 of 10 outside target users say they would pay or switch after reading the PR/FAQ, FRIDAY as a product is dead and stays a personal tool.",
  "test": "Write a one-page PR/FAQ with a headline, a customer quote, a $20/mo price, and the requirements stated plainly (Windows only, loopback audio device, consent disclosure). By 2026-11-18, Kenneth shows it to 10 people who run 10 or more external calls a week across 2 or more roles and don't use JARVIS. Pass: 4 or more of the 10 say, unprompted, that they'd pay or switch, and name what they'd stop using. Fewer than 4 kills it.",
  "changed": false,
  "new_evidence": ""
}
```
