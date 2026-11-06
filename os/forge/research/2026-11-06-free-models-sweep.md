# Free models sweep, 2026-11-06 (ANVIL)

Kenneth: "fix nvidia api error find more free models we can intergate in JARVIS".
Method: today's scout (`node bin/modellab/scout.mjs`, report `runtime/modellab/scout/2026-11-06.md`), plus live probes of
listed-but-never-probed ids (one fixed prompt, "Reply with the single word OK.", no repo data), plus a web sweep of free tiers.
Every web number below is a SECONDARY source (third-party blogs disagree with each other), so verify each against the vendor's
console before relying on it. Probe results are measured on this box at ~16:30-16:45 ET.

## 1. The NVIDIA 410: fixed (JARVIS's edit, since jarvis-ui is the kernel's)
Cause: `/api/trainer/rep` (Maverick /reps) had no `NVIDIA_MAVERICK_MODEL`, so it fell back to `meta/llama-3.3-70b-instruct`,
which NVIDIA retired (410). JARVIS added `NVIDIA_MAVERICK_MODEL=google/diffusiongemma-26b-a4b-it` (the live id the other four
NVIDIA cockpit routes already use) and loads it with the cockpit rebuild it had running. The dead code defaults in interview/prep,
markets/ask, trainer/rep and lambo/script get repointed after that build (brief: `os/forge/routed/2026-11-06-jarvis-nvidia-maverick-410.md`).

## 2. Alive today, free, on keys already on the box (probed)
| model | provider | latency | note |
|---|---|---|---|
| ministral-14b-latest | mistral | 307 ms | 100% deterministic bench (n=3, 08-30) |
| **mistralai/mistral-large-4-1t-a52b** | nvidia | 867 ms | new to us; 1T MoE; unbenched |
| gemini-2.5-flash | gemini | 870 ms | |
| google/diffusiongemma-26b-a4b-it | nvidia | 921 ms | runs the cockpit's NVIDIA routes |
| **gemini-3.5-flash-lite** | gemini | 1,048 ms | new to us; unbenched |
| **nvidia/nemotron-3-ultra-550b-a55b** | nvidia | 1,139 ms | new to us; unbenched |
| mistral-large-4 | mistral | 2,140 ms | `mistral-large-latest` is no longer listed; this replaces it. Returns structured content (the probe printed `[object Object]`): check `lib/call.mjs`'s text extraction for it |
| nvidia/nemotron-3.5-lightning-30b-a3b | nvidia | 2,737 ms | 100% deterministic bench (n=3, 08-30) |
| **gemini-3.5-flash** | gemini | 3,075 ms | thinking model: empty at a 16-token cap, fine with room |
| google/gemma-4-31b-it | nvidia 20.9 s / gemini 24.3 s | slow | on gemini it prints its reasoning instead of an answer |
| deepseek-ai/deepseek-v4.1-flash | nvidia | 55.8 s | alive but too slow for anything interactive |

Bench next (deterministic, no Claude tokens):
`node bin/modellab/bench.mjs --models "nvidia:mistralai/mistral-large-4-1t-a52b,nvidia:nvidia/nemotron-3-ultra-550b-a55b,gemini:gemini-3.5-flash-lite,gemini:gemini-3.5-flash,nvidia:google/diffusiongemma-26b-a4b-it"`
(held today: the box ran 85-95% commit and the disk hit 0 MB).

### Finance arithmetic (added 2026-11-06 on JARVIS's flag; bench `runtime/modellab/bench/2026-11-06T22-22-06`)
JARVIS reported that the S&T Interview Desk's model (`google/diffusiongemma-26b-a4b-it`) got a convexity add-back wrong by 10x in a live
lesson ($5,000 vs 0.5 x 100 x 0.01^2 x $10M = $50,000) while DV01 was right. The battery had no finance task, and `contains`
grading can't see a 10x slip, so: a new `number` grader (last number in the output; $, commas, unicode minus and k/m handled;
sign graded; 0.5% default tolerance; `bin/modellab/lib/grade.mjs`) and five finance tasks (DV01, convexity adjustment, total
price change with sign, put-call parity, expected value). Tests: `node bin/tests/test-modellab-finance.mjs` 8/8, grader mutants
7/7 caught, and every battery answer is recomputed from its formula in the test.

Each model ran each task twice (n=2: a small sample; read it as a screen, not a ranking).
| score | median | model |
|---|---|---|
| 10/10 | 1.9 s | gemini:gemini-3.5-flash |
| 10/10 | 2.2 s | gemini:gemini-2.5-flash |
| 10/10 | 3.2 s (tails 18-38 s) | nvidia:nvidia/nemotron-3-ultra-550b-a55b |
| 10/10 | 3.8 s | nvidia:nvidia/nemotron-3.5-lightning-30b-a3b |
| 10/10 | 4.6 s | nvidia:mistralai/mistral-large-4-1t-a52b |
| 7/10 | 0.7 s | **nvidia:google/diffusiongemma-26b-a4b-it (the Interview Desk, Kenny /markets and lambo scripts today)**: put-call parity wrong both runs (2.42, 2.44 vs 4.56), DV01 wrong once |
| 6/10 | 0.7 s | gemini:gemini-3.5-flash-lite: convexity total (-645,000) and expected value (170, 160) wrong |
| 0/10 | 0.4 s | mistral:ministral-14b-latest: every task wrong. It tops the scout's latency table, which shows why latency alone mustn't pick a model |

**Moving the Desk's model is a routing call (Kenneth, via /council), not ANVIL's or JARVIS's.** The smallest change is the same
provider: `nvidia/nemotron-3.5-lightning-30b-a3b` (10/10 here, 100% on the 08-30 deterministic bench, 3.8 s), so no new egress.
The Gemini 10/10s are faster, but Gemini's free tier trains on input, which matters if a Desk session carries anything about Kenneth.

## 3. Broken today (a listing is not an entitlement)
- **Listed, but 404:** nvidia `moonshotai/kimi-k2.6`, `nvidia/nemotron-3-super-120b-a12b`, `nvidia/llama-3.1-nemotron-ultra-253b-v1`.
- **Hung twice (45 s, then 60 s): barred by modellab's hard gate:** nvidia `openai/gpt-oss-20b`, `z-ai/glm-5.3-flash`.
- **Cerebras: 402 Payment Required on both ids** (`gpt-oss-120b`, `qwen-3.8-27b`). The web agrees: in July 2026 Cerebras replaced
  its standing free tier with a one-time $5 trial credit that needs a payment method, expiring 30 days after activation. It is no
  longer a free lane.
- **Quota:** gemini `gemini-3.1-pro-preview` 429 on this key (no free quota for it).

## 4. The free pool (revolver) has rotted since August (staged, carries no traffic, so nothing is down)
- `bin/revolver/chambers.json`: the nvidia chamber's two models (`meta/llama-3.1-8b-instruct`,
  `nvidia/llama-3.3-nemotron-super-49b-v1`) and mistral's `mistral-large-latest` are no longer listed, and the cerebras chamber
  (marked live) returns 402.
- The ratified `routing/policy.json` records the 08-17 measured winners: `rev-classify` = nvidia 8B (delisted), `rev-extract` and
  `rev-code` = cerebras gpt-oss-120b (402), and `rev-draft` = mistral-large-latest (delisted). **3 of 4 are dead or paywalled.**
  Before the pool is ever ratified, the Routing Council has to re-measure (`bin/revolver/rank.mjs` stages, then Kenneth ratifies).
  ANVIL doesn't edit chambers.json by hand (that is rank's stage-then-ratify path) or policy.json (kernel). The rev-extract result
  matters most: on 08-17, gpt-oss-120b was the only chamber that didn't fabricate a missing field.

## 5. More free capacity to integrate, ranked by capacity for the effort
All of it is **Class B only**. None of these can carry the 13 Class A loops (CLAUDE.md §8). Adding one to the third-party FLEET
lane would need a decision like `decisions/2026-08-23-class-a-third-party-egress.md`.
| # | Provider | What it takes | Free capacity (secondary) | Training on input |
|---|---|---|---|---|
| 1 | **Google AI Studio chamber** | no new account: modellab already uses `GOOGLE_API_KEY` against the same API (alive today). The chamber expects `GOOGLE_AI_STUDIO_KEY`, so stage the mapping via rank | limits shown only inside AI Studio | yes on the free tier |
| 2 | **Groq** | **rotate the compromised key** (`bin/rotate-groq-key.ps1`, Kenneth); the chamber is already written | about 30 RPM, 1,000 RPD on the big models (gpt-oss-120b, qwen3.8-27b), up to 14,400 RPD on llama-3.1-8b-instant; per org, not per key | no, per docs |
| 3 | **Cloudflare Workers AI** | an API token + account id (the account already exists: it serves FLUX) | 10,000 neurons/day; some big models (Kimi K2.6, GLM-5.2) need Workers Paid | no, per docs |
| 4 | **OpenRouter `:free`** | a key; body-level `provider.data_collection: deny` (already in the chamber) | 20 RPM, 50 RPD; **1,000 RPD after a one-time $10 credit purchase** (the models stay free); cap is per account | depends on the downstream provider |
| 5 | GitHub Models | a fine-grained PAT (`models:read`) | 15 RPM, 150 RPD (low tier) per one source; **another lists it as retired**. Verify before any effort | no, per docs |
| - | Cerebras | a card on file for a $5 one-time credit | trial only | no, per docs |
| - | Local Ollama | already installed, no model pulled | the only free route that could ever take Class A | local |

Local Ollama stays closed on this box for now: there's no GPU, CPU inference caps the usable size near 8B, and today ran 85-95%
commit with the disk full.

**For "as much token usage as possible":** the cheapest large gains are #2 (Groq, minutes: rotate one key) and #4 (OpenRouter:
$10 once moves 50 to 1,000 requests a day). #1 is free and needs only a staged config change. Each new chamber goes through
rank → Routing Council → Kenneth ratifies, and ultron gates the pool before it carries traffic (`routing/REVOLVER.md`).

## Kenneth's steps
1. Run `bin\rotate-groq-key.ps1` (Groq unblock).
2. If wanted: an OpenRouter key and the $10 credit; a Cloudflare API token.
3. Once: `powershell -NoProfile -ExecutionPolicy Bypass -File bin\modellab\install-scout-cron.ps1`, so the scout catches the next
   410 before Maverick does.
4. Free disk on C: (0 MB at ~15:50, about 5 GB at ~16:30). Without space, the pagefile can't grow and seats die.

Sources (secondary): [Cerebras free tier history (usagepricing.com)](https://www.usagepricing.com/blueprint/activity/cerebras-2026-07-21-free-tier-credit-trial),
[costbench Cerebras free plan](https://www.costbench.com/software/llm-api-providers/cerebras-inference/free-plan/), [cerebras.ai/pricing](https://cerebras.ai/pricing),
[OpenRouter: free LLM APIs compared](https://openrouter.ai/blog/tutorials/free-llm-apis-compared/), [requesty: free LLM APIs](https://www.requesty.ai/blog/free-llm-apis),
[klymentiev: free LLM API](https://klymentiev.com/blog/free-llm-api), [dev.to: free tiers October 2026](https://dev.to/tariqnasser/free-llm-api-tiers-in-october-2026-whats-left-and-how-i-chain-them-227l),
[benchlm Groq free tier](https://benchlm.ai/md/free-tier/groq.md), [Groq community: free tier limits](https://community.groq.com/t/is-there-a-free-tier-and-what-are-its-limits/790),
[eesel: Groq pricing](https://eesel.ai/blog/groq-pricing). Primary to check: console.groq.com/docs/rate-limits, openrouter.ai/docs, developers.cloudflare.com/workers-ai/platform/pricing.
