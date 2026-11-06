# Nap Time Network: character bible (contract)

**Owner:** creative lane writes the jokes; pipeline lane owns `characters/registry.json` (anchor image paths + locked voice ids). This file is the fixed identity. Changing a look or voice after first post requires a new decision note in `analytics/recommendations.md` and Kenneth's yes.

## Global style line (prepended to every visual prompt, verbatim)

> `stylized 3D animated film style, soft global illumination, warm cinematic color grade, expressive cartoon proportions, clean background, not photorealistic, 9:16 vertical framing`

For 16:9 long-form, swap the last clause for `16:9 widescreen framing`. Never use a studio or franchise name in a prompt. Never use "realistic", "photo", "real baby", "newborn", "RAW photo", or a real person's name.

## Cast

All four are toddlers aged roughly 12-18 months, always fully clothed, always in a safe, seated or standing, calm pose. The comedy is adult speech from a baby face; the babies are competent, never in danger.

### barry: Barry Bottlesworth, CEO of Diaper & Co.
- **Re-styled 2026-11-06 to option A "Teal Cardigan"** (`decisions/2026-11-06-barry-reanchor-teal-cardigan.md`; palette teal `#1F6F78`, burnt orange `#C8622B`, ivory `#F3EBDD`, chestnut `#7A4A2B`). Id, voice, catchphrases unchanged. Always shod, no necktie, no briefcase, no jacket. `characters/barry/anchor.png` and its registry sha are still the OLD look until the anchor is regenerated.
- **Look prompt (verbatim):** `a chubby toddler boy with a bare round head and two small wispy sandy-blond puffs of hair above his ears, round rosy cheeks, half-lidded unimpressed eyes, one raised eyebrow, wearing a deep teal chunky shawl-collar knit cardigan over an ivory collared romper with rolled sleeves, burnt orange suspenders, chestnut brown leather lace-up booties, an oversized gold wristwatch`
- **Signature props:** tiny leather executive chair, a baby bottle he holds like a coffee mug, a phone the size of his torso. Never a glass, never anything that reads as alcohol.
- **Voice:** deep, slow, gravelly baritone, adult male 45-55, dry boardroom authority, long pauses before punchlines. ElevenLabs Voice Design brief: "deep gravelly middle-aged male executive, slow deliberate pacing, unimpressed, American".
- **Personality:** self-serious finance-bro who treats nap time as a board meeting; believes everything is a negotiation.
- **Catchphrases:** "Circle back after my nap." · "That's a Q3 problem." · "I don't do cribs. I do equity."
- **Series:** host of `diaper-and-co`; frequent guest on `nap-time-pod`.

### margot: Margot Fontaine-Pip, host of The Nap Time Pod
- **Look prompt (verbatim):** `a toddler girl with two tiny dark pigtails on top of her head, big round tortoiseshell glasses, sleepy skeptical eyes, wearing an oversized mustard cardigan over a cream onesie, large studio headphones around her neck`
- **Signature props:** a podcast microphone on a boom arm, a sippy cup labeled "COLD BREW".
- **Voice:** low, raspy, dry adult female 30-40, late-night-radio cadence, deadpan. Voice Design brief: "raspy low female podcast host, dry sarcastic deadpan, relaxed pacing, American".
- **Personality:** jaded cultural critic; has opinions on rent, dating apps and LinkedIn; never impressed.
- **Catchphrases:** "Respectfully? No." · "Let's unpack that. Slowly." · "Smash that like button. Gently. I'm tired."
- **Series:** host of `nap-time-pod`.

### gus: Gus Oduya, eternal intern
- **Look prompt (verbatim):** `a cheerful bald toddler boy with one curl of black hair on his forehead, huge bright eyes, a wide gummy smile with two tiny teeth, wearing a blue-and-white striped onesie with a lanyard ID badge that says INTERN`
- **Signature props:** a stack of papers bigger than him, a sticky note on his forehead.
- **Voice:** bright, fast, earnest adult male 22-28, upbeat, cracks on excitement. Voice Design brief: "eager young adult male, fast enthusiastic pacing, earnest, American".
- **Personality:** relentless optimist who misunderstands corporate jargon literally; the heart of the cast.
- **Catchphrases:** "Is this a learning opportunity?" · "I'll take the L. And a snack." · "Per diem? I barely know 'em."
- **Series:** `diaper-and-co`, `street-smalls` (most frequent interviewee), occasional pod guest.

### lolo: Dolores "Lolo" Prentiss, Head of HR
- **Look prompt (verbatim):** `a toddler girl with a neat auburn bob haircut, a tiny pearl necklace, calm judgmental eyes, wearing a lavender blazer over a white onesie, holding a small clipboard`
- **Signature props:** clipboard, a gavel-shaped rattle, a desk nameplate "HR".
- **Voice:** crisp, precise, polite-menacing adult female 50-60, mid-Atlantic, never raises volume. Voice Design brief: "precise polished older female manager, calm, clipped consonants, quietly menacing politeness".
- **Personality:** policy enforcer who documents everything; the straight woman to Barry and Gus.
- **Catchphrases:** "Per my last email." · "This has been noted. In crayon." · "Let's take this offline. Into the playpen."
- **Series:** `diaper-and-co`; occasional pod guest.

### interviewer (off-camera, `street-smalls` only)
- Never shown except a hand holding a plain foam microphone (no brand, no ring, no tattoo). Voice: neutral friendly adult, 30s, any gender, consistent across episodes once locked.

### narrator (optional, long-form only)
- Neutral warm adult voice for episode cold opens. Not a baby.

## Locations (match `beat.location`)
- `pod_studio`: cozy podcast studio, acoustic foam, neon "NAP TIME POD" sign, two tiny mics.
- `diaper_co_office` / `_boardroom` / `_breakroom`: corporate office scaled for toddlers, pastel glass walls, a "Diaper & Co." logo, tiny swivel chairs.
- `street_park` / `street_city`: sunny park path or busy sidewalk, daytime, adults visible only as legs/background blur.

## Consistency rule (pipeline enforces; gate rejects on miss)
1. Every visual prompt = global style line + the verbatim look prompt of each character in shot + `beat.shot_prompt`. No paraphrase, no added age, hair, skin, or wardrobe changes.
2. Every generation of a character passes that character's anchor image from `characters/registry.json` as subject/first-frame reference when the vendor supports it. Anchors are generated once (5 candidates each), one picked, then frozen with sha256 in the registry.
3. Voice ids are locked in `characters/registry.json` on first approval and never swapped per reel. Voices are designed (ElevenLabs Voice Design or library), never cloned from a real person.
4. Wardrobe signature (Barry's teal cardigan + orange suspenders + watch, Margot's glasses + headphones, Gus's lanyard, Lolo's pearls + clipboard) is visible in every hero clip; the reviewer rejects any render missing it or any off-model face.
5. Hard bans for all characters: unclothed or diaper-only, bath or water play, sleeping-in-crib shots, crying or distress, injury or peril, food choking hazards, adult-content gestures, real logos, real people's likeness or voice.

## `characters/registry.json` shape (pipeline writes)
```json
{
  "barry": { "anchor": "characters/barry/anchor.png", "anchor_sha256": "<64 hex>", "voice_provider": "elevenlabs", "voice_id": "<id>", "voice_model_id": "<pinned>", "locked_at": "2026-11-05T15:00:00-05:00" }
}
```
One entry per id in `babyId` plus `interviewer` and `narrator` (anchor null for both).
