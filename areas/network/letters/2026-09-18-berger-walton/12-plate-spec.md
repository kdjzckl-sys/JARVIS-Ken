# The photograph plate — superseded by the inline figures, kept as the alternative

> **Decision reversed 2026-09-22, by Kenneth, after seeing both.** The rule below said *separate sheet, behind the letter, not inline — a photograph in the body of a gift offer reads like a listing.* The images now sit **in the letter**, at the text measure, beside the prose that describes them. The rule was written when there were no photographs at all, and it turned out to be wrong about this one: set at the measure with a quiet caption, the specimen reads as evidence rather than as a listing, and it lands where the sentence describing it lands. `plate.html` and `berger-walton-enclosures.pdf` remain on disk as the prose-only alternative. **Everything below about honesty, captions, and what not to generate still governs both.**

**State: built 2026-09-22 and printable.** `plate.html` + `plate.css` render to `berger-walton-enclosures.pdf`, two sheets, via `render.ps1`. **It runs on one photograph, not five.** Shot 1 is standing in for the establishing view; shots 2, 3 and 4 are still outstanding and the plate improves the day they arrive.

**The standing rule held, and it still holds. Do not generate, render, or illustrate a substitute.** Nothing on either sheet was produced by a model. Both images are Berger's own files, lifted byte-identical out of his docx and reproduced without a crop, a retouch or a colour correction, which is what the captions say.

**Do not generate, render, or illustrate a substitute.** The letter offers one specific physical object. A picture of a different crystal — or of no crystal — inside an offer of that object is the single fastest way to lose a curator, and it would undo the reason this whole folder was rebuilt.

## What to ask Berger for

Already asked, as item #1 of `10-email-gaiters.md`:

| Shot | Why it exists |
|---|---|
| **1 — full specimen, front, plain ground** | The establishing view. Neutral grey or black seamless, no props, no hands |
| **2 — the same, with a ruler in frame** | Scale. The letter carries a blank where the dimensions go; this is what makes the numbers checkable rather than claimed |
| **3 — lit from behind** | **The load-bearing shot.** "Water-clear" is the entire claim of the letter and backlighting is the only thing that proves it |
| **4 — termination detail, raking light** | Condition. A curator reads damage at the tips first |
| **5 — optional, in a room with a human for scale** | Only if it is genuinely large. If it is a cabinet specimen, this shot argues against the letter and should be left out |

Ask for the largest files his camera made. Not screenshots, not anything that has been through a messaging app.

## The plate itself

- **Separate sheet, behind the letter.** Not inline. The letterpress page stays prose — a photograph in the body of a gift offer reads like a listing
- Matte stock, same weight as the letter
- **Shot 1 large on the recto**, shots 2–4 as a row beneath it at roughly a third the width
- No borders, no drop shadows, no captions under each frame
- **One caption, once, at the foot of the plate:** the specimen's name or locality, the dimensions, the weight, the century it came out of the ground. Nothing else — no adjectives, and no valuation
- Nothing printed on the verso

## What was built, 2026-09-22

| Sheet | Carries | Caption |
|---|---|---|
| **Plate I** | `plate/01-specimen.jpg`, full column width | Locality, the 1890s, and the dimensions blank in rust red. One line saying the photograph is reproduced as supplied |
| **Exhibit A** | `exhibits/people-weekly-1987.png` | The publication and date, the printed caption verbatim, and a line saying the clipping names neither the cathedral nor the origin of the stone |

> **Reversed 2026-09-22, by Kenneth: the note goes in.** The paragraph below argued for keeping it out. It is now the third figure in the letter and **Exhibit B** on the enclosure sheets, where it prints at full width and can actually be read. The reasoning below is kept because it is still the right thing to be careful about, and because the caption on both now carries the disclosure the argument was worried about: retyped, not a scan, dated by its own internal evidence, and the verb is *acquired*.

**The Post note was deliberately not enclosed, until it was.** `exhibits/post-note-2017.png` is the evidence behind the letter's Smithsonian sentence, and it stays on this side of the envelope. It is a retyped quote on a grey slide rather than a scan, and enclosing it invites exactly the scrutiny it cannot survive. The letter already claims only what the note says. A curator who wants the source can telephone Mineral Sciences, which is what the letter tells her to do.

**The composition, and why.** The image is centred in the sheet rather than pushed to the top, so the air splits above and below instead of pooling under the photograph. The caption sits directly beneath the image with a rule the full width of it. No border, no shadow, no rounded corner: a frame around a photograph of an object reads as a listing, and the white of the sheet is the frame.

**The enclosure line at the foot of the letter is now true**, and `letter.html` carries it: *Plate I — the specimen. Exhibit A — People Weekly, 15 June 1987.* If Berger never sends the remaining shots the plate still prints. If he sends nothing further at all, cut the plate and cut that line together, exactly as before.

## Re-rendering

`pwsh -File render.ps1` rebuilds both PDFs and asserts the page counts — the letter is 3 pages, the enclosures 2. Chrome headless is the renderer; re-running it against the v8 sources reproduced the old PDF byte for byte, so the pipeline is verified rather than assumed.

## Still outstanding

1. Shot 2, with a ruler in frame. The one photograph in hand has **a hand** in frame, which gives a curator an estimate where the letter needs a number
2. Shot 3, lit from behind
3. Shot 4, termination detail in raking light
4. The dimensions themselves, which is the blank on Plate I and in the letter's second paragraph

## For the email, which is a different problem

`08-email-artoffers.md` has an attachment gate. It stays shut. **Do not attach photographs to the first email to `artoffers@crystalbridges.org`** — attachments from unknown senders hurt deliverability and museum mailboxes are conservative. The first email offers the photographs; the reply is what carries them, or a link to them.
