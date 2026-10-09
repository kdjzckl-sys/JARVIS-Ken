# HD / 4K sources for the three clips (checked 2026-10-07)

Resolutions were read off each video's format list with yt-dlp `-F` (metadata only, nothing downloaded).
PRISM doesn't download broadcast footage. You grab the files; the build swaps them in.

## The honest ceiling

- **MJ 1998** was broadcast in SD (480i). No native 4K exists. The best file is a fan 4K HDR remaster (AI upscale + regrade). It will still look much sharper than a screen recording of a doc, because the upscale was done on a clean master.
- **Bolt 2008**: Beijing was produced in HD. The official Olympics channel serves the full race at **1080p** (25fps). That's the top tier anywhere public. It's a big jump from the 480-line SD clip in the current cut.
- **Djokovic 2024**: Paris was produced in UHD HDR, but YouTube copies top out at **1080p** (50 or 60fps). True 4K exists only in broadcaster archives.

## Pick these

| Slot | File name to save as | Source | Max | Why |
|---|---|---|---|---|
| Basketball | `source/hd/bb.mp4` | youtube.com/watch?v=6kARhdu_yqk (PSV4K, "Final minute of Game 6 1998 NBA Finals in 4k HDR", 5:06) | 3840x2160 HDR, 30fps | Same play as the cut (1998 G6 last shot, confirmed by Kenneth 10-07): crossover on Russell, the shot, the swish. The arms-up close-up at F48-59 came from the doc; if this file doesn't have it, that one segment stays on the recording (`null` in hd_map.json). HDR is tonemapped automatically |
| Tennis | `source/hd/tn.mp4` | youtube.com/watch?v=I-BRgX4oceo (Olympic Games, "Djokovic Completes the Golden Slam", 3:12) | 1920x1080, 50fps | Official, match point + collapse on the clay. Alt: IVDOSe7Hocw (match point only, 1080p60, unofficial uploader) |
| Sprint | `source/hd/sp.mp4` | youtube.com/watch?v=Q11AxHv5PK8 (Olympic Games, "Full Replay Men's 100m Beijing 2008", 4:03) | 1920x1080, 25fps | Official full race incl. arms-wide finish. Avoid o-urnlaJpOA (240p) |

Also checked: 92fLApYaCGI NBA full game (1080p), _M6cRuJqIBs NBC Djokovic (1080p), jiQ-4TFeeO8 NBC Bolt (1080p, but it's the 2009 9.58 race, not Beijing).

Take the **highest video stream**. If you use yt-dlp: `-f "bv*+ba/b" --merge-output-format mp4`. Rename to the file names above. Media here is git-ignored.

## Then (PRISM does this part)

1. `python ../build/sheets.py` makes contact sheets of each HD file (`source/hd/sheets/`).
2. PRISM reads them and fills `source/hd/hd_map.json`: one `[time, cx, cy, h]` per segment, in source-frame fractions.
3. `python ../build/real_v7.py`, then cards_v6 + `V6=1 CUTS=hard bash ../build/assemble_real_v5.sh` → `preview/REAL-athlete_cut_v7-...mp4`.
4. `reel-lab/measure.py` on the new cut vs v6 (blur score). That's the before/after proof.

Any file you don't drop in keeps the screen-recording footage, so a partial swap still builds.
