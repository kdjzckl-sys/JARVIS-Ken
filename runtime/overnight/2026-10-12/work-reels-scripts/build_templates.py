import csv
import pathlib

root = pathlib.Path("C:/Users/lionelke/Downloads/JARVIS")
md_path = root / "os/altego/content/2026-10-12-reel-templates.md"
csv_path = root / "os/altego/content/2026-10-12-reel-templates.csv"

COLS = ["brand", "template", "hook line", "shot list", "on-screen text", "VO", "length", "CTA", "brand fit", "gear and production needs"]

AE_FIT = "Dark-to-light per the lane (D2C product cuts light/natural, meme cuts follow the dark vs light test). Violet (hex 7C5CFF), cyan (hex 5CC8E0), gold sparingly. Michroma on the wordmark and end card, Inter Tight for body."
AU_FIT = "Dark, minimal, premium. Muted gold (hex C8A45C) on near-black. Fraunces headline, Inter small text. Faceless."

rows = [
    # ---- Alt. Ego (8)
    ["Alt. Ego", "AE1 Identity line over footage",
     "you're a [Archetype] if [specific, slightly painful scene].",
     "1) 3.5s hook over a slow push on atmosphere footage. 2) Shadow line, cut on a sound hit. 3) One line from the archetype's own pathway or shadow copy. 4) Leap mark end card.",
     "Hook (15+ words, native text). 'the Shadow is the [name].' One verbatim shadow clause. 'take the free read. link in bio.'",
     "None. Original synthesized audio only.",
     "14-15s", "take the free read. link in bio.",
     AE_FIT + " This is the strongest cell in the lab: identity hooks 7.88x own median (n=14).",
     "Phone or stock footage, CapCut or the Remotion reel factory, synthesized audio bed (ffmpeg on-box). No face, no mic. Scripts E1, E2, E4, E5, E7."],
    ["Alt. Ego", "AE2 Pair contrast (same room)",
     "a [Archetype A] and a [Archetype B] in the same room: [one verb phrase] vs [another].",
     "1) Doorway or table with two silhouettes, split by a physical divider not a graphic split. 2) Push to A with A's reveal line. 3) Push to B with B's reveal line. 4) Both House names, tag-a-friend line.",
     "Hook. One reveal line each (verbatim). Two House names. 'tag the one who's the other.'",
     "None. Two competing rhythms that sync on the last card.",
     "15s", "take the free read. link in bio. + tag a friend.",
     AE_FIT + " Share-driver cut: the number to watch is shares and sends per 1,000 views.",
     "Two people or props backlit in a hallway, or stock. Phone on a tripod, CapCut. Script E8."],
    ["Alt. Ego", "AE3 House motto",
     "the House of [name] says [motto]. you're a [Archetype] if you only ever manage [half].",
     "1) Slow push down a location that fits the Archetype (library aisle for Sage). 2) Macro on one object. 3) Hold on silence over the second half of the motto. 4) Shadow line, end card.",
     "Hook with the motto verbatim. Motto halves one at a time. Shadow name.",
     "None. Room tone, one low note on the second half.",
     "14s", "take the free read. link in bio.",
     AE_FIT + " Brotherhood world, introduced through a motto instead of the word Brotherhood.",
     "Location or stock, macro lens or phone macro, CapCut. Script E9. Keep a week away from the sage-and-innocent reel."],
    ["Alt. Ego", "AE4 Reveal screen-demo (D2C)",
     "the free read gives you two names. one is you at your best. the other is the one you'd rather nobody met.",
     "1) 0 to 4s: native text over a still portrait from the cast. 2) Blank beat, hard cut. 3) 5 to 11s: real screen capture of the reveal at 1x, one take. 4) Shadow line. 5) End card.",
     "Hook over the still. The app's own reveal line stays on screen as written. 'take the free read. link in bio.'",
     "None. Clean tonal swell when the result loads.",
     "15s", "take the free read. link in bio.",
     AE_FIT + " Natural or light grade. Product enters at 5s or later, never at 2 to 5s (0.31x).",
     "Screen recording of the live build at 1x (no speed-up), phone, CapCut. Needs the web deploy of `?via=` first or it counts 0 starts. Script E3."],
    ["Alt. Ego", "AE5 Plan screen-demo (D2C)",
     "the plan you downloaded was written for someone else. this one is built from who you actually are, week by week.",
     "1) Desk shot: a pen strikes through a printed generic plan. 2) Hard cut. 3) Real capture of the Higher-Self plan at 1x. 4) Pathway line. 5) End card.",
     "Hook. Pathway name and line verbatim. End line.",
     "None. Pen scratch, then a tone.",
     "15s", "take the free read. link in bio.",
     AE_FIT + " Light grade. Verify 'week by week' against the live plan screen before posting.",
     "Phone, desk, natural window light, screen capture at 1x, CapCut. Script E6."],
    ["Alt. Ego", "AE6 Founder on camera, one premise",
     "knowing who you are is free. proving it in front of people who will check is the part nobody builds.",
     "One take, chest-up, plain wall, window light. Face on the cover. Cut only to burn in native text. No app UI.",
     "Hook text in the top third. 'know it. build it. prove it.' End line.",
     "Kenneth, direct to camera, about 70 words.",
     "30s", "take the free read. link in my bio. (personal IG, ?via=kenneth-ep24)",
     "Founder lane on the personal account. Face on the cover (3.22x in person-led accounts, n=124). Unflinching, no hype. Do not state his age until confirmed.",
     "Phone, tripod, lav mic (see gear note), window light. 15-minute shoot. Script E10."],
    ["Alt. Ego", "AE7 Archetype list (test cell)",
     "each archetype at 11:58pm on a Sunday.",
     "Seven cards, each over its own moving footage clip (not a flat text card), 2s each, a ranked build.",
     "Hook, then one line per archetype in the hook bank's voice.",
     "None.",
     "15s", "which one are you? take the free read. link in bio.",
     AE_FIT + " HYPOTHESIS, not proven: list hooks are 4.13x but the question form is flat (H03 2.07x, H20 open). Post twice with different footage before judging. Flat cards would trip the majority-text demotion risk.",
     "Seven short clips (stock or phone), CapCut. From the STRATEGY.md hook bank, items 8, 9, 10 and 17."],
    ["Alt. Ego", "AE8 Reaction to a friend's reveal",
     "my friend took the free read and it named the thing they never say out loud.",
     "Friend (with written consent) reads their Shadow aloud, phone-held reaction, Kenneth off camera or half in frame. Cut on the pause.",
     "Hook. The Shadow clause, verbatim. 'does this sound like you?'",
     "The friend, unscripted. Kenneth's single question.",
     "20 to 25s", "take the free read. link in bio.",
     "Founder lane. One person beats a crowd (Made to Stick). Unflinching: keep the pause. Consent in writing before posting any friend's result.",
     "Phone, a willing friend, tripod, lav mic helps. Founder script 13 is the original."],
    # ---- Auctus (5)
    ["Auctus", "AU1 One number, source on screen",
     "It cost $10,936 to make one mortgage in the second quarter. The profit was $973.",
     "Big numbers on near-black, a thin bar showing the profit as a sliver, source line in the bottom third for the whole reel.",
     "Two numbers. Source: MBA, Q2 2026, 334 companies. End line.",
     "Voiceover, flat and unhurried, about 55 words.",
     "24s", "Free 20-minute call. Fri or Sat. Link in bio.",
     AU_FIT + " Every figure sourced on screen.",
     "Remotion `stat` template, synthesized bed, voiceover (Piper or Kenneth). No camera. Script A2."],
    ["Auctus", "AU2 Illustrative arithmetic build",
     "Sixty files a month. Three hours of retyping each.",
     "Slow push on a stack of folders, numbers type in one per beat, the word ILLUSTRATIVE stays on screen for the full beat.",
     "60 files, 3 hours, $35, $6,300 a month, $75,600 a year, ILLUSTRATIVE.",
     "Voiceover, about 50 words.",
     "22s", "Free 20-minute call. Fri or Sat. Link in bio.",
     AU_FIT + " Never presented as a measured result.",
     "Remotion `stat` template or CapCut, stock or generated folder still. Script A1."],
    ["Auctus", "AU3 Two columns",
     "Take a sheet of paper. Draw two columns.",
     "Dark page, white line draws the divide, text fills each column as spoken.",
     "LEFT: finished by AI, last 30 days. RIGHT: runs on one person's memory. 'The right column is your bottleneck.'",
     "Voiceover, about 55 words.",
     "20s", "Bring me the right column. Free call, Fri or Sat. Link in bio.",
     AU_FIT + " No statistic, so nothing to source. Safest first post.",
     "Remotion `points` template. No camera. Script A3."],
    ["Auctus", "AU4 Calculator screen recording",
     "Put your own numbers in. Here is what 60 files a month costs.",
     "Screen recording of `closing-leak.html`: type files, hours and rate, the annual figure counts up.",
     "The three inputs, the result, the ILLUSTRATIVE label, the calculator's URL.",
     "Voiceover, about 45 words.",
     "20s", "Free 20-minute call. Fri or Sat. Link in bio.",
     AU_FIT + " The one reel with a working product on screen. Only post once the calculator is deployed to the live site.",
     "Screen recording at 1x of the calculator (math checked at 390px on 10-07), Remotion for the frame. Needs the site patch applied first."],
    ["Auctus", "AU5 Primary-source chart reveal",
     "26.5% of New Jersey home loan applications in 2025 were withdrawn or closed incomplete.",
     "Single bar chart draws on, the NJ figure highlights, then the NY comparison (19.7%). Source line stays up.",
     "43,149 of 162,839. NJ 26.5%, NY 19.7%. Source: HMDA 2025, first-lien purchase and refinance.",
     "Voiceover, about 55 words.",
     "24s", "Free 20-minute call. Fri or Sat. Link in bio.",
     AU_FIT + " Figures are TORQUE-verified on the primary source and staged for issue 12 (ships 11-17, not yet approved). Post after the issue ships.",
     "Remotion `stat` template, data from `bin/newsletter/staging/12-the-43149-hmda_agg.py`. Do not post before issue 12 is approved."],
]

with open(csv_path, "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(COLS)
    w.writerows(rows)


def esc(s):
    return str(s).replace("|", "/").replace("\n", " ")


md = []
md.append("# Reel templates: 8 for Alt. Ego, 5 for Auctus")
md.append("")
md.append("Written overnight 2026-10-12 to 10-13 by the reels-scripts worker. Kenneth builds and posts every reel himself; these are specs. The CSV beside this file (`2026-10-12-reel-templates.csv`) holds the same rows.")
md.append("")
md.append("## What the reference reel is, and what this is built from")
md.append("")
md.append("**Kenneth never named \"that reel\" in a file I could open.** The best candidate is the Instagram save he keeps returning to: **\"which one are you, based on how you're wired\" by @buildingwithandy**, which PRISM picked as the one series to start (`os/altego/ig-saves-2026-10-12/SERIES-PICK.md`). I could not watch it: the saves sweep kept captions only, there is no URL or video on disk, and the lab corpus has no row for that account. So **its hook, beats and pacing are not broken down here, because I would be inventing them.** If it is a different reel, give me the link and the breakdown is a 20-minute job.")
md.append("")
md.append("What the templates stand on instead, all of it on disk:")
md.append("")
md.append("- `os/altego/startup-reels-lab/FINDINGS.md`: 222 scored posts across 32 accounts, breakout = 2.0x or more of an account's own median. Identity hooks 7.88x (n=14), secret 8.13x (n=5, borderline), demo 5.11x, list 4.13x, contrarian 0.29x. Founder on camera 3.09x (n=113) against 1.02x faceless. On-screen text 2.58x against 1.07x without.")
md.append("- Our own finished cuts (`os/altego/reels/LEDGER.md`) and the posting plan (`os/altego/marketing/2026-10-09-to-15-slate.md`). **Alt. Ego has posted 0 reels, so none of this is measured on our audience.**")
md.append("- For Auctus: the shipped Remotion templates (`points`, `stat`, `quote`), the 12-reel shortlist, and the sourced figures in the newsletter.")
md.append("")
md.append("I did not collect new comparable reels overnight. The lab corpus already holds the comparison set, and re-scraping it adds nothing a template needs.")
md.append("")
md.append("## Alt. Ego (8)")
md.append("")
md.append("| # | Template | Hook line | Length | CTA |")
md.append("|---|---|---|---|---|")
for r in rows[:8]:
    md.append(f"| {esc(r[1].split(' ')[0])} | {esc(' '.join(r[1].split(' ')[1:]))} | {esc(r[2])} | {esc(r[6])} | {esc(r[7])} |")
md.append("")
md.append("## Auctus (5)")
md.append("")
md.append("| # | Template | Hook line | Length | CTA |")
md.append("|---|---|---|---|---|")
for r in rows[8:]:
    md.append(f"| {esc(r[1].split(' ')[0])} | {esc(' '.join(r[1].split(' ')[1:]))} | {esc(r[2])} | {esc(r[6])} | {esc(r[7])} |")
md.append("")
md.append("## Full rows")
md.append("")
for r in rows:
    md.append(f"### {r[1]} ({r[0]})")
    md.append("")
    for c, v in zip(COLS[2:], r[2:]):
        md.append(f"- **{c}:** {v}")
    md.append("")
md.append("## Notes")
md.append("")
md.append("- **Grade conflict, stated plainly.** The brand brief says dark and cinematic. The lab says dark ran 0.37x on showcase (product) posts, so the D2C templates call for natural or light. Meme templates follow the dark-versus-light test already scheduled. Kenneth's call (`os/altego/marketing/2026-10-08-DECISION-visual-default-vs-data.md`).")
md.append("- **Auctus stays faceless**, as ratified. The founder-on-camera evidence applies to Alt. Ego only.")
md.append("- **Scripts for these live in** `os/altego/content/2026-10-12-reel-scripts.md` (AE1 to AE6) and `os/auctus/content/2026-10-12-marketing-scripts.md` (AU1 to AU3).")
md.append("")
md_path.write_text("\n".join(md), encoding="utf-8")
print("ok", len(rows))
