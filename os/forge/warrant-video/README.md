# warrant-video

Silent 50s concept film for WARRANT (forge incubation, `os/forge/research/cyber-2026-10/00-brief.md`).
Remotion 4.0.484, 1500 frames @ 30fps, two cuts from one component: `Warrant` (1920x1080), `WarrantVertical` (1080x1920).

    npm install
    npm run render            # out/warrant-concept-v1.mp4
    npm run render:vertical   # out/warrant-concept-v1-vertical.mp4

Both render scripts regenerate `src/fonts.gen.ts` first (Inter + JetBrains Mono inlined as base64 from @fontsource).
Fonts are inlined instead of loaded with FontFace.load(), which hangs headless Chrome on this box. Renders use
`--concurrency=1 --x264-preset=veryfast`, same as jarvis-reels. About 4 min per cut. Check free space on C: first.

Scenes (`src/scenes/`): S1 agents act (0-150), S2 22s hand-off (150-330), S3 ISO CG 40 47/48 (330-570),
S4 IBM 97% (570-750), S5 authorize + hash-chained log + tamper demo (750-1170), S6 data moat (1170-1350), S7 wordmark (1350-1500).
The S5 fingerprints are real FNV-1a chain values computed in the component, so the tamper demo is honest.

Sources on screen: Mandiant M-Trends 2026; ISO CG 40 47 / CG 40 48 (eff. 2026-01-01); IBM 2025 (Cost of a Data Breach).
