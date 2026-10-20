# SHU networking batch, 2026-10-20 (status: for Kenneth's review)

**Mailbox: SHU only** (kenneth.lionel@student.shu.edu). **Nothing sends.** No draft is queued, scheduled or wired to the
SHU Outlook auto-send path. Contact files carry the text under `## Proposed draft (for Kenneth's review: NOT queued)`
with no `headline:`, so `st_line.py queue` cannot pick them up. `first_touch` is left empty on every file.

Origin: OUTCRY dispatch on Kenneth's words, 2026-10-20. Style: "short and sweet" but about THEM. Each note has one
true detail from their own bio, one line on Kenneth, and a call ask with a specific easy out. 70-91 words, plain copy,
no hobby hooks. The sign-off and SHU block appear in the body once. Append nothing on load.

## What's here (15 new first touches)

| # | File | Seat | Send | Score |
|---|---|---|---|---|
| 1 | `kyle-collazo.md` | Junior Trader, Tocqueville (NY) | 10-30 | SEND |
| 2 | `nico-hasty.md` | Equity Trader, Crossmark (ex-Citi) | 10-30 | SEND |
| 3 | `kiernan-mccloskey.md` | FI Research Analyst & Trader, Chartwell | 11-05 | SEND |
| 4 | `matt-dunn.md` | AVP Sales & Trading, Ziegler (ex-RBC muni prop) | 11-05 | SEND |
| 5 | `justin-parker.md` | AVP, muni trading, Davenport | 11-06 | SEND |
| 6 | `matthew-kiselica.md` | International Equity Trader, TSW (Rutgers) | 11-06 | SEND |
| 7 | `tyler-jaglowski.md` | FI trader, Becker | 11-10 | SEND |
| 8 | `chris-pilecki.md` | PM / Trader / Quant, Gator | 11-10 | SEND |
| 9 | `breck-masterson.md` | Securities Trader, BFS (ex-JP Morgan) | 11-11 | SEND |
| 10 | `jonathan-d-smith.md` | Equity Trader, Buckhead (ex-Deutsche Bank) | 11-11 | REWRITE* |
| 11 | `selena-gonzalez.md` | Head Trader, Eagle Global | 11-12 | SEND |
| 12 | `gracie-c-matsuda.md` | FI Trader, Clifford Swan | 11-12 | SEND |
| 13 | `amy-raymond.md` | VP, Senior FI Trader, Cumberland | 11-13 | SEND |
| 14 | `alex-yelensky.md` | Director of Global Trading, A.G.P. | 11-13 | SEND |
| 15 | `pete-koelewyn.md` | Trading Supervisor, Navellier | 11-16 | SEND |

Scores are from `os/career/outreach/cli.py score --stdin --level <tier>`, with ANCHOR ignored as the known stdin
artifact. MASS ran 0-10, against a cap of 40. SIGNAL is 63.8 on every draft except Smith. The batch shares no
sentences. *Smith is at 53.8 for one reason only: his bio prints no number, and the scorer wants a two-digit detail.
Nothing was invented to fix that. He clears once the file-mode anchor counts.

All 15 are untouched contacts from the 10-12 `st-new-targets` batch, and these drafts **supersede** their 10-12
proposed drafts. Every address and every hook was re-fetched from the person's own employer page on 2026-10-20 and
is still printed there. Parker's address is Cloudflare-encoded and was decoded from the page bytes. Each outbox file
records the quoted hook and an omission note. Enron was left out of Gonzalez's note, and Dunn's degree out of his.
None of the 15 appears in SHU Sent Items, and none appears in any send receipt.

Dates follow the 10-16 batch, which ends 10-28. They run two a day on weekdays with the lightest S&T load, and avoid
11-04 and 11-09 (Nasdaq / Journey). The call ask says "next week", so a slipped send never needs re-dating.

## Why no JPM / JPM AM drafts

The CRM holds 26 JPMorgan contacts, and **none has an address of any kind**. JPM publishes no staff emails, and the
CRM rule is never to construct one. JPM stays on the LinkedIn-only list in `../2026-10-16-shu/README.md` (connection
note drafted there). Breck Masterson (ex-JP Morgan) is the nearest email-reachable JPM thread in this batch.

## Held (not drafted), and why

- **MDs with no headcount on file:** Kevin McLaverty (Penserra), Bill Mingione (Bancroft), Keener Billups (Wiley
  Bros.), Buddy Harding (Carty Harding), Kory Kirshenbaum (Mesirow). A call ask is allowed only under `md_small_firm`
  (500 or fewer people), and none of these files carries a size. Add a first-party headcount to release each one.
- **Phillip Price (SAMCO):** filed as `tier: md`, but his printed title is "Trader, Government". Fix the tier first.
- **Patrick Gordon (Piper Sandler):** still held by the bank-size `md` rule (10-16).
- **No new campus-recruiter inboxes.** The 10-16 sweep found only the 7 already drafted, and nothing re-ran today
  (RAM 0.64 GB, no Chrome).
