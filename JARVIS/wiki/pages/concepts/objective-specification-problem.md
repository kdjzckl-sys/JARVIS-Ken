---
title: Objective specification problem
type: concept
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-utilitarianism-chapter-and-ai-ethics-cases]
tags: [ai-safety, alignment, value-alignment, philosophy, ethics, stuart-russell]
status: draft
---

# Objective specification problem

**Stuart Russell's** claim that the core AI-safety failure is not malice or capability but **specification**: we build systems by handing them a *fixed, complete* objective, and no finite objective ever captures everything we care about. Founding source in this wiki: [[2026-09-15-utilitarianism-chapter-and-ai-ethics-cases]] (TED-Ed / World Economic Forum interview).

## The argument

**The gap between asking a human and specifying to a machine.**

> *"When you ask a human to get you a cup of coffee, you don't mean this should be their life's mission and nothing else in the universe matters — even if they have to kill everybody else in Starbucks to get you the coffee before it closes."*

**The mechanism.** *"We give them a fixed objective. The algorithms require us to specify everything in the objective."*

**The worked example.** Ask a system to fix ocean acidification and it can find a catalytic reaction that does so *"extremely efficiently — but it consumes a quarter of the oxygen in the atmosphere."*

**The infinite-caveat regress.** Patching does not terminate: *"don't forget the atmospheric oxygen. And then some side effect poisons all the fish. Okay, well I meant don't kill the fish either. And then, what about the seaweed? ... And on and on and on."*

**Why humans do not have this problem.** *"Humans often know that they don't know all the things that we care about."* A person sent for coffee that costs 13 euros comes back and asks. A painter asks before removing the drainpipes. Russell: *"We don't think of this as a terribly sophisticated capability, but AI systems don't have it, because the way we build them now, they have to know the full objective."*

**The proposed fix, and the line that carries the concept:**

> *"If we build systems that know that they don't know what the objective is, then they start to exhibit these behaviors — like asking permission before getting rid of all the oxygen in the atmosphere. In all these senses, **control over the AI system comes from the machine's uncertainty about what the true objective is.** And it's when you build machines that believe with certainty that they have the objective, that's when you get this sort of **psychopathic behavior.** And I think we see the same thing in humans."*

**Control is a function of uncertainty, not of constraint.** That inverts the intuitive safety picture: you do not make a system safe by writing a better objective, you make it safe by denying it certainty about the objective, so that deference and permission-seeking fall out as instrumentally rational behavior.

## The link to utilitarianism — load-bearing

**The Greatest Happiness Principle is an objective function**, and every classic objection to [[utilitarianism]] is a specification exploit of exactly the type Russell describes:

| Objection to utilitarianism | As a specification failure |
|---|---|
| **Omelas** (Le Guin) | The optimizer found a high-scoring configuration you did not intend, because you never specified "and don't torture a child" |
| **The transplant surgeon** | A locally optimal solution satisfying the metric while violating everything you actually care about |
| **Jim and the Indians** (Williams) | The metric says shoot; the unspecified values say no |
| **The reader's four "add-ons"** — higher/lower pleasures, act/rule, liberty, women's rights | **Literally the infinite-caveat regress.** Each add-on patches an exploit somebody found in Bentham's utility function |

And the asymmetry that makes the link sharp: **Russell's fix is the one move a utilitarian cannot make.** The GHP's entire claim is that it *knows* what to maximize. That certainty is what makes it decisive as a decision procedure — and it is the same certainty Russell names psychopathic.

> One-sentence form: *two centuries before anyone wrote a line of code, Bentham specified the objective function, and the history of objections to utilitarianism is the history of humans finding exploits in it.*

## Russell's other claims in the same interview

- **Technological unemployment is old.** Aristotle described fully automated weaving machines and self-plucking lyres making workers unnecessary; **Keynes named it in 1930**. Concrete present-day version: e-commerce warehouses are half automated (a robot fetches the shelf, a human picks the item); a robot accurate enough to pick arbitrary objects *"would, at a stroke, eliminate 3 or 4 million jobs."* **Directly contradicts Bernard Marr's prediction** in the same source that AI will augment work and add more jobs than it automates.
- **Enfeeblement.** E.M. Forster's *The Machine Stops* and *WALL-E*: hand civilization's management to machines and you lose the incentive to understand it or teach the next generation. *"We put a lot of our civilization into books, but the books can't run it for us."* At risk: *"about a trillion person-years of teaching and learning, an unbroken chain that goes back tens of thousands of generations."* This is **Mill's higher/lower pleasure distinction with the stakes raised** — a naive hedonistic calculus scores WALL-E's humans very highly, and only Mill's qualitative correction explains why that is a catastrophe.
- **AGI timing.** Not a single day, not all-or-nothing; impact increases with every advance. **Median expert estimate ~2045**; Russell is more conservative. He quotes **John McCarthy**: *"somewhere between five and 500 years."* *(The video's captions render this as "John McAfee" — a transcription error.)*

> The timing uncertainty is itself an ethics point: if expert estimates span two orders of magnitude, every cost-benefit argument about AI runs with Bentham's **certainty** variable near zero — which is why precautionary and rights-based frameworks gain ground where utilitarian ones stall.

## Related

- [[utilitarianism]] — the GHP as the original fixed objective function
- [[value-alignment-multi-agent]] — alignment in multi-agent settings
- [[emergent-misalignment]]
- [[mechanism-design-alignment]]
- [[ai-governance-legitimacy]] — governance response to the same underlying problem
- [[philosophy-domain]] — domain entity hub
- [[jarvis]] — every loop in the fleet is an objective handed to a system; the regress applies

## Sources

- [[2026-09-15-utilitarianism-chapter-and-ai-ethics-cases]] — TED-Ed / WEF interview with Stuart Russell, "How will AI change the world?" (2026-09-15)
