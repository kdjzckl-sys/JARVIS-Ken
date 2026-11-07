# FORMAT: how every episode is built

**Venture:** ai-job-security-channel. **Class:** B. **Written:** 2026-11-06 by workflow `ajs-restart`, step "Pick".
**Inputs:** `BRIEF.md` (correction of 2026-11-06 PM), `research/restart/learning-and-format.md`, `research/restart/skills-exposure.md`, `contracts/scene.schema.json`, `render/make.mjs`, `jarvis-reels/src/ChannelEpisode.tsx`.
**Tags:** FETCHED = primary page opened by the research step. MEASURED = computed by us with code. JUDGMENT = our call. Source keys are listed at the end with URLs.

---

## 0. The contract in one paragraph

Each episode teaches one work skill that AI is changing, using one practice file, at three levels. **Level 1, by hand:** the viewer learns the skill itself in numbered steps. **Level 2, with AI:** the viewer still does every step, and AI helps with each one. The episode shows the exact prompt and says what to do with the answer. **Level 3, AI does most of it:** one handoff to an AI. Then a "what the AI did, step by step" map ties each thing it did back to a Level 1 step, so the viewer understands the work and knows where to look. Checking follows from understanding the work. It is never the show. v1's "the AI got it wrong, here's how I caught it" framing is retired (`BRIEF.md`).

---

## 1. The three levels: what each must do

### Level 1: By hand
- **6 to 10 numbered steps.** Each step is one action with a result you can see, and its name starts with a verb ("Get your control total").
- **Each step works on its own.** It says which file or tab you are in and what you should see when the step is done. Learners watch 2 to 3 minutes of a tutorial at a time, re-watch tutorials more than lectures, and pause at step boundaries (GUO, FETCHED). Plenty of viewers will jump straight to one step.
- **Concept setup takes 60 to 90 s at most**, inside the first Level 1 section.
- **The skill's own self-check is a numbered step:** a control total, a before-and-after row count, or a line number for every item. It belongs to the skill. It is not a test aimed at the AI.
- **Level 1 ends with the deliverable fully built** and every item on the step checklist green.

### Level 2: With AI (tutor mode)
- **Each Level 2 step names the Level 1 step or steps it helps with** ("-> L1 Step 6").
- **The prompt asks for a hint, an explanation, a check of the viewer's own work, or one piece of a draft. It never asks for the whole task.** Evidence: plain GPT-4 raised practice scores 48% but cut exam scores 17% below control, while a hint-giving tutor raised practice 127% with no exam loss (BAST, FETCHED via the Wharton summary). In Anthropic's trial, the AI group scored 50% on a mastery quiz against 67% for hand-coders, and asking for explanations protected learning (ANTSK, FETCHED).
- **The viewer does the action:** types the formula, makes the decision, picks the sentence.
- **Every prompt card shows "Do this with the answer":** the action to take, and how to check it against Level 1.
- **At least one Level 2 step uses no AI** ("this one's yours"). Usually it is the self-check number.
- **Prompts are exact and self-contained,** with the data they need pasted in, so anyone can rerun them. In `PLAN.md`, the paste slots are written `[PASTE: ...]` and get filled with the episode's synthetic text at record time. The final prompt goes into `ai-run.md` verbatim.

### Level 3: AI does most of it
- **One handoff prompt** to an assistant that can open files and run code, or to a chat AI with the files attached.
- **The prompt restates the Level 1 rules** (what counts, what to keep, what never to invent). It also asks the AI to **list its steps and its self-check numbers.**
- **Then the map, "What the AI did, step by step".** Each row has three parts: what the AI did, the Level 1 step it matches, and what you look at to confirm it (a number, a cell, a line). You read it the way you would read a coworker's work: you know the steps, so you know where to look. Evidence for this framing: in Lee et al., higher confidence in GenAI went with less critical thinking, and higher self-confidence went with more (LEE, FETCHED). AI-using knowledge workers rank "quality control of AI output" (50%) as the human skill that matters more (WTI, FETCHED).
- **If the AI took a different route,** say which Level 1 step that route replaces (example: code that groups and sums, instead of a PivotTable).
- **If its result differs from the answer key,** say so in plain words, show which Level 1 step tells you, and move on. That moment never becomes the hook, the thumbnail or the title. Do not use reveal music, countdowns, or lines like "let's see if it messed up".

### Recap
Three lines, one per level. "Try it tomorrow" with the practice file. When to use which level, for example: "Use Level 3 on a file like this after you've done Level 1 on one." Then the sourced "why this keeps you employable" fact on a source card.

---

## 2. Run order and time budget

Target total: **about 12:30, hard range 10:00 to 14:00.** Check it against `total_seconds_planned` from `node render/make.mjs tNN --dry-run`. Run the forge preflight first, and never run a full render without Kenneth.

| Part | Time | Words of VO (2.6 words/s, the rate `make.mjs` uses) | Voiced sections |
|---|---|---|---|
| Cold open | 0:30 to 0:40 | 80 to 100 | 1 |
| Level 1 | 4:00 to 6:00 | 650 to 900 | 4 to 5 |
| Level 2 | 3:00 to 4:00 | 450 to 600 | 3 to 4 |
| Level 3 | 2:15 to 3:15 | 330 to 480 | 2 |
| Recap | 0:40 to 0:50 | 100 to 120 | 1 |
| Level cards (3 x 2 s) | 0:06 | 0 (silent) | 0 |
| **Total** | **10:00 to 14:00** | **about 1,650 to 2,200** | **11 to 13 (hard cap 14)** |

Why these numbers: a sample of 20 top tutorials has a median length of 13:11, a median of 10 chapters, about 82 s per chapter and a 40 s intro chapter, and 12 of the 20 offer a practice file (TUT20, MEASURED). YouTube's retention report singles out the first 30 seconds and asks that they match the title and thumbnail (YTRET, FETCHED).

**The voiced-section cap is a hard renderer limit.** `make.mjs` makes one TTS call per voiced section and refuses an episode or clip with more than 14 (`MAX_TTS_CALLS = 14`, target about 12). Silent sections (`"vo": ""`) cost no TTS. So a "step" is a visual chapter inside a voiced section, not a section of its own.

---

## 3. Section plan for the renderer

| Section id | `pass` | Holds | VO words | Elements |
|---|---|---|---|---|
| `open` | `intro` | Cold open: the task in one sentence, the finished deliverable on screen, and "By the end you'll be able to do this by hand, do it with AI step by step, and hand it to AI and understand exactly what it did." | 80-100 | `title_card` (task, 0-3 s), the finished deliverable (`spreadsheet`, `chat` or `checklist`), a "By the end you can" `checklist` with 3 items |
| `lvl1` | `manual` | Silent level card, 2 s | 0 | `title_card` "Level 1: By hand" / "Learn the skill itself", amber |
| `l1-a` ... `l1-e` | `manual` | 1 or 2 steps each. `l1-a` also introduces the practice file and the setup source card | 130-200 each | Step card (`title_card` at 0, until 1.2), the Level 1 `checklist`, a `spreadsheet` or `chat` showing that step's result, one `source_card` in `l1-a` only |
| `lvl2` | `ai` | Silent level card, 2 s | 0 | `title_card` "Level 2: With AI" / "You drive. AI helps at each step.", blue |
| `l2-a` ... `l2-d` | `ai` | One prompt card each. `l2-a` opens with the tutor rule. The no-AI step rides in the section next to the step it feeds | 100-140 each | Step card, `chat` (verbatim prompt and response), a "Do this with the answer" `checklist` |
| `lvl3` | `both` | Silent level card, 2 s | 0 | `title_card` "Level 3: AI does it" / "One handoff. Then read what it did.", green |
| `l3-a` | `both` | The handoff prompt and what came back | 110-140 | `chat` (prompt verbatim, response excerpt), then the AI's output (`spreadsheet` or `chat`) |
| `l3-b` | `both` | "What the AI did, step by step" | 220-300 | Map `checklist`: "AI action -> L1 Step n", plus `compare` (your number vs the AI's) |
| `recap` | `outro` | Recap, try it tomorrow, when to use which level, the why fact | 100-120 | "You can now" `checklist`, `source_card` (why this keeps you employable) |

At most 2 steps go in one voiced section, so only one switch in the middle of a section needs timing.

---

## 4. On-screen conventions

**Pass to level.** `manual` = Level 1 (amber). `ai` = Level 2 (blue). `both` = Level 3 (green). `intro` and `outro` are white. The renderer's top bar already draws "1 BY HAND / 2 WITH AI / 3 AI DOES IT" and lights the current level, so the level name is said once, on the level card, not in every section.

**Colors carry meaning.**
- Amber is the viewer's own work, blue is AI helping, and green is the AI's handed-off work confirmed against your steps.
- **Red marks only a real error in a result.** It is never used for emphasis or for "AI mistake" drama.
- White and muted are neutral.

**Disclosure.**
- `disclosure.label` is always "AI voice / AI-assisted".
- `disclosure.model_label` is "AI runs: <exact model id>, recorded <YYYY-MM-DD>".
- `synthetic_data` is always `true`: the company, the people and the numbers are made up.

**Element rules, by scene kind** (limits read from `jarvis-reels/src/ChannelEpisode.tsx`):

- **`title_card`** is an overlay: it covers everything else in the body. Use it for:
  - level cards (silent 2 s sections);
  - step cards (`at` 0, `until` 1.2, title "Step n of N", subtitle the step name in 2-5 words);
  - the cold-open title (`until` at most 3).

  Never hold one longer than 3 s while the VO is teaching.
- **`motion_text`** depends on size:
  - `huge` is also an overlay. Use it only for a clip's opening hook and at most once in the cold open.
  - `small` and `medium` sit in the flow and take a column. Use them for one rule or one quoted line ("Before - merged = after"; "Line 61, Priya: let's move it to Elm Street").
  - 8 words at most.
- **`spreadsheet`** is the workhorse.
  - Up to 6 columns in an episode and 4 in clips. Columns share the width equally, and cell text is clipped, not wrapped, so keep cells to about 12 characters.
  - At most 14 rows are ever drawn; the renderer prints "n more rows not shown". Use `visible_rows` 8 or fewer in clips.
  - Header = grid row 1 and the first data row = row 2, so cell addresses in the VO and in prompts must match the grid.
  - Put the formula in `formulas` and set `selected`: that is how a formula is "typed" on screen.
  - Highlights use the level color (amber in Level 1, blue in Level 2, green in Level 3), each with its own `at`, so the eye follows the narration. Red only for a real error.
- **`chat`**
  - Prompt and response are verbatim from `ai-run.md`. Trim only with "[...]". Never retype, tidy or fix AI text.
  - `model_label` is the model id from the run log. "[MODEL NAME]" appears only in drafts.
  - The prompt types at about 60 characters/s and the response reveals in 3.2 s or less. So show at most about 450 characters of prompt and 700 of response. For longer text, show the opening, then "[...]", then the part being discussed. The full text lives in `ai-run.md` and the video description.
  - `code: true` for formulas and code.
- **`checklist`** is the step list.
  - Level 1: items like "1 Name the question", flipped from `todo` to `pass` as each step completes. Each item has its own `at`, and the mark lands 0.6 s later.
  - Level 2: "Do this with the answer" items ending in "-> L1 Step n".
  - Level 3: map items, "Added up Revenue -> L1 Step 1".
  - At most 7 items visible, about 40 characters each.
  - `fail` only when a result really is wrong, and then the item says what differs, in plain words.
- **`compare`**
  - Two numbers side by side: before and after (rows 40 -> 34), or yours vs the AI's (control total).
  - Left is yours (amber). Right is the AI's (blue in Level 2, green in Level 3).
  - Add `gap` only when the two differ, with a plain label ("$120.00 apart").
- **`source_card`** is required for every statistic on screen, no exceptions.
  - `claim` is 90 characters or fewer, `source` is a short name, `date` is the publication or measurement date.
  - `tag` is MEASURED, FETCHED or FORECAST, and a forecast says it is one. **A SEARCH-ONLY claim never goes on screen.**
  - At most 2 per episode: the setup fact and the why fact.

**Layout.**
- Flow elements (everything except `title_card` and `huge` motion_text) sit side by side in the 16:9 frame, and a spreadsheet takes twice the width.
- **Show at most 2 flow elements at once.** Use `until` to retire one before the next arrives.
- Portrait clips stack them: still 2 at most, and a spreadsheet of 8 rows or fewer.
- For arrows in on-screen text, write "->".

**Timing.**
- `at` and `until` are seconds from the section's start.
- A section's real length is max(`duration_s`, spoken VO + 0.4 s).
- Place a mid-section switch where its first word lands, estimated at 2.6 words/s.
- After the first TTS pass, re-time against the cached audio durations that `make.mjs` records.

**Writing the VO.**
- Second person, plain words, 20 words or fewer per sentence. Say what to do and why.
- **Never read formula syntax aloud.** Say "SUMIFS: add up revenue where the region matches and the month matches", and let the formula bar show the rest.
- Say a cell address only when it is on screen.
- Captions are burned in from `vo`, so the text has to read cleanly.
- Words that never appear in the VO or a title: "gotcha", "caught the AI", "AI got it wrong", "job security", "AI-proof", "will AI take your job", "replace you". People search how-to, not fear: "will ai take my job" scores 0.0 against 82.9 for "how to use ai" on YouTube US (TRENDS, MEASURED).

---

## 5. Chapters, titles, thumbnails

**Chapters.**
- YouTube rules: the first chapter starts at 00:00, there are at least 3, and each lasts at least 10 s (YTCH, FETCHED).
- Name them "0:00 What you'll make", "L1 Step 1: Name the question", ..., "L2 Step 1: Ask what to check first", ..., "L3: Hand it over", "L3: What the AI did, step by step", "Recap".
- Chapter times come from the dry-run plan (each section's start plus its step-card `at`) and get refreshed after TTS.
- In the description, each map row cites the Level 1 chapter time, for example "AI step 6 = L1 Step 6 (3:12)", so a viewer can jump back.

**Titles.**
- Skill first, AI second, the job third when it fits.
  - Shape: "<Skill>: by hand, with AI, and letting AI do it".
  - Example: "Pivot tables and SUMIFS: by hand, with AI, and letting AI do it".
- Why this order:
  - For 25 of 30 work skills, none of the 10 "how to <skill>" YouTube suggestions contains an AI word.
  - For 18 of 30, "<skill> with ai" is itself a suggestion (AC, MEASURED).
  - "pivot table" is still about 3.5x "copilot excel" on YouTube US, though it is falling and "copilot excel" is rising (TRENDS, MEASURED).
- Name the AI tool in the description and on screen, not in the title.

**Thumbnails** show the finished deliverable. No scared faces, no red X, no "AI FAIL".

---

## 6. The standalone clip rule

- **Format:** 1080x1920, 30 to 45 s of narration (75 to 110 words), 1 to 3 inline voiced sections in `scenes.json` `clips`.
- **5-second rule.** Someone who has never seen the channel knows the task and the payoff within 5 seconds:
  - a `huge` motion_text with the task and the payoff in 3-6 words holds for about the first 3 s;
  - the first VO sentence states the task and what the viewer will be able to do;
  - no channel shorthand ("Level 2") unless the same sentence says what it means.
- **Each clip teaches one concrete thing,** in one of three shapes:
  - A. "The N steps to do X by hand" (or the one formula, or the one rule).
  - B. "The one prompt for X, and what to do with the answer."
  - C. "What the AI actually did when I handed it X", mapped to steps.
- **It ends on the finished thing** (the table, the reply, the list). Never a cliffhanger, never "watch the full video to see what went wrong".
- **Phone sizing:** at most 2 flow elements, spreadsheets of 4 or fewer columns and 8 or fewer rows, checklists of 5 or fewer items, short text. The renderer enlarges elements about 1.28x in portrait.
- **Volume:** 2 clips per episode to start. YouTube enforces the monetization policy per channel. TechCrunch reports YouTube's Matt Halprin as saying channels with "too much" of the flagged content types will not be able to monetize (TC26, FETCHED; TechCrunch's sentence, not a direct quote). A clip is a real one-step lesson, not filler.

---

## 7. Honesty rules (every episode)

1. **Synthetic and disclosed.** Every company, person and number is made up. They are generated by a seeded script (`episodes/tNN/data/make_data.py`) and disclosed on screen (`synthetic_data: true`) and in the description. Use reserved fiction values where they exist: phone numbers 555-0100 to 555-0199, emails at example.com or example.org. Public cases may be cited with sources, but they are never shown as data.
2. **Every number on screen is MEASURED or sourced.** It is either computed by code into the episode's answer key (`manual-key.md`) or a statistic on a `source_card` with its tag.
3. **AI output comes from real runs, verbatim.** It carries the model id, timestamp and duration (`ai-run.md`). Do not stage, seed or cherry-pick runs, and no data is planted to make the AI fail.
4. **The Level 3 map is built from what the AI actually did**: its own step list and its output files, compared to the answer key with code. If it matches, say so. If it differs, say what differs and which Level 1 step shows it.
5. **No claim that any job will vanish, and no claim that any job or skill is safe.**
6. **No fake human expert.** No invented host name, face or credentials, and no "as an accountant, I...". The episodes teach procedures on made-up data. They give no financial, legal or medical advice. YouTube's July 2026 rule covers "AI-generated personas" delivering "information on sensitive topics" (YPP, FETCHED; TC26, FETCHED).

---

## 8. Originality guardrails (YouTube Partner Program)

- **What the policy allows and forbids.** It allows "Same intro and outro for your videos, but the bulk of your content is different", and a series in which each video has "a distinct storyline, focus, or concept". It disallows content that "looks like it's made with a template", "Image slideshows, templated storylines, or scrolling text with minimal or no narrative", and "AI-generated content made with generic or unoriginal templates giving the impression of mass production" (YPP, FETCHED).
  - So the three-level skeleton stays. Everything inside it changes every episode: the skill, the file, the real AI runs, and narration that explains the decisions ("I check this first because...").
- **Disclosure.** YouTube's disclosure label covers realistic altered content, meaning real people and real events (YTDISC, FETCHED). Our narrator is not a real person, and we disclose the AI voice on screen anyway.
- **Nothing here proves a monetization review would pass.** That stays untested until the channel applies.

---

## 9. Files per episode

```
episodes/tNN/
  data/make_data.py      seeded, deterministic; writes the practice file(s)
  data/<inputs>          the practice file(s) the viewer downloads
  manual-key.md          the Level 1 answer key, computed by code
  ai-run.md              every prompt and output, verbatim, with model id, timestamp, duration
  ai-output/             the files the Level 3 run produced, plus its transcript
  script.md              narration, section by section, following this file
  scenes.json            valid against contracts/scene.schema.json
  NOTES.md               renderer gaps and open questions
```
Validate with `node render/make.mjs tNN --dry-run` and `--clip N --dry-run` for each clip, after `py -3 -I os/forge/bench/preflight.py --json` says GO or DEGRADED. No full render without Kenneth.

**Known renderer gaps** (to log in `NOTES.md`, not to work around silently):
- There is no chart scene kind.
- There is no document or quote panel for long source text (transcripts, policies); use `motion_text` for one quoted line.
- There is no screen recording; the spreadsheet is drawn, not captured.

---

## 10. Skeleton `scenes.json`

Validated against `contracts/scene.schema.json` with Python `jsonschema` (Draft 2020-12) on 2026-11-06: valid, 9 sections, 6 voiced. A real episode adds `l1-b` ... `l1-e` and `l2-b` ... `l2-d` for 11 to 13 voiced sections. Bracketed text is placeholder. It has not been run through `make.mjs`, because node was not run in this step.

```json
{
  "schema_version": 1,
  "id": "t00",
  "title": "[Skill] by hand, with AI, and letting AI do it",
  "synthetic_data": true,
  "disclosure": { "label": "AI voice / AI-assisted", "model_label": "AI runs: [MODEL NAME], recorded [YYYY-MM-DD]" },
  "sections": [
    {
      "id": "open", "pass": "intro", "duration_s": 34,
      "vo": "[80-100 words: the task in one sentence, the finished deliverable on screen, and: by the end you'll be able to do this by hand, do it with AI step by step, and hand it to AI and understand exactly what it did.]",
      "elements": [
        { "kind": "title_card", "title": "[Task, 3-6 words]", "subtitle": "By hand. With AI. AI does it.", "color": "white", "at": 0, "until": 3 },
        { "kind": "spreadsheet", "columns": ["Region", "2026-01", "2026-02", "2026-03", "Total"], "rows": [["[the finished deliverable]", "", "", "", ""]], "caption": "[What you'll have at the end]", "at": 3 },
        { "kind": "checklist", "title": "By the end you can", "items": [
          { "text": "Do it by hand", "state": "todo", "at": 0 },
          { "text": "Do it with AI, step by step", "state": "todo", "at": 0.8 },
          { "text": "Hand it to AI and read what it did", "state": "todo", "at": 1.6 }
        ], "at": 14 }
      ]
    },
    {
      "id": "lvl1", "pass": "manual", "duration_s": 2, "vo": "",
      "elements": [ { "kind": "title_card", "title": "Level 1: By hand", "subtitle": "Learn the skill itself", "color": "amber" } ]
    },
    {
      "id": "l1-a", "pass": "manual", "duration_s": 60,
      "vo": "[Intro to the practice file + Step 1 + Step 2, about 150 words. Never read formula syntax aloud.]",
      "elements": [
        { "kind": "title_card", "title": "Step 1 of 9", "subtitle": "[Step name, 2-5 words]", "color": "amber", "at": 0, "until": 1.2 },
        { "kind": "checklist", "title": "Level 1", "items": [
          { "text": "1 [step]", "state": "pass", "at": 20 },
          { "text": "2 [step]", "state": "todo" }
        ], "at": 1.2 },
        { "kind": "spreadsheet", "columns": ["Date", "Region", "Product", "Units", "Price", "Revenue"], "rows": [["2026-01-03", "North", "[item]", 4, "25.00", "100.00"]], "selected": "F2", "visible_rows": 8, "at": 1.2 },
        { "kind": "source_card", "claim": "[How AI is changing this skill, one line]", "source": "[Short source name]", "date": "[YYYY-MM-DD]", "tag": "MEASURED", "at": 8, "until": 16 }
      ]
    },
    {
      "id": "lvl2", "pass": "ai", "duration_s": 2, "vo": "",
      "elements": [ { "kind": "title_card", "title": "Level 2: With AI", "subtitle": "You drive. AI helps at each step.", "color": "blue" } ]
    },
    {
      "id": "l2-a", "pass": "ai", "duration_s": 45,
      "vo": "[Prompt card: which Level 1 step this helps, why you ask for a hint or a check and not the answer, what came back, what you do with it. About 110 words.]",
      "elements": [
        { "kind": "title_card", "title": "Step 1 of 5", "subtitle": "Ask what to check first", "color": "blue", "at": 0, "until": 1.2 },
        { "kind": "chat", "model_label": "[MODEL NAME]", "prompt": "[Exact prompt, verbatim from ai-run.md]", "response": "[Real response, verbatim; trim only with [...]]", "at": 1.2 },
        { "kind": "checklist", "title": "Do this with the answer", "items": [
          { "text": "[Action 1] -> L1 Step 2", "state": "todo", "at": 0 },
          { "text": "[Action 2]", "state": "todo", "at": 0.8 }
        ], "at": 18 }
      ]
    },
    {
      "id": "lvl3", "pass": "both", "duration_s": 2, "vo": "",
      "elements": [ { "kind": "title_card", "title": "Level 3: AI does it", "subtitle": "One handoff. Then read what it did.", "color": "green" } ]
    },
    {
      "id": "l3-a", "pass": "both", "duration_s": 50,
      "vo": "[The one delegation prompt, why it asks the AI to list its steps, and what came back. About 120 words.]",
      "elements": [
        { "kind": "chat", "model_label": "[MODEL NAME]", "prompt": "[Delegation prompt, verbatim; long prompts trimmed with [...]]", "response": "[Real reply excerpt]", "at": 0 },
        { "kind": "spreadsheet", "columns": ["Region", "2026-01", "2026-02", "2026-03", "Total"], "rows": [["[AI output]", "", "", "", ""]], "caption": "What the AI produced", "at": 20 }
      ]
    },
    {
      "id": "l3-b", "pass": "both", "duration_s": 95,
      "vo": "[What the AI did, step by step: each action, the Level 1 step it matches, and what you look at to confirm it. About 250 words.]",
      "elements": [
        { "kind": "checklist", "title": "What the AI did", "items": [
          { "text": "Added up Revenue -> L1 Step 1", "state": "pass", "at": 2 },
          { "text": "Kept the refunds -> L1 Step 2", "state": "pass", "at": 12 },
          { "text": "Control total -> L1 Step 3", "state": "pass", "at": 22 }
        ], "at": 0 },
        { "kind": "compare", "left": { "label": "Your control total", "value": "[n]", "color": "amber" }, "right": { "label": "AI's control total", "value": "[n]", "color": "green" }, "at": 22, "until": 40 }
      ]
    },
    {
      "id": "recap", "pass": "outro", "duration_s": 42,
      "vo": "[Three lines, one per level. Try it tomorrow with the practice file. When to use which level. The why-this-matters fact. About 110 words.]",
      "elements": [
        { "kind": "checklist", "title": "You can now", "items": [
          { "text": "[L1 in 6 words]", "state": "pass", "at": 0 },
          { "text": "[L2 in 6 words]", "state": "pass", "at": 4 },
          { "text": "[L3 in 6 words]", "state": "pass", "at": 8 }
        ], "at": 0 },
        { "kind": "source_card", "claim": "[Why this keeps you employable: the sourced fact]", "source": "[Short source name]", "date": "[YYYY-MM-DD]", "tag": "FETCHED", "at": 16 }
      ]
    }
  ],
  "clips": [
    {
      "n": 1, "title": "[Task]: the [N] steps by hand",
      "sections": [
        {
          "id": "c1-hook", "pass": "manual", "duration_s": 38,
          "vo": "[75-110 words. First sentence names the task and the payoff for someone who has never seen the channel.]",
          "elements": [
            { "kind": "motion_text", "text": "[Task + payoff, 3-6 words]", "size": "huge", "color": "amber", "at": 0, "until": 3 },
            { "kind": "checklist", "title": "[Task] by hand", "items": [ { "text": "1 [step]", "state": "pass", "at": 4 } ], "at": 3 }
          ]
        }
      ]
    }
  ]
}
```

---

## Sources

| Key | Source | Status |
|---|---|---|
| GUO | Guo, Kim, Rubin, "How Video Production Affects Student Engagement", ACM L@S 2014 https://www.cs.rochester.edu/hci/pubs/pdfs/edX-MOOC-video-production-and-engagement_LAS-2014.pdf | FETCHED |
| BAST | Bastani et al., summarized by Knowledge at Wharton https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education | FETCHED (the PNAS version is SEARCH-ONLY) |
| ANTSK | Anthropic, "How AI assistance impacts the formation of coding skills" (2026-01-29) https://www.anthropic.com/research/AI-assistance-coding-skills | FETCHED |
| LEE | Lee et al., CHI 2025, Microsoft Research https://www.microsoft.com/en-us/research/?p=1135061 | FETCHED |
| WTI | Microsoft Work Trend Index 2026 https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization | FETCHED |
| TUT20 | 20 high-performing tutorials, watch-page metadata (`research/restart/data/learning-and-format/watch1.txt`) | MEASURED 2026-11-06 |
| TRENDS | Google Trends explore endpoints, US, 5 years weekly (`research/restart/data/learning-and-format/trends_sum.txt`, `trends_sum2.txt`) | MEASURED 2026-11-06 |
| AC | YouTube autocomplete, suggestqueries.google.com ds=yt (`research/restart/data/learning-and-format/strict.txt`) | MEASURED 2026-11-06 |
| YTCH | YouTube Help, video chapters https://support.google.com/youtube/answer/9884579 | FETCHED |
| YTRET | YouTube Help, audience retention https://support.google.com/youtube/answer/9314415 | FETCHED |
| YPP | YouTube channel monetization policies https://support.google.com/youtube/answer/1311392 | FETCHED (excerpts) |
| YTDISC | YouTube Help, disclosing altered or synthetic content https://support.google.com/youtube/answer/14328491 | FETCHED |
| TC26 | TechCrunch, 2026-07-20 https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/ | FETCHED |
