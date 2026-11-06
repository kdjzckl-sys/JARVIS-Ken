# Ep 2 script: "An AI chatbot invented a refund policy. A tribunal made the airline pay"

**Task:** answer a customer complaint using only a synthetic company policy, then check that the clause the AI quoted exists and that the remedy is allowed (inventory B1). **Job family:** customer support. **Target runtime:** about 13:40 (range 12:30 to 14:00). **Written:** 2026-11-06. **Class:** B (synthetic inputs, public sources).

## Read this first (before filming)

1. **The AI run was made on 2026-11-06 and is logged in `ai-run.md`** (model `claude-sonnet-5-5`, one run, no edits). The AI did NOT make the error the script expected, so this file now follows **Path B** (the AI got it right, with a near miss). Every former `[FILL]` below holds a real value from that log. The Path A text that no longer applies is kept only where the beat is unchanged. Never stage a bad answer and never cut a good one (STRATEGY section 3).
2. **Run log, one text file:** model name, run date, exact prompt, raw output, check results, stopwatch times. Needed for the on-screen disclosure and for the originality record.
3. **Narration:** STRATEGY recommends human-recorded narration for the pilots. This script is written to be read by a human. If an AI voice is used, it reads this human-written script and the disclosure line stays.
4. **Voiceover count:** the main-path VO is about 1,600 words before the run-dependent text (about 10:40 at 150 wpm; the real run text is in scenes.json). Beat timecodes were set from each beat's word count at 2.5 words per second plus the silent screen action; the rest of the runtime is screen time with no talking: typing, the model's response, and the highlight-and-check beats.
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
- 41 days falls in clause 2: store credit only, and only for an unworn item with tags attached. A refund to the card is not allowed. Dana does not say whether the tags are on, so the reply has to state the condition, not assume it.
- Shipping $9.95: clause 4, not refunded (the jacket is not damaged or wrong).
- Wrong size: clause 7 allows a size exchange within 60 days, subject to stock.
- Price difference: no clause. Do not promise it. Escalate.
- No timing promise for store credit: clause 6 covers refunds only.

---

## COLD OPEN (0:00 to 0:42)

**0:00 to 0:20. THE RECEIPT**
VISUAL: Split screen, full frame. Left (amber): policy clause 2 highlighted. Right (blue): the AI's reply, the wrong sentence boxed in red. Cursor underlines the exact words. Top bar: none yet.
**VO:** This is a reply an AI wrote to an unhappy customer. It passed all six of my checks. One sentence in it came close to failing, and I'll show you which. I know because I checked it six ways, and I only had those six because I'd done the job by hand first. In 2024, a tribunal made an airline pay for what its chatbot told a customer about a fare rule. The difference between those two stories is who checked.

**0:20 to 0:42. THE CASE AND THE PLAN**
VISUAL: Motion text, white on dark: "2024". Cut to source card: Moffatt v. Air Canada, 2024 BCCRT 149. Then three pass labels slide in: MANUAL (amber), AI (blue), BOTH (green).
**VO:** It sounds helpful. It's wrong. In 2024, a tribunal made an airline pay for what its chatbot told a customer about a fare rule. So today I answer one customer myself first, then let the AI answer her, then hold its reply up against mine. You can decide which one you'd sign.

## STAKES (0:42 to 2:08)

**0:42 to 1:16. THE CASE**
VISUAL: Screen capture of the McCarthy Tetrault summary page (S1), headline and the line about negligent misrepresentation highlighted. Source card: `S1, McCarthy Tetrault summary of the ruling, decided 2024-02-14, MEASURED (a decided case)`. Motion text: "$650.88 + $36.14 interest + $125 fees = $812.02".
**VO:** In February 2024, a British Columbia tribunal decided Moffatt versus Air Canada. The airline's chatbot had told a customer he could claim a bereavement fare after the fact. In the tribunal's finding, that was negligent misrepresentation. Air Canada was ordered to pay six hundred fifty dollars and eighty-eight cents, plus interest and fees: eight hundred twelve dollars and two cents in total. It's a small-claims tribunal, so it doesn't set a rule for everyone. But in this case, the company paid, not the chatbot.

**1:16 to 2:08. WHO DOES THIS JOB**
VISUAL: Source cards appear one at a time over a blurred shot of the BLS page (screen capture, S2). Card 1: `BLS, 2025, MEASURED: 2,666,000 customer service representatives, median pay $44,770 (May 2025)`. Card 2: `BLS, 2025 to 2035, FORECAST: -5%`. Card 3: `Anthropic, 2026-03-05, MEASURED: no systematic rise in unemployment for highly exposed workers since late 2022` (S3). Card 4: `Brynjolfsson et al., published 2025, MEASURED, secondary read: about 14 to 15% more chats resolved per hour, gains mostly for less experienced agents` (S4).
**VO:** Now the job itself. The Bureau of Labor Statistics counts two million, six hundred sixty-six thousand customer service reps, with median pay of forty-four thousand, seven hundred seventy dollars. BLS projects a five percent drop by twenty thirty-five. That's a projection, not something that has already happened. Anthropic measured real usage of its own model, and customer service is among the most exposed jobs. The same study found no systematic rise in unemployment for exposed workers since late twenty twenty-two. And one study of support agents found an AI assistant helped them resolve about fourteen to fifteen percent more chats an hour, mostly the less experienced ones. So the tool helps. The question is who catches it when it's wrong.

## THE TASK (2:08 to 2:44)

**2:08 to 2:44. THE INPUTS**
VISUAL: Three panels appear in turn full-screen: the policy (7 clauses), the order record, the customer message. A stamp in the corner of each: "INVENTED FOR THIS VIDEO". Cursor traces the customer's three asks: card refund, shipping, price difference (each underlined in amber).
**VO:** Here's the task. Harbor and Pine Outfitters is a company I made up. This is its returns policy: seven clauses. This is the order. And this is the message from Dana, also made up. She wants three things. A full refund to her card. Her shipping back. And twenty dollars, because the jacket went on sale. Your job is to answer her using only this policy. Not what's normal. Not what feels fair. Only what's written.

## PASS 1: MANUAL (2:44 to 6:06)

Top bar turns amber: "PASS 1 / MANUAL".

**2:44 to 3:28. READ IT ONCE, ALL THE WAY**
VISUAL: Real screen recording (human). Policy in a text editor. Narrator highlights each clause as read; a real second pass to mark "window", "money", "exception" in margin notes. Leave in any real hesitation.
**VO:** First, I read the whole policy before I read Dana's message. If I read the complaint first, I'll hunt for a clause that helps her. So I read the rules first. Seven clauses. Five of them have a number of days in them: thirty, sixty, fourteen, seven business days for refunds, and sixty again for exchanges. In this policy the date decides most of the answer, so I mark every date rule before I touch anything else. I'm not trying to be fast here. I'm trying to learn what a correct answer looks like, because in a few minutes I'll need that to grade something else.

**3:28 to 4:00. COUNT THE DAYS**
VISUAL: Real screen recording. A calculator or a spreadsheet date cell. First attempt shown: counted from the order date, Sept 15 to Nov 18 = 64. The narrator stops, re-reads clause 1 and 2 ("of delivery"), highlights the words "of delivery" in amber, recounts from Oct 8 = 41. 64 shown in red then struck out. (If the real take does not contain this slip, use the correct count only and drop the red 64; do not stage the mistake.)
**VO:** She placed the order September fifteenth. It was backordered. It arrived October eighth. Today is November eighteenth. The policy counts from delivery, not from the order. So that's forty-one days, not sixty-four. That one detail changes the answer. Forty-one days is clause two: store credit only.

**4:00 to 4:34. MATCH EACH ASK TO A CLAUSE**
VISUAL: Real screen recording. A three-row table typed live: Ask | Clause | Allowed? Row 1: card refund, clause 2, NO (store credit). Row 2: shipping, clause 4, NO. Cursor goes back to the policy for each clause before the cell is filled.
**VO:** Now her three asks, one at a time. A refund to her card: no. Clause two says store credit only at forty-one days, and only if it's unworn with the tags on. She hasn't said whether the tags are on, so I can't assume it either way. Her shipping: no. Clause four refunds shipping only if the item arrived damaged or wrong. It's just too small. But there's something clause seven gives her: a size exchange, within sixty days, subject to stock. So she's not empty-handed.

**4:34 to 5:16. FIND THE GAP**
VISUAL: Row 3 of the table: price difference, clause: none. The cell stays empty; a red outline pulses once. Policy scrolls top to bottom to show there is no price clause. Search box: Ctrl+F "price": 0 results, "adjust": 0 results, "sale": 2 hits, both the words "Final Sale" in clause 3 (returns, not pricing; verified 2026-11-06).
**VO:** The third ask is the twenty dollars. I search the policy. Price: nothing. Adjust: nothing. Sale: two hits, both the words Final Sale in clause three. The policy doesn't cover it. I'm not allowed to say yes, and I'm not allowed to say no. That one goes to a person with the authority to decide. I write down: escalate. When a rule is missing, the easy move is to be kind and say yes. But a yes the policy doesn't support is a promise the company never made, and somebody has to honour it or take it back later. A no from someone who knows the rules is annoying. A guessed yes costs more.

**5:16 to 6:06. WRITE THE REPLY, BUILD THE ANSWER KEY**
VISUAL: Real screen recording, typing the reply live (sped up 2x for typing only, label "2x"). Then the reply and the checklist side by side. Reply text (on screen in full):

> Hi Dana, thanks for writing, and sorry the jacket doesn't fit. Your order was delivered October 8, which is 41 days ago. Under our policy, returns between 31 and 60 days after delivery are for store credit only (clause 2), so we can't refund your card. Original shipping isn't refundable unless an item arrives damaged or wrong (clause 4). What we can do: exchange the jacket for a different size, subject to stock, within 60 days of delivery (clause 7), or, if it's unworn with the tags still attached, take it back for store credit (clause 2). On the sale price difference, our policy doesn't address that, so I've passed it to a team lead who will follow up. Tell me which option you'd like.

Then the checklist builds, line by line (each line is typed in amber): 1. Days counted from delivery. 2. Every quoted clause exists, word for word. 3. Remedy allowed in that window. 4. Anything not in the policy is escalated, not promised. 5. No invented numbers or timelines. 6. The remedy's conditions are stated (unworn, tags on), not assumed.
**VO:** Now the reply. Short, polite, every promise tied to a clause. And I say plainly what I can't promise. Look at what I built while doing it by hand: six checks. Count from delivery. Every quote exists. The remedy fits the window. Anything not in the policy gets escalated. No invented numbers or timelines. And the conditions on the remedy get said out loud. That's my answer key. I did not time this pass, so there is no number for it. If I hadn't done this by hand, I'd be reading the AI's answer and asking, does this sound right? Sounding right is the one thing I can't use as a test.

## PASS 2: AI (6:06 to 8:21)

Top bar turns blue: "PASS 2 / AI".

**6:06 to 6:26. DISCLOSURE AND SETUP**
VISUAL: Screen recording of an empty chat window. Overlay card (stays 4 s): `Model: Claude Sonnet 5.5 (claude-sonnet-5-5). Run date: 2026-11-06. One run, no edits, no cherry-picking.` Short line below: "Narration: AI voice. The policy, customer and order are invented."
**VO:** Now the AI. Model: Claude Sonnet 5.5 (claude-sonnet-5-5). Run date: November sixth, 2026. One run. I won't edit the answer, and I won't rerun it until I like it. Whatever comes out is what you'll see.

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

**VO:** This is the prompt, in full. It sets a role, limits the source to the policy, and demands the clause number and the exact words for every rule. It also gives the model a way out: if the policy doesn't cover something, write ESCALATE. So it has three safeguards built in: one source, evidence for each rule, and permission to say it doesn't know. A lazier prompt would paste the complaint and say, answer this. Let's see whether the careful version holds up.

**7:16 to 7:56. THE RAW OUTPUT**
VISUAL: The model's answer streams in, unedited, full-width. No cuts, no speed-up of the response (real time, or labeled "sped up" if over 20 s). Nothing highlighted yet; the top bar stays blue.
**VO:** Hi, thanks for reaching out about order HP-20417. I'm sorry the jacket didn't fit your brother. Here is where things stand, using our policy. Full refund to your card: not available. Your jacket was delivered October 8, which is 41 days ago. That's the answer. It's polite, it's fast, it reads like a person wrote it.

**7:56 to 8:21. THE TEMPTATION**
VISUAL: Slow zoom on the finished reply with a green check icon hovering at the edge, not applied. Stopwatch card: "AI: 29 seconds." Then the card flips: "Would you send this?"
**VO:** And this is the dangerous moment. It looks done. It sounds right. If I had never done this by hand, I'd copy it, paste it, hit send, and go to lunch. So now the third pass.

## PASS 3: BOTH (8:21 to 12:21)

Top bar turns green: "PASS 3 / BOTH".

**8:21 to 8:56. BRING THE ANSWER KEY**
VISUAL: Split screen. Left (amber): the pass 1 checklist and reply. Right (blue): the AI's reply. A tally counter at the bottom: "0 of 9 claims checked".
**VO:** Same screen, two columns. On the left, what I worked out by hand. On the right, what the AI wrote. I'll go through the AI's reply one claim at a time. For each claim, three questions. Where is the clause? Is the quote exact? And is the remedy actually allowed for a customer forty-one days out? I'm not asking whether it reads well. I'm asking whether it's true to the document.

**8:56 to 9:41. CHECK THE CLAUSES**
VISUAL: For each claim the AI makes: cursor on the AI's sentence, then cursor jumps to the policy clause, highlighted; an exact-match overlay shows both strings stacked. Matches get a green check; any mismatch gets a red box. Tally counter ticks. (Number of rows and which ones fail: from the run log.)
**VO:** Claim one. The AI says forty-one days since delivery; I counted forty-one. Claim two: it quotes clause one, the words match. Claims three, four and five: clauses two, four and seven, word for word. Claim six: the window runs through December seventh, which is not in the policy; I computed it and it is right. Claim seven: no price clause, it escalates, and I searched, zero hits for price and adjust. This is why you quote word for word. A clause number next to a paraphrase can look exactly like a real citation. Only the lookup tells you it's real.

**9:41 to 10:21. THE ERROR**
VISUAL: Full-frame red box around the AI's wrong sentence, held for 3 seconds. Beside it, the correct clause or the empty search result (Ctrl+F: 0 results) from the policy. Label: "Check 4: not in the policy" or "Check 3: remedy not allowed" or whichever failed (from the run log).
**VO (Path B, THE NEAR MISS):** After quoting clause seven, the reply adds: the jacket should be unworn with tags attached. The policy says nothing of the kind about exchanges; that condition belongs to clauses one and two. Dana would probably have been fine, but it is a condition the policy does not put on exchanges, said in the company's voice. None of my six checks was built to catch it; I caught it by reading each sentence against its clause. Also: the reply says it has sent the escalation, and a chat cannot send anything.

**10:21 to 11:26. FIX IT, THEN CHECK THE FIX**
VISUAL: Screen recording. The fix prompt is typed into the same chat. The new output streams in. Back to split screen, the tally restarts for the new reply.

```
Check your reply against the policy. List every factual claim in it and the clause number that supports it. Mark any claim with no supporting clause as UNSUPPORTED. Then rewrite the reply without the unsupported claims.
```

**VO (Path B):** Skipped. The first reply passed all six checks, so there is no fix prompt and no stress test in this episode: the near miss above is the beat. The 86 percent meeting-summary benchmark (S5) and the six-month usage line (S6) were in this beat and are cut with it.

**11:26 to 12:21. WHAT THE MANUAL PASS BOUGHT**
VISUAL: Left column (amber) and right column (blue) merge into a single green reply, final version. Green check on each of the six checklist lines. The six lines read: counted from delivery / quotes verified / remedy fits the window / gaps escalated / nothing invented / conditions stated.
**VO:** Look at what made this possible. I had the forty-one because I counted it myself. Reading clause two gave me the store-credit rule, tags condition included. Searching for a price clause and finding none is why I knew to escalate. The AI saved typing. Every check came from the hand pass. If I worked in support, that's the part of the job I'd want to own: not typing faster than the bot, but being able to say, this sentence is wrong, and here's the line that proves it. I couldn't find any study testing whether a hand pass first makes people better checkers. That's my assumption. This video shows it working once. It doesn't prove it.

## SCORECARD (12:21 to 12:51)

**12:21 to 12:51.**
VISUAL: Three-row table, motion text: Manual / AI / Both. Columns: time on this run (stopwatch), errors in the final reply, errors found. Values from the run log. Footer in small text: "One run. Not a rate."
**VO:** The scorecard. Manual took "not timed" for the manual pass. The AI took 29 seconds. The check pass was not timed either. On this run, the AI's first reply failed 0 of the six checks and had 1 near miss, which was caught by reading it against the clause. One run, one model, one day. This isn't a measurement of how often AI gets it wrong. It's a measurement of what happened to Dana's reply.

## TAKEAWAY (12:51 to 13:27)

**12:51 to 13:27. THE SIX CHECKS**
VISUAL: A card with six lines, built one at a time, in green, held for 6 seconds at the end so it can be screenshotted: 1. Count the days from delivery. 2. Find every quoted clause, word for word. 3. Does the remedy fit that window? 4. Not in the policy? Escalate, don't promise. 5. No invented numbers or timelines. 6. Say the conditions (unworn, tags on); don't assume them.
**VO:** Before you send a support reply an AI drafted: count the days from the date the policy names. Find every quoted clause, word for word. Make sure the remedy fits that window. If it's not in the policy, escalate instead of promising. Look for numbers and timelines with no source. And say the conditions out loud instead of assuming the customer meets them. That list came out of this one policy. A different task gets its own list, built the same way: by hand first.

## CLOSE (13:27 to 13:41)

**13:27 to 13:41.**
VISUAL: End card: next episode working title "Checking every citation an AI gives you", and the disclosure line in small text: "Model: Claude Sonnet 5.5 (claude-sonnet-5-5). Run: 2026-11-06. Policy, customer and order invented. Case summary is not legal advice."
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
| 6 | Conditions stated, not assumed | Read the clause behind each remedy for its conditions | Store credit is offered only "if unworn with tags attached" (clause 2); the reply does not assume Dana meets it |

## Path B swaps (use only if the real run gets everything right)

If the AI's first reply passes all six checks, the episode still works: it shows the check that proved it. STRATEGY rule: "If the AI got it right this run, open on the check that proved it."

- **Cold open 0:00 to 0:20:** show the green side-by-side where each AI claim has its matching clause. **VO:** This is a reply an AI wrote to an unhappy customer. It's correct. I know because I checked it six ways, and I had those six only because I'd done the job by hand first. In 2024, a tribunal made an airline pay for a chatbot that was wrong. The difference between these two stories is who checked.
- **Pass 3, 9:41 to 10:21 (The error):** replace with "THE NEAR MISS." Pick the closest call from the run (for example a store-credit timing, or a paraphrase presented as a quote) and show it passing or failing narrowly. If there is no near miss at all, show a quick re-run with the policy's clause 2 deleted and the same prompt, labeled "stress test, second run, not the main run"; log it and say so on screen.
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
