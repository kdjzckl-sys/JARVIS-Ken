# FOMC Engine: pitch (Pitch Council, 2026-11-04)

Venture id `fomc-engine`. Stage `building`, owner career (OUTCRY). **Advisory only**: another OS owns it; the stage is OUTCRY's call. Part of Kenneth's all-ideas run: **judged as a pre-revenue idea.** Outside users: not measured (registry).

**Problem.** People who trade rates want a read on what the Fed will do at the next meeting, and how far to trust that read (registry; /fed command description).

**Who has it.** Rates traders, macro investors and students of the Fed. Who would pay: UNKNOWN.

**What they do today.** UNKNOWN. The clerk checks CME FedWatch (free), Kalshi/Polymarket Fed markets, and sell-side Fed previews.

**The product.** A Fed reaction-function model: 36 years of decisions, ordered-logit odds per meeting, scored walk-forward against stated baselines (registry). Deployed on Vercel (project fomc-dashboard); a GitHub Action refreshes the snapshot on weekdays. It feeds Kenny's Fed odds inside JARVIS (registry; forge MEMORY 2026-10-02).

**Why now.** UNKNOWN

**How it makes money.** UNKNOWN. No price on record. Career owns it "because it is the S&T artifact" (os/auctus/rates/README.md).

**Why him.** Math Finance major, S&T target (CLAUDE.md §1). He built and runs it.

**Known against a paid product.** In the Auctus wrapper (Rate Exposure), a free curve proxy beat the engine on move direction, 91.7% to 65.3% (registry, rate-exposure).

**The ask.** Should the FOMC Engine be a product other people pay for, beyond its role as a career artifact?

**Prototype.** The repo at C:/Users/lionelke/Downloads/fomc-engine and its deployed dashboard. Read only.
