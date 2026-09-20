# letterlab

The evidence and trajectory layer under a single high-stakes letter. **Class C — deterministic, no model, no keys, no network.**

```
python bin/letterlab/letterlab.py ledger       # what each claim rests on + the gate
python bin/letterlab/letterlab.py trajectory   # how the prose moved across versions
```

`ledger` exits non-zero while any claim is blocking, so it works as a pre-send gate.

## Why this exists and not a scorer

The slop layer (`bin/slop/`) already measures whether the prose reads like a machine wrote it. It says nothing about whether the sentences are **true**, and this letter's entire risk model is one sentence: *a claim a curator disproves in an afternoon contaminates their read of everything else.* Polished prose makes that worse, not better — a confident unbacked line is more dangerous than a clumsy one.

So letterlab measures the other axis: **what can the recipient verify, and with what effort.**

## Tiers

Tier is about *verifiability*, not truth. A true claim with no paper behind it is still `unbacked`.

| Tier | Gate | Meaning |
|---|---|---|
| `record` | pass | public institutional record the recipient can pull themselves |
| `press` | pass | named publication with a date, verifiable in an archive |
| `transcribed` | warn | a document retyped or photographed by the claimant — not verifiable as presented |
| `self` | warn | the claimant's own assertion about his own life or objects |
| `unbacked` | **block** | self-assertion about an **institution**, which the recipient can check cheaply and we cannot |
| `contradicted` | **block** | evidence in hand contradicts the sentence as written |
| `blank` | **block** | the letter has a hole where a fact goes |

The `unbacked` / `self` split is the one that does the work. "I bought my first crystal in 1968" is his to assert. "Harvard held it for a century" is not — Harvard has a catalog, and the recipient has a registrar.

## What it found on 2026-09-20

Three exhibits arrived inside `Alice_Walton_Invitation_with_Images.docx`. They moved five claims and killed one sentence:

- **`contradicted`** — the specimen photograph shows a cream-to-amber, iron-stained, internally fractured cluster. The letter said **"It is water-clear."** Four drafts of polish, 0.0 on the slop layer, and the second paragraph was wrong about the object the whole letter is offering.
- **`press`** — *People Weekly*, 15 June 1987 backs the cathedral gift that had been **cut in v4 for having no evidence**. The evidence existed; nobody had looked in the docx.
- **`transcribed`** — the Post note is real but is a retyped quote on a grey slide, and it does not say Harry Winston Gallery, does not say Hope Diamond, and does not say three. It says *acquired*, which is a purchase.

## What it is not

**A predictor.** Zero letters sent, zero replies received. `trajectory` reports version-over-version movement and nothing else — it cannot tell you what works on a museum, and it says so in its own footer. Same honest limit as the S&T outreach lane: with no outcomes, a layer learns from the corpus or it learns nothing.
