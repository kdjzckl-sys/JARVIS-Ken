# Decision: the FOMC engine leaves JARVIS and becomes its own private repository

Date: 2026-09-18
**Status:** active
Scope: the FOMC reaction-function engine and the `/fed` dashboard only. Says nothing about `os/career/outreach`, `os/career/hsf`, or any other career system — they stay. Creates no new OS and retires none.

---

## The call

**The engine moves to `Downloads/fomc-engine`, a private GitHub repo (`kdjzckl-sys/fomc-engine`), and the `/fed` dashboard moves with it.** The cockpit loses `/fed`; the repo serves its own on :3050. JARVIS keeps the `fed` slash command, repointed, and `os/auctus/rates` keeps reading the backtest artifact — read-only, as it always has.

`os/career/os.json` no longer declares `fomc` as a system. It is recorded in a new `external` block instead, with the repo URL, the date, and a pointer to this decision. That keeps `registry.py check --strict` honest: the path is gone from disk, so a `systems` entry would be a GHOST finding, and silencing it by deleting the record entirely would lose the fact that career work left the building.

## Why

**It is the only system here that loses nothing by leaving.** Class C, no PII, no client data, no LLM in the path, zero dependencies, and a single public-data key. Everything else in `os/career` reads Kenneth's contacts, drafts, or application material. This reads FRED.

**It is the portfolio artifact, and it was unshowable.** The career north star is live recruiting conversations, and the argument a sophomore at a non-target can actually make on an S&T desk is *here is a reaction function, here is what it gets wrong, and here is the baseline it has to beat*. That argument requires handing someone the repo. It could not be handed to anyone while it sat inside a monorepo holding client pipelines, personal journals, and sixteen agent profiles.

**The coupling was already thin.** Two constants in `os/auctus/rates`, one `FOMC_DIR` in the cockpit's data layer, one slash command, one manifest entry. Nothing else in the repo imported it. A dependency that narrow is a dependency that wants to be a boundary.

## What we are accepting

**A cross-repo read that can silently go stale.** `os/auctus/rates` now resolves the engine at `../fomc-engine` (or `FOMC_ENGINE_ROOT`). If the sibling checkout is missing, `differential.py` raises `FileNotFoundError` with "this is a wiring bug, not an unscored engine" — the pre-existing fail-closed gate, which is exactly the protection this move needed and is the reason the repoint was safe. What it does *not* protect against is a checkout that exists but is months behind. That is a real, knowingly open gap.

**Two repos to keep green instead of one.** The engine's tests and the dashboard's typecheck no longer run under any JARVIS gate. Nothing schedules them. If they rot, nothing here will say so.

**The auto-commit Stop hook does not reach the new repo.** Work there has to be committed deliberately. That is mostly a feature — the hook's churn is what made the JARVIS history unusable as a portfolio narrative, which is why the new repo started from a clean initial commit rather than a filtered history — but it means uncommitted engine work is genuinely uncommitted.

**Stale evidence downstream, found during the move and not fixed here.** `os/auctus/rates` hardcodes `65.3%` / `91.7%` / `8.7% false alarms` into its prose across six files, from the pre-futures 2026-09-17 record. The live figures are 65.75% / 91.78% / 6.9%. The gate's *verdict* is unchanged — the curve still wins on the move subset — so this is stale evidence, not a wrong decision. It is named here so it is not rediscovered as a mystery.

## Kill condition

**Kill condition:** the split has cost more than it bought — either (a) the engine has not been shown to a single recruiting contact by the check date, which was the whole justification, or (b) `os/auctus/rates` has read a stale artifact into a client-facing deliverable, or (c) the engine's tests have been red for more than two weeks because nothing gates them. Any one of these and it folds back into `os/career/fomc` as a declared system.

**Kill check:** 2026-11-17
