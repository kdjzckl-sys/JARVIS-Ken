# Fusion recipe — the personal "Alt Ego" avatar

**What it is:** the Astra reveal outputs three archetypes — **primary + secondary + shadow** (`astra-reveal-loop.md` §4). This recipe fuses them into ONE faceless figure: the user's personal Alt Ego, and the hero image on their Identity Card (`astra-reveal-loop.md` §3, element 2). This is the shareable at the center of the growth loop.

**Aesthetic:** inherits the locked spine — **Hybrid PS1 low-poly form + premium cinematic grade** (`goals/altego-archetype-art.md`).

---

## The fusion rule (which archetype controls which layer)

| Layer | Driven by | Why |
|---|---|---|
| **Silhouette / body / emblem** | **PRIMARY** | Who you fundamentally are — the dominant form. Use the primary's §4a emblem as the base figure. |
| **Palette / aura / light** | **SECONDARY** | How the primary is *modulated* — the color and mood, not the shape. |
| **Fractures / cracks / shadow-motif** | **SHADOW** | What's breaking through under pressure — rendered as the shadow archetype's motif erupting through the primary figure (cracks of its palette + its emblem fragment). |

The shadow is never the whole figure — it's the **flaw in the render**, which is exactly the credibility beat (`astra-reveal-loop.md` §3.4: a card that only flatters reads as a horoscope). You *see* the shadow fracturing the ideal.

---

## v1 — single prompt-fusion (free-stack, agent-drivable now)

One generation. Template:

```
[PRIMARY emblem as the base faceless figure], rendered in [SECONDARY palette] light and aura,
with [SHADOW motif + palette] cracking through the figure like fault-lines.
+ the locked SPINE (low-poly PS1 form, premium cinematic dark grade, volumetric fog,
faceless, tarot-card composition, 9:16).
seed = hash(primary+secondary+shadow)  # deterministic → same result reproduces the same avatar
```

Deterministic seed per triad means the same reveal result always renders the same avatar — the user's Alt Ego is *stable and ownable* (matters for an identity brand + reshares).

## v2 — 3-portrait composite (later, higher fidelity)

Composite the three canonical `portraits/*.jpg` in a layered template (primary full-opacity base, secondary as a color-grade/overlay, shadow masked into fracture zones). Higher control, needs the Pagani card template + a compositor step; deferred until v1 share-rate validates the format.

---

## Worked example — Sovereign × Sage × Rebel

- **Primary Sovereign** → crowned silhouette on an obsidian throne (the body).
- **Secondary Sage** → cold teal-blue light and a faint lantern-eye glow (the aura/palette).
- **Shadow Rebel** → a *shattered crown* and red-black fault-lines cracking through the throne and figure (the flaw breaking through).

Reads as: *a self-governing sovereign, lit by clear sight, fracturing along the lines of the rule-breaker they suppress.* Rendered → `fusion/example-sovereign-sage-rebel.jpg`.

---

## Guardrails
- Faceless always (no real or synthetic face) — `astra-reveal-loop.md` §10.1.
- Commercial-safe render only if published (FLUX-schnell/Cloudflare) — `marketing-stack.md`.
- Never invent an archetype for the fusion — the triad comes from the engine's locked §4a output only.
