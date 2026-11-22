# Logo lab session: soft S variations (2026-11-21, evening)

Kenneth: "I want you to take 2 hours to come up with more variations, use canva, framer, adobe mcps to aid you". Base = the soft S he picked (LiftYYSwitch S3; seam `M50 0V4C34 38 66 62 50 96V100`, paper circle 48,56 r36, raised circle 52,44 r36). Prior board: LiftSoftS (E1-E8, A1-A6), canvas v38.

Box was at 781 MB free / 94% commit at the start. Progress is logged here after each phase so a crash loses one step at most.

## Tools
- Adobe: font_recommend works; suggest_type_palettes NOT entitled on this account. Adobe display picks (unseen, metadata only): Aquavit (Felix Braden / Floodfonts), Galix Mono (Dave Rowland), Neighbor (Mark Caneso / ps Type), New Atlas (Miles Newlyn). Adobe Fonts can't load on the canvas board (Google Fonts only), so the boards use Google analogues and name the Adobe option.
- Framer: connected. Workspace "Kenneth's Workspace" (free plan). New project for this: "Alt. Ego Brand Lab (draft, soft S)" https://framer.com/projects/9HWffRn3eQEnZwgkme34 . The other project (SaaS kit copy) is untouched. Nothing gets published.
- Canva: create-design / generate-image for outside takes and mockups.

## Progress
- [x] Phase 0: tools loaded, Adobe fonts pulled, Framer project created.
- [x] Phase 1 (Framer): Brand Lab home page built (nav, metal hero, "One identity. Three worlds.", 3 world cards, A2 + A1 cards, footer), all draft. Tokens AE Ground/Surface/Paper/Muted/Astra/Higher-Self/Brotherhood + 6 AE text styles. Michroma display; Inter Tight not accepted by Framer presets, body = Geist.
- [x] Soft S recomputed as plain outline paths (gen_poly.py -> masters/poly-*.svg, poly-paths.json). Masks/clip-paths do not survive shader or tool rasterisation; these do. Use the poly masters for the final kit.
- [x] Materials: logo-spectrum renders VERIFIED (Astra #33247A, Higher-Self #0F4350, Brotherhood #5A4210, A2 bands #2C2640) on draft pages /lab/spectrum-*. logo-glass and logo-crystal render BLACK in Framer's screenshot service with any custom image (default Framer logo renders fine): unverified, may work in the live editor. Pages /lab/glass-*, /lab/crystal, /lab/three-bands-glass left in place, flagged.
- [x] Canva: flat mark (media MAHbnMo3y3U) + M1 metal render (MAHbnDDajA4) uploaded as references. Mockups: hoodie MAHbnEsqk18, chrome sculpture MAHbnN27hYY, app icon MAHbnLRLb5g, Instagram MAHbnL_pDRI (app icon + IG invented label text "Split"/"split studio": mark-only reads). Tool returns 161x200 thumbs; full size lives in Kenneth's Canva.
- [x] Canvas v39: LiftSoftForms (09, x1680 y8420, F1-F12; picks F3 higher lift, F5 lean forward, F10 grown self) + LiftSoftMaterials (10, x3360 y8420; M1-M4 metal, F1 Framer page, C1-C4 Canva). 9 images in the artifact asset store.
- [x] Canva create-design lockup sheet: design DAHbnJkkQ-Y https://canva.link/pjmouhcq6vdovjv (horizontal / stacked / tagline, mixed-case grotesk; close to L2). Exported PNG viewed.
- [x] Canvas v40: LiftSoftLockups (11, x1680 y9840; L1-L12, picks L1 Michroma, L6 mark-as-O, L7 mark-as-dot; L12 = Adobe shortlist links) + LiftSoftContext (12, x3360 y9840; K1 Instagram profile, K2 reel end card, K3 splash, K4 favicon 16-48px, K5 business card, K6 Canva sheet).
- [x] Canvas v41: LiftSoftAllInOne2 (13, x0 y10620; B1 core rings, B2 rising thirds, B3 climbing bands, B4 triad, B5 rosette, B6 orbit; P1 three-world pattern, P2 super-graphic). Picks B1, B3.
- [x] Framer: "The Lift, moving" section on the home page: paper half still, raised half in a wrapper frame with appear (y 24 -> 0 spring) + loop (y -8, mirror, 2.6s, pauses offscreen). Effects can't sit on SVGNode; wrap in a FrameNode.
- Renders downloaded to scratchpad/symbol/renders/ (metal-astra/higherself/brotherhood/bands.jpg, framer-brandlab-page.jpg).
