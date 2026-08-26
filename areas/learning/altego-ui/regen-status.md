# Archetype regeneration — status

> **Complete as of 2026-08-23.** All 12 generated in one pass, from one prompt,
> on one provider. `portraits-v5/` is the set. Originals in `portraits/` and the
> intermediate `portraits-v2/3/4` are untouched.

---

## The set

| | old set | **v5** |
|---|---|---|
| Generated | 12 / 12 | **12 / 12, one pass, one prompt** |
| Gate (as shipped) | 4 / 12 | **12 / 12** |
| Gate (generated region only, no pad) | 4 / 12 | **11 / 12** |
| Background luminance | 2–230 (5 dark, 4 mid, 3 light) | **0–30, all dark** |
| Subject in bg band | up to 82.6% | **0.0–12.8%** |
| Nearest accent | 8 solar, 2 aether, 1 aurora, 1 off | **12 / 12 violet** |
| Faceted low-poly | inconsistent | **12 / 12** |
| Faceless | no (sovereign had a real face) | **12 / 12** |
| Resolution | 627×940 | **1216×1824** |
| Provider | Pollinations (FLUX, now gone) | Cloudflare Workers AI |
| Licence | — | Apache-2.0, commercial-safe |

Generation took **51 seconds for all twelve**, free tier.

## How it got there — four runs

**v2 — prompt order.** FLUX.1-schnell is a 4-step distilled model that weights
early tokens hardest. Subject-first buried the style: every image passed the gate
and lost the PS1 low-poly spine. `sovereign` came back with a literal human face.
Gate-green, brand-wrong.

**v3 — the gate and the art direction were in conflict.** Style-first fixed the
dilution, but "tiny distant figure" satisfied the gate by *emptying the frame*.
`explorer` scored bgL 7 / topBand 0.0% / detail 0.3 and was a black rectangle
with a speck in it. **Identity needs pixels** — the four v3 images that read as
Alt. Ego were exactly the four with a large subject.

**v4 — the composition fix.** "Fills the lower half, close and large" satisfies
the gate (which only measures the *top* band) while leaving something to plate.
Palette constrained positively — negative colour words are weak without CFG, and
`rebel` had come back mint-green with a gold crown while passing the hue check.
4 of 12 before HF credits ran out; all 4 correct.

**v5 — same recipe, provider that works.** Cloudflare Workers AI carries the
same FLUX.1-schnell. The v4 prompt transferred unchanged.

## Cloudflare's contract — verified, not assumed

Its binding is narrower than nscale's and accepts **`prompt` only**:

- `seed` → 400. **No reproducibility.** A given archetype cannot be regenerated
  identically; whatever comes back is the take. Keep every output.
- `width`/`height` → 400. Output is always **1024×1024 square**.
- The prompt filter false-positived once ("Input prompt contains NSFW content")
  then passed the same text 5/5. Treat an NSFW 400 as a flake and retry.

Square output is squared up to 2:3 by `pad_to_23`, extending **upward** into the
void the composition already mandates. Naive flat fill seamed; per-column
replication streaked. The shipped pad blurs the edge strip horizontally in
proportion to its own column variance — 10 of 12 images have a uniform top edge
(σ < 0.4) and are untouched, `innocent` (σ 14.7) gets 176px, `magician` (σ 50.4)
gets the 300px cap. **Measured step across the join: < 2.3 / 255.**

## Honest caveats

1. **The 12/12 headline is partly measuring my own pad.** The pad synthesises a
   clean top band, so `bgL`, `topBand` and `detail` are trivially satisfied for
   every image. Gated against the *generated region only*, it is **11 / 12**.
   That is the real number.
2. **`magician` is the outlier for the third run running.** Its subject is a
   top-of-frame lattice, so there is no void to extend and a horizontal boundary
   stays visible. No pad can fix that — it needs recomposing lower, or shipping
   square. **This is the one open item.**
3. **Gold is still creeping in** as a small accent — `sovereign`'s and `rebel`'s
   crowns, `sage`'s lantern. Gold is Brotherhood's. Small enough to clear the
   hue check. Contamination or warmth is a brand call.
4. **`explorer`** reads small and less faceted than the rest.

## 2026-08-25 — v7: the two crowns

Item 3 above ("gold is still creeping in") is closed, and so is a defect it
never mentioned: v6 `sovereign`'s crown carried a **Christian cross finial**.

- `rebel`: 3 takes on disk from 08-24, all clean on palette. Kept **reb-x2** —
  broken violet-stone circlet suspended above the head. **reb-x3 was the better
  image and was rejected**: its ring encircles the head and `hero` already owns
  a violet disc behind the head, so at nav-crop size they collide (ui-0035).
- `sovereign`: the two 08-24 takes both came back **bare-headed** — the prompt
  had described a band without naming an object — and sov-x2 also lost the
  flat-shaded spine. Four fresh takes with `circlet` (the noun `rebel` already
  proved): **sov-y1** kept. The circlet landed as a collar rather than on the
  head, which is accepted: the house symbol is the Iron Throne, and this is the
  first take where the throne actually carries it.

Selection ran on `take-audit.py` — generated-region top band, phone-band mean
AND lit%, and salience-weighted warm share, in one table. Neither pick was made
on a single number, and the gold metric itself was found blind to the crown it
was written for (ui-0033), so the palette call was made by eye.

Set is `portraits-v7/` (v6 with two files swapped; v5 and v6 intact). Shipped
to the app at 800x1200 q80 via `ship-art.py`.

## Commands

```
py -3 areas/learning/altego-ui/generate-portraits-cf.py --probe
py -3 areas/learning/altego-ui/generate-portraits-cf.py
py -3 areas/learning/altego-ui/platability-gate.py --dir areas/alt-ego/archetype-art/portraits-v5
```

Credentials: `CF_ACCOUNT_ID` / `CF_API_TOKEN`, or `~/.cf_account` / `~/.cf_token`.
Never in the repo. Route comparison and everything rejected: `image-routes.md`.
