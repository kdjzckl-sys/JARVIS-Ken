---
description: Tempo — the real-estate cycle-compression GaaS. Measure a firm's sales cycle, find the removable days, and say honestly whether half is reachable. Class C, no model, no keys.
---

# /gaas [status | run <client> | demo | learn <client> | explain <intervention> | check]

Auctus's Growth-as-a-Service product for real estate. Constitution:
`os/auctus/gaas/README.md`. The offer: `os/auctus/gaas/OFFER.md`. Read the
README before changing any gate — every one of them exists because the engine
produced a false green without it.

**Everything here is deterministic, zero-token, no-LLM, no-key.** Kaplan-Meier
and a log-rank test over stage timestamps. Do not route any of it through a
model. Client exports are **Class A** — third-party PII in `clients/<id>/`.

Run from `os/auctus/gaas/`.

## status — where every engagement stands

```bash
python gaas.py list
python gaas.py status --client <id>
```

## run — the full chain on one client

```bash
python gaas.py run --client <id> --adapter csv --model re-listing
```

`ingest → analyze → learn → plan → report → seam_check`. The seam check runs
last and **raises**; a non-zero exit means the outputs above it are not
trustworthy, however good they look.

Adapters: `csv` (a client CRM export plus `clients/<id>/mapping.json`),
`lambo` (Auctus's own pipeline, the dogfood instance), `synthetic` (the demo).

Models: `re-listing`, `re-buyer`, `auctus-re`.

## demo — the mechanism demo for a call

```bash
python gaas.py run --client demo-brokerage --adapter synthetic --model re-listing
```

Generated data, stamped `synthetic.json`, and every report it produces carries a
SYNTHETIC banner. It is **not** a case study and may not be cited as one. This
is the honest proof asset while there is no client: *"No client list yet. So
here's the machine."*

## learn / explain — the learning layer

```bash
python learn.py --client <id> --model <id>
python learn.py --client <id> --model <id> --explain speed-to-lead
```

Tiers: `starved` (below the sample gate) · `learning` (gate cleared, not
distinguishable from noise) · `confounded` (the arm and a cohort variable are
the same column) · `measured` (≥40 obs and ≥5 exits per arm, p < 0.05, and
survives Benjamini-Hochberg across the run).

**Only `measured` may appear in a client-facing number.** `report.py` enforces
it in code. If the answer is "nothing is quotable yet," that is the correct
output at this volume, not a failure.

## check — the tests and the seam

```bash
python test_gaas.py
python seam_check.py --client <id> --model <id>
```

## What to refuse

- Quoting a percentage before an export has been analysed.
- Letting a synthetic artefact reach a prospect without its banner.
- Committing to days on market, appraisal turnaround, or title scheduling. Those
  stages are marked `external` and are excluded from the SLA by design.
- Putting the name "Tempo" in front of a prospect — trademark and domain are
  unverified, and `Keel` is already blocked for exactly that
  (`docs/outreach-sop.md` §6.1). The mechanism sells fine unnamed.
