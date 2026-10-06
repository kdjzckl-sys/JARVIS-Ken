# Chasing Greatness: posting plan

Kenneth posts by hand. No scheduler, no API publish.

## Account

**@altdotego** (the Alt. Ego brand account), as a Reel, shared to the feed. Not Kenneth's personal account: the reel is faceless brand content and fits the text-card grid. Share it to Kenneth's own story afterwards with a sticker pointing at the post; that's where friends who don't follow the brand yet will see it.

Before posting: bio link set to www.alt-ego.org. Cover uploaded per `cover.md`.

## When

**Recommended: Tuesday 2026-10-06, 12:00 ET** (inside the 11:00 to 13:00 Reels window).

Why not today: the friends-kit already has today's story sequence (10:00 to 12:00) and the static feed card on @altdotego. Stacking a reel on the same day splits a small audience across two feed posts, and the reel still needs Pagani's stock pull, cards and a CapCut assembly. Posting it a day later gives the beta a second touch instead of a duplicate one. Also, the line on this one is "build something worth being slow about." Don't rush the cut to make tonight.

If the cut is locked and checked by 18:30 ET today, **Monday 19:30 ET** is fine as a second option. Don't post after 21:00.

Backup slots this week if Tuesday slips: Wednesday 10-07 at 12:00 ET, then Thursday 10-08 at 19:30 ET.

## The first hour

1. Post. Within 60 seconds, add the first comment from `copy.md` and pin it.
2. Share to Kenneth's personal story.
3. Reply to every comment in the first hour. Anyone who replies "chase" gets the link by DM, sent by hand.
4. Don't edit the caption after posting. Edits in the first hour can reset distribution, and the snapshot logged by /posted should match what's live.

## Logging it: the /posted line

`/posted` snapshots a draft file and registers it in the ground-truth store. Before running it, make sure `midas/post.md` matches exactly what went live (the caption and first comment you actually used; it currently holds caption A).

If you post on Tuesday 10-06, run:

```
/posted altego --id 2026-10-06-chasing-greatness --draft os/altego/reels/2026-10-05-chasing-greatness/midas/post.md
```

If you post on a different day, change the date in `--id` to the posting date. Run it once only; a second run creates a duplicate row.

**Known gap:** `/posted` calls `log-post.ps1` without `-Platform`, and the script defaults to `linkedin`. Run as-is, this row will say platform=linkedin. Until `/posted` passes the platform, use the direct command instead, which is the same registration with the platform set:

```
powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\log-post.ps1 register -Draft os\altego\reels\2026-10-05-chasing-greatness\midas\post.md -Store areas\content\altego\performance.jsonl -ArchiveDir areas\content\altego\archive -Id 2026-10-06-chasing-greatness -Platform instagram
```

It should report `kw='chase'`. If it reports an empty keyword, the first comment line was changed and attribution won't work.

Outcome logging, later (24h, 7d): `log-post.ps1 outcome -Id 2026-10-06-chasing-greatness -Replies <n>` with the same `-Store`. Count "chase" replies and beta sign-ups you can trace to them. Don't estimate.
