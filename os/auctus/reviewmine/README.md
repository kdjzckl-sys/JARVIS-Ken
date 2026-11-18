# reviewmine: the diagnosis, written before the first call

Owned by **auctus (TORQUE)**. Class C: no model, $0 per run. Stage-only by default; nothing contacts anyone.

## The method

Kenneth, 2026-11-17: most angry reviews of a local service business aren't about the work. They are about four things:

| Leak | What the customer wrote | What Auctus builds against it |
|---|---|---|
| **callback** | nobody called back | missed-call text-back, a 5-minute speed-to-lead rule, an after-hours answering flow |
| **punctuality** | nobody showed up on time | automatic confirmations, a day-before reminder, an on-my-way text with a live ETA |
| **quote** | the quote changed | written quotes the customer approves, a change-order step before extra work |
| **explanation** | nobody explained what was going on | a plain-language job summary after each visit, status texts while the job is open |

Each one is a process leak with a fix Auctus sells. So read a business's one- and two-star reviews, count the four leaks, and show up with the diagnosis already written: "you have 7 one-star reviews; 5 of them aren't about the work, 3 say nobody called back, and 2 of those are from this year." Workmanship complaints (`quality`) and rudeness (`attitude`) are counted separately so they never inflate the four. A business drowning in workmanship complaints ranks lower, because Auctus can't fix the work.

## How it runs

```
search "<trade> <area>" on Google Maps          gmaps.py   (headless, logged out, one tab, human-paced)
  -> drop chains/franchises, businesses already in the pipeline, <15 or >2500 reviews, closed
  -> each listing: Reviews tab -> Sort -> "Lowest rating" -> read the 1-2 star reviews
classify each review into the four leaks          classify.py (regex rules; `py -3 classify.py` runs the selftest)
name the owner                                    run.py: a reply the business signed with a role ("- Mike, Owner")
                                                  cslb_owner.py: CA only, the principal on the CSLB license
rank + write the diagnosis + stage the CSV         run.py -> leadsources/common.write (bmw's 35-column format)
```

```
py -3 -I os/auctus/reviewmine/run.py --trade "hvac contractor" --area "Irvine CA" --places 6 --reviews 30
py -3 -I os/auctus/reviewmine/run.py --batch os/auctus/reviewmine/targets.json --rotate 3   # what the weekly task runs
py -3 -I os/auctus/reviewmine/run.py --from-raw <raw.json>                                   # re-score a saved run, no browsing
```

Useful flags: `--places` businesses read per search (default 12; keep it small), `--reviews` max low reviews per business, `--gap` seconds between businesses (default 12, randomized), `--target-gap` seconds between batch targets (default 240), `--rotate N` only the N targets read least recently, `--show` visible browser, `--promote N` (see below).

**Weekly automation.** `JARVIS-Auctus-ReviewMine`, Mondays 06:30 ET, runs `weekly.ps1`: the 3 least recently read targets from `targets.json` (all 8 come round every 3 weeks), 6 businesses each, **stage only**. Install or remove it with `install-task.ps1` (`-Uninstall`). Log: `%LOCALAPPDATA%\jarvis\reviewmine\run.log`. It skips the week when the box has under 1 GB free.

**Promotion is Kenneth's call.** `--promote N` copies the top N rows that have a named owner and a dialable, non-toll-free phone into `JARVIS/wiki/raw/agents/bmw/`, which **enters the pipeline** on the next board load. The scheduled task never passes it. To promote a week's best after reading the report: `py -3 -I os/auctus/reviewmine/run.py --from-raw <raw.json> --promote 5`.

## Outputs

| Where | What |
|---|---|
| `out/YYYY-MM-DD-reviews-<trade>-<area>.md` | The diagnosis. One card per business with a leak: listing, owner and where the name came from, leak counts (recent = last 12 months), the diagnosis paragraph, the one question to ask first, and up to 4 quotes. Read it before dialing. |
| `../leadsources/out/YYYY-MM-DD-reviews-<trade>-<area>.csv` | The same businesses in bmw's CSV format, staged. `gate_status` is `shipped` (owner + phone) or `needs_dm`. No CSV is written when nothing had a leak. |
| `%LOCALAPPDATA%\jarvis\reviewmine\raw\` | What the page showed, per run, outside the repo (untrusted data). `--from-raw` re-scores it. |
| `%LOCALAPPDATA%\jarvis\reviewmine\rotation.json` | Last date each target was read without hitting the wall. |

Exit codes: `0` done, `3` Google's sign-in wall stopped the run, `2` bad arguments.

## Honest limits

- **Google's terms restrict automated access to Maps.** This reads the public page a logged-out person would see, at low volume: a few businesses per search, 8-16 s between them, 3 searches a week. Don't raise it into a bulk scraper, and don't try to get around the sign-in wall below.
- **The sign-in wall (2026-11-18).** After a fast run, Google answered every Sort click from this network with "Sign-in to get the best of Google Maps", and a logged-out reader then gets only ~5 "most relevant" reviews. Montclair NJ sorted fine on 11-17 at 23:56; 16 minutes later all 9 Irvine CA listings hit the wall, and Montclair did too on a re-probe. It is network-wide, not regional, and not a selector bug. The collector now spots it on the first listing, dismisses it, stops the target and the batch (exit 3), and leaves the un-run targets first in line for next week. If it never lifts, logged-out review reading is over. The options are Kenneth's: a signed-in browser profile on a separate Google account (that account carries the risk), or a paid reviews API that sorts by lowest rating.
- **The classifier is keyword rules.** It can miss a complaint or misread one (sarcasm, a review about a different company). Read the quotes on the card before you lean on a number.
- **Owner names come from two places only:** a reply the business signed with a role ("- Mike, Owner"), or, in California, the current principal on the CSLB license whose phone matches the listing (strong) or whose exact name matches in the same county (weaker, labeled "confirm on the call"). An RMO sitting on 3+ licenses is a qualifier for hire and is never named as owner. Everywhere else the owner is blank and bosch fills it. Nothing is guessed.
- **The CSLB cache can be partial.** The portal cuts downloads at ~150 s; on 2026-11-17 the personnel file ended at license #1148501, so newer licenses can't name a principal. `cslb_owner.py` reads the cache and never downloads; the leadsources CSLB adapter refreshes it. On an offline test against 48 real Irvine HVAC listings it named 20 owners (42%).
- **Counts describe the sample read** (up to `--reviews` low reviews per business, as Google showed them on the run date), not the business's whole history.

## Files

`gmaps.py` Maps collector (all selectors in `SEL`) · `classify.py` the four-leak rules · `cslb_owner.py` CA owner from the CSLB cache · `run.py` pipeline, scoring, report · `targets.json` the weekly trade x area list · `weekly.ps1` the scheduled batch · `install-task.ps1` registers it.
