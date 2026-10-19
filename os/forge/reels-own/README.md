# reels-own: our own reels, scored, and tied to leads

Built by ANVIL on 2026-10-19 (brief: `inbox/routed/2026-10-19-reels-own-post-scoring.md`). It's Class C: deterministic, no model, no network. The two labs own what renders in their FINDINGS. This folder owns the engine and two sidecar formats.

| piece | where | written by |
|---|---|---|
| engine | `own_posts.py` | ANVIL |
| IG metrics sidecar | `metrics/<brand>.jsonl` (one row per media id) | `own_posts.py ingest` only |
| lead attribution sidecar | `areas/auctus/attribution/source_reel.jsonl` (TORQUE's area) | `own_posts.py attribute` only, never `deals.json` |
| keyword per reel | `areas/content/<brand>/performance.jsonl` | `/posted` -> `bin/loops/log-post.ps1` |
| lab hook | `patches/apply_lab_patch.py auctus\|altego` | run by TORQUE / PRISM in their own lab |

## Rules (the labs' rules, unchanged)

ratio = views / our own median over our 35 most recent posts that are at least 7 days old. Breakout is 2.0x or more. A post under 7 days old is listed but not scored. With n < 5 the summary says "not evidence". Our rows stay out of the competitor ledger: they're compared with the lab's base rates and never mixed into its claims.

## Run

```
py -I -B os/forge/reels-own/own_posts.py selftest                      # 15 checks in a temp dir
py -I -B os/forge/reels-own/own_posts.py show --brand auctus           # the section, as the lab will render it
py -I -B os/forge/reels-own/own_posts.py ingest --brand auctus --from <snapshot.json>
py -I -B os/forge/reels-own/own_posts.py attribute --keyword escrow --lead <deal id> --channel ig_dm [--booked --call-date YYYY-MM-DD]
```

Snapshot format (an agent session builds it from the `instagram` MCP: `instagram_whoami` gives the username, `instagram_list_media` the media, and one `instagram_media_insights` per media id):

```json
{"account": "<ig username>", "fetched": "YYYY-MM-DD",
 "media": [<instagram_list_media items>], "insights": [<instagram_media_insights results>]}
```

A media item with no insights is skipped and never zero-filled. An older snapshot never overwrites a newer one. Re-ingesting the same snapshot leaves the file unchanged, byte for byte.

## How a reel joins its /posted row

Rows are matched in this order: media_id, then url = permalink, then a CTA keyword that appears exactly once on each side. Last comes the posting day, used only when exactly one unmatched IG reel and one unmatched IG row share that day. A keyword used on two reels attributes a lead to neither, and `attribute` refuses it. `log-post.ps1` now refuses to register a second post that reuses a keyword in the same store. It also prints `UNATTRIBUTABLE` for a reel with no keyword and no `?via=` tag.

## Status 2026-10-19

- The `instagram` MCP is DARK: `INSTAGRAM_ACCESS_TOKEN is not configured on the server`. Until the token is set, no IG metrics exist. The section shows zeros plus "registered but unmeasured: 12" for Auctus's 12 hand-logged IG posts from March and April.
- TikTok and YouTube Shorts have no connector. A `/posted` row on those platforms that carries `views` is scored as it is.
- Step 3 (a confidence-routed label cascade) is a design note only: `LABEL-CASCADE.md`.
