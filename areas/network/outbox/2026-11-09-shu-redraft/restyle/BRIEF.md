# Restyle brief, 2026-11-10: one line per person

**Kenneth's words (2026-11-10):** "i want them to be like the emails i sent out for the oct 20 event but keep it brief"

**Nothing sends.** You write ONE file: `areas/network/outbox/2026-11-09-shu-redraft/restyle/lines-<k>.json`. Do not edit drafts, CRM files or anything else. No web fetches needed: every fact you may use is already in your input file.

## What Kenneth actually sent on Oct 20 (his real emails, from his Sent Items)

> Hi Jack,
>
> Kenneth Lionel here. I run partnerships for Seton Hall's Entrepreneurship Club. The betting-odds-and-beer-sales example from Guac's launch is still the clearest explanation of demand forecasting I've come across.
>
> I'd love to get on the phone with you to hear more about your experiences. I'm also a founder myself, working toward sustainable income now and building companies down the road, so your perspective would mean a lot.
>
> Best,
> Kenneth

> Hi Jason,
>
> I'm Kenneth Lionel, and I run partnerships for Seton Hall's Entrepreneurship Club. Clad is one of the few AI products I've seen aimed at a boring, expensive problem: a contractor draws the dig area and AI drafts the 811 ticket, state by state.
>
> Our members mostly pitch AI apps to other students.
>
> I'd really like to get on a call and hear more about what you've learned along the way. I'm also a founder, working on sustainable income today and the companies I want to build down the road.
>
> Best,
> Kenneth

A script builds every new email in that shape:

```
Hi <First>,

<identity line, supplied by the script> <YOUR LINE>

<call ask, supplied by the script> <closer, supplied by the script>

Best,
Kenneth
```

So the identity ("I'm Kenneth Lionel, a sophomore at Seton Hall studying Mathematical Finance."), the call ask and the closer ("I'm working toward a seat on a markets desk, so your perspective would mean a lot.") are already written. **You write only YOUR LINE**: the one thing about this person, the job the Guac and Clad sentences do above.

## Rules for YOUR LINE

1. **One sentence**, 12 to 30 words. A plain statement, **not a question**. It reads as the next sentence after "I'm Kenneth Lionel, a sophomore at Seton Hall studying Mathematical Finance."
2. **Only facts from your input row**: `hook`, `evidence` (verbatim source text) and `current_opener` (the old draft's opening, built from the same evidence). Add no new fact, number, date, title, school or firm. If `current_opener` says something `evidence` doesn't support, leave that part out.
3. Say it the way Kenneth says it in those two emails: concrete, a little reaction, no flattery words. Good moves he uses: naming the specific thing and why it stuck ("is still the clearest explanation of X I've come across"), calling out what's unusual about it ("one of the few ... aimed at a boring, expensive problem"). You may say a path or piece "stood out", is "the part I most want to ask about", or is "a path I haven't seen before". Do NOT claim Kenneth met them, heard them speak live or used their product. Saying he read their article, paper or interview is fine ONLY when `evidence_url` is that piece.
4. **Vary the sentence shape across your batch.** The old drafts all opened "You went from X to Y to Z", which made the set look templated. Use that shape at most 3 times in your whole batch. Start with the thing itself ("Going from Cornell ag econ to a small-cap book...", "The Two Sigma piece on...", "Running muni trading at a 12-person shop...") as often as with "You" or "Your".
5. **Never:** a question mark, "I noticed", "I came across" (note "I've come across" is his own phrase and is fine, once or twice in the batch at most), "Your bio says", "According to", "impressed", "passionate", "fascinating", "incredible", "inspiring", "journey", "leverage(d)", "signal", "streamlined", "unique", "truly", "deeply", em or en dashes, exclamation marks, semicolons, quotation marks, Seton Hall, Mathematical Finance, any ask, any mention of a call, and the word "hear" (the ask that follows already says "hear more about").
6. Faculty rows (`level: faculty`): same rules, address the work not the person's warmth.
7. If the row's facts are too thin for an honest line, write your best plain line anyway and put the concern in `note`.

## Output: `restyle/lines-<k>.json`

A JSON array, one object per input row, same order:

```json
[{"id": "abe-ejilemele", "line": "Going from the New Seekers Summit to an Equities Forecast Management internship to a full-time research seat at Two Sigma is a path I haven't seen many people take.", "note": ""}]
```

Every input id must appear exactly once. Validate the file parses (`py -3 -c "import json;print(len(json.load(open(r'<path>',encoding='utf-8'))))"`) before you finish. End your final message with: rows written / rows with a note.
