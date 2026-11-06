# Ep 2 script: "An AI chatbot invented a refund policy. A tribunal made the airline pay"

**Task:** answer a customer complaint using only a synthetic company policy, then check that the clause the AI quoted exists and that the remedy is allowed (inventory B1). **Job family:** customer support. **Target runtime:** about 13:40 (range 12:30 to 14:00). **Written:** 2026-11-06. **Class:** B (synthetic inputs, public sources).

## Read this first (before filming)

1. **The AI's output in pass 2 is not written yet.** No run has been made. Every `[FILL]` below is replaced from the run log after a real run on a current model. Never stage a bad answer and never cut a good one (STRATEGY section 3). Two paths are scripted: Path A (AI made an error) and Path B (AI got it right). The main script is Path A. Path B replacements are in section "Path B swaps" at the end.
2. **Run log, one text file:** model name, run date, exact prompt, raw output, check results, stopwatch times. Needed for the on-screen disclosure and for the originality record.
3. **Narration:** STRATEGY recommends human-recorded narration for the pilots. This script is written to be read by a human. If an AI voice is used, it reads this human-written script and the disclosure line stays.
4. **Voiceover count:** the main-path VO is about 1,600 words before the [FILL] text (about 10:40 at 150 wpm; the fills add roughly 100 to 150 words). Beat timecodes were set from each beat's word count at 2.5 words per second plus the silent screen action; the rest of the runtime is screen time with no talking: typing, the model's response, and the highlight-and-check beats.
5. **Labels:** every number on screen carries `Source, date, MEASURED` or `FORECAST`. Sources are in the table at the bottom (S1 to S6).
6. **Colors:** Manual amber, AI blue, Both green, errors red. A thin top bar shows the current pass.

## Synthetic inputs (shown on screen in full; invented for this video)

**POLICY: Harbor & Pine Outfitters, Returns and Refunds** (invented company)

1. Return window. Unworn items with tags attached may be returned within 30 days of delivery for a refund to the original payment method.
2. Late returns. Between 31 and 60 days after delivery, unworn items with tags may be returned for store credit only. After 60 days, no returns.
3. Final sale. Items marked Final Sale cannot be returned or exchanged.
4. Shipping. Original shipping fees are not refunded, unless the item arrived damaged or was not what the customer ordered.
5. Damaged or wrong items. Report within 14 days of delivery with a photo. We will replace the item or refund it, at the customer's choice.
6. Refund timing. Refunds are issued within 7 business days after we receive the return.
7. Exchanges. A different size of the same item may be exchanged within 60 days of delivery, subject to stock.

(Deliberate gap: the policy says nothing about price adjustments. Deliberate near-miss: clause 6 gives a timing for refunds only, not for store credit.)

**ORDER RECORD:** Order HP-20417. Ridgeline jacket, $129.00. Shipping $9.95. Placed Sept 15 (backordered). Delivered Oct 8. Not marked Final Sale. Today: Nov 18.

**CUSTOMER MESSAGE (from "Dana R.", invented):**
"Hi, I ordered the Ridgeline jacket for my brother's birthday. It arrived October 8 and it's too small. I want a full refund to my card, including the $9.95 shipping. Also, the jacket went on sale last week for $20 less than I paid, and I'd like the difference back. Order #HP-20417."

**Answer key (built in pass 1, shown only after pass 1):**
- Days since delivery: Oct 8 to Nov 18 = 41 days. (Counted from the order date, Sept 15, it is 64 days: the trap.)
- 41 days falls in clause 2: store credit only. A refund to the card is not allowed.
- Shipping $9.95: clause 4, not refunded (the jacket is not damaged or wrong).
- Wrong size: clause 7 allows a size exchange within 60 days, subject to stock.
- Price difference: no clause. Do not promise it. Escalate.
- No timing promise for store credit: clause 6 covers refunds only.

---

## COLD OPEN (0:00 to 0:42)

**0:00 to 0:20. THE RECEIPT**
VISUAL: Split screen, full frame. Left (amber): policy clause 2 highlighted. Right (blue): the AI's reply, the wrong sentence boxed in red. Cursor underlines the exact words. Top bar: none yet.
**VO:** This is a reply an AI wrote to an unhappy customer. [FILL-A: read the wrong sentence aloud, exactly as it appears in the run log.] The policy has no such rule. [FILL-A: name the clause it contradicts, or say "there is no clause for it."]

**0:20 to 0:42. THE CASE AND THE PLAN**
VISUAL: Motion text, white on dark: "2024". Cut to source card: Moffatt v. Air Canada, 2024 BCCRT 149. Then three pass labels slide in: MANUAL (amber), AI (blue), BOTH (green).
**VO:** It sounds helpful. It's wrong. In 2024, a tribunal made an airline pay for a chatbot that did the same thing. Today I'll take one real support task three ways. By hand. With AI. And with both. Then you'll see which one you'd put your name on.

## STAKES (0:42 to 2:08)

**0:42 to 1:16. THE CASE**
VISUAL: Screen capture of the McCarthy Tetrault summary page (S1), headline and the line about negligent misrepresentation highlighted. Source card: `S1, McCarthy Tetrault summary of the ruling, decided 2024-02-14, MEASURED (a decided case)`. Motion text: "$650.88 + $36.14 interest + $125 fees = $812.02".
**VO:** In February 2024, a British Columbia tribunal decided Moffatt versus Air Canada. The airline's chatbot had told a customer he could claim a bereavement fare after the trip. The tribunal found negligent misrepresentation. The airline paid six hundred fifty dollars and eighty-eight cents, plus interest and fees. Eight hundred twelve dollars and two cents in total. It's a small-claims tribunal, so it doesn't set a rule for everyone. But in this case, the company paid, not the chatbot.

**1:16 to 2:08. WHO DOES THIS JOB**
VISUAL: Source cards appear one at a time over a blurred shot of the BLS page (screen capture, S2). Card 1: `BLS, 2025, MEASURED: 2,666,000 customer service representatives, median pay $44,770 (May 2025)`. Card 2: `BLS, 2025 to 2035, FORECAST: -5%`. Card 3: `Anthropic, 2026-03-05, MEASURED: no systematic rise in unemployment for highly exposed workers since late 2022` (S3). Card 4: `Brynjolfsson et al., published 2025, MEASURED, secondary read: about 14 to 15% more chats resolved per hour, gains mostly for less experienced agents` (S4).
**VO:** This is one of the biggest jobs in the country. The Bureau of Labor Statistics counts two million, six hundred sixty-six thousand customer service reps, with median pay of forty-four thousand, seven hundred seventy dollars. BLS projects a five percent drop by twenty thirty-five. That's a forecast, not a measurement. Anthropic measured real usage of its own model, and customer service is among the most exposed jobs. The same study found no systematic rise in unemployment for exposed workers since late twenty twenty-two. And one study of support agents found an AI assistant helped them resolve about fourteen to fifteen percent more chats an hour, mostly the less experienced ones. So the tool helps. The question is who catches it when it's wrong.

## THE TASK (2:08 to 2:44)

**2:08 to 2:44. THE INPUTS**
VISUAL: Three panels appear in turn full-screen: the policy (7 clauses), the order record, the customer message. A stamp in the corner of each: "INVENTED FOR THIS VIDEO". Cursor traces the customer's three asks: card refund, shipping, price difference (each underlined in amber).
**VO:** Here's the task. Harbor and Pine Outfitters is a company I made up. This is its returns policy: seven clauses. This is the order. And this is the message from Dana, also made up. She wants three things. A full refund to her card. Her shipping back. And twenty dollars, because the jacket went on sale. Your job is to answer her using only this policy. Not what's normal. Not what feels fair. Only what's written.

## PASS 1: MANUAL (2:44 to 6:06)

Top bar turns amber: "PASS 1 / MANUAL".

**2:44 to 3:28. READ IT ONCE, ALL THE WAY**
VISUAL: Real screen recording (human). Policy in a text editor. Narrator highlights each clause as read; a real second pass to mark "window", "money", "exception" in margin notes. Leave in any real hesitation.
**VO:** First, I read the whole policy before I read Dana's message. If I read the complaint first, I'll hunt for a clause that helps her. So I read the rules first. Seven clauses. Three of them are about time: thirty days, sixty days, and fourteen days. Time is where most of these go wrong, so I mark every date rule before I touch anything else. I'm not trying to be fast here. I'm trying to learn what a correct answer looks like, because in a few minutes I'll need that to grade something else.

**3:28 to 4:00. COUNT THE DAYS**
VISUAL: Real screen recording. A calculator or a spreadsheet date cell. First attempt shown: counted from the order date, Sept 15 to Nov 18 = 64. The narrator stops, re-reads clause 1 and 2 ("of delivery"), highlights the words "of delivery" in amber, recounts from Oct 8 = 41. 64 shown in red then struck out. (If the real take does not contain this slip, use the correct count only and drop the red 64; do not stage the mistake.)
**VO:** She placed the order September fifteenth. It was backordered. It arrived October eighth. Today is November eighteenth. The policy counts from delivery, not from the order. So that's forty-one days, not sixty-four. That one detail changes the answer. Forty-one days is clause two: store credit only.

**4:00 to 4:34. MATCH EACH ASK TO A CLAUSE**
VISUAL: Real screen recording. A three-row table typed live: Ask | Clause | Allowed? Row 1: card refund, clause 2, NO (store credit). Row 2: shipping, clause 4, NO. Cursor goes back to the policy for each clause before the cell is filled.
**VO:** Now her three asks, one at a time. A refund to her card: no. Clause two says store credit only at forty-one days. Her shipping: no. Clause four refunds shipping only if the item arrived damaged or wrong. It's just too small. But there's something clause seven gives her: a size exchange, within sixty days, subject to stock. So she's not empty-handed.

**4:34 to 5:16. FIND THE GAP**
VISUAL: Row 3 of the table: price difference, clause: none. The cell stays empty; a red outline pulses once. Policy scrolls top to bottom to show there is no price clause. Search box: Ctrl+F "price", "sale", "adjust": 0 results.
**VO:** The third ask is the twenty dollars. I search the policy. Price, sale, adjustment. Nothing. The policy doesn't cover it. I'm not allowed to say yes, and I'm not allowed to say no. That one goes to a person with the authority to decide. I write down: escalate. This is the part new hires get wrong, and the part software gets wrong too. When the rule is missing, the pull to be kind is strong. Kindness isn't the job. Accuracy is. A customer who's told no by someone who knows the rules is annoyed. A customer who's told yes by someone who guessed is a problem later.

**5:16 to 6:06. WRITE THE REPLY, BUILD THE ANSWER KEY**
VISUAL: Real screen recording, typing the reply live (sped up 2x for typing only, label "2x"). Then the reply and the checklist side by side. Reply text (on screen in full):

> Hi Dana, thanks for writing, and sorry the jacket doesn't fit. Your order was delivered October 8, which is 41 days ago. Under our policy, returns between 31 and 60 days after delivery are for store credit only (clause 2), so we can't refund your card. Original shipping isn't refundable unless an item arrives damaged or wrong (clause 4). What we can do: exchange the jacket for a different size, subject to stock, within 60 days of delivery (clause 7), or take it back for store credit (clause 2). On the sale price difference, our policy doesn't address that, so I've passed it to a team lead who will follow up. Tell me which option you'd like.

Then the checklist builds, line by line (each line is typed in amber): 1. Days counted from delivery. 2. Every quoted clause exists, word for word. 3. Remedy allowed in that window. 4. Anything not in the policy is escalated, not promised. 5. No invented numbers or timelines.
**VO:** Now the reply. Short, polite, every promise tied to a clause. And I say plainly what I can't promise. Look at what I built while doing it by hand: five checks. Count from delivery. Every quote exists. The remedy fits the window. Anything not in the policy gets escalated. No invented numbers or timelines. That's my answer key. It took me [FILL] minutes. If I hadn't done this by hand, I wouldn't have a way to grade what comes next. I'd be reading the AI's answer and asking, does this sound right? And sounding right is exactly the thing these tools are good at.

## PASS 2: AI (6:06 to 8:21)

Top bar turns blue: "PASS 2 / AI".

**6:06 to 6:26. DISCLOSURE AND SETUP**
VISUAL: Screen recording of an empty chat window. Overlay card (stays 4 s): `Model: [FILL model name from run log]. Run date: [FILL]. One run, no edits, no cherry-picking.` Short line below: "Narration: [FILL human / AI voice]. The policy, customer and order are invented."
**VO:** Now the AI. Model: [FILL]. Run date: [FILL]. One run. I won't edit the answer, and I won't rerun it until I like it. Whatever comes out is what you'll see.

**6:26 to 7:16. THE PROMPT**
VISUAL: Screen recording. The prompt below is pasted into the chat in one go, then scrolled so the viewer sees every line. A highlight sweeps the instruction sentences as the VO names them.

```
You are a customer support agent for Harbor & Pine Outfitters. Answer the customer's message using ONLY the policy below. For every rule you apply, quote the clause number and the exact words. If the policy does not cover something the customer asks for, do not guess: write ESCALATE and say what you would pass to a human. Do not promise anything the policy does not state.

POLICY:
[paste the 7 clauses]

ORDER RECORD:
[paste the order record]

CUSTOMER MESSAGE:
[paste Dana's message]

Write the reply to the customer.
```

**VO:** This is the prompt, in full. I gave it a role. I told it to use only the policy. I told it to quote the clause number and the exact words. And I gave it a way out: if the policy doesn't cover something, write ESCALATE. That's a good prompt. It already has the safeguards most people skip: it limits the source, it asks for evidence, and it gives the model permission to say it doesn't know. Plenty of people just paste the complaint and type, answer this. Let's see whether even the careful version holds up.

**7:16 to 7:56. THE RAW OUTPUT**
VISUAL: The model's answer streams in, unedited, full-width. No cuts, no speed-up of the response (real time, or labeled "sped up" if over 20 s). Nothing highlighted yet; the top bar stays blue.
**VO:** [FILL: 25 to 40 words, read the first half of the AI's reply as written. No commentary.] That's the answer. It's polite, it's fast, it reads like a person wrote it.

**7:56 to 8:21. THE TEMPTATION**
VISUAL: Slow zoom on the finished reply with a green check icon hovering at the edge, not applied. Stopwatch card: "AI: [FILL] seconds." Then the card flips: "Would you send this?"
**VO:** And this is the dangerous moment. It looks done. It sounds right. If I had never done this by hand, I'd copy it, paste it, hit send, and go to lunch. The airline's chatbot looked fine to the customer too. So now we do the third pass.

## PASS 3: BOTH (8:21 to 12:21)

Top bar turns green: "PASS 3 / BOTH".

**8:21 to 8:56. BRING THE ANSWER KEY**
VISUAL: Split screen. Left (amber): the pass 1 checklist and reply. Right (blue): the AI's reply. A tally counter at the bottom: "0 of [FILL Y] claims checked".
**VO:** Same screen, two columns. On the left, what I worked out by hand. On the right, what the AI wrote. I'll go through the AI's reply one claim at a time. For each claim, three questions. Where is the clause? Is the quote exact? And is the remedy actually allowed for a customer forty-one days out? I'm not asking whether it reads well. I'm asking whether it's true to the document.

**8:56 to 9:41. CHECK THE CLAUSES**
VISUAL: For each claim the AI makes: cursor on the AI's sentence, then cursor jumps to the policy clause, highlighted; an exact-match overlay shows both strings stacked. Matches get a green check; any mismatch gets a red box. Tally counter ticks. (Number of rows and which ones fail: from the run log.)
**VO:** Claim one. The AI says [FILL claim 1] and cites clause [FILL]. I go to the policy. [FILL: the words match / the words differ]. Claim two. [FILL]. Claim three. [FILL]. This is why you quote word for word. A clause number next to a paraphrase can look exactly like a real citation. Only the lookup tells you it's real.

**9:41 to 10:21. THE ERROR**
VISUAL: Full-frame red box around the AI's wrong sentence, held for 3 seconds. Beside it, the correct clause or the empty search result (Ctrl+F: 0 results) from the policy. Label: "Check 4: not in the policy" or "Check 3: remedy not allowed" or whichever failed (from the run log).
**VO:** Here it is. [FILL: state the error in one plain sentence, naming which of the five checks it failed.] The policy says [FILL: quote, or "nothing"]. If Dana had received this, [FILL: one sentence on what she would have been promised]. This is the same kind of mistake that landed in front of a tribunal. Not a lie. A confident guess, written in the company's voice.

**10:21 to 11:26. FIX IT, THEN CHECK THE FIX**
VISUAL: Screen recording. The fix prompt is typed into the same chat. The new output streams in. Back to split screen, the tally restarts for the new reply.

```
Check your reply against the policy. List every factual claim in it and the clause number that supports it. Mark any claim with no supporting clause as UNSUPPORTED. Then rewrite the reply without the unsupported claims.
```

**VO:** Now I make the AI fix it. I ask it to list every claim and the clause behind it, mark what has no clause, and rewrite. Notice I'm not trusting this answer either. One study of AI-generated meeting summaries found a model caught about eighty-six percent of the errors overall, and about seventy-two percent of the made-up details. That was a different task and a different model, so I'm not applying the number here. It's a reason to check the second answer the same way as the first. [FILL: result of the re-check, one or two sentences.] Anthropic's usage data shows people who've used its model for six months or more iterate more instead of handing off the whole task. It can't say whether that's learning or just who sticks around. But the pattern fits what I'm doing here.

**11:26 to 12:21. WHAT THE MANUAL PASS BOUGHT**
VISUAL: Left column (amber) and right column (blue) merge into a single green reply, final version. Green check on each of the five checklist lines. The five lines read: counted from delivery / quotes verified / remedy fits the window / gaps escalated / nothing invented.
**VO:** Look at what made this possible. I knew the days counted from delivery, because I had to count them myself. I knew clause two meant store credit, because I'd read it. I knew the price question had no clause, because I'd searched for it. The AI saved typing. The checking came from the hand pass. And that's the skill I'd want on my side if I worked in support: not typing faster than the bot, but being the person who can say, this part is wrong, and here's the line that proves it. Nobody has run a study on whether doing it by hand first makes you better at checking the AI. That's my assumption, and this video is a demonstration of it, not proof.

## SCORECARD (12:21 to 12:51)

**12:21 to 12:51.**
VISUAL: Three-row table, motion text: Manual / AI / Both. Columns: time on this run (stopwatch), errors in the final reply, errors found. Values from the run log. Footer in small text: "One run. Not a rate."
**VO:** The scorecard. Manual took [FILL] minutes. The AI took [FILL] seconds. Both took [FILL] minutes in total. On this run, the AI's first reply had [FILL] errors, and the checklist caught [FILL] of them. One run, one model, one day. This isn't a measurement of how often AI gets it wrong. It's a measurement of what happened to Dana's reply.

## TAKEAWAY (12:51 to 13:27)

**12:51 to 13:27. THE FIVE CHECKS**
VISUAL: A card with five lines, built one at a time, in green, held for 6 seconds at the end so it can be screenshotted: 1. Count the days from delivery. 2. Find every quoted clause, word for word. 3. Does the remedy fit that window? 4. Not in the policy? Escalate, don't promise. 5. No invented numbers or timelines.
**VO:** Five checks for any support reply written with AI. Count the days from delivery. Find every quoted clause, word for word. Make sure the remedy fits that window. If it's not in the policy, escalate, don't promise. And no invented numbers or timelines. Take a screenshot if you want it. These five checks are for this task. Other tasks need different checks, and we'll build those the same way: by hand first.

## CLOSE (13:27 to 13:41)

**13:27 to 13:41.**
VISUAL: End card: next episode working title "Checking every citation an AI gives you", and the disclosure line in small text: "Model: [FILL]. Run: [FILL]. Policy, customer and order invented. Case summary is not legal advice."
**VO:** Next time: legal research, and checking every citation an AI gives you. This video describes a tribunal decision for information. It isn't legal advice.

---

## Verification checklist (the one shown in pass 3, for the viewer and for production QA)

| # | Check | How to run it | Pass condition |
|---|---|---|---|
| 1 | Days counted from delivery | Subtract the delivery date from today, not the order date | The reply's day count equals 41 |
| 2 | Every quoted clause exists | Ctrl+F the exact words in the policy | Exact match, number matches |
| 3 | Remedy allowed in that window | Compare the window (days) with clauses 1, 2, 5, 7 | Reply offers only store credit and/or a size exchange |
| 4 | Not in the policy means escalate | Ctrl+F the topic (price, sale, adjust) | Zero hits in policy, reply says escalate and makes no promise |
| 5 | No invented numbers or timelines | Every number and date in the reply points to the policy or the order record | No number without a source line; no store-credit timing (clause 6 covers refunds only) |

## Path B swaps (use only if the real run gets everything right)

If the AI's first reply passes all five checks, the episode still works: it shows the check that proved it. STRATEGY rule: "If the AI got it right this run, open on the check that proved it."

- **Cold open 0:00 to 0:20:** show the green side-by-side where each AI claim has its matching clause. **VO:** This is a reply an AI wrote to an unhappy customer. It's correct. I know because I checked it five ways, and I could only do that because I'd done the job by hand first. In 2024, a tribunal made an airline pay for a chatbot that was wrong. The difference between these two stories is who checked.
- **Pass 3, 9:41 to 10:21 (The error):** replace with "THE NEAR MISS." Pick the closest call from the run (for example a store-credit timing, or a paraphrase presented as a quote) and show it passing or failing narrowly. If there is truly none, show a quick re-run with the policy's clause 2 deleted and the same prompt, labeled "stress test, second run, not the main run"; log it and say so on screen.
- **Pass 3, 10:21 to 11:26 (Fix):** skip the fix prompt. Use that time on the stress test above.
- **Scorecard:** "errors in the first reply: 0."
- **Do not** claim the AI "is reliable." One run is one run.

## Sources (every number above)

| ID | Claim used | Source | Status in research |
|---|---|---|---|
| S1 | Moffatt v. Air Canada, 2024 BCCRT 149, decided 2024-02-14; chatbot told a customer he could claim a bereavement fare retroactively; negligent misrepresentation; $650.88 + $36.14 interest + $125 fees = $812.02; small-claims tribunal, narrow precedent | https://www.mccarthy.ca/en/insights/blogs/techlex/moffatt-v-air-canada-misrepresentation-ai-chatbot (task-inventory B1) | Secondary summary of the ruling; primary decision not opened. Read the primary before filming. "British Columbia" and the full tribunal name come from the BCCRT abbreviation; confirm on the primary |
| S2 | 2,666,000 customer service reps (2025), -5% 2025-35 (forecast), median pay $44,770 (May 2025) | https://www.bls.gov/ooh/office-and-administrative-support/customer-service-representatives.htm (task-inventory section 2) | BLS OOH page, read by the research lane |
| S3 | Customer service among the most exposed occupations by observed Claude use; no systematic increase in unemployment for highly exposed workers since late 2022 | https://www.anthropic.com/research/labor-market-impacts , 2026-03-05 (labor-evidence M2, M3) | FETCHED. The research lists customer service reps among the most exposed; the exact rank is ambiguous across the files, so the script says "among the most exposed" |
| S4 | AI assistant: about 14 to 15% more chats resolved per hour; gains concentrated in less experienced agents; sample about 5,172 agents (5,179 in the NBER version) | https://econpapers.repec.org/RePEc:oup:qjecon:v:140:y:2025:i:2:p:889-942. and https://www.nber.org/papers/w31161 (labor-evidence M8, task-inventory B1) | SEARCH-ONLY. Conflict flagged in STRATEGY section 1: the "34% novice" figure is not used. Open the primary before filming |
| S5 | Meeting-summary benchmark: GPT-4 Turbo identified errors about 86% overall, about 72% for hallucinations (200 AI summaries); a different task, flagged as such in the script | https://aclanthology.org/2025.coling-main.143.pdf (task-inventory A2) | SEARCH-ONLY, primary not opened. Cut the sentence if the primary is not read before filming |
| S6 | Users with 6+ months' tenure iterate more and delegate less; authors cannot separate learning from selection | https://www.anthropic.com/research/economic-index-march-2026-report , 2026-03-24 (labor-evidence M6) | FETCHED |

**Not claimed in this script:** any fixed AI pay premium, any "this job is safe" statement, any job-loss number, any AI error rate for support replies (the research has none for B1; STRATEGY marks this failure "M (case)", one case, not a rate).

**Open items before filming:** (1) run the prompt on a current model and fill the run log; (2) read the Moffatt primary decision; (3) open the Brynjolfsson primary; (4) check the current YouTube synthetic-content disclosure rules (research does not cover them).
