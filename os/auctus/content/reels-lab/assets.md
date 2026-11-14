# Reels Lab: the only visuals a reel may use

Real product UI only. If a shot needs a screen that isn't listed here, the script says "NEEDS CAPTURE: <what>". TORQUE then captures it from the running app. An agent never invents it.

| Product | Source | Notes |
|---|---|---|
| Keel (inbox and calendar decision drafts) | `%LOCALAPPDATA%/jarvis/keel-e2e/2026-11-07T10-06-03-905Z/` (ANVIL's phone-matrix run of record, 142/142, about 1,791 PNGs) | Fixture account. The app header reads "Sends are simulated"; keep it in frame or say demo. Phone-shaped screens suit 9:16. |
| Keel, lead engine, diagnostics | `os/auctus/content/saas-video/2026-11-12-auctus-products-16x9.mp4`: frames cut at named timestamps | Already cleaned: lead-engine phone, email and LinkedIn fields are blurred, and the "Monthly quota 50,000" box is cropped. The 16:9 frames need a crop or pan for 9:16. The scene list is in `2026-11-12-script.md`. |
| Diagnostics (sales cycle, rate exposure) | The same video, plus each report's own SYNTHETIC banner | Synthetic rehearsal data. Keep the SYNTHETIC banner in frame. |

**Render-ready copies** (use these paths in specs): `os/auctus/content/reels-lab/screens/`.
- `keel/`: iPhone-390 dark screens 03, 07, 08, 09 and 26 from the run of record. Crop above y 600 on 08 and 09; the yellow test-executor toast sits below that.
- `leadgen/`: `leads-table.png` and `lead-record.png`. Crop to the company, phone, email and LinkedIn fields. Never show the sidebar quota box, the "Provider: mock" panel, or the event timeline (it says "phone verified" while the field says "unverified").
- `reports/`: `tempo.html` and `rates.html`. These are the real report outputs on synthetic data. Shots anchor on a heading. Keep the SYNTHETIC banner in the first shot of each.

Never on screen:
- Real lead or client names, phones or emails.
- Anything from deals.json.
- Pricing.
- Any number from demo data presented as a real result.
