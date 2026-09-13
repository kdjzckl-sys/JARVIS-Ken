# W.E.B. Du Bois: Rebel with a Cause — Arkansas screening
## v4 — cosponsor logos, headshots, Eventbrite

> Written 2026-09-11. Supersedes `dubois-screening-posts-v2-2026-09-09.md`.
> Build: `v4/prep_photos.py` (once) → `v4/build.py` → `v4/out/*.png` → `v4/packet.py`
> Ship: **`v4/DuBois-Posts-Final-2026-09-12.zip`** — built by `packet.py`, which now also
> writes the zip and deletes older ones. Supersedes the 09-11 zips, which predate the
> dated day-of card.
> Event: **Friday, October 9, 2026 · 2–5 p.m. (doors 1:30) · CALS Ron Robinson Theater, Little Rock.**
> Register: **eventbrite.com/e/1999852412400** · Questions: celebratingmaya@gmail.com

---

## What the client asked for, and what was done

| Ask | Status |
|---|---|
| Cosponsor logos (CALS, CMP, Netflix) on each post | **Done** — logo band under the art on all 9 images |
| Rita's and Wade's photos included | **Done** — they were inside the two `.docx` files. Post 2 is now a two-slide carousel. See *Photos* |
| Eventbrite link added | **Done** — replaces the email CTA in every caption |
| Plain-English posting instructions | **Done** — section 2 of the client packet |
| Deliver as pictures + PDF | **Done** — 9 PNGs + one PDF |

---

## The logo decision, and why it went below the art rather than on it

Every supplied image already carries the film's own credit block across the bottom —
the Du Bois signature, *Rebel with a Cause*, American Masters, and PBS. On the key art
there is also the Apple / Android / Roku row and the red `NOW STREAMING` badge.

There is no empty space on any of these files. Putting CALS, CMP and Netflix onto the
art means printing over a distributor's credit block on art we did not make and do not
control. That is the one move a partner objects to.

So each post is now a **1080 × 1350 card**: the supplied art at 880 × 1100 on paper
stock, with a hairline rule and a `PRESENTED BY` band beneath it carrying the three
logos. The film's art is untouched and uncropped; the cosponsors get a clean,
full-size lockup that reads at thumbnail size. It also survives a screenshot, which
overprinted small type does not.

Logo sources — all official files, none redrawn by hand:

- **CMP** — `celebratemayaproject.org` masthead vector (`FINALL.svg`). Transparent, exact brand purple/pink.
- **CALS** — the file in the supplied asset folder, mislabelled `RRT logo.png`. It is not the Ron Robinson Theater mark; it is the full Central Arkansas Library System logo, 1000 × 1000 with transparency. Trimmed to its content box (900 × 423).
- **Netflix** — official wordmark, `#E50914`.

---

## The closing block — changed in all four captions

The v2 closing block routed every RSVP to an inbox. The Eventbrite listing now exists,
so it replaces the email as the call to action. **Old:**

> Free and open to the public. Reservations encouraged.
> celebratingmaya@gmail.com

**New, and identical on all four posts and the day-of reminder:**

> **Stories That Change the World**
> *W.E.B. Du Bois: Rebel with a Cause*
> Friday, October 9 · 2–5 p.m. · Doors 1:30
> CALS Ron Robinson Theater · Little Rock
> Free. Reserve a seat: eventbrite.com/e/1999852412400
> Questions: celebratingmaya@gmail.com

Three notes on that block.

1. **`eventbrite.com/e/1999852412400` is the real link**, not a shortener. Eventbrite
   serves it as a 301 to the full title URL. It is used because the full URL is 94
   characters of slug and nobody reads that in a caption.
2. **Doors at 1:30 is new** — it is on the Eventbrite page and was not in any earlier draft.
3. **Free is confirmed.** The Eventbrite listing prices at $0.00. *Free and open to the
   public* is still accurate on every surface.

**Instagram does not make caption links clickable.** On Instagram the last two lines
become *Free — registration link in our bio* and the Eventbrite URL goes in the profile
bio for the run of the campaign. Facebook and LinkedIn take the URL inline. This is
handled in the client packet so nobody has to remember it.

---

## The title, and a discrepancy worth one email

The Eventbrite listing reads **"W.E.B. Du Bois: A Rebel with a Cause."** The film is
**"W.E.B. Du Bois: Rebel with a Cause"** — no article. The key art says so, the PBS
American Masters page says so, and the distributor's own Memphis screening listing says so.

The posts use the film's title. The Eventbrite page is the odd one out, and it is the
page a reporter or a partner will check. Worth asking the client to edit the listing
title — it is one field and it takes thirty seconds. Not a blocker for shipping the posts.

---

## Photos — unblocked, and where they actually were

**They were on this machine the whole time, inside the Word documents.**

v2 and the first pass of v4 both concluded the two headshots had not come through,
because the loose attachments the client named — `RCW Rita Perfect Profile Photo
Credit_ Megan Schmidt (1).jpg` and `wadedavis600.jpg` — genuinely are not in Downloads,
Desktop, Documents or Pictures. What nobody opened was the two `.docx` files sitting in
the same supplied folder. A `.docx` is a zip; the portraits were in `word/media/`:

```
Rita Coburn press release and social media post.docx  -> word/media/image1.jpg  345x518
Wade Davis press release and social media posts.docx  -> word/media/image1.png  293x343
```

This is the same failure as the CALS logo, which sat in the supplied folder for two
revisions under the filename `RRT logo.png`. **A supplied asset folder is not a list of
the assets supplied.** Open the documents too.

`v4/prep_photos.py` extracts and conditions both, and `v4/build.py` picks them up —
Post 2 is now the two-slide carousel: headshot card, then the 1905 quote card. Captions
did not change.

### What the two files needed before they could sit side by side

They were shot for different purposes and neither is a clean pair with the other:

| | Rita | Wade |
|---|---|---|
| Size | 345 × 518 | 293 × 343 |
| Background | light grey room | solid black, background-removed |
| Framing | seated 3/4 portrait | head-and-shoulders |

Two problems, one fix. Cropping both to the same **4:5 head-and-shoulders frame** matches
the subject scale *and* reduces each background to an edge detail, which is the only way
to reconcile them — neither background can be masked out, because Wade's scarf and jacket
are as dark as his backdrop and Rita's wall is baked in behind her.

The third problem needed its own fix. Wade's file is a background-removal job and carried
a one-to-two pixel light fringe around the silhouette — invisible on white, obvious against
black once the card's grayscale and contrast grade hit it, worst along the light sweater.
`defringe()` finds the black field **by connectivity** (threshold, then flood-fill inward
from the four corners), grows that mask by three pixels, and paints it black. Finding it by
brightness alone instead — the obvious first attempt — also selects his eyes, the shadow
under his jaw and most of the scarf, and growing *that* punches black holes through his face.

**These are Word-compressed derivatives, not the originals.** Wade's embedded copy is
293 px wide where the attachment the client named is 600 px. Both land at roughly 1.3×
upscale in the card, which is matched softness and reads as a treatment rather than a
mistake — the sharp-beside-soft problem is avoided. Not a blocker.

If the originals turn up, they go in by pointing `SRC` in `prep_photos.py` at them — not by
dropping files into `v4/assets/photos/`, which `prep_photos.py` overwrites. Expect to retune
the two crop boxes: they are pixel coordinates into *these* files, and a larger original
will not frame the same way. The card gets sharper; nothing else changes.

Photo credit for Rita's image is **Megan Schmidt**, per the filename. Now that slide 1
actually publishes it, the credit ships **inside all three Post 2 caption files** rather
than as an instruction someone has to remember — a credit the poster has to remember is a
credit that gets dropped. It is also called out on the Post 2 page of the client packet.

---

# THE FOUR POSTS

Captions below are final. Everything above the closing block is unchanged from v2 —
the client signed off on the copy ("The posts are great- amazing"). Only the CTA moved.

---

## POST 1 — THE ANNOUNCEMENT

**Image:** `v4/out/post1-announcement.png`
**Publish:** Mon, Sept 14 · Instagram, Facebook, LinkedIn

### Caption A — Instagram / Facebook

> A film that premiered on PBS American Masters this year is coming to Little Rock. One screening. Free.
>
> *W.E.B. Du Bois: Rebel with a Cause* — narrated by Viola Davis, with performances by Common,
> Courtney B. Vance and Jeffrey Wright — tells the story of a man born five years after the
> Emancipation Proclamation who died in Ghana on the eve of the 1963 March on Washington. Nearly
> a century of American life, spent refusing the terms he was handed.
>
> Then the room stays full. Producer and director Rita Coburn, who won a Peabody for *Maya Angelou:
> And Still I Rise,* sits down with Netflix vice president and former NFL player Wade Davis for the
> conversation afterward.
>
> **Stories That Change the World**
> *W.E.B. Du Bois: Rebel with a Cause*
> Friday, October 9 · 2–5 p.m. · Doors 1:30
> CALS Ron Robinson Theater · Little Rock
> Free. Reserve a seat: eventbrite.com/e/1999852412400
> Questions: celebratingmaya@gmail.com
>
> Presented by Celebrate! Maya Project with CALS and Netflix.
>
> #WEBDuBois #CelebrateMayaProject #LittleRock #Arkansas #AmericanMasters #RitaCoburn #WadeDavis #BlackHistory #DocumentaryFilm

### Caption B — LinkedIn

> On Friday, October 9, Celebrate! Maya Project brings *W.E.B. Du Bois: Rebel with a Cause* to the
> CALS Ron Robinson Theater in Little Rock — a PBS American Masters documentary, screening free and
> open to the public.
>
> The film is directed and produced by Rita Coburn, a Peabody and Emmy winner whose body of work —
> Maya Angelou, Marian Anderson, and now Du Bois — amounts to a deliberate project: keeping Black
> American lives in the historical record, told at full length. She will be joined in conversation
> by Wade Davis, a Netflix vice president and former NFL player.
>
> 2–5 p.m., doors at 1:30. Free; reserve a seat: https://www.eventbrite.com/e/1999852412400
>
> Presented with CALS and Netflix, as part of Stories That Change the World.

**Alt text:** Key art for *W.E.B. Du Bois: Rebel with a Cause,* a PBS American Masters documentary,
screening October 9 at the CALS Ron Robinson Theater in Little Rock.

---

## POST 2 — THE CONVERSATION

**Format:** carousel, two slides — `post2-slide1-headshots.png` (Rita and Wade) then
`post2-slide2-quote.png` (the 1905 quote card). The single-card fallback
`post2-conversation.png` is retired; `build.py` still writes it if the photos ever go
missing, but it is out of the shipped packet.
**Publish:** Thu, Sept 17 · LinkedIn primary, Instagram and Facebook secondary

### Caption A — Instagram / Facebook

> "Either the United States will destroy ignorance, or ignorance will destroy the United States."
>
> Du Bois said that in 1905. Two people are coming to Little Rock to sit with it.
>
> **Rita Coburn** started as a production assistant at a Chicago television station in 1980. Four
> decades later she has a Peabody and an Emmy, and a filmography — Maya Angelou, Marian Anderson,
> W.E.B. Du Bois — that reads as one long argument for putting Black American lives on the record
> at full length. She directed and produced this film.
>
> **Wade Davis** was born in Jacksonville, Arkansas, grew up mostly in Denver, and still says his
> Southern roots live in soul food, gospel and the blues. He played professional football, became
> the NFL's first LGBT inclusion consultant, served as a national surrogate for President Obama,
> taught at NYU, and is now a vice president at Netflix.
>
> Coburn has spent years on the question of what this country owes the people inside it. Davis asks
> a narrower, harder version of it of the organizations he advises. That is the conversation, and
> it starts the moment the film ends.
>
> **Stories That Change the World**
> *W.E.B. Du Bois: Rebel with a Cause*
> Friday, October 9 · 2–5 p.m. · Doors 1:30
> CALS Ron Robinson Theater · Little Rock
> Free. Reserve a seat: eventbrite.com/e/1999852412400
> Questions: celebratingmaya@gmail.com
>
> #RitaCoburn #WadeDavis #WEBDuBois #Netflix #CelebrateMayaProject #LittleRock #Arkansas #Leadership

### Caption B — LinkedIn

> Rita Coburn and Wade Davis have worked inside institutions that do not usually talk to each other
> — public broadcasting, an NFL locker room, a presidential campaign, a streaming company — and
> both have spent their careers on the same subject: what has to be true inside an institution
> before the people in it can do their best work.
>
> Du Bois asked what a democracy owes the people inside it. That question is 120 years old and has
> not aged.
>
> On Friday, October 9, Coburn screens *W.E.B. Du Bois: Rebel with a Cause* at the CALS Ron Robinson
> Theater in Little Rock and stays for a conversation with Davis, a Netflix vice president who was
> born in this state.
>
> 2–5 p.m., doors at 1:30. Free; reserve a seat: https://www.eventbrite.com/e/1999852412400
>
> Presented by Celebrate! Maya Project with CALS and Netflix.

**Alt text (headshot slide):** Rita Coburn, director and producer, and Wade Davis, Netflix vice
president, who will be in conversation after the October 9 screening. Photo of Rita Coburn by
Megan Schmidt.
**First comment:** Rita Coburn photo by Megan Schmidt.

---

## POST 3 — IN HIS OWN WORDS

**Format:** Instagram **carousel**, four slides in this order.

| Slide | Image |
|---|---|
| 1 | `post3-slide1-sheer-rot.png` — 1915, on women. The slide that gets screenshotted |
| 2 | `post3-slide2-color-line.png` — the color line, 1903 |
| 3 | `post3-slide3-prosperity.png` — 1953, prosperity measured by the absence of poverty |
| 4 | `post3-slide4-key-art.png` — key art and the ask |

**Publish:** Tue, Sept 22 · Instagram, Facebook, LinkedIn

### Caption

> In 1915, in *The Crisis,* W.E.B. Du Bois wrote that the idea a woman is weaker than a man was
> "sheer rot" — the same sort of thing, he said, that people say about 'darker races' and 'lower
> classes.'
>
> Most people know the color line sentence. Fewer know that one.
>
> He was born five years after the Emancipation Proclamation and died in Ghana on the eve of the
> 1963 March on Washington. In between: Fisk, then a Harvard doctorate in 1895 — the first ever
> awarded to a Black man by that institution — *The Souls of Black Folk,* the Niagara Movement, the
> NAACP, and sixty years of writing that has not stopped being current.
>
> Swipe for three things he said. Then come see the film.
>
> *W.E.B. Du Bois: Rebel with a Cause* — narrated by Viola Davis, with performances by Common,
> Courtney B. Vance and Jeffrey Wright.
>
> **Stories That Change the World**
> Friday, October 9 · 2–5 p.m. · Doors 1:30
> CALS Ron Robinson Theater · Little Rock
> Free. Reserve a seat: eventbrite.com/e/1999852412400
> Questions: celebratingmaya@gmail.com
>
> #WEBDuBois #TheSoulsOfBlackFolk #BlackHistory #CelebrateMayaProject #LittleRock #Arkansas #AmericanMasters #TheCrisis

**Do not quote the color line sentence in the caption.** Slide 2's art drops a word — it reads
"The problem of 20th century." The correct line is "The problem of the twentieth century is the
problem of the color line." If you want it in text, put it in the first comment.

---

## POST 4 — FREE, AT THE LIBRARY

**Image:** `v4/out/post4-free-library.png`
**Publish:** Tue, Sept 29 · Instagram, Facebook, LinkedIn

### Caption A — Instagram / Facebook

> The first Black man to receive a doctorate from Harvard. Screening for free, in a public library
> theater, in the state capital.
>
> A film like this does not arrive in Arkansas on its own. Somebody decides it should.
>
> **CALS** — the Central Arkansas Library System — is giving us the Ron Robinson Theater. A library
> co-hosting a Du Bois film is not a coincidence. He would have understood the assignment.
>
> **Netflix** is bringing the film to a public audience here, and sending vice president Wade Davis
> to sit in the conversation afterward rather than lend a name to it.
>
> Our president, Janis F. Kearney, put it plainly: this screening happens in Little Rock because
> CALS and Netflix decided Arkansas should have it.
>
> **Stories That Change the World**
> *W.E.B. Du Bois: Rebel with a Cause*
> Friday, October 9 · 2–5 p.m. · Doors 1:30
> CALS Ron Robinson Theater · Little Rock
> Free. Reserve a seat: eventbrite.com/e/1999852412400
> Questions: celebratingmaya@gmail.com
>
> #CALS #Netflix #PublicLibraries #WEBDuBois #CelebrateMayaProject #LittleRock #Arkansas

### Caption B — LinkedIn

> Three organizations are putting *W.E.B. Du Bois: Rebel with a Cause* in front of a Little Rock
> audience on October 9, free of charge.
>
> **CALS** is providing the Ron Robinson Theater — the civic infrastructure that makes a public
> screening possible at all.
>
> **Netflix** is bringing the film to this audience and sending vice president Wade Davis into the
> post-screening conversation.
>
> **Celebrate! Maya Project** is convening it, as part of Stories That Change the World — our
> ongoing work making storytelling central to how we educate young people and adults across this
> state.
>
> Partnerships get announced constantly and mean very little. This one produced a specific outcome:
> a documentary about the first Black man to earn a Harvard doctorate, screening for free, in a
> public library theater, in the state capital.
>
> Friday, October 9, 2–5 p.m., doors at 1:30 · CALS Ron Robinson Theater, Little Rock.
> Free; reserve a seat: https://www.eventbrite.com/e/1999852412400

**Approval gate, still live:** this post names two partner organizations and characterizes what
each contributed. Send the copy to a contact at CALS and at Netflix before it goes up. Partners
rarely object to being thanked; they object to being described.

**Still cut: the Darragh Center reception.** It is invitation-only and it is a fundraiser. It does
not appear on any public surface. That has not changed.

---

## Schedule

| # | Post | Date | Image |
|---|---|---|---|
| 1 | The Announcement | Mon, Sept 14 | `post1-announcement.png` |
| 2 | The Conversation | Thu, Sept 17 | headshots + quote card (2 slides) |
| 3 | In His Own Words | Tue, Sept 22 | 4-slide carousel |
| 4 | Free, At the Library | Tue, Sept 29 | `post4-free-library.png` |
| — | Day-of reminder | Fri, Oct 9 · 8 a.m. | `dayof-reminder.png` |

**Post 1 ships Sept 14 — three days out.**

## Still open

Three drafts are staged in `outbound/`. Two of them cannot be sent until the client supplies
a contact. See `outbound/README.md`.

**The partner deadline is Sept 14, not Sept 29.** Earlier passes of this document dated the
partner gate to Post 4. That is wrong by fifteen days: the `PRESENTED BY` band puts the CALS
and Netflix marks on **all five images**, so partner logo use begins with **Post 1 on
Monday, Sept 14**. Post 4's copy is the second gate. The copy gate now has a fallback and
cannot slip the schedule; the logo gate has no fallback except rebuilding the images without
the marks.

- [ ] **A CALS contact and a Netflix contact.** Blocks both approval emails. No contact exists
      in any supplied file - all four `.docx` were opened, both press releases are the same
      text, and the only address in the set is `celebratingmaya@gmail.com`. Asked as item 1 of
      `outbound/2026-09-11-cmp-open-items.md`, which is sendable now.
- [ ] **Partner sign-off**, on the logo band (Sept 14) and on Post 4's copy (Sept 29).
      Drafted: `outbound/2026-09-11-cals-approval.md`, `outbound/2026-09-11-netflix-approval.md`.
      If copy sign-off has not landed by **Sept 25**, Post 4 runs
      `outbound/post4-fallback-captions.md` instead and the schedule holds.
      **Both gates now have a fallback.** As of 09-12 the logo gate does too:
      `v4/out/post1-announcement-NO-PARTNER-LOGOS.png`, built but held out of the client zip.
      Approval before Monday is not tight, it is unavailable — the ask goes out on a Saturday
      and lands on two corporate desks that reopen after the post is due. Post 1 is now a
      decision, not a wait.
- [ ] **Eventbrite listing title** reads "A Rebel with a Cause." The film has no article. One field.
      Note the client's own Rita press release uses the article in its body while its own headline
      does not, so this is worth confirming rather than assuming it is a typo.
- [ ] **Media contact** - the press release still reads `[Name], [Phone], [Email]`. It cannot go to
      a newsroom in that state. Not in the posting packet's path; it blocks press outreach only.
- [ ] **The press release publicizes the Darragh Center reception.** It reads "An invitation-only
      fundraising reception will follow at the CALS Darragh Center." Every public post correctly
      omits it - the press release does not, and a newsroom will print that sentence as written.
      Recommend cutting it. Client's call, raised as item 4 of the client note.
- [ ] **Program name appears two ways** - "Stories That Change the World" everywhere except the
      Rita Coburn release, which says "The Stories That Changed Our World." Posts use the former.
- [ ] **Originals of the two headshots**, if they exist. Quality-only, not a blocker - see *Photos*.
- [ ] **Confirm the packet actually reached the client.** The `cmp-open-items` draft opens with
      "the posting packet is done and in your hands," and the email that would have carried it was
      never sent. Nothing in this folder records a delivery by any other route. If the zip has not
      gone, that sentence is wrong and the zip has to ride with the email.

## Known and accepted

- **The key art still appears twice**, on Post 1 (Sept 14) and as Post 3's closing slide
  (Sept 22) - both hash `5ff3a88e`. That one is deliberate: a carousel's last slide is a
  sign-off, and eight days apart in different contexts it reads as a motif rather than a
  repeat. The Oct 9 collision was the real defect and is fixed below.

## Closed since v2

- ~~Reservation link~~ — Eventbrite listing exists and is live. All captions route to it.
- ~~Free vs ticketed~~ — confirmed $0.00 on the listing.
- ~~Netflix logo~~ — official wordmark in hand, not redrawn.
- ~~CALS logo~~ — it was in the supplied folder the whole time, filed under `RRT logo.png`.
- ~~The two headshot files~~ — same story: inside the supplied `.docx` files, in `word/media/`.
- ~~Rita's photo credit~~ — now inside all three Post 2 caption files, not an instruction.

## Fixed 2026-09-12

- **The Oct 9 day-of card is no longer the Sept 14 announcement.** It was byte-identical
  (`5ff3a88e`), so the client would have posted the same picture twice, 25 days apart, with
  only the caption changed. The card now carries a dateline on the paper beneath the art -
  **TODAY**, a gold rule, then `Friday, October 9 - 2-5 p.m. - Doors 1:30` and the venue.
  The poster scales to 760x950 to make room, so the film's art is still uncropped and its
  American Masters / PBS credit block is still untouched - the rule that drove the whole
  layout has not been bent to fit the fix. The card now opens on the same word its own
  caption does. New hash `499f044e`; the other eight cards rebuilt byte-identical, which is
  the check that the change was contained.

- **`packet.py` now writes the zip.** It was assembled by hand through v4. That is the same
  shape of mistake as the hand-kept `READ-ME-FIRST.txt` - anything the client receives has to
  be produced by the thing that builds it, or the two drift silently. It also deletes older
  `DuBois-Posts-Final-*.zip` files, so there is never a question of which one is current.

- **Both renderers were hanging, and the reason was never the fonts.** `build.py` stalled 25
  minutes on a single card and `packet.py` never exited at all. Both called Chrome with
  `capture_output=True`: Chrome writes the screenshot or the PDF, the process it was launched
  as goes away, and a lingering child keeps the stdout handle - so the pipe never reaches EOF
  and `subprocess.run` waits forever on work that already succeeded. It did not happen on
  09-11 because no other Chrome was running then; it happens now because there are three
  dozen. **The output file is the completion signal, not the exit code.** Both scripts now
  launch Chrome with no pipes, poll for the artifact until its size stops changing, kill the
  process, and fail loudly if nothing landed. Profiles are unique per run and live in the OS
  temp dir - a locked leftover profile under `.render` had made the staging directory
  undeletable and blocked the next build.

## Corrected in this pass

- **Sept 22 and Sept 29 are Tuesdays, not Mondays.** This document said Monday in three places;
  the packet and the client READ-ME had it right, so nothing shipped wrong — but the spec and the
  generator disagreed, and the spec was the wrong one.
- **`READ-ME-FIRST.txt` is now generated by `packet.py`.** It was a hand-kept file living inside
  `deliverable/`, which `packet.py` deletes and rebuilds on every run. It was lost exactly that
  way during this pass and recovered out of the shipped zip. It can no longer go missing.
