# Hoffman lens — round 1

**Restatement:** FRIDAY is a Windows desktop overlay, hidden from screen share, that listens to both sides of a live call, answers on a keypress (Haiku warm lane in about 1.5 s, connector-backed deep lane in 22-67 s) and writes a recap afterwards. The pitch asks whether to turn it from Kenneth's personal tool into a product for people who run back-to-back calls across several roles.

## Through this lens

Function: distribution and scale. Framework: *Blitzscaling* (Hoffman and Yeh, 2018). Its growth factors are market size, distribution, gross margin and network effects. Its growth limiters are product/market fit and operational scalability. I also use the recurring *Masters of Scale* theme that distribution gets designed before launch and isn't discovered after it.

**1. What exact channel gets the first 100 users, and has Kenneth already worked it?**
None is named. The outside segment that would pay is `UNKNOWN` (PITCH.md L7), and FACTS.md §5 says flatly: "No channel to outside meeting-copilot users exists for FRIDAY." The channels Kenneth has worked have produced 0 paying clients for Auctus outbound, 6 completes in 7 days on the Alt. Ego Instagram and friends beta, and 0/10 on Keel's founder test (FACTS.md §5, registry.json). The one user so far is Kenneth, and no real-meeting session is on record (PITCH.md L17; FACTS.md §5). The pitch doesn't reach the lens's instant-PASS pattern "post content and do outreach," because it has no distribution plan at all.

**2. Does it spread itself, or does every user cost a sale?**
It's built not to spread. The core feature is invisibility: `WDA_EXCLUDEFROMCAPTURE` hides the HUD from every capture path (README L208-219), and the recap goes only to the user's own `inbox.md` (README L283-289). Nothing in the product is seen by the other people on the call. That surface is the category's proven acquisition loop: Otter's bot joins the call and emails the transcript to attendees. Sacra's estimate (secondary, not company-disclosed) is about 7.5 new-person exposures per meeting and roughly $0.32 CAC (https://sacra.com/c/otter/; https://www.saastr.com/from-0-to-1-billion-meetings-how-otter-ai-built-a-bottom-up-ai-saas-empire-without-a-single-sales-rep). The product has no network effect either. Its stated edge, inheriting the repo's `.mcp.json` connectors (README L40-54), makes it better for one user and does nothing for a second user.

**3. Gross margin at scale, and can it fund paid distribution?**
Unknown, and the price ceiling is low. No price is named (PITCH.md L15). The reference prices are Cluely Pro at $19.99/mo, free MIT and GPL clones (Pluely, Glass, Natively), and Zoom AI Companion bundled into paid licenses at no extra cost (FACTS.md §1). Today the build runs on Kenneth's Claude subscription through `claude -p` (README L60). Anthropic's Agent SDK docs say third-party developers may not offer claude.ai login or rate limits in their products unless Anthropic has approved it, and must use API keys instead (https://code.claude.com/docs/en/agent-sdk/overview). A product version would therefore carry per-question model costs, plus a cost that grows inside each meeting because "each [answer] carries the conversation so far" (README L256-258). Without a measured CAC there's no basis for buying growth, and at $0-20/mo against free substitutes there's little room to buy it.

**4. Is the market winner-take-most, and is speed possible with Kenneth's hours?**
Meeting AI belongs to scaled players and platform bundling. Otter has 35M+ users, Fireflies 20M+, Granola is valued at $1.5B, and Zoom includes it for free (FACTS.md §1). In the hidden-overlay sub-segment, the funded leader (Cluely, $20.3M raised) disclosed only $5.2M ARR and has drifted toward being a standard notetaker (FACTS.md §1, §3). *Blitzscaling* says that winning a market like this takes speed, and there's no sign Kenneth has it here. Hours per week are `UNKNOWN` (PITCH.md L21), FRIDAY isn't in compass.md, and both ranked bets face kill checks within four weeks: Alt. Ego on 11-06 and Auctus on 12-01 (FACTS.md §5).

**5. What breaks first at 10x users?**
Installation and support, before cost or quality. To run it you need Windows 10 2004 or later, a loopback device such as Stereo Mix or VB-Cable, the `jarvis-voice` venv and a logged-in `claude` CLI. There is no installer, multi-user setup, auth, billing or macOS build (FACTS.md §6; README L164-182). Every new user is therefore a hands-on setup session with Kenneth, which is the "operations scale linearly with Kenneth's hours" instant-PASS pattern. Second to break is the differentiator itself: the connector fleet is Kenneth's own `.mcp.json`, and it doesn't exist on anyone else's machine (PITCH.md L17 marks this `UNKNOWN`).

## The deciding reason

FRIDAY's defining feature, invisibility to everyone else on the call, removes the only acquisition loop this category has shown works at low cost: the visible bot and the shared recap that turn each meeting into exposure to new users. Without that loop, every user has to be bought or sold, and the pitch names no channel, no price and no CAC. Kenneth's track record on the channels he would have to use is 0, 6 and 0/10. Meanwhile free clones and bundled platform AI cap the price that would have to pay for that acquisition. Three instant-PASS patterns apply at once: no virality where competitors have it, operations that scale with Kenneth's hours, and no distribution plan.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "FRIDAY is a Windows desktop overlay, hidden from screen share, that listens to both sides of a live call, answers on a keypress and writes a recap, pitched for productization to people who run back-to-back calls across several roles.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §5: 'No channel to outside meeting-copilot users exists for FRIDAY.'",
    "FACTS.md §5: Kenneth's worked channels produced Auctus outbound 0 paying clients, Alt. Ego IG/friends beta 6 completes in 7 days, Keel founder test 0/10.",
    "PITCH.md L7, L15, L21: paying segment, price and hours per week all UNKNOWN.",
    "prototype: README L208-219 and L283-289, HUD excluded from every capture path and recap written only to the user's own inbox, so no one else on the call is exposed to the product.",
    "FACTS.md §1: Cluely Pro $19.99/mo; free MIT/GPL clones Pluely, Glass, Natively; Zoom AI Companion included at no extra cost.",
    "FACTS.md §6: requires Windows 2004+, a loopback driver (Stereo Mix/VB-Cable), the jarvis-voice venv and a logged-in claude CLI; no installer, auth, billing or macOS.",
    "https://sacra.com/c/otter/ : Otter's growth loop is the visible meeting bot plus emailed transcripts (Sacra estimate, about 7.5 new-person exposures per meeting, about $0.32 CAC; secondary, not company-disclosed).",
    "https://code.claude.com/docs/en/agent-sdk/overview : third-party products may not offer claude.ai login or rate limits unless approved, so a product version moves model cost onto API keys."
  ],
  "falsifier": "A measured, named channel that brings non-network users to a hidden overlay at a cost the price can carry. For example, one 14-day channel run that yields 150+ outside signups and 10+ refundable pre-orders at $20/mo or more for 10 hours or less of Kenneth's time. Or evidence of a built-in spread mechanism the prototype lacks, such as a shared recap other attendees receive.",
  "kill_condition": "If by 2026-12-01 one named outside channel, run for 14 days, has produced fewer than 50 signups from people outside Kenneth's network and zero pre-orders, FRIDAY is dead as a product and stays a personal tool.",
  "test": "Record a 60-second demo on a synthetic call (the P0 bars real meetings). Post it with a waitlist and a $20/mo refundable pre-order to one named channel where Claude Code/MCP power users gather, capped at 10 hours and $0. Pass: 150+ signups from outside Kenneth's network and 10+ pre-orders within 14 days, a CAC of 4 minutes or less of his time per signup. Fail: under 50 signups or 0 pre-orders.",
  "changed": false,
  "new_evidence": ""
}
```
