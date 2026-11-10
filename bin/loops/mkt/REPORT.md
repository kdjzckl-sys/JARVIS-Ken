# [MKT] market-evidence bridge - report

Written by `bin/loops/reflect-mkt.ps1` (Class C, no model) whenever the evidence fingerprint changes. Config and holds: `bin/loops/mkt/mkt-bridge.json`. Design: `bin/loops/mkt/README.md`.
Precedence [GT] > [MKT] > judge-taste. Budget: 4 [MKT] lessons per ledger. Fingerprint `284f7a175464bb33`.

## Held for Kenneth (11)

Gated market rules that conflict with a standing preference. They are NOT in any ledger. To rule on one, set that hold's `status` in mkt-bridge.json: `cleared` = the market rule is written on the next nightly pass; `upheld` = your preference wins and it stops being surfaced.

- **arl:A03v** - market says: For real-estate and mortgage buyers, put the founder on camera. (vertical_oncam=True wins: 1.04x vs 0.64x own-median reach (1.62x); n=158, 5 accounts, P(direction)=0.999; drop>100x P=0.999 n=158; auctus-reels-lab run 2026-10-19) Conflicts with: Auctus stays faceless: no talking head, Kenneth not on camera [JARVIS memory feedback_content_visual_defaults (Auctus unchanged 2026-10-08); os/auctus/content/2026-10-12-marketing-scripts.md].
- **arl:A22** - market says: Use a podcast clip as the format. (format=podcast_clip wins: 1.07x vs 1.0x own-median reach (1.07x); n=58, 6 accounts, P(direction)=0.905; drop>100x P=0.923 n=58; auctus-reels-lab run 2026-10-19) Conflicts with: Auctus stays faceless: no talking head, Kenneth not on camera [JARVIS memory feedback_content_visual_defaults (Auctus unchanged 2026-10-08)].
- **sc:first_frame_words=15+_words** - market says: In product-showcase reels, put 15 or more words on the first frame. (first_frame_words=15+ words wins: 11.36x vs 1.84x own-median reach (6.17x); n=9, 6 accounts, P(direction)=0.992; drop>100x P=0.989 n=7; showcase-lab run 2026-10-07) Conflicts with: ultra-concise copy ('less words = more impact'); avoid too much text [JARVIS memory feedback_content_visual_defaults].
- **sc:format=lifestyle_broll** - market says: Do not use lifestyle B-roll as the format. (format=lifestyle_broll loses: 0.94x vs 2.12x own-median reach (0.44x); n=13, 6 accounts, P(direction)=0.987; drop>100x P=0.999 n=11; showcase-lab run 2026-10-07) Conflicts with: faceless content built on B-roll, text animation and charts [JARVIS memory feedback_content_visual_defaults].
- **sc:grade=dark** - market says: In product-showcase reels, avoid a dark grade. (grade=dark loses: 1.04x vs 2.82x own-median reach (0.37x); n=12, 6 accounts, P(direction)=0.962; drop>100x P=0.918 n=11; showcase-lab run 2026-10-07) Conflicts with: dark background, premium and cinematic (Kenneth's default aesthetic) [JARVIS memory feedback_content_visual_defaults].
- **sc:text_style=tiktok_native** - market says: In product-showcase reels, use TikTok-native text styling. (text_style=tiktok_native wins: 3.93x vs 1.82x own-median reach (2.16x); n=26, 10 accounts, P(direction)=0.911; drop>100x P=0.862 n=23; showcase-lab run 2026-10-07) Conflicts with: premium look with strong typography; avoid generic styling [JARVIS memory feedback_content_visual_defaults].
- **srl:H05** - market says: Put a face on the cover (the first second) instead of a faceless cover. (face_in_first_second=False loses: 1.06x vs 2.66x own-median reach (0.4x); n=58, 18 accounts, P(direction)=0.982; drop>100x P=0.989 n=56; startup-reels-lab run 2026-10-07) Conflicts with: faceless content: no selfies, no talking-head video [JARVIS memory feedback_content_visual_defaults].
- **srl:H05c** - market says: On a person-led account, put a face on the cover. (person_face=True wins: 3.22x vs 1.06x own-median reach (3.04x); n=124, 20 accounts, P(direction)=0.985; drop>100x P=0.985 n=124; startup-reels-lab run 2026-10-07) Conflicts with: faceless content: no selfies, no talking-head video [JARVIS memory feedback_content_visual_defaults].
- **srl:H12** - market says: Put the founder on camera. (founder_on_camera=True wins: 3.09x vs 1.02x own-median reach (3.03x); n=113, 20 accounts, P(direction)=0.983; drop>100x P=0.991 n=113; startup-reels-lab run 2026-10-07) Conflicts with: faceless content: no selfies, no talking-head video [JARVIS memory feedback_content_visual_defaults].
- **srl:H16** - market says: On the founder's personal account, put the founder on camera. (personal_on_cam=True wins: 4.13x vs 0.75x own-median reach (5.51x); n=15, 3 accounts, P(direction)=0.961; drop>100x P=0.961 n=15; startup-reels-lab run 2026-10-07) Conflicts with: faceless content: no selfies, no talking-head video [JARVIS memory feedback_content_visual_defaults].
- **srl:S02** - market says: Put the founder on camera to raise the share rate. (founder_on_camera=True wins: 0.33% vs 0.13% share rate; n=58, 9 accounts, P(direction)=0.966; drop>100x P=0.966 n=58; startup-reels-lab run 2026-10-07) Conflicts with: faceless content: no selfies, no talking-head video [JARVIS memory feedback_content_visual_defaults].

## In the ledgers

### aston-content.md (4/4 [MKT] active)

- les-00030 `arl:S03` End on a comment-keyword CTA ('comment X and I'll send it') to earn saves; the keyword must be unique to the reel.
- les-00029 `arl:A08` Cut Auctus reels to 16-30 seconds.
- les-00028 `arl:A21` Do not use a talking-head format.
- les-00027 `arl:A11` Put an on-screen text overlay on the cover of every reel.
- queued (admitted, over budget, strongest first): arl:S04, arl:A12, arl:A18, arl:S02, arl:A08b

### ferrari-content.md (4/4 [MKT] active)

- les-00004 `srl:H18` Do not open on a contrarian hook ('stop being X', 'never say this') when the goal is reach.
- les-00003 `sc:hook=meme_text` In product-showcase reels, open on a meme-text hook (a caption-style joke over the first frame).
- les-00002 `srl:H01` Default to an identity hook ('you are X', 'how it feels to be X').
- les-00001 `srl:H04b` On a brand or product account (not a person-led one), cut reels to 15 seconds or less.
- queued (admitted, over budget, strongest first): sc:format=screen_demo, srl:H19, srl:H07

### midas-briefs.md (4/4 [MKT] active)

- les-00004 `srl:H10` Put an on-screen text overlay on every reel.
- les-00003 `sc:hook=meme_text` In product-showcase reels, open on a meme-text hook (a caption-style joke over the first frame).
- les-00002 `srl:H01` Default to an identity hook ('you are X', 'how it feels to be X').
- les-00001 `srl:H04b` On a brand or product account (not a person-led one), cut reels to 15 seconds or less.
- queued (admitted, over budget, strongest first): srl:H14, srl:H18, srl:H19

### pagani-briefs.md (4/4 [MKT] active)

- les-00004 `srl:H14` Use original sound, not a borrowed trending track.
- les-00003 `srl:H10` Put an on-screen text overlay on every reel.
- les-00002 `sc:median_shot_length=2.0-3.5s` In product-showcase reels, cut to a median shot length of 2.0 to 3.5 seconds.
- les-00001 `srl:H04b` On a brand or product account (not a person-led one), cut reels to 15 seconds or less.
- queued (admitted, over budget, strongest first): sc:product_first_appears=2-5s, sc:format=screen_demo, srl:H07

## Hypotheses, not constraints

Never written to a ledger. FRAGILE = does not survive dropping >100x posts. Anecdote = n<5.

- ANECDOTE **arl:A02b** - text_graphic_video=True wins: 0.64x vs 1.0x own-median reach (0.64x); n=2, 2 accounts, P(direction)=0.0; drop>100x P=0.0 n=2; auctus-reels-lab run 2026-10-19. Why not evidence: n=2 < 5.
- FRAGILE **sc:hook=visual_spectacle** - hook=visual_spectacle wins: 5.8x vs 1.93x own-median reach (3.01x); n=11, 7 accounts, P(direction)=0.903; drop>100x P=0.527 n=6; showcase-lab run 2026-10-07. Why not evidence: without >100x posts P(direction)=0.527, n=6.
- ANECDOTE **srl:S01** - hook_type=identity wins: 0.67% vs 0.17% share rate; n=3, 3 accounts, P(direction)=0.851; drop>100x P=0.834 n=3; startup-reels-lab run 2026-10-07. Why not evidence: n=3 < 5.
- ANECDOTE **srl:S03** - hook_type=secret wins: 1.68% vs 0.16% share rate; n=2, 2 accounts, P(direction)=1.0; drop>100x P=1.0 n=2; startup-reels-lab run 2026-10-07. Why not evidence: n=2 < 5.
- ANECDOTE **srl:S04** - hook_type=contrarian wins: 1.28% vs 0.15% share rate; n=3, 2 accounts, P(direction)=0.997; drop>100x P=0.998 n=3; startup-reels-lab run 2026-10-07. Why not evidence: n=3 < 5.

## Sources

| lab | file | output date | age (d) | cells | admitted | held | fragile | anecdote | below gate | excluded | read |
|---|---|---|---|---|---|---|---|---|---|---|---|
| showcase-lab | `os/altego/showcase-lab/lessons.json` | 2026-10-07 | 34 | 9 | 4 | 4 | 1 | 0 | 0 | 0 | ok |
| startup-reels-lab | `os/altego/startup-reels-lab/hypotheses.json` | 2026-10-19 | 22 | 30 | 7 | 5 | 0 | 3 | 13 | 2 | ok |
| auctus-reels-lab | `os/auctus/reels-lab/hypotheses.json` | 2026-10-19 | 22 | 35 | 9 | 2 | 0 | 1 | 23 | 0 | ok |

Excluded by config: srl:H01b (subset of srl:H01 (identity hooks, brand accounts only, 16.45x n=8); one rule, one slot); srl:H01c (subset of srl:H01 (identity hooks, person-led accounts only, 5.22x n=6); one rule, one slot)

[GT] wiring for our own outcomes (Auctus inbound, Alt. Ego ?via=): `bin/loops/mkt/gt/STATUS.md`.
