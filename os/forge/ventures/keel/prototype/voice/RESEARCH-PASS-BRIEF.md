# stark brief: apply the use-case research to the voice prototype (ANVIL, 2026-11-07)

> **SUPERSEDED 2026-11-07.** Kenneth: "I want to actually use instead of creating scenarios". The research now goes into the real app instead, through `v1/STARK-V14-ASSISTANTS-BRIEF.md`. Do not run this brief.

Kenneth: "apply all the research that you found to keel". The spec is `os/forge/ventures/keel/PRODUCT.md`. Read §2 and §3 first. The evidence is in `os/forge/ventures/keel/research/use-cases/USE-CASE-RESEARCH.md`.

Edit `prototype/voice/index.html` only. Never touch `prototype/index.html`, the council folder (its frozen `PROTOTYPE-SNAPSHOT.html` stays as is) or `v1/`. ANVIL republishes the private artifact afterwards. Keep the file a normal standalone document, because ANVIL strips the outer tags at publish time.

## Changes

1. **Replace the Calendar sample with Investors.** Calendar is parked as a standalone assistant. The research's top 3 are Pipeline, Investors and Meeting Brief.
   - Investors sample, about 1.5 minutes scripted, signed Rae. It watches investor threads and the calendar, and reads Stripe for numbers (read only; a "Connect Stripe" chip with a read-only scope, like the HubSpot chip).
   - Does on its own: logs every ask from investor mail ("send the deck", "metrics next month"), tracks where each investor is, pulls MRR and growth for the update, and reminds her when the update is due.
   - Drafts: the investor update with numbers filled in, post-meeting follow-ups and intro requests.
   - Change by voice: "Send the update every two weeks, not monthly." Show the before/after and update the activity accordingly.
   - Its morning, with invented investors on .example: 2 asks logged, 1 update drafted with numbers, 1 follow-up after yesterday's partner call.
2. **Meeting Brief stays inside Pipeline's memory.** Pipeline already "puts Priya's history on one page". Label that activity row and the charter line as the meeting brief, so the shared memory reads as one memory under several assistants.
3. **Calendar holds go on Keel's own calendar, with zero guests.**
   - Pipeline's watch line becomes: "Google Calendar: when you are free. Holds go on a separate Keel calendar with no guests, so nobody else sees them."
   - The activity row becomes: "Held Thu 2:00 pm on your Keel calendar. No guests, no invite."
4. **The promotion ladder (PRODUCT.md §3).** Approval fatigue is the risk the research named.
   - **Batch approve.** In "Waiting for your tap", add "Approve all N follow-ups" for same-kind drafts. Every draft stays listed and visible, and nothing is hidden.
   - **The offer.** Count approvals of the same kind with no edit or kill. The real threshold is 10 in a row. The prototype asks after **3**, and says so: "Keel asks after 10 in the real app; this prototype asks after 3 so you can see it." Text: "You've approved Pipeline's last 3 quiet-lead follow-ups without changing a word. Let it send this kind on its own?" The options are **Let it send these** and **Keep drafting**. Keep drafting means it doesn't ask again in this session.
   - **On accept:**
     - The charter line moves from Drafts for you to Does on its own, with "Promoted by you just now" and a **Demote** button.
     - Its fences show as sub-lines: only replies in threads you started; up to 5 a day; quiet hours 8 pm to 8 am; a 10-minute undo before each send.
     - Pending follow-ups of that kind show "Sends at 9:10 am unless you undo", each with Undo.
     - The activity strip gets one row per scheduled send.
     - An honest line: "In the real Keel this needs permission to send from your Gmail, which Keel doesn't ask for today. Until it does, Approve still opens your mail app."
   - **Demote** puts everything back to drafts.
   - Never offer promotion for a first message to someone new, invites, or anything in Never.
5. **Locked Never lines.** These are the same for every assistant and can never be promoted:
   - "Nothing goes out unless you approved it, or promoted that kind of message." This replaces "Nothing goes out until you approve it". It's the proposed brand line, and PRODUCT.md marks it as Kenneth's call.
   - "Never moves money, signs or accepts terms, or deletes, labels or archives your mail."
   - "Never writes first to someone new, and never books anything onto another person's calendar."
   - "Never shares a file outside your accounts."
6. **The typed parser** sorts lines about the cut list honestly:
   - Labels, archiving or starring land under Does on its own with the note: "Keel keeps its own tags inside Keel. It never changes your Gmail."
   - Customer support or Slack lands with the note: "Customer support isn't in Keel yet."
   - Paying or sending invoices land under Never, as they do now.
7. **Copy.** Update the header comment and footer: Investors instead of Calendar. Name Stripe as an example tool. Nothing connects.

## Checks (same as the last pass)

Playwright Chromium at 390 and 1366, and WebKit with an iPhone UA at 390x844. Pass means:
- 0 console errors;
- 1 request;
- no horizontal scroll;
- every tap target at least 44 px;
- visible keyboard focus;
- the hold buttons still suppress the long-press callout.

Run the Pipeline promotion flow end to end: approve 3, accept, Undo one, Demote. Switch assistants and back, and check that state survives.

Box rules:
- `py -3 -I os/forge/bench/preflight.py --json` before launching a browser. Exit 4 = stop and report.
- No npm install.
- Write only that file and screenshots in `.playwright-mcp/`.

Return:
- the file size;
- what changed;
- the check results;
- three things for Kenneth to try.
