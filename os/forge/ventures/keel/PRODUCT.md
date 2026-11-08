# Keel: product spec v2 (research applied, 2026-11-07)

Kenneth, 2026-11-07: "apply all the research that you found to keel". This spec does that. Evidence lives in `research/use-cases/`: four lanes, a synthesis and a verification pass covering 52 claims (39 CONFIRMED, 11 WEAK, 2 WRONG, all corrected below).

**What it isn't.** It isn't a council verdict, and the founder test still decides. Council run 2026-11-07 round 1 was 0-7 PASS; the founder test is 0/10 with a kill check on 11-28. Nothing here is built yet. The roadmap at the end stages it.

## 1. What Keel is (Kenneth's words)

"You can build your own assistant, have like multiple assistants if you want to, each taking care of different tasks for you... the assistant is supposed to do things that are actually meaningful." The aim is to move a founder's needle, not to tidy an inbox. Setup happens by talking (or typing), and each assistant gets a charter the founder can read, edit, and change by voice.

## 2. The first three assistants, sharing one memory

The edge is **one memory under three assistants**, not any single job. Every one of these jobs has competitors on its own (synthesis §1).

| Rank | Assistant | Does on its own (reaches no one) | Drafts for a tap | Why it's in |
|---|---|---|---|---|
| 1 | **Pipeline** | Lead memory in Keel: last touch, the promise made, the stage. Flags quiet leads. Moves a lead when they reply. Puts the history on one page before a call. | Follow-ups, the last-try email, the reply offering times, the recap | The loudest and most recent pain (8 sources, 6 from 2026). Founders already ask for "nudge me, hand me a draft, one tap to send". Nobody holds stage, promise and draft together. |
| 2= | **Investors** | Logs every ask from investor mail. Tracks the round. Pulls numbers from Stripe (read). Reminds the founder when the update is due. | The update with the numbers filled in, post-meeting follow-ups, intro requests | 11 of 16 startup postings pay salaried staff ($90k-275k) for it. Crowded: Visible, Cabal, Foundersuite, JustPaid, FounderUpdate. Founders on record send updates weekly, not monthly. |
| 2= | **Meeting Brief** | Before each outside meeting: who it is, the last thread, open asks. After: the action list, then tracking whether each item got done. | The recap email | Cheapest to build. Runs with zero taps. It's where the shared memory shows. |

Promises the founder made ("I'll send it Friday") and operating metrics are fields inside Pipeline's and Investors' memory, not separate assistants.

**Parked** (not cut; revisit with founder evidence):
- Calendar as a standalone assistant. Its holds fold into Pipeline and Meeting Brief, and scheduling is "a 100% solved problem" to its own users.
- Inbox, Hiring, Admin, Relationships. Relationships folds into Pipeline's memory.
- Travel and Events. Human-EA menus list them; Keel doesn't do them yet.

**Cut for now:**
- **Customer support assistants.** No founder demand found. Slack requires 10 workspaces and up to 10 weeks of review, and allows 1 request a minute until then.
- **Anything that labels, archives or stars in Gmail.** That needs `gmail.modify`, which is Restricted and can send. Keel keeps its own tags inside Keel.
- **Invoice nudges sent alone.** Stripe already sends reminders.
- **Writing back to the CRM by default.** A stage change can fire the founder's own HubSpot workflows, and those email contacts.
- **LinkedIn automation.**
- **Anything that books, pays, phones, posts or speaks for the founder.**

## 3. The autonomy model: draft first, earn "do it alone"

Research: human EAs send and book. One founder moved his EA from drafts to sending investor emails after two weeks of flawless drafts. The biggest risk to a draft-everything rule is approval fatigue: "forty obvious yeses a week" and people give up. So Keel gets a promotion ladder, per kind of task, never global.

1. **Draft (the default for anything that reaches a person).** One tap to approve, hold or kill. Same-kind drafts can be approved as a batch. Every draft stays visible: "Approve all 3 quiet-lead follow-ups" lists all three, and none are hidden.
2. **Offer to promote.** After **10 approvals in a row of the same kind, unchanged** (no edit, no kill), Keel asks once: "You've sent Pipeline's last 10 quiet-lead follow-ups without changing a word. Let it send this kind on its own?" The founder can say "Keep drafting" and Keel won't ask again for 30 days.
3. **Does it alone, inside fences the founder can see in the charter:**
   - only replies in a thread the founder started, never a first message to someone new;
   - a daily cap (default 5);
   - quiet hours;
   - a 10-minute undo window before it goes;
   - a line in the activity strip for every send.

   The charter shows the line moving from "Drafts for you" to "Does on its own", marked "Promoted by you on <date>", with a Demote button.
4. **Automatic demotion** back to Draft on any bounce, any reply that reads as a complaint, or the founder editing or undoing two sends in a week. Demote is always one tap.

**Locked "Never" lines (the same for every assistant, never promotable):**
- move money;
- sign or accept terms;
- delete, label or archive mail;
- share a file outside the founder's accounts;
- send a first message to someone new;
- book a meeting that reaches another person's calendar. Proposing times can be promoted; an invite is drafted, every time.

**What promotion costs.** Sending alone needs `gmail.send`. It's Sensitive rather than Restricted, with review in up to about 10 days, but it gives Keel's server the power to send. That's a new security surface, and it needs **an ultron gate before it ships**. Until it does, the promotion offer can show in the prototype and stay off in the app, and v1.3's hand-off to the mail app remains the only send path. Of all the send paths, that hand-off is the one where "never sends without a tap" is guaranteed by the permissions themselves.

**Brand line, Kenneth's call.** "Keel never writes to anyone without your tap" is true until the first promotion. Proposed replacement: **"Keel never writes to anyone unless you've told it to. Every send is one you approved, or a kind of send you promoted."**

## 4. Permissions (Google and others)

| When | Scope | Class | What it's for | Note |
|---|---|---|---|---|
| v1 (today) | `gmail.readonly` | Restricted | reading mail | Already Restricted: verification plus a CASA assessment every year before going past Testing (100 users, 7-day tokens). Every assistant shares this cost. |
| v1 (today) | `calendar.readonly` | Sensitive | reading the calendar | |
| next | `calendar.app.created` | not confirmed (UNSOURCED) | holds | Writes only to a calendar Keel creates for itself. **Holds have zero attendees**: Google puts any event with attendees on their calendars even with `sendUpdates=none`. |
| later, only with promotion + ultron | `gmail.send` | Sensitive | promoted sends | Never `gmail.compose`, `gmail.modify` or full mail: all three are Restricted and can send. |
| Investors | Stripe read (Apps / OAuth) | n/a | numbers for updates | 25-tester cap before Marketplace review. Fine for the beta. |
| Pipeline (optional) | HubSpot `crm.objects.contacts.read`, `crm.objects.deals.read` | n/a | lead stages | Read only. Scope names not yet confirmed against HubSpot docs. |
| never (for now) | Slack, Drive transcripts (`drive.readonly`, Restricted), CRM write, LinkedIn | | | See the cut list. |

## 5. Roadmap (staged; nothing starts without Kenneth's go, and the security pieces go through ultron)

- **P0, now:** the founder test with the five research questions (TEST.md, added 11-07), plus the voice prototype as an optional last two minutes. This is the gate for everything below.
- **P1, Pipeline memory in v1.** Leads, the last touch, the promise and the stage, built inside Keel from `gmail.readonly`. It needs no new scope. This is the biggest product step, and it's invisible to Google.
- **P2, Meeting Brief.** Uses only the scopes v1 already has.
- **P3, charters.** Setup by voice or text, with Claude writing the charter. Class A: Anthropic only. Audio comes from the phone keyboard's dictation, so Keel never receives audio.
- **P4, holds on Keel's own calendar** (`calendar.app.created`, zero attendees), with an ultron gate.
- **P5, Investors,** with Stripe read.
- **P6, the promotion ladder and `gmail.send`,** behind an ultron gate and Kenneth's brand-line decision.

## 6. Open for Kenneth

1. The brand line once promotion exists (§3).
2. The promotion threshold: 10 unchanged in a row, or another number.
3. Whether proposing meeting times can be promoted. Invites stay drafted either way.
4. Whether Calendar comes back as its own assistant if founders ask for it on the calls.
