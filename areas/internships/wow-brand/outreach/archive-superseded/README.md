# Superseded invite drafts

Ten packets archived 2026-08-04. None of these are lost leads — every business here
is live in `leads.csv` under a different `outreach_slug`, with its own complete,
gate-passing invite. These are the older draft of the same invite to the same owner.

| archived here | live packet |
|---|---|
| `automotive-diamond-finish-detailing` | `automotive-diamond-finish-detailing-inc` |
| `automotive-exclusive-auto-detailing-and-coating` | `automotive-exclusive-auto-detailing-and-ceramic-coating` |
| `automotive-great-bear-auto-repair-and-auto-body` | `automotive-great-bear-auto-repair` |
| `automotive-lit-long-island-tire-and-accessories` | `automotive-lit-long-island-tire` |
| `automotive-the-car-guys-motorgroup` | `automotive-the-car-guys-motorgroup-llc` |
| `automotive-xclusive-autoworks-and-paint-protection` | `automotive-xclusive-autoworks-inc` |
| `services-a-good-plumber-inc` | `services-a-good-plumber` |
| `services-bella-cleaning` | `services-bella-cleaning-inc` |
| `services-harris-water-main-and-sewer` | `services-harris-water-main-and-sewer-contractors` |
| `services-mcas-roofing-and-contracting-inc` | `services-mcas-roofing-and-contracting` |

## Why they exist

Downstream damage from the merge truncation fixed on 2026-08-04 (see the
carry-forward block in `bin/loops/wow-merge.py`). The merge carries a lead's slug
forward by matching PHONE against the prior `leads.csv`. When a run deleted the
prior queue, a business re-sourced later had no prior row to match, so the merge
slugged it fresh from a business name the agent had written slightly differently
("LIT Long Island Tire" vs "LIT Long Island Tire and Accessories") and cruise drafted
a second invite against the new slug.

With carry-forward in place the phone match now survives between runs, so a business
keeps its original slug and this cannot recur.

Kept rather than deleted because four of them are marginally longer than the live
version and nothing that cost agent time should disappear silently. Nothing reads
this directory: the gate and the merge both look for `outreach/<slug>.md` one level
up, and `bin/wow-neon.js` loads by slug from `leads.csv`.
