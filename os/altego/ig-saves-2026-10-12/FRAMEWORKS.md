# Two product frameworks from the saves: assessed, neither adopted

PRISM, 2026-10-12. Source: `inbox/routed/2026-10-12-ig-saves-prism.md` item 4. The rule was to assess both and adopt neither off one reel. The verdicts are below. Neither changes the product today.

---

## 1. King, Warrior, Magician, Lover (@billyloveofficial)

**What it is.** Robert Moore and Douglas Gillette, *King, Warrior, Magician, Lover* (1990). It's a Jungian model of four mature masculine archetypes. Each has a two-pole shadow (the King's are the Tyrant and the Weakling). It's popular in the men's self-development lane. It has no psychometric validation. Treat it as a cultural frame, not a measurement.

**What Alt. Ego already has.** The engine's 12 archetypes on the deploy branch (`ARCHETYPES` in `alt-ego-app.html`, `beta/friends-2026-10-05` @ `4bc7c12`) are: sovereign, sage, warrior, creator, magician, lover, explorer, rebel, caregiver, hero, innocent, jester. All four of Moore and Gillette's are already in the set (King = Sovereign). The engine also has a shadow layer (8 shadow items, margin 0.5, 10-04).

**Verdict: don't change the model. Use it as a content angle.**
- *Product:* nothing to add. KWML is a strict subset of the existing 12, and the engine is gender-neutral by design. Rebuilding Brotherhood's identity model around an explicitly masculine 4-type frame would shrink the addressable user base and throw away the benchmarked scorer (top-1 51.1% at 100k, `os/altego/benchmark/`).
- *Content:* it's useful. "King, Warrior, Magician, Lover: which one runs you?" is an identity hook in vocabulary the men's lane already knows, and Alt. Ego can answer it honestly, since those four are real outcomes of the intake. It fits the "Which one are you" series (see `SERIES-PICK.md`) as a Brotherhood-flavored episode, and the answer lives in the app.
- *Copy rule if used:* say "four of the twelve archetypes Alt. Ego reads". Never imply the app scores KWML or that KWML is science.

## 2. The Harvard AI-tutor study (@chatgptips)

**What the study actually is.** Kestin, Miller, Klales, Milbourne and Ponti, "AI tutoring outperforms in-class active learning", *Scientific Reports* (2025), DOI 10.1038/s41598-025-97652-6. It was an RCT in one Harvard physics course (Physical Sciences 2, fall 2023, 194 students, crossover across two weeks on surface tension and fluid flow). A GPT-4 tutor with instructor-written, research-based prompts walked students through each problem in sequence. Reported learning gains were about double, with a median 49 minutes of time on task vs 75 in class, plus higher self-reported engagement. The authors' own limits: one course, two weeks, no long-term retention measure. Sources: [Harvard Gazette](https://news.harvard.edu/gazette/story/2024/09/professor-tailored-ai-tutor-to-physics-course-engagement-doubled/), [Harvard SERL](https://serl.fas.harvard.edu/publication/ai-tutoring-outperforms-class-active-learning-rct-introducing-novel-research-based), [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/).

Effect size, per the paper: "in the range of 0.73 to 1.3 standard deviations."

**The caption gets it wrong.** "Withheld answers" is the reel's framing, not the paper's. The authors fed the tutor *full step-by-step solutions* so it would be accurate, and designed it to "guide students sequentially through each part of each problem." They list "determining when the AI tutor should openly provide answers versus guiding students to reflect on their own responses" as an **open question**. They didn't test withholding. The finding is about a *structured, expert-scripted* tutor vs an already-good active-learning class.

**What the mentor does today.** `MENTOR_SYSTEM` in `server/routes/llm.js:31` voices the mentor as the user's future self, keeps replies to 2-5 sentences, and says "Ask one sharp question when it moves them more than an answer would." So it's already partly Socratic, with answers as the default. It's **inert in the beta**: no key, scripted fallback.

**Verdict: don't adopt "withhold answers". Carry one principle forward.**
- *Weak transfer:* physics problems have a correct answer the tutor can scaffold toward. Higher-Self questions ("what should I do this week", "why do I keep quitting") don't. Withholding there reads as evasive, not pedagogical.
- *What the study supports transferring:* **structure.** An expert-scripted sequence per lesson beat a good live class. For Higher-Self, that argues for the authored course modules (`data/native-courses.json`) driving the mentor's sequence, not an open-ended chat.
- *PRISM's hypothesis, not the study's finding:* **scaffold, don't solve, on plans.** When the user asks for a plan, the mentor asks for their first step before offering its own, then sharpens it. It's plausible, but the paper itself calls answer-vs-guide an open question, so it's a test, not a rule.
- *When:* only after the mentor runs on a model (key + spend cap + ultron's `/api/llm` auth fix, per the 10-04 gate). Then A/B it against the current prompt on a signed-in metric, e.g. plan commitments kept at 7 days. Until then, a prompt change ships to nobody.

## What needs Kenneth

Nothing to decide. Both are parked as above. If he wants the KWML episode, it rides on the series decision in `SERIES-PICK.md`.
