---
title: Utilitarianism — Reader Ch. IV, lecture videos, and AI-ethics case studies
type: source
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-utilitarianism-chapter-and-ai-ethics-cases]
raw: raw/manual/2026-09-15-utilitarianism-chapter-and-ai-ethics-cases.md
source_id: 2026-09-15-utilitarianism-chapter-and-ai-ethics-cases
author: "(B) Business Ethics Reader, Ch. IV (course text, author not named in PDF) + 7 video transcripts"
published: 2026-09-15
url: ""
tags: [philosophy, ethics, utilitarianism, mill, bentham, ai-ethics, ai-governance, coursework]
status: mature
---

# Utilitarianism — Reader Ch. IV, lecture videos, and AI-ethics case studies

## Summary

Compiled study notes for Kenneth's Business Ethics course, stacking four source types: **Chapter IV of the course reader** (Bentham and Mill, read end-to-end from the PDF), **three lecture videos** that correct and deepen it, and **four AI-ethics videos** assigned as case studies. The synthesis argues that utilitarianism is the *de facto* operating ethic of the AI industry — every ML system maximizes a scalar objective over an aggregate, which is the Greatest Happiness Principle rendered as code — and that the canonical objections to utilitarianism reappear one-for-one as the canonical failures of AI systems. Full notes at `raw/manual/2026-09-15-utilitarianism-chapter-and-ai-ethics-cases.md`.

Structurally interesting for the wiki: this is the **first philosophy source in the vault that is a primary ethical system rather than a framework applied computationally** (contrast [[2026-08-11-artificial-leviathan-exploring-social-evolution-of-llm-agent]], which ran Hobbes through LLM agents). Here the movement runs the other way — a 19th-century ethical theory used as the analytic frame for contemporary AI governance.

## Key claims

### From the reader (Ch. IV)

- **Utilitarianism is a normative theory built on a descriptive one.** Bentham: *"nature places man under the governance of two masters, pain and pleasure."* From that psychological description the theory derives what we *ought* to do. **load-bearing** — this is the structural claim the whole chapter rests on, and it is also the theory's most attackable joint (an is–ought move).
- **The Greatest Happiness Principle (GHP) / Principle of Utility:** the ethical action is the one producing the greatest happiness for the most people while minimizing pain for the fewest possible. Operationalized as **hedonistic calculus** — sum pleasures, sum pains, compare the ratio.
- Bentham's significance is the **tight coupling of ethics to legislation and public policy** — the theoretical impetus behind the modern welfare state. **load-bearing** for the AI-governance link below.
- Mill splits pleasures into **higher (intellectual) and lower (physical)**, judged by the **competent-judges test**: only those who have experienced both can rank them, and they reliably prefer the higher. *"Better to be Socrates dissatisfied than a fool satisfied."*
- Mill constrains the GHP with the **Harm Principle** (*On Liberty*): individuals may do as they wish, including self-harm, **provided they are rational and understand what they are doing**; the state intervenes only to prevent harm to others, and to protect those incapable of governing themselves. **load-bearing** — this proviso is what the AI consent cases break.
- **Marx: utilitarianism (and Kantianism) is "shopkeeper ethics"** — it treats the world in terms of uses, **reduces people to objects of measurement**, and makes ethics a game of cost-benefit calculation.
- Four standing objections in the text: **(1) the possibility of hedonistic calculus** (commensurability + tractability), **(2) justice** (no principle of distribution), **(3) consequence prediction**, **(4) missed items** (animal ethics, motives/intentions, Marxian economics).

### Defects found in the course text — verified against the videos

- **The reader's definition of "act utilitarianism" (§4) is non-standard and effectively inverted** — it describes prohibiting categories of act, which is closer to rule utilitarianism. Crash Course and Dr. Gloria Frost both give the standard definition (evaluate each individual act on its own consequences). **load-bearing correction.**
- **The reader lists five components of Bentham's calculus in §2 and six in §6.** Bentham's felicific calculus has **seven**: intensity, duration, **certainty**, **propinquity**, fecundity, purity, extent (per the Then & Now video). The two dropped are exactly what the reader's own "consequence prediction" objection attacks.
- **The reader's Section 7 promises five issues and delivers four** — "Human Nature" appears in the section header and is never written; the chapter ends mid-list where Ch. V begins.

### The three-way dispute on rights (unresolved, and worth keeping)

- **Dr. Gloria Frost:** *"According to utilitarianism, the greatest happiness for everyone is more important than the rights of individuals, and any action can be morally justified if it leads to the greatest possible happiness."*
- **Then & Now:** *"as his two most famous works, Utilitarianism and On Liberty, are an attempt together to show that the first principle of utility is the protection of the rights of all."*
- **The reader:** treats liberty and women's rights as **"Add-on #3"** — a supplement to the GHP, not its first principle.

These are three incompatible readings of the same philosopher, tracking the live scholarly split over whether Mill is an **act utilitarian** (rules are always-overridable rules of thumb) or an **indirect/rule utilitarian** (rights are constitutive of utility). **Do not resolve this in the wiki — it is a genuine contradiction in the sources.**

### From the AI case studies

- **IBM** — five pillars of trustworthy AI (**fairness, explainability, robustness, transparency, privacy**); three principles (**augment not replace**; **data and insights belong to their creator**; **transparent and explainable across the lifecycle**). The binding business fact: **over 80% of AI proofs of concept stall in testing**, usually because people do not trust the model's results. AI ethics is *"not a technological challenge... it's a socio-technological challenge"* addressed through **people/culture, process/governance, tooling**.
- **UNESCO** — the **consumer-choice model of tech ethics has failed**: *"that power imbalance cannot be addressed by simply giving consumers more information or giving them individual rights of complaint."* Responsibility must move to designers and deploying organizations. Grounds itself explicitly in **human rights and human dignity**, not aggregate welfare. Tracks the progression **awareness-raising → strategy → implementation → regulation** (Latin American national strategies and hard law; EU draft AI acts; US Congress on monopoly power). **load-bearing:** on exclusion — *"the decisions generated in such a process would just not apply to a person who was not part of the data set. So in fact **you are deleted. You don't exist.**"* Also flags that **previously colonized countries are excluded from governance conversations**, and the risk that AI becomes an **arms race**.
- **Bernard Marr** — seven challenges: **bias** (in data *and* in algorithm — ImageNet's white-face skew, Amazon's male-biased recruiting tool, Google image search); **control problem / moral agency** (human-in-the-loop, defeated by speed — *"over 90% of all financial trades are now driven by algorithms"*, autonomous vehicles); **privacy and consent** (the AI-enabled Barbie children talk to; app-data aggregators); **power balance** (Amazon/Facebook/Google monopolies; China's state-backed strategy; Putin's *"whoever will win the race in AI will probably become the ruler of the world"*); **ownership/IP and responsibility** (deepfakes, fake-news bots — who owns AI-composed music, who is accountable); **environmental impact** (*"training an AI can create 17 times more carbon emission than the average American does in about a year"* — his claim, uncited in the video, traceable to Strubell et al. 2019); **human meaning and work** (he predicts AI will **augment** jobs and **add more than it automates**).
- **Stuart Russell (TED-Ed / WEF)** — the **objective-specification problem**. *"The algorithms require us to specify everything in the objective."* The ocean-acidification catalyst that consumes a quarter of atmospheric oxygen; the infinite-caveat regress (*"don't kill the fish... and the seaweed... and on and on"*); humans avoid this because **they know they don't know all the things we care about**. **load-bearing:** *"Control over the AI system comes from the machine's uncertainty about what the true objective is. And it's when you build machines that believe with certainty that they have the objective, that's when you get this sort of **psychopathic behavior**."* Also: technological unemployment (Aristotle → Keynes 1930 → a good-enough picking robot eliminating **3–4 million jobs at a stroke**); **enfeeblement** (E.M. Forster's *The Machine Stops*, WALL-E, the *"trillion person-years"* teaching chain); AGI timing (**median expert estimate ~2045**, not a single day, not all-or-nothing).

### The synthesis claim

**Every canonical objection to utilitarianism reappears as a canonical failure mode of AI systems**, because a trained model *is* an aggregate-maximizing objective function:

| Ch. IV objection | AI form |
|---|---|
| Justice — no principle of distribution | Aggregate accuracy rises while one group is systematically failed |
| Possibility of calculus — commensurability | No single metric ranks driver against pedestrian |
| Consequence prediction | Expert AGI estimates span "five to 500 years" |
| Motives ignored | The responsibility gap: nobody is accountable for a fake-news bot |
| Who counts in the aggregate | People outside the dataset are structurally unrepresentable |
| Marx — people as objects of measurement | Data aggregation turns a person into a priced profile |

**load-bearing:** Chapter IV's own structure — a bare GHP followed by four "add-ons" (higher/lower pleasures, act/rule, liberty, women's rights) — is *formally identical* to Russell's infinite-caveat regress. Each add-on patches an exploit somebody found in the objective function. And Russell's proposed fix — a system uncertain about the true objective, which therefore asks permission — is the one move a utilitarian cannot make, because the GHP's entire claim is that it knows what to maximize.

**Counterweight (do not let the page become one-sided):** Marr's environmental argument is one no rights-based theory can make. No individual's right is violated by a recommendation engine's carbon footprint; only an aggregative framework can say the total harm exceeds the total benefit and the energy would produce more good elsewhere. Utilitarianism also converts directly into policy in a way virtue ethics cannot — which is Bentham's actual legacy and why AI regulation is utilitarian in *structure* (risk tiers, impact assessments, cost-benefit thresholds) even where it is grounded in rights.

## Quotes worth preserving

> "Nature places man under the governance of two masters, pain and pleasure." — Bentham, quoted in reader §1

> "It is better to be a human being dissatisfied than a pig satisfied, better to be Socrates dissatisfied than a fool satisfied. And if the fool or the pig is of a different opinion, it is only because they only know their own side of the question." — Mill, quoted in reader §2 and Then & Now

> "Internal states of the agents, such as the agent's motive or intention, do not matter to assessing whether the agent's action was morally good or morally bad." — Dr. Gloria Frost, defining consequentialism

> "Control over the AI system comes from the machine's uncertainty about what the true objective is. And it's when you build machines that believe with certainty that they have the objective, that's when you get this sort of psychopathic behavior." — Stuart Russell, TED-Ed

> "So in fact you are deleted. You don't exist." — UNESCO panel, on those absent from the training data

> "Do we accept this and say these AIs are just trained on the real world, or do we change them?" — Bernard Marr, on bias

> "This is not a technological challenge... This is a socio-technological challenge." — IBM

## Methodology note

Six of the seven video transcripts came from YouTube's own caption tracks. **The Bernard Marr video's captions are corrupted** — YouTube has that video's language tagged as `vi` (Vietnamese), so its ASR ran a Vietnamese model over English audio and returned gibberish. Its transcript was regenerated locally with Whisper (`small.en`). Two further transcription artifacts were caught and corrected: the TED-Ed captions render **John McCarthy** as "John McAfee," and the Then & Now manual caption track covers only the first 30 seconds (the auto track is the complete one).

> Generalizable lesson, not specific to this source: **a caption track that returns confident nonsense is a language-tag defect, not a bad audio defect** — check the video's `language` field before assuming the speech was unintelligible. See [[2026-09-15-utilitarianism-chapter-and-ai-ethics-cases]] raw notes.

## Connections

- [[philosophy-domain]] — entity hub; first primary ethical-system source to land under it
- [[mill-utilitarianism]] — the primary text (1861–63), entity
- [[unesco]] — AI-governance body, entity
- [[utilitarianism]] — the concept page this source founds
- [[objective-specification-problem]] — the concept page this source founds (Russell)
- [[philosophy]] — concept; now has an actual school indexed under it
- [[ai-governance-legitimacy]] — UNESCO's "you are deleted" is a legitimacy failure of the exclusion type
- [[kenneth]] — Business Ethics coursework, Seton Hall, fall 2026
- [[jarvis]] — the sourcing/transcription defect documented above

## Open questions

1. **Is Mill an act or an indirect utilitarian?** Three sources, three answers (see above). Unresolved by design.
2. **Which reading does the course grade on?** The reader's "add-on" framing suggests the instructor treats liberty as supplementary. Worth confirming before an exam essay leans on the Then & Now reading.
3. **Does the assignment want the AI videos analyzed *through* utilitarianism, or as free-standing case studies?** The notes assume the former. Not confirmed.
