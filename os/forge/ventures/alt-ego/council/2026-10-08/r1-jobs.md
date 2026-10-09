# Steve Jobs lens — round 1

**Restatement:** Alt. Ego is a free web app for ambitious 18-24-year-olds that reads your archetype from a written intake, turns it into a plan, and promises to hold you to it through peer Houses. The 14-day ask is to put Kenneth's time behind the shareable Origin Card loop plus accelerator applications, with Alt. Ego kept as his biggest bet.

Sources for the lens: the 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no), Isaacson, *Steve Jobs* (2011), ch. 25 (the 1997 cut of Apple's product line to a four-box grid), the 1998 BusinessWeek interview (the product has to lead), and Isaacson on end-to-end control and simplicity. All paraphrased.

## Through this lens

**1. What is the one moment, and is it delightful?** It's the reveal and the Origin Card. The card is the best-crafted object in the venture. `card-ink.png` has a large serif "The Sage", an engraved chart plate, a gold Shadow line ("The Tyrant") and "What's yours? · @altdotego". That moment is close to delightful. Reaching it is not. The user has to get through a Google sign-in gate (`alt-ego-app.html` line 4703), then **8 confessional free-text prompts** with 50-80-word caps, such as "What does it cost to be you? Think of the part nobody else seems to see." (lines 7371-7380), then **20 forced-choice dilemmas** (line 10895). The measured path is about 25 minutes against the "About 10 minutes" the page promises (FACTS §5). `dashboard/latest.json` d7 shows `p1_view 11 → p8_submit 5`: 6 of the 11 people who saw the first prompt never submitted the eighth (test sessions included, small n). In the ui-390 render the card sits below a long philosophy block, and two violet primary buttons ("Share your Origin Card", "Enter Your Worlds") compete for the same tap.

**2. Can it be explained in one sentence to a non-expert?** The pitch's sentence, "A system that reveals who you really are, then builds your life around it", is abstract. The landing needs four sections plus a manifesto to explain three worlds and a loop (`index.html` lines 1173-1430). The one sentence that works is on the referral page: "Your friend is The Sovereign. Which one are you?" (`landing-c-sovereign.png`). That sentence describes a 30-second personality card. It doesn't describe the three-world product the landing sells.

**3. What did Kenneth cut?** One real cut: birth data came off the path to the card (GTM P2, comment at lines 4728-4731). Nothing else was cut. The app still ships three worlds and about 44 dashboard cards: shadow watch, focus shields, event prep and debrief, gym block, mastery lanes, the 14-day Discipline Forge, pathway marks and more. It also shows users a "Connect a model" settings card that tells them to run `cd server && npm install && npm start` (lines 5594-5598). `PITCH.md` lists nothing v1 refuses to do, and the ask adds speedrun and YC applications instead of removing anything. The same sprawl shows at the portfolio level: about ten other registry products run alongside this one (FACTS §5). That is the pre-1997 Apple product line in Isaacson ch. 25, before the cut.

**4. Did it start from the experience or from the technology?** Both, and they conflict. The Origin Card works backward from a user moment, Instafest's "see a friend's poster, get your own" (GOLDEN-GTM §2). The intake works forward from the engine. Eight essay answers feed an extractor that the code labels "Rule-based Phase 2 extractor — MOCK" (line 7382), and the model read is OFF in production (FACTS §4, §6). The user writes for about 20 minutes and gets a keyword match. GOLDEN-GTM's own mechanism #2 says Instafest needed about 30 seconds and no input before the payoff. On the path that matters most, the order is the reverse of the 1997 WWDC principle.

**5. Would someone show it to a friend unprompted?** Unknown, and nothing has tested it. The card isn't live, so there are 0 share events (FACTS §6, §7). The proxies that exist are cold: 0 feedback notes, 0 fit-check submits and 0 waitlist across 6 completes, test sessions included (`latest.json`). Any user who follows a card into Brotherhood sees "47 active members. House standing: rising." That string is hardcoded for every user (line 12111), and it sits over an empty feed that says "Nothing here yet" (FACTS §6). It is the opposite of something you show a friend, and it contradicts the product's own scoring-error line: "We would rather show you nothing than a reading we can't stand behind."

**The seat's direct question, "What are the three things v1 will not do?"** The pitch doesn't answer it. The landing answers it the wrong way: section 04 (`id="wedge"`, lines 1376-1419) sells Brotherhood as the wedge, and Brotherhood has no multi-user server route (FACTS §6).

## The deciding reason

The product has one beautiful moment and buries it. The Origin Card sits behind a sign-in, eight confessional essays and twenty dilemmas: about 25 minutes against a promised 10, and 6 of 11 people lost inside the prompts. The Instafest playbook the ask depends on works only when the payoff arrives before boredom. So the 14-day card loop, as built, would measure the intake's drop-off, not the card's pull. Around that moment sits feature soup: three worlds, about 44 cards, a social wedge that is marketed but faked, and no list of refusals. In an experience-led identity category that is this seat's instant-PASS pattern, and the ask adds applications rather than cuts.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "Alt. Ego is a free web app for ambitious 18-24-year-olds that reads your archetype from a written intake, turns it into a plan, and promises peer accountability through Houses; the ask is Kenneth's next 14 days on the shareable Origin Card loop plus accelerator applications, with Alt. Ego kept as his biggest bet.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "prototype: alt-ego-app.html lines 4703, 7371-7380, 10895: Google sign-in, then 8 free-text prompts (50-80-word caps, e.g. 'What does it cost to be you?'), then 20 forced-choice dilemmas, all before the reveal and Origin Card",
    "os/altego/dashboard/latest.json d7: p1_view 11 -> p8_submit 5 -> reveal_view 5 (test sessions included); 6 of 11 who saw prompt 1 never submitted prompt 8",
    "FACTS.md §5: the page says 'About 10 minutes'; the measured intake is about 25 min",
    "os/altego/GOLDEN-GTM-STRATEGY.md §2 mechanism 2: Instafest took about 30 s with no input before the payoff, the opposite of this path",
    "prototype: card-ink.png: the Origin Card itself is well crafted (serif headline, engraved chart plate, gold Shadow line, 'What's yours? · @altdotego')",
    "prototype: index.html lines 1376-1419 sell Brotherhood as 'the wedge'; FACTS.md §6: Brotherhood is client-only with '47 active members' hardcoded (app line 12111) and no multi-user server route",
    "prototype: about 44 dashboard cards across three worlds, including a user-visible 'Connect a model' card telling users to run 'cd server && npm install && npm start' (app lines 5594-5598)",
    "prototype: app line 7382: the free-text extractor is labelled 'Rule-based Phase 2 extractor — MOCK'; FACTS.md §4/§6: the model read is OFF in production",
    "PITCH.md: no list of what v1 refuses to do; the ask adds speedrun and YC applications to the card loop",
    "FACTS.md §6/§7: the Origin Card is not live; 0 share events, 0 feedback notes, 0 fit-check submits"
  ],
  "falsifier": "Five target users (18-24, not briefed, not Kenneth or test sessions) open a ?c= referral link cold on their own phones, and at least 4 reach the Origin Card without help in 10 minutes or less while at least 2 share it or ask to show someone unprompted. Or Kenneth ships a written v1 refusal list that cuts the card path to the dilemmas (or 3 prompts at most), and the live median start-to-card time drops under 5 minutes with no new drop-off cliff.",
  "kill_condition": "By 2026-11-06, with at least 40 non-test reveal completes on the live card, fewer than 15% of revealers tap Share, or the median start-to-card time is still above 10 minutes. Either result means the core moment is not delightful enough or not reachable, and the identity-card thesis is dead.",
  "test": "Between 2026-10-09 and 2026-10-22, watch 5 target 18-24 users go from a ?c= referral link to the card, unguided, on their own phones, timing each prompt. Pass: at least 4 of 5 reach the Origin Card without help in 10 minutes or less, and at least 2 share it or ask to show someone without being asked. Fail: 2 or more stall or quit inside the free-text prompts.",
  "changed": false,
  "new_evidence": ""
}
```
