# Free image-generation routes — tested 2026-08-22

> Requirement: **FLUX.1-schnell or equivalent, Apache-2.0 / commercially safe,
> zero cost.** Everything below was actually called, not read about.

## Result: no free route is available today

Every free path this account can reach routes back to the same HuggingFace
account, and **both of its lanes are spent**:

| Lane | Mechanism | State |
|---|---|---|
| HF Inference Providers (nscale, fal-ai…) | monthly included credits | **depleted** — HTTP 402 |
| HF Spaces **ZeroGPU** | per-account priority quota | **exhausted** — "No GPU was available after 60s" |

The ZeroGPU exhaustion is **per account, not per space.** Confirmed by testing
12 separate spaces including three that had worked earlier in the session
(`black-forest-labs/FLUX.1-schnell`, `multimodalart/FLUX.1-merged`,
`hysts-mcp/FLUX.1-schnell`, `cbensimon/FLUX-1-schnell-mcp`). All return the same
error with a Subscribe-to-Pro link. **Duplicating or hunting spaces cannot fix
this** — that was the obvious move and it does not work.

## What was tested and rejected

| Route | Verdict |
|---|---|
| **Pollinations** | Serves only `sana`. NVIDIA SANA's licence is not clean for commercial product art. Rejected on licence, not availability. |
| **Together AI** | Has `FLUX.1-schnell-Free`. **401 — needs an API key.** |
| **DeepInfra** | Model list confirms `black-forest-labs/FLUX-1-schnell`. Needs an API key. |
| **HF Spaces, 94 candidates surveyed** | 16 RUNNING on non-ZeroGPU hardware — all `cpu-basic`, i.e. thin proxies onto the HF Inference API, so they hit the same depleted credits. The rest are ZeroGPU, PAUSED, or RUNTIME_ERROR. |
| **`multimodalart/FLUX.1-merged`** | Generated one image successfully before quota ran out. **Wrong aesthetic anyway** — dev+schnell merge renders bright lavender, soft edges, no faceting, and fills the frame rather than holding black. Would break the set's consistency. |
| **Higgsfield** (connected) | Balance **1.64 credits, free plan**. Not enough for one image. |
| **Local generation** | Intel integrated graphics, 2 GB VRAM, 15.4 GB RAM. FLUX at 1216×1824 is not viable here. |

## What to do

1. **Wait.** ZeroGPU quota resets on a rolling window (hours). HF Inference
   credits reset monthly. Both restore the exact proven recipe at zero cost.
   This is the no-action answer and it works.
2. **Cloudflare Workers AI** — the durable free fix. Free tier is 10,000
   neurons/day, carries `@cf/black-forest-labs/flux-1-schnell`, and is a
   *different account*, so it ends the single-provider dependency that has now
   stalled this three times. Needs an account ID + API token; the account is
   free to create. **This is the recommendation.**
3. Do **not** switch model to keep moving. Three runs were spent recovering the
   PS1 low-poly spine; `FLUX.1-merged` would lose it again for the sake of
   finishing today.
