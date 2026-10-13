# Alt. Ego first reel: 4K footage plan, and mic + tripod

Written overnight 2026-10-12 to 10-13 by the reels-scripts worker. The sticky note says: "Upload 4k videos for first reel of Alt. ego, make more reels that fit the brand & vibe."

## 1. The 4K files were not found

**Bottom line: there is no 4K footage on this laptop or in Google Drive.** Nothing to cut and nothing rendered. The footage is almost certainly still on your phone or in iCloud Photos.

Where I looked, and what I found:

| Place | Result |
|---|---|
| `C:\Users\lionelke\Downloads` (top two levels) | No video above 1080p |
| `C:\Users\lionelke\Downloads\altego-post-pack\` | 12 mp4s, all 1080x1920, the finished reels |
| `C:\Users\lionelke\Desktop` | 2 mp4s (`JARVIS-demo*.mp4`), both 1920x1080 |
| `C:\Users\lionelke\Videos` (all subfolders) | 12 Alt Ego reels (1080x1920), 6 Stage Left Showreel files (1080x1920), 2 screen recordings (1920x1200 and 1920x1092), 2 older recordings (1912x868 and 1920x942) |
| `C:\Users\lionelke\Downloads\JARVIS\os\altego\` | No video files |
| Google Drive connector | Two searches (videos modified since 2026-08-01, and anything titled or mentioning "4k"): both returned nothing |

**How it was checked:** every video file in those folders was probed with ffprobe for width and height. The widest anything gets is 1920 pixels; a 4K file is 3840 or wider. No file carried the cloud-only (offline) attribute. I did not look in iCloud Photos or OneDrive, on purpose: the 93 GB of cloud-only placeholders there are what hung the last run.

**What you need to do:** get the 4K clips onto the box. Fastest is AirDrop-equivalent: iCloud for Windows, "Download" on just those clips, then copy them to `C:\Users\lionelke\Videos\Alt Ego 4K\`. **C: has about 3 GB free.** A minute of 4K phone video is roughly 170 MB (HEVC) to 400 MB (H.264) at 30 fps, so budget up to 2 GB for five minutes of footage and do not copy the whole library. If you would rather not use the disk, cut it in CapCut on the phone and send only the 1080x1920 export.

## 2. The edit plan, ready for when the clips are here

This is a plan, not a render. It assumes one hero reel from 4K footage and follows the rules already established for the account.

**Rules it carries (from the posting plan and the lab):**
- Identity or founder hook on frame 1, native text, 15+ words. Face on the cover if it is the founder lane (3.22x in person-led accounts).
- 15 seconds for the brand account; up to 30 for the founder cut on your personal account.
- Text sits over moving footage, never on a flat card (majority-text reels get shown less).
- Original audio. No trending sound.
- Safe zone from the ledger: keep all text inside **y 330 to 1450 and x 90 to 990** on the 1080x1920 frame.

**Cut list (15s brand cut):**

| Time | Shot | Text over it |
|---|---|---|
| 0 to 3.5s | Best 4K clip, slowest camera move, punched in to fill 9:16 | The hook (a declarative identity line, 15+ words) |
| 3.5 to 8s | Second clip, a contrast in scale or motion | One shadow or pathway clause, verbatim from the app |
| 8 to 12s | Third clip, the emotional beat | Nothing (let it breathe, 2 to 3s) |
| 12 to 15s | Wide or end shot | "take the free read. link in bio." + leap mark |

Pick the 4K clips for **light and motion**: golden hour, gym chalk, a track, a window. Dark clips crush in H.264 at this size.

**Export (Instagram-ready):**
- Container and codec: MP4, H.264 High profile, AAC audio.
- Frame: **1080x1920**, 30 fps (match the source; if the source is 60 fps, set 30).
- Video bitrate 8 to 10 Mbps CBR or VBR 2-pass; audio AAC 128 kbps, 48 kHz.
- Loudness about -14 LUFS integrated, true peak below -2 dBTP (the same target as the finished reels).
- Keep the file under about 100 MB; the 15s cut will land near 15 to 20 MB.

If the edit happens on this box instead of a phone, the downscale from a 4K vertical clip is one ffmpeg line, with ffmpeg at `C:\Users\lionelke\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe`:

`ffmpeg -i in.mov -vf "scale=1080:1920:flags=lanczos,fps=30" -c:v libx264 -profile:v high -crf 18 -preset medium -c:a aac -b:a 128k -movflags +faststart out.mp4`

For a landscape 4K clip, add a crop first: `crop=ih*9/16:ih,scale=1080:1920`. Check disk with `Get-PSDrive C` before any transcode, and delete the temp files after.

**What the hero reel should say:** use script E1, E4 or E10 in `2026-10-12-reel-scripts.md`, depending on what the footage is. Gym footage is E1. A track or sprint is E4. You on camera is E10.

---

## 3. Gear: one mic, one tripod, phone reels on a student budget

**Prices below are what I could verify from dated pages. I could not open Amazon, and B&H blocked my fetch, so none of these is a live price on today's date.** Treat each as a ceiling to compare against and check the retailer before buying.

### Mic: Hollyland Lark M2 combo (about $99)

Pick this over the more famous Rode. It is a two-transmitter wireless lavalier set with a charging case; the version you want for a phone is the one with the USB-C receiver (Combo or Mobile USB-C). The founder lane is chest-up, one person, indoors and outdoors, which is exactly what a clip-on lav is for. The case holds the charge, and you can record two people when a friend reacts (template AE8).

| Retailer | Price seen | Source |
|---|---|---|
| Best Buy | $99.00 (combo with 2 transmitters, 3 receivers and case; was $110.99) | [Best Buy listing](https://www.bestbuy.com/product/hollyland-lark-m2-combo-wireless-microphone-for-iphone-camera-android-pc-black-2tx-3rx-charging-case-black/JJ8Y39Q8VP) |
| B&H, Full Compass, Sweetwater | $99 | [B&H](https://www.bhphotovideo.com/c/product/1809525-REG/hollyland_hl_lark_m2_combo_lark_m2_2_person_wireless.html) |
| Hollyland's own store | Combo $99.00 (struck from $183.00); Mini Combo $88.00 | [Hollyland store](https://store.hollyland.com/products/lark-m2) |
| Gotham Sound | $87.20 | [Gotham Sound](https://www.gothamsound.com/product/lark-m2-combo-wireless-system) |

What is in the box (Hollyland product page): 2 transmitters, charging case, USB-C plug-in receiver, windscreens, cable, necklace cases, magnets. The current package does not include the free back clip.

**Check on delivery:** that the combo you buy has the receiver matching your phone's port (USB-C or Lightning). Lightning versions are listed separately.

**Alternative if you want the better-known brand:** Rode Wireless GO III. Prime Day 2026 low was $142.49 against a $178 regular price for the black unit ([Consequence, 2026-06-26](https://concerts.consequence.net/articles/rode-wireless-go-iii-mics-prime-day-deal)). The sale ended; the regular price is $43 to $79 more than the Lark. The extra buys build quality and range a chest-up phone reel does not need. Not worth it on a student budget.

### Tripod: UBeesize 67-inch with Bluetooth remote (about $20 to $50)

A 67-inch aluminum tripod that converts to a selfie stick, with a Bluetooth shutter remote and a phone holder. It stands tall enough for eye-height founder shots, and the remote lets you start and stop without touching the phone.

| Where | Price seen | Source |
|---|---|---|
| Walmart, 67" with travel bag | $49.99 (was $59.99), undated page | [Walmart listing](https://www.walmart.com/ip/UBeesize-67-Camera-Tripod-Travel-Bag-Cell-Phone-Tripod-Bluetooth-Remote-Phone-Holder-Compatible-Cameras-Cell-Phones-Projector-Webcam-Spotting-Scopes/563082674) |
| eBay, open-box new | $20.99 | [eBay listing](https://www.ebay.com/itm/404395646561) |
| Amazon, 2022 deal | $8.46 (expired, shown only to say how low it has gone) | [Slickdeals](https://slickdeals.net/f/16149694-ubeesize-67-aluminum-tripod-stand-w-remote-8-45) |

**Honest uncertainty:** the search returned conflicting prices across seller and condition ($8 to $50), and some listings are the camera-tripod variant, not the phone-only model. The UBeesize store page I could see did not list the 67" model. Buy it new at the lowest price you can find under about $30, and confirm the phone holder and remote are in the listing.

### What this buys you

About **$120 to $150 total** for a founder-lane kit that fixes the two worst things in a phone reel (muffled audio and a hand-held wobble). Total at the verified prices: $99 + $20 to $50 = $119 to $149.

## 4. What I did not do

- No 4K edit or render (no files).
- No new reference-reel breakdown (see the templates file for why).
- Prices not confirmed live on Amazon or B&H.
