---
name: Autumn Qiu
network: s-and-t
tier: analyst
entry: sourced
role: Analyst, Public Finance, NW Financial Group LLC
firm: NW Financial Group LLC (HQ Bloomfield, NJ; Hoboken is one of six listed offices)
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-09-19
first_touch: ""
planned_first_touch: 2026-10-20
last_touch: ""
next_touch: 2026-10-20
crm: st
priority: high
pirate_overlap: false
email: aqiu@nwfinancial.com
email_status: verified
email_pattern: "aqiu@nwfinancial.com"
email_pattern_basis: "nw financial group published format (low confidence), constructed 2026-09-28 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: https://www.linkedin.com/in/autumnqiu/
phone: ""
inbox: ""
channel: linkedin
channel_source: "Public LinkedIn profile URL returned by web search 2026-09-19 with no login. Result title read verbatim: 'Autumn Qiu - Analyst at NW Financial Group' - name, firm AND rank all match the first-party roster independently."
channel_verified: verified
channel_checked: 2026-09-19
email_source: "https://www.nwfinancial.com/about-the-firm/autumn-qiu/ (mailto:aqiu@nwfinancial.com printed under her name and the title Analyst on her own bio page; raw HTML via curl 2026-10-30)"
email_verified: "2026-10-30"
source_urls:
  - https://www.nwfinancial.com/about-the-firm/professionals/
headline: "NJ public finance: what you model by hand"
queued_at: "2026-09-28"
gmail_draft_at: "2026-10-08"
---

# Autumn Qiu

## Gate fields - all five PASS

| Field | Value |
|---|---|
| Full name | Autumn Qiu |
| Current firm | NW Financial Group LLC. **Corrected 2026-10-13:** the firm's own contact page prints its headquarters as "522 Broad Street Bloomfield, NJ 07003" and lists Hoboken ("95 River Street, Ste 206 P.O. Box 499, Hoboken, NJ 07030") as one of six offices (https://www.nwfinancial.com/contact-us/, retrieved 2026-10-13). This row previously read "2 Hudson Place, Hoboken NJ", an address no first-party page prints today (a CB Insights listing still carries it). Which office she works from is not published. |
| Current seat | **"Analyst"**, listed under the **Public Finance** group - verbatim from NW Financial's own Professionals roster, retrieved 2026-09-19. Tier `analyst` derived directly from the printed word, no inference in either direction. |
| Why-them | NW Financial is a **New Jersey municipal underwriter and advisor twenty-five minutes from campus**, and she is one of four people the firm prints at Analyst rank. The whole `s-and-t` lane is built out of people Kenneth can never watch work. She is the opposite: a junior in the one bond market that is physically local to him, at a shop small enough that an analyst touches a real deal instead of a slide. That is a specific, checkable reason, not "works in finance." |
| Source URL | `https://www.nwfinancial.com/about-the-firm/professionals/` - first-party, retrieved 2026-09-19, prints name + rank + group together. |

## Channel - CHANNEL-LIVE (this is why she was sourced)

`https://www.linkedin.com/in/autumnqiu/`, returned by a public web search on
2026-09-19 **with no login and no automation**. The search result's own title
line read *"Autumn Qiu - Analyst at NW Financial Group"* - name, firm and rank
all matching the first-party roster, which is what distinguishes this from a
snippet asserting an unverified credential.

**The profile page was deliberately NOT fetched.** LinkedIn is auth-walled and
this CRM never touches it programmatically. That is acceptable here in a way a
constructed email never is: **a wrong LinkedIn URL is caught by Kenneth's own
eyes before he types a word; a wrong email sends a real message to a stranger
silently.** He opens the profile, confirms the seat, then sends.

**No email is recorded and none was constructed** (`les-00019`). Her individual
bio page (`/about-the-firm/autumn-qiu/`) exists but was **not retrieved**, so
nothing about her tenure, prior schooling or specific deal work appears anywhere
in this file or in the draft below.

## Why this person matters

**The trade.** Kenneth asks one question that costs her two lines and zero
calendar time. No referral ask, no resume, no call. What he gives back is the
only currency he has at this stage - a question specific enough to prove he
knows what a public-finance analyst actually does with a day.

**Honest lane note.** Her seat is public finance / municipal advisory at a
boutique broker-dealer, **not a trading desk.** She cannot advocate inside a
bulge-bracket S&T class. She is filed `s-and-t` because the lane covers boutique
broker-dealers and because a two-years-out junior in NJ fixed income is a
decade-long relationship that will actually answer a student. Recorded rather
than glossed.

## Draft (retired 2026-10-15, superseded by the call-ask draft below)

**Person:** Autumn Qiu - **Network:** `s-and-t` (tier `analyst`) - **Channel:**
LinkedIn connection note - **Character count: 277** (`len()`-derived against the
literal string below on 2026-10-13 after the location fix, under the 300 ceiling;
was 262). `bin/slop/score.py`: SLOP 0.0, clean.
**Send date: 2026-10-05.** **Hook expiry: NONE** - her rank and her firm's
state are standing facts; no dated event is referenced.

*Rewritten 2026-10-13.* The old note told her she was "at NW Financial in
Hoboken". The firm's HQ is Bloomfield and her office is not published, so the
sentence asserted a location nobody has confirmed. The new note claims only
what the roster prints (Public Finance analyst) and that the firm is in New
Jersey.

```
Autumn - Kenneth, Seton Hall '29, Math Finance. NW Financial's roster lists you as a Public Finance analyst at a New Jersey muni shop, which is the bond market closest to me. One question: what do you model on a deal that a textbook would never tell me to? Two lines is plenty.
```

**Prerequisites to send:** NONE. Open the profile URL above, confirm the seat
still reads Analyst at NW Financial, send.

**Follow-up trigger:** **21 days after the note is actually sent, capped at
2026-11-16.** Written relative to the real send event, not to a planned date
(`les-00020`) - if 10-05 slips, the chase slips with it.

```
Autumn - following up once. Still curious which part of a deal you actually model by hand. If it's not a question you answer in writing, no problem, I'll stop here.
```

Then stop. No third touch on a cold first contact.

## Touchpoints
- 2026-09-19 - Sourced from NW Financial's first-party Professionals roster; public LinkedIn URL retrieved by search, no login. Nothing sent.
- 2026-10-13 - Hoboken pass (geo check). **Not tagged `geo: hoboken`, status UNVERIFIED.** The firm's contact page lists six offices with HQ in Bloomfield; Hoboken (95 River Street) is one of them, and neither the roster nor anything else retrieved says which office she sits in. Her LinkedIn location was not fetched (never is). Both drafts asserted Hoboken and were rewritten to say "New Jersey" (LinkedIn note now 277 chars; email subject and body changed; both SLOP 0.0). **The Gmail draft saved 2026-09-29 to the pattern address aqiu@nwfinancial.com still carries the old "Public finance in Hoboken" text. Kenneth: delete it rather than send it.** Upgrade path: if her profile shows Hoboken as her location, add `geo: hoboken` with that as the basis. Nothing sent.
- 2026-10-15 - Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Tue 10/27 or Thu 10/29). Both old drafts retired, not deleted. Send 2026-10-05 -> 2026-10-20. Gate: SEND (analyst). Nothing sent.
- 2026-10-30 - first-party address search: VERIFIED aqiu@nwfinancial.com, printed as a mailto under her name and 'Analyst' on her own NW Financial bio page (https://www.nwfinancial.com/about-the-firm/autumn-qiu/, raw HTML). Seat re-checked the same day: the Professionals roster still lists her as ANALYST in the Public Finance group. The 09-28 pattern guess happened to match; it is now observed, not constructed. Nothing sent.
- 2026-10-30 - email first touch drafted to the verified address in areas/network/outbox/2026-11-06-gmail-eclub-format/drafts.json (subject 'Public Finance at NW Financial', 73 words, hook = the roster line above). Door check: no other NW Financial contact in contacts/ or outbox/ (only her own 09-29 pattern draft). OUTCRY gates and loads. Nothing sent.

## Notes

**Same-house rule.** NW Financial gets exactly one live door and this is it.
Also printed on the same first-party roster and **deliberately not entered**, so
a later pass does not re-spend: Brendan Hansen, Cooper Lewis and William
Matsikoudis (all `Analyst`); Christina Alessi, Jana Warmiak, Manas Bharadwaaj
Subramanian, Adam Fattah (all `Vice President`); Albert De Angelis and Edward F.
Dempsey (both `Senior Vice President, Underwriting Sales/Trading` - the only
genuine S&T seats on the roster, and neither carries a retrievable channel).
**Zero emails are printed anywhere on that page** - De Angelis in particular was
dropped precisely because no channel came back, which is the sourcing filter
this pass was run under.

**Spacing against the other municipal junior sourced the same day.**
`oceane-payne.md` (Blaylock Van, municipal finance, New York) is the same pitch
shape to the same kind of seat. The two are deliberately staged **ten weeks
apart** (10-05 vs 12-14) so they never read as one campaign (`les-00007`).

## Draft (retired 2026-10-15, superseded by the call-ask draft below; pattern-only address, never send) - first touch (volume batch, 2026-09-28)

**Subject:** NJ public finance: what you model by hand

**Personal hook:** NW Financial's own Professionals roster lists her as Analyst, Public Finance group; NJ municipal shop about 25 minutes from Seton Hall.

**Hook source:** https://www.nwfinancial.com/about-the-firm/professionals/

**VERIFY:** Address aqiu@nwfinancial.com is a pattern, LOW confidence, never observed. File also holds a LinkedIn connection note staged 2026-10-05; send one channel, not both. Confirm she still reads Analyst at NW Financial.

```
Autumn -

NW Financial's roster lists you as an analyst in Public Finance, and a New Jersey municipal shop is about the closest real bond business to my campus. I'm a Math Finance sophomore at Seton Hall and cover a sector on our student fund, but muni deals are a blind spot for me.

On a live deal, what ends up being modeled by hand that no textbook mentions? A couple of lines would be more than enough.

Kenneth
```

## Draft - call ask, LinkedIn connection note, 2026-10-15 (send 2026-10-20)

Supersedes both drafts above. One channel: LinkedIn (public profile URL on file). Same hook as the 10-13 rewrite (roster rank + "New Jersey", no Hoboken claim). The model-by-hand question is now the call's topic.

```
Hey Autumn, NW Financial's roster lists you as a Public Finance analyst at a New Jersey muni shop, the bond market closest to me. I'm a sophomore at Seton Hall. Would a 10-minute call Tue 10/27 or Thu 10/29 suit you? I'd ask what you model on a deal that a textbook would never tell me to.
```

*Length (len(), 2026-10-15):* 289 characters, 57 words.

*Gate (score.py --level analyst, 2026-10-15):* MASS 32 / SIGNAL 84 / boilerplate 0% (batch of 24 in this pass: 14%) / SEND.

Call days are tied to send date 2026-10-20. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending. Follow-up: 21 days after the note actually goes out (the old 2026-11-16 cap was keyed to a 10-05 send and now moves with the send), the one follow-up above with no re-ask of the call; then stop. The 09-29 Gmail draft to the pattern address must be deleted, not sent.

## First-party facts, re-retrieved 2026-10-30

- Bio page (https://www.nwfinancial.com/about-the-firm/autumn-qiu/, raw HTML 2026-10-30): prints only her name, the title "Analyst", and the mailto aqiu@nwfinancial.com. No narrative bio, tenure or schooling is published, so none is claimed anywhere.
- Roster (https://www.nwfinancial.com/about-the-firm/professionals/, raw HTML 2026-10-30): NW Financial lists her as an Analyst in the Public Finance group, one of five people printed at ANALYST rank there, under the page heading "Dedicated and Experienced Public Finance Professionals".
