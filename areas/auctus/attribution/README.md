# Reel-to-lead attribution (TORQUE area)

`source_reel.jsonl` in this folder says which of our reels a lead came from. It's a sidecar, and `deals.json` is never written from here. TORQUE took it over from ANVIL on 2026-10-19 (`os/forge/routed/2026-10-19-torque-reels-own-posts.md`).

## Who writes it

There is ONE writer, and lambo runs it (TORQUE decided 2026-10-19). lambo already owns every reply, and a lead naming a reel keyword is a reply.

```
py -I -B os/forge/reels-own/own_posts.py attribute --keyword <word> --lead <lead id> --channel ig_dm|ig_comment|email|linkedin|call|form|other
py -I -B os/forge/reels-own/own_posts.py attribute --keyword <word> --lead <lead id> --channel <same> --booked --call-date YYYY-MM-DD
```

No hand edits, no other script. A re-run updates the existing row, and a booking is never undone.

## Lead id

- If the firm is already in `areas/auctus/lambo/deals.json`, use its deal id.
- If it isn't, mint `ib-YYYYMMDD-NN` (the day the reply arrived, plus a counter for that day). The engine refuses names and emails as ids.
- Log the same lead in the inbound funnel as well, so qualified/call/held/won are tracked there:
  `py -I os/auctus/inbound/inbound.py log --channel instagram --firm "<firm>" --how "reel //<keyword> lead=<lead id>"`
  inbound.jsonl is keyed by firm, and the `lead=` tag in `how` is the join back to this file.

## How a reply gets captured (manual, for now)

1. A reel is registered with `/posted auctus --id <reel-id> --draft <caption .md> --platform instagram`. log-post.ps1 pulls the `//keyword` out of the caption and refuses a keyword that's already in use.
2. A prospect DMs or comments the keyword. **The IG connector has no token, so no agent can read those DMs.** Kenneth sees the reply in the app and hands it to lambo: "lambo: signlog DM from <firm>".
3. lambo mints or looks up the id, then runs `attribute` and the `inbound.py log`. It drafts the reply, and Kenneth sends it. Once a lead responds, the channel agents go silent on it.
4. When a call is booked, lambo re-runs `attribute ... --booked --call-date`.

The lab shows the result under "Our own posts" in `os/auctus/reels-lab/FINDINGS.md`. To refresh it, run `py -I os/auctus/reels-lab/analyze.py`.

## State on 2026-10-19

Nothing is attributable yet. The 17 rows in `areas/content/auctus/performance.jsonl` (12 IG, 5 LinkedIn, March to April) carry no reel keyword. None of the 12 shortlisted reels (`os/auctus/content/reels/01-12`, keywords `//signlog` through `//servelog`, all unique) has been posted. The first `/posted` of one of them makes its keyword live.
