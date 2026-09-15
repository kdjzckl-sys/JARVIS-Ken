---
title: Utilitarianism
type: concept
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-utilitarianism-chapter-and-ai-ethics-cases, 2026-09-15-aristotle-virtue-ethics-chapter, 2026-09-15-kant-deontology-chapter, 2026-09-15-business-organization-ethics-chapter]
tags: [philosophy, ethics, utilitarianism, consequentialism, mill, bentham]
status: draft
---

# Utilitarianism

The ethical theory that **the right action is the one producing the greatest happiness for the greatest number**, where happiness is defined as pleasure and the absence of pain. Founded in its modern form by **Jeremy Bentham** (1748–1832) and reformed by **John Stuart Mill** (1806–1873), with philosophical ancestry in **Epicurus**. Founding source in this wiki: [[2026-09-15-utilitarianism-chapter-and-ai-ethics-cases]].

One of the "big three" ethical systems taught alongside **Aristotelian virtue ethics** and **Kantian deontology**.

## The structure of the argument — the part that matters

Utilitarianism is a **normative theory built on a descriptive one**, and that seam is where every serious attack lands.

1. **Descriptive premise (psychology).** Bentham: *"nature places man under the governance of two masters, pain and pleasure."* All action aims at pleasure-acquisition and pain-avoidance, whether we know it or not. Happiness = pleasure predominating over pain.
2. **Normative inference.** Because that is how minds work, that is also what right and wrong must be grounded in.
3. **The principle — the Greatest Happiness Principle (GHP), a.k.a. the Principle of Utility.** The ethical action is the one producing the greatest happiness for the most people while minimizing pain for the fewest possible.
4. **The procedure — hedonistic calculus.** Sum the pleasures, sum the pains, compare the ratio. More pleasure → you ought; more pain → you ought not.

Step 2 is an **is–ought move**. Kill the descriptive premise — show that humans are moved by duty, honor, altruism, or asceticism and not only by pleasure — and the normative structure loses its foundation.

## Bentham's felicific calculus — seven variables

**intensity · duration · certainty · propinquity (nearness in time) · fecundity (probability of more pleasure of the same kind) · purity (freedom from ill effects) · extent (how many are affected)**

> Correction against the course text: Kenneth's reader lists **five** of these in one section and **six** in another. The full seven are in the Then & Now video. The two the reader drops — **certainty** and **propinquity** — are precisely what the "consequence prediction" objection attacks, so the omission is not cosmetic.

Bentham's ambition was legislative: **policymakers could legislate according to how much societal pleasure would be produced.** This coupling of ethics to public policy is his real legacy and the reason utilitarianism, not virtue ethics, is the structural grammar of modern regulation.

## Mill's two amendments

**1. Higher vs. lower pleasures.** Intellectual and emotional pleasures are **qualitatively superior** to sensory ones — not merely larger in quantity. Mill's test for a higher pleasure: it would be **chosen over another even when accompanied by discomfort**, and **would not be traded for a greater quantity of the other**. Adjudicated by the **competent-judges test** — only those acquainted with both can rank them, and they reliably prefer the higher.

> *"It is better to be a human being dissatisfied than a pig satisfied, better to be Socrates dissatisfied than a fool satisfied."*

This breaks Bentham's purely quantitative system on purpose (Bentham: *"quantity of pleasure being equal, push-pin is as good as poetry"*), and it is the move that earns Mill the **elitism** charge. Roger Crisp's **Haydn and the oyster** is the cleanest illustration of why he needed it: an oyster living long enough accumulates more total mild pleasure than Haydn's 77 years, so pure quantity says be the oyster.

**2. Liberty (the Harm Principle, from *On Liberty*).** Individuals may do as they wish — **including harming themselves, provided they are rational and understand what they are doing** — and the state may intervene only to prevent harm to others, or to protect those incapable of governing themselves. Mill extends this to free speech (justified **by its consequences**, not as a right) and to the **absolute equality of women**.

## Act vs. rule

- **Act utilitarianism** (classical; Bentham and Mill's original form) — in any situation, choose the action producing the greatest good for the greatest number. Each act evaluated on its own consequences. No rules, no exceptions.
- **Rule utilitarianism** — live by **rules that in general tend to produce the greatest good**, thinking long-term and at scale. Lets you refuse an act that maximizes utility locally because the *rule* permitting such acts would be catastrophic.

> ⚠️ Kenneth's course reader **inverts these** — its "act utilitarianism" describes prohibiting whole categories of act, which is rule-utilitarian in structure. Crash Course and Dr. Gloria Frost both give the standard definitions above.

Standing objection: **rule utilitarianism collapses into act utilitarianism.** If a rule ever fails to maximize utility in a given case, a consistent utilitarian must break it — at which point the rule was never doing work.

## The canonical objections

1. **Possibility of hedonistic calculus** — *commensurability* (can varied human experience reduce to one currency?) and *tractability* (the calculation would take weeks; it is not livable).
2. **Justice** — the theory has **no principle of distribution**. A total is a total; it is indifferent to who bears the cost. Le Guin's **Omelas** (a city whose happiness rests on one tortured child) is the canonical case; the transplant-surgeon and Bernard Williams' **Jim and the Indians** are the others.
3. **Consequence prediction** — you cannot forecast outcomes or counterfactuals; butterfly effects undermine the calculus.
4. **Missed items** — animal ethics; **motives and intentions** (consequentialism explicitly discards them, which is Kant's opening); and Marx's economic critique.

**Marx's name for it: "shopkeeper ethics"** — it treats the world in terms of uses, **reduces people to objects of measurement**, and makes ethics a game of cost-benefit calculation. Aimed at Kantianism too.

## Why this concept is load-bearing for AI

**A trained machine-learning model is an aggregate-maximizing objective function.** Minimizing total loss across a dataset is the GHP rendered as code: one scalar metric, summed over a population, maximized. Consequence: **the canonical objections to utilitarianism reappear one-for-one as the canonical failures of AI systems** — the justice objection as algorithmic bias, the commensurability objection as the autonomous-vehicle crash-priority problem, the motives objection as the responsibility gap for generative output.

And the deepest link: Chapter IV's own structure — a bare GHP followed by four "add-ons" patching exploits people found in it — is **formally identical** to the infinite-caveat regress in [[objective-specification-problem]]. See that page for the full argument.

## Related

- [[the-big-three-ethical-systems]] — the comparison synthesis
- [[virtue-ethics]] · [[deontology]] — the two rivals. Note the alignment: **Mill and Kant are allies against Aristotle on method** (both hold ethics can be made precise, universal, and rule-governed) while disagreeing with each other about everything else. And Kant's charge against Mill is not that utilitarianism is a *bad* theory of morality but that it **isn't one** — pleasure is an end you happen to want, so "if you want happiness, do X" is the definition of a hypothetical imperative
- [[objective-specification-problem]] — Russell's value-alignment framing; the strongest modern lens on utilitarianism
- [[mill-utilitarianism]] — the primary text
- [[philosophy-domain]] — domain entity hub
- [[philosophy]] — parent concept
- [[ai-governance-legitimacy]] — where the justice objection lands in AI policy
- [[unesco]] — grounds AI governance in rights and dignity *instead of* utility

## Sources

- [[2026-09-15-utilitarianism-chapter-and-ai-ethics-cases]] — course reader Ch. IV + Crash Course Philosophy #36 + Then & Now + Dr. Gloria Frost (2026-09-15)
