# Run plan: Keel re-pitch, 2026-11-07 (chair: ANVIL, non-voting)

Status: STAGED. Free RAM was 868 MB at 11-07 staging, under the 1,500 MB floor, so nothing has been dispatched.
Launch only after `py -3 -I os/forge/bench/preflight.py --json` exits 0 and free RAM holds at or above 1,500 MB.

Mode `--full`: prototype, then the clerk, then seven seats, then round 2 every time.
If RAM still won't allow parallel seats, run them one at a time and seal each file the way the 10-29 run did: hash it, move it into `.sealed-2026-11-07/`, re-hash it, and unseal all seven together. Write that in VERDICT.md's procedure disclosure.

## Step 2: prototype (stark, one pass)

Write only to `os/forge/ventures/keel/prototype/voice/index.html`. **Never touch `prototype/index.html`**: it is the founder-test link.

- Self-contained, dark, no backend, no real data, no PII. Invented names only.
- **No live microphone.** The browser speech API sends audio to a third party, so the transcript is scripted. Offer a "type instead" box as well.
- It must show the core moment as three beats:
  1. **First screen:** "Tell Keel how you work", with a hold-to-talk button.
  2. **The action:** a scripted 2-3 minute setup transcript, played back quickly.
  3. **The result:** the rules Keel wrote, each editable as text, in four groups (urgent, ignore, how drafts sound, also watch). Show at least one rule that needs a connector Keel lacks today, with a "connect" chip naming the read scope it would need.
- Then a "hold to change" beat: "stop showing me recruiters" produces a visible before/after on that rule.
- Then one queue card rendered under the new rules: approve, hold or kill. Nothing sends.

## Step 2b: prototype revision for PITCH v2 (stark, same file)

Kenneth clarified the idea: "create your own assistant tailored to you similar to how i created you". So the setup creates an **assistant with a charter**, not only a rule list. Revise `prototype/voice/index.html` in place; `prototype/index.html` stays untouched.

- The setup transcript now covers: a name (optional, and "Keel" is fine), its job in one line, what it watches, what it may do on its own, what always waits for the founder, how it sounds and when it interrupts, and what to remember.
- The result is **the charter**: one readable page in those sections. Each line can be edited as text, and each shows where it was heard. "Nothing goes out until you approve it" stays locked.
- The current rule groups become charter sections. Keep the connect chip, the hold-to-change before/after and the queue card.
- Add one memory line the founder can delete ("Forget this").
- Keep the same rules as step 2: no microphone, scripted only, invented names, no network, at least 44 px targets, working at 390 px.
- **Additions (Kenneth, 11-07, later): multiple assistants and autonomy.** Read USE-CASES.md.
  - **The one the founder builds by voice is "Pipeline"**, Kenneth's sales example. Its charter has two sections, **"Does on its own"** and **"Drafts for you"**, plus the locked **"Never"**.
  - **A roster** shows that assistant plus one or two others, for example Calendar and Investors, each with a one-line job and an "Add an assistant" button.
  - **An activity strip** lists what Pipeline did alone since setup. Example: "Logged Ines's reply and moved her to Warm", "Flagged 2 leads quiet for 9 days", "Held Thu 2:00 on your calendar (no invite sent)".
  - **Drafted follow-ups** sit beside the strip, waiting for one tap.
  - **The queue card** becomes a drafted follow-up to a lead that went quiet.

## Step 3b: clerk addendum (append to FACTS.md under "Addendum, PITCH v2")

Products that let a user create a personal assistant conversationally: ChatGPT's GPT Builder and custom GPTs, Gemini Gems, Claude Projects and custom instructions, Claude Duet, and Lindy's agent builder. For each, record whether setup can be done by voice, whether it reaches mail and calendar, whether it can act or only draft, price, and links. Facts only.

## Step 3: clerk asks (FACTS.md: facts only, every line sourced or UNSOURCED)

1. Who already ships an assistant you program in plain language or by voice: Lindy, Shortwave, Superhuman, Fyxer, Cora, Town, Gemini in Gmail, ChatGPT agents or custom GPTs. For each, record whether it uses voice, text or neither, its price, and its link. Check each one; don't assume.
2. Where setup audio goes on each transcription path: browser speech APIs, phone keyboard dictation, server speech-to-text. Note which paths keep Keel's "one model provider, Class A" promise.
3. What "its whole job" costs in connectors: the read scopes for the likely next tools, and Google's restricted-scope verification for anything beyond `gmail.readonly` and `calendar.readonly`.
4. The founder: the same facts as 10-29, plus founder test 0/10, kill check 11-28, the v1.3 state, and the 11-07 gate (SHIP-WITH-FIXES, 0 P0/P1).

## Seats

Seats get PITCH.md, FACTS.md and `prototype/voice/`. They may read the 10-29 VERDICT.md, because the re-pitch answers it. They may not read any 11-07 `r1-*.md` or the sealed folder.

## Prototype snapshot (judged by every v2 seat)

`PROTOTYPE-SNAPSHOT.html` is a byte-exact copy of `prototype/voice/index.html` taken 2026-11-07 18:29, sha256 `9daec26a42e2cb94e623717bbc7626dadcee8de88b8851ca37ae107768d3c471`. That is stark's v2 revision plus the chair's "Suggested next" relabel. Seats from thiel on read the snapshot; graham read the live file before any further edit. `prototype/voice/index.html` keeps changing for Kenneth's own testing after this point. Those changes are not what the council judged.

## Round 2 (chair, resumed 2026-11-08)

- graham's r2 was sealed 2026-11-07 19:33. The other six run one at a time, each starting only once the box is clear (preflight GO, commit under 88%, at least 2,600 MB free, two clear reads in a row). Each is sealed as soon as it lands.
- Each seat gets graham's r2 prompt word for word, with the seat name changed. One clause is added to the "Do NOT read" list: `os/forge/ventures/keel/PRODUCT.md`, `founder-test/`, `marketing/` and anything else under `os/forge/ventures/keel/` outside this run directory.
  - Why: PRODUCT.md (spec v2, with the use-case research applied) and the TEST.md research questions were written 2026-11-07 ~20:57, after graham's r2. Without the clause, six seats could cite facts graham never had.
  - graham's prompt already listed the files a seat may re-open (PITCH, USE-CASES, FACTS, snapshot). The clause names the newer files explicitly; it doesn't change what a seat is allowed to read.
- What this round judges is PITCH v2. The research-applied product in PRODUCT.md (three assistants on one memory, the earn-promotion ladder) is NOT what the council judged. The verdict says so, and a vote on it needs a new run with a new PITCH.md.
