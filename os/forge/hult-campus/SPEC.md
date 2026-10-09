# Mechanics spec: clean-room handoff (v0, 2026-10-07)

**Clean-room provenance.** This spec was written from `README.md` and `PILOT.md` in this folder
only. No Alt. Ego source file, PRD or logic doc was opened to write it. It describes
*behavior*, not implementation. It contains no code, no data model, and no screen copy
from any other product. The builder (a listed team member who is not Kenneth and has
never seen the Alt. Ego code; board decision 2026-10-07) works from this file and its
own judgment. Questions go back in writing and get answered in writing, and the answers are appended here.

Name: Holdfast (confirmed by Kenneth 2026-10-07).

## 1. People and roles

| Role | Who | Can |
|---|---|---|
| Member | A first-year student who opted in | Join one pod, set and prove commitments, attend check-ins, give and receive carries |
| Peer leader | A trained sophomore or junior, one per 3-4 pods | See their pods' activity summary, run check-ins, get quiet flags, log outreach |
| Program admin | The sponsoring office | Create cohorts, assign leaders, see de-identified aggregates only |

A member's data is visible to their pod and their leader. It is never visible to other pods, and the admin sees no individual answers.

## 2. Pods

- 4-6 members. The program forms the pods from opt-in answers: residence hall, class schedule overlap and intended major. A member may name **one** friend to be placed with.
- Pods are fixed for the term. A leader can move a member once, on request.
- A pod has a name its members choose in week 1.

## 3. Weekly commitments

- Each member sets 1-3 commitments per week, chosen from a short list (attend every class, one office hour, one study block, one campus event) or written by the member.
- A commitment is **proven** when one podmate confirms it. Members can't confirm their own.
- States: set → proven, or set → missed (auto at week end). Nothing else. Fewer states than you'd think you need.
- No public ranking of individuals, ever. Pods see their own proven count.

## 4. Sunday check-in

- 20 minutes, the pod plus its leader, in person or video.
- Each member answers: what happened, what's next week.
- Attendance is recorded by the leader. The check-in is where next week's commitments get set.

## 5. Carries

- In a bad week, a member can mark themselves "carried". A podmate takes it on by committing to one concrete thing for them (walk to class, share notes, eat together).
- Carries are logged and visible to the pod. They count toward the pod's total, not against the carried member.

## 6. Quiet flag (the retention mechanism)

- Triggers: 2 missed check-ins in a row, or 7 days with no activity.
- Action: the peer leader gets a prompt to reach out personally within 48 hours, and logs that they did.
- Escalation to a university advisor happens only if the member gave separate, revocable consent, and only after the leader has reached out.
- A leader can mark a flag "resolved" with a one-line note. Flags are never shown to podmates.

## 7. What the system must never do

- Rank, shame or publicly expose an individual's misses.
- Show any member's flag, carry or survey answer outside their pod and leader.
- Send anything to a member's family, professors or the registrar.
- Use astrology, personality typing or archetypes in matching or anywhere else.
- Call a third-party LLM with member content (Class A). An LLM is not needed for v1.

## 8. Data (Class A)

- Store only: name, school email, pod, commitments and their state, check-in attendance, carries, flags with leader notes, consent flags.
- Survey responses (spring pilot only, under IRB) are stored separately and exported de-identified.
- Infrastructure is the venture's own: its own database project and credentials, with isolation enforced at the database, not by convention in queries.
- Delete on request. Delete everything at program end unless the IRB protocol says otherwise.

## 9. v1 is small on purpose

Build v1 only after the December micro-pilot shows people come back (see `DECEMBER-RUNBOOK.md`).
v1 = pods, commitments with podmate proof, check-in attendance, carries, quiet flags, the
leader view. No feed, no chat (pods use their own group chat), no gamification.
