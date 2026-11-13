# LA Summit donation page (2026-11-13)

Built for the Unity Student Leadership Gathering, Thu Nov 19 2026, Soho House West Hollywood. The 8:45 slot is "Fundraising Invitation: Open the Next Door".

- **Public: https://unity-trendsetters-la.vercel.app** (own Vercel project `alt-ego/unity-trendsetters-la`, kept separate from the club's `unity-trendsetters` site so a deploy here can't ship the stale `/journey` page). `/give` is a 307 straight to PayPal, and `/qr.png` is the print QR. To redeploy, edit `index.html`, then run `py build_site.py`, then `cd site && vercel deploy --prod --yes --scope alt-ego`. `site/` is generated output, so never edit it by hand. `build_site.py` adds the doctype, head and OG tags that the artifact skeleton normally supplies, plus the `[hidden]` rule that keeps the projector overlay shut.
- Artifact copy (private until shared): https://claude.ai/artifact/KK1pKWt2hA3F4aijXAqqiU. Republish by publishing `index.html` here with the same `files` map, and pass that `url` from any other session or you orphan the link.
- The QR encodes the PayPal link itself: `https://www.paypal.com/donate/?hosted_button_id=F6FVT34YW294A`. Scanning works even if the page stays private. `py make_qr.py` rebuilds it. It was decoded back with zxing-cpp (full size and 180 px) and matched exactly.
- Print/slide files: `Unity-LA-Donate-QR.png` (ink on white, 24 px per module, 4-module quiet zone) and `Unity-LA-Donate-QR.svg`.
- `#present` on the URL opens the full-screen projector QR directly.
- Copy is Unity's, taken verbatim from `../deck.tpl.html`: the slot name, the fundraising line, the evening's goal, and the "sponsorship supports" list. It makes no tax-deductibility claim and no per-dollar impact claim, because nothing on disk supports either.
- The lockup is route 04 reversed, the same asset as the LA decks. The photo is `../photos/unity-soho-networking.jpg` (Unity's own Summit Draft frame).
