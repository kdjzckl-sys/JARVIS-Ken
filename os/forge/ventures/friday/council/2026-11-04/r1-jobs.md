# Steve Jobs lens — round 1

**Restatement:** FRIDAY is a Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call and on a keypress paints a short suggested answer (about 1.5 s from a tool-free model, or 22-67 s when it has to check Kenneth's calendar and notes), then writes a transcript and a decisions recap when the call ends. The pitch asks whether to sell it to people who run back-to-back calls across several roles.

## Through this lens

The prototype is Python code, not an HTML page, and seats don't run it (FACTS.md §6). Everything below about what the user sees is read off `overlay.py`, `session.py`, `brain.py` and `config.yaml`, not off a running screen.

1. **What is the one moment, and is it delightful?** Nothing shows until a meeting is armed (`config.yaml` L21, `show_when_idle: false`). Then a dark 460 px panel opens top-right with a green "live" dot, a meta line in system terms (`warm (boot 6.1s)` or `warm DOWN → deep`), a one-line `THEM:` transcript tail and a footer listing five hotkeys (`session.py` L601-613, `overlay.py` L58-98). The moment comes on Ctrl+Alt+Space: "thinking · warm", then "…", then an answer of under 60 words painted all at once after about 1.5 s (`brain.py` L226; README L60). That fast answer comes from a model with no tools (README L60), so it's the same generic transcript-to-suggestion that Cluely and the free clones give (FACTS.md §1, rows 1 and 8). The answer that's actually FRIDAY's own, grounded in Kenneth's calendar and vault, shows up as "Checking with the connector lane…" and lands 22-67 s later (`session.py` L391-396; README L61), after the conversation has moved on. The moment works, but it isn't delightful, and the part of it that's delightful isn't FRIDAY's.

2. **Can it be explained in one sentence to a non-expert?** Only as Cluely's sentence: "a hidden cheat-sheet that tells you what to say on a call" (README L4 calls it "same idea as Cluely"). FRIDAY's own sentence needs a reader who knows what MCP connectors are, and PITCH.md L11 spends the product paragraph on lanes, latency, 239 selftests and Ultron gates rather than on what the user gets. The category leader has already backed away from the plain-language version of that sentence (FACTS.md §3).

3. **What did Kenneth cut?** The README's "What it does not do" list (L295-309) holds one real refusal: no send or write verb. Its other items are gaps waiting to be filled. OCR is described as "a real gap… call it out if you want it", and diarization and the Ultron gate are simply unbuilt. Meanwhile the build kept four ways to arm it, six hotkeys, three answer lanes, auto-assist, an HTTP control surface and a phone mirror over Tailscale (README L184-206, L266-281). At the product level the pitch is two products, a live answer (Cluely's) and a recap (Otter, Granola, Fireflies, and Zoom's free bundle, FACTS.md §1). It picks neither, and it names no segment and no price (PITCH.md L7, L15). Per Isaacson ch. 25, focus is the 1997 cut to four products on a 2x2 grid. Nothing comparable has been cut here.

4. **Experience first, or technology first?** The stated intent starts from experience. The README's "Why it exists" (L31-38) describes a real feeling: contexts running in his head, and a meeting that evaporates once it ends. But that experience has never been had. "FRIDAY has never been run" (decisions/2026-09-01 L146), and "No repo evidence of a real-meeting session was found" (FACTS.md §5). An open Ultron P0 says "Do NOT run FRIDAY in a real meeting until fixed" (inbox.md L207, via FACTS.md §5), and every verification used synthetic WAVs and synthetic questions (FACTS.md §5). The 1997 WWDC principle is to start from the customer experience and work backward to the technology. Here the iteration has all been on the technology (latency, egress gates, tool allowlists), and no customer, not even the builder, has had the experience. The code's own docstring names its centerpiece as a 2020 Windows API, "the entire trick behind this class of tool" (`overlay.py` L5-7; FACTS.md §4).

5. **Would someone show it to a friend unprompted?** Unknown, because there are zero users, the builder included (FACTS.md §5). Structurally, the signature feature is that nobody else in the call can see it (README L208-219). The output you could show someone is the recap, which is the commoditized half (FACTS.md §1, Zoom row). The one pull on record, Kenneth's 2026-10-21 ask through TORQUE, was for call context in Auctus follow-ups, which means the recap. That recap seam is still STAGED, not applied (FACTS.md §5).

**Instant-PASS patterns hit:** "the pitch needs a paragraph before the product makes sense" (PITCH.md L11), and "an experience-led category where the prototype is merely functional": the HUD shows the user internal words like "warm lane", "connector lane" and boot seconds. Engineering honesty is a virtue in a personal tool, but here the plumbing is in front of the user instead of taken out.

**Asked of Kenneth, unanswered in the pitch:** what are the three things v1 will not do?

## The deciding reason

The pitch asks to turn into a product something its own maker has never used in a real meeting, and his own open P0 still tells him not to. So there's no experience to judge yet, only plumbing. In the product as built, the moment that's fast (about 1.5 s) is generic and already sold or free elsewhere. The moment that's distinctive (answers grounded in his fleet) takes 22-67 s, which is too late to count as a live moment, and that fleet doesn't exist for any other user (PITCH.md L17). Nothing has been cut, and the only pull on record is for the recap, which is a different and crowded product. That fails this seat's bar: a core moment that's clear in 30 seconds, one sentence, and a short list of what v1 does next to a longer list of what it refuses.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "FRIDAY is a Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call and on a keypress paints a short suggested answer (about 1.5 s tool-free, or 22-67 s when it checks Kenneth's calendar and notes), then writes a transcript and decisions recap at the end; the pitch asks whether to sell it to people who run back-to-back calls across several roles.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md 5: 'No repo evidence of a real-meeting session was found.' and decisions/2026-09-01 L146: 'FRIDAY has never been run'",
    "FACTS.md 5: inbox.md L207 Ultron P0 'Do NOT run FRIDAY in a real meeting until fixed.'",
    "prototype: README L60-61, the 1.5 s warm lane has no tools; the connector lane that README L40-46 names as the differentiator takes 22-67 s, and session.py L391-396 shows 'Checking with the connector lane...' while it waits",
    "prototype: session.py L601-613 and overlay.py L58-98, the HUD shows plumbing (meta line 'warm (boot 6.1s)' / 'warm DOWN -> deep', a five-hotkey footer, lane banners) instead of hiding it",
    "PITCH.md L11: the product paragraph is lanes, latency, 239 selftests and Ultron gates; PITCH.md L7 and L15: segment and price UNKNOWN",
    "prototype: README L295-309, the only deliberate refusal is 'no send verb'; OCR is framed as a gap to add on request, while four arm paths, six hotkeys, three lanes, auto-assist and an HTTP surface were kept",
    "FACTS.md 1: Cluely Pro $19.99/mo does the same overlay plus screen reading; free MIT/GPL clones exist (Pluely, Glass, Natively)",
    "FACTS.md 5: the only internal pull (2026-10-21, TORQUE) was for call context in Auctus follow-ups, meaning the recap; the recap.json seam is STAGED, not applied"
  ],
  "falsifier": "Evidence that the live moment is worth having to someone who has had it: Kenneth's own sessions showing he pressed the answer key and used the answer in a majority of at least 8 real calls, plus at least 4 of 5 outside target users reaching a useful answer unguided and at least 2 asking how to get it. Or a v1 cut to one moment (live answer or recap, not both) with a written list of what it refuses to do and the plumbing removed from the HUD.",
  "kill_condition": "If by 2026-11-18 jarvis-friday/sessions/ holds fewer than 3 real-call sessions, or Kenneth used a live answer in fewer than half of the real calls he ran it on, the product idea is dead and FRIDAY stays a personal tool at most.",
  "test": "14 days, ending 2026-11-18. Once Ultron clears the inbox P0, Kenneth runs FRIDAY on his next 8 real calls (with consent per state law) and notes after each call whether he used a live answer. Separately, 5 people who run back-to-back calls each try it unguided on Kenneth's machine in a 10-minute mock call. Pass: he used a live answer in at least 5 of 8 calls, at least 4 of 5 testers reach a useful answer without help, and at least 2 of 5 ask how to get it.",
  "changed": false,
  "new_evidence": ""
}
```
