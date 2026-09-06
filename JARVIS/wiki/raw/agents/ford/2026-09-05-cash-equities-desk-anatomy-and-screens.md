---
agent: ford
query: What does a real Wall Street cash equities trading desk actually look like — people, screens, software, hotkeys, day rhythm, and UI conventions — so a paper-trading simulator can be made faithful?
date: 2026-09-05
mode: litreview
top_finding: The three-panel layout is missing the two surfaces a real desk is actually *organised around* — a blotter with FIX-style order state, and a position/P&L/risk pane that constrains quoting — plus the auction machinery (NYSE MOC/LOC cutoff 15:50, Nasdaq 15:55; NOII fields published from 15:50) that produces ~9% of daily volume in a five-minute window.
connects_to: [sales-and-trading, finance-career, prospect-theory, kenneth]
---

# Anatomy of a cash equities desk: people, screens, hotkeys, and the shape of the day

## Mode

**litreview** — a landscape survey across five sub-domains (org structure, vendor screen stack, input model, intraday rhythm, information design), 30+ sources, most vendor documentation and exchange filings. A pulse would have forced guessing on exactly the details that make a simulator feel fake.

## Answer

A cash equities floor is not one desk; it is four seats wired to each other — **market making / central risk book (CRB)**, **high-touch sales trading**, **low-touch / electronic execution**, and **program (portfolio) trading** — with the buy-side execution trader on the far end of a chat window, not a phone, most of the time [24][30][2]. The screen stack is **four to six monitors** organised around two things the simulator does not have: a **blotter** (orders + fills, FIX order-state lifecycle) and a **position/P&L/risk pane** whose limits actually bind quoting behaviour [17][33]. Order entry is **click-on-ladder plus hotkeys**, never sliders — CQG and TT both ship an explicit "enable keyboard trading" preference, and TT's ladder is *static* by design so the price you click is the price you meant [15][14]. The day is shaped by two auctions and a midday trough: NYSE MOC/LOC entry cuts off at **15:50** with a significant-imbalance publication and 1-second informational imbalance updates thereafter; Nasdaq's MOC cutoff is **15:55**, with NOII published from **15:50** (every 10s to 15:55, then every 1s) [20][21]. The closing auction was **~9.13% of consolidated US equity volume at end-2024**, >10% for S&P 500 names [22]. Colour is a *setting*, not a constant — LSEG Workspace ships four instrument-movement templates: "American, European and Asian 1 & 2" [31].

---

## 1. Desk roles and seating

### The four sell-side seats

**Market making / Central Risk Book (CRB).** The CRB is where a bank internalises client flow before it hits the market. J.P. Morgan's own posting for a *Central Risk Book Trader / Program Trading Risk* analyst describes the job as managing "incoming client equity trade flow in a systematic and efficient way," risk-managing "the systematic trading portfolios, calibrating the system and intervening manually if and when required," and researching/backtesting "automated trading and systematic liquidity provision strategies." It names the internal counterparties: "Cash Trading, Linear Quant Research, Equities Technology," plus "cash equity, derivatives & delta-1 trading and sales trading desks." The stated objective is to "maintain & improve CRB & PT Risk economic performance" [24].

Two consequences for a sim. First, the CRB seat is **half-automated by construction** — the human calibrates a system and intervenes; he is not clicking every quote. Second, its P&L is a *desk* P&L, not a per-trade commission.

**High-touch sales trading.** Human intermediation for large/illiquid/complex orders, mostly over voice and chat. Low-touch "sets and oversees the algos that handle ordinary, routine trades, while high-touch gives personalized service to big clients and works the larger and more complex transactions." The high-touch trader's product is *market colour* and access to natural liquidity — which is why IOIs matter.

**Low-touch / electronic execution.** Owns the algo suite, the smart order router, the client FIX sessions, and the exception queue. Measured on fill quality and on not blowing up: TCA outliers, reject rates, venue mix.

**Program / portfolio trading.** Baskets, $1m+ handled as a single transaction. The critical distinction is **agency vs principal**: on agency the broker works the list for commission and the client keeps market risk; on **principal (risk bid)** the broker buys the whole portfolio at an agreed price and owns the market risk, charging a risk premium — which is why "principal cost being higher than expected agency cost" is the normal outcome [25]. **Blind principal bidding** is the extreme case: the broker bids for a basket *without seeing the names*, given only risk characteristics, guaranteeing execution at closing prices for a flat per-share fee [25]. There is an academic literature treating that choice as a **prospect-theory** decision — paying a certain premium to avoid an uncertain shortfall [25]. That connects directly to [[prospect-theory]].

### The other side of the call: the buy-side execution trader

A buy-side execution desk receives orders from portfolio managers, not from the market. The stated objective is to "deliver a price that is as close, or even better, than the price that the Portfolio Manager originally sent" — i.e. **arrival price is the buy-side trader's scoreboard**. Best-execution policies enumerate the MiFID-style factors: price, costs, speed, likelihood of execution and settlement, size, nature of the order — and require continuous monitoring "through transaction cost analysis (TCA)."

### Who talks to whom, and what each seat is measured on

| Seat | Talks to | Primary metric |
|---|---|---|
| CRB / market making | Cash trading, delta-1, sales trading, quant research [24] | Desk P&L; inventory vs risk limits [24][33] |
| High-touch sales trader | Buy-side traders, PMs, block traders, research [30] | Commission wallet share, decided by the **broker vote** [26] |
| Low-touch / electronic | Buy-side traders, algo quants, venue relationships | TCA vs benchmark; reject/outlier rate [1] |
| Program trading | Buy-side PM/trading, CRB, risk | Risk-bid P&L vs expected agency cost [25] |
| Buy-side execution trader | PMs, sell-side sales traders, algos | Slippage vs arrival; best-ex evidence [1] |

The **broker vote** is the mechanism that pays the sell side. Buy-side firms score brokers on execution quality, research value, sales coverage and analyst access; the score is tabulated, multiplied by a dollar-per-vote, and the commission wallet allocated accordingly [26]. This is the most under-modelled thing in trading sims: on a real high-touch desk, *being right* and *being paid* are separated by a quarterly popularity contest.

---

## 2. The screen stack

### 2a. Bloomberg functions genuinely used, by verification level

Split three ways, because several widely-repeated mnemonics could not be confirmed against anything Bloomberg published.

**Verified from a Bloomberg-published document** (the *Bloomberg's Trading Analytics* fact sheet, 2018, and the BTCA product page) [1][2]:

| Mnemonic | What Bloomberg says it is |
|---|---|
| `TCA <GO>` | Pre-trade Transaction Cost Analysis — "estimate market impact" |
| `BTCA <GO>` | Post-trade Transaction Cost Analysis |
| `TP <GO>` | Intra-trade Trading Performance — "measure trading alpha attributes" |
| `AVAT <GO>` | Average Volume at Time — "forecast trading volumes"; in-trade, "measure remaining balance vs expected volume" |
| `VWAP <GO>` | Price and Volume Dashboard — "analyze trading intervals" |
| `ALGO <GO>` | Broker Algorithm Selector — "rank algorithm relevance & performance" |
| `RBLD <GO>` | EMSX Rule Builder — automation and real-time outlier alerting |
| `IGPO <GO>` | Intraday Price Graph — "view order, routes & fills on chart" |
| `VENU <GO>` | Venue Analytics — "compare fill venue vs market" |
| `IOIO <GO>` | Options IOI, launched **1 June 2026** — NLP over Instant Bloomberg chats, structuring indications of interest into one dashboard [4] |

`IGPO <GO>` is the most directly copyable idea in this brief: **the intraday chart with your own order, routes and fills drawn on it.** That is what a real execution chart is; a bare price chart is not.

**Verified from university/teaching references** [5][6][7][8]: `DES`, `GP`, `GIP` (intraday price chart, up to 240 days), `HP`, `COMP`, `RV`, `BQ`, `OMON`, `MOST` (day's most active, advancers/decliners, per exchange), `IMAP` (intraday market map), `IMOV`, `MOV`, `TOP`, `N`, `CN`, `ERN`, `EE`, `ANR`, `DVD`, `CACS`, `BETA`, `WEI`, `ECST`, `EQS`, `PORT`, `FA`, `RELS`, `MGMT`, `RG`, `LEAG`, `MA`, `FXIP`, `GRAB`, `LAST`.

**Could NOT verify — do not present as fact:** `QR` (trade recap), `VAP` (the trail leads to a **third-party** app, "TAS PRO VAP Map," running *on* Bloomberg — not a native mnemonic), `BLOT`, `IOIA`, `MSG`. Note the confirmed IOI mnemonic is `IOIO`, for options, launched 2026 [4] — evidence that the equity IOI mnemonic is *something*, just not something sourceable here. `TAS` is **not** a Bloomberg time-and-sales mnemonic; in this context it is the vendor TAS Market Profile.

**Products, not mnemonics:** EMSX (equities/futures/options EMS), TSOX (fixed income EMS), TOMS (sell-side), AIM (buy-side OMS), PORT, MARS, Instant Bloomberg / IB (chat).

### 2b. OMS vs EMS

**An OMS manages the life of an order; an EMS manages the life of an execution.**

- OMS: "manages the entire lifecycle on an order" — creation, tracking, settlement, allocation, compliance, recordkeeping. Sits between the PMS and the EMS. Users: PMs and middle office. Off the latency-critical path [9].
- EMS: "display market data and provide fast access to execution venues." Users: traders and execution desks. Latency-sensitive. Receives orders from the OMS [10][9].
- The line has blurred into the **OEMS** — Charles River Trader markets order construction, program/list management, crossing and internal transfers, broker wheel automation, "in-trade analytics & real-time benchmarking," rule-driven allocation, MiFID II reporting and a managed FIX network in one product [13].

**Vendors actually in use.** Buy-side OMS/OEMS: Charles River (State Street), SS&C Eze, LSEG TORA, Limina, Bloomberg AIM, BlackRock Aladdin [9][13]. Buy-side EMS: Bloomberg EMSX, FlexTrade, Virtu Triton, Instinet Newport, TS Imagine [9][3]. Sell-side equities OMS: **ION Fidessa is the incumbent** — ION won "Best Sell-Side OMS" at the Capital Markets Technology Awards APAC 2025 [12] — with Broadridge and Quod as challengers. The structural fact: **Bloomberg announced in 2019 it would sunset SSEOMS and exit the sell-side equities OMS market**, which is why that space consolidated around ION [11].

Connectivity scale, from Bloomberg's own materials: the EMSX API Server "connects firms to 1,600+ brokers representing more than 2,800 algorithmic, direct market access (DMA), program and cash trading destinations" (fact sheet, undated); the current EMSX product page claims 3,700+ global broker destinations over FIX [3].

### 2c. The ladder / depth-of-market tool, and how order entry actually works

**Layout (CQG DOMTrader, from CQG's own preferences documentation)** [15][16]:

- **Centre column is always the price column.** Everything else is optional and re-orderable.
- Far-left and far-right are the **order columns** (buy/sell); they "must be displayed to place orders using drag and drop."
- Optional: **total volume** column (numeric or graphic bar) left of price; **DOM** (depth) column right; Greeks; yield.
- DOM colouring: bid-side sizes green, offer-side sizes red; bids/asks can be split into two columns or merged [15].
- Overlaid on the price column: **last-trade indicator with up/down arrows**, last traded volume above/below it, **recent-trade-sequence circles** sized by recency, two vertical lines marking the bid–ask spread, a **green line at the session high and red line at the session low**, and the **average fill price** as a line, shading, or both [15].
- **Watermarks** repeat every fourth row showing current order size, Buy/Sell, and LMT/STP mode — so you can never forget what a click will do [15].
- **Price scale behaviour is a setting**: *Responsive* (inside market drifts until it hits the edge, then recentres) vs *Dynamic* (inside market pinned to the middle) [15]. TT's equivalent is the **static price ladder**, which "gives you the confidence to enter an order at a specific price level" [14].
- Working orders live **in** the ladder rows: "to the left of the position is the number of working buy orders, and on the right of the OTE is the number of working sell orders," and when you scroll away an **order scroll bar** appears with a marker to jump back [16].
- TT's ladder columns can also show average price of open position, **estimated position in queue (EPIQ)**, last traded quantity (LTQ), and volume-at-price (VAP) [14].

**Order entry methods** [16][15]: drag and drop (drag the price into the buy or sell column); **fast-click** (one click on the buy/sell/bid/ask column at a price level, must be enabled by the clearing firm); **middle-click** (order at a second default size); **sweep mode** for aggressive multi-level orders; **CTRL toggles limit ⇄ stop** mid-click with the mode indicator changing at the top; **stacked orders** at the same price; and **keyboard trading is an explicit enable-flag** [15]. CQG's own warning is worth stealing verbatim as a sim behaviour: "the price of a working order does not necessarily correspond to the cursor position" because the market moves during transmission [16].

**Equities-specific: the Level 2 montage.** A cash equities desk sees something a futures ladder does not — **named participants**. Nasdaq Level 2 shows the top price level per market participant, tagged by **MPID**; TotalView shows every order at every price level, with MPID attribution carried in the Add Order with MPID Attribution message [18][19]. DAS Trader's manual is concrete: the middle section lists MM/ECN IDs with bid or ask and size, "size is abbreviated and you can multiply it by 100"; "left mouse click on any MM or ECN ID to load the Trade Montage window with an order to that specific MM or ECN at the quoted price"; clicking the displayed size loads the share box [17].

**Tick size is about to stop being a constant.** SEC amendments to Reg NMS Rule 612 create a second minimum increment of **$0.005** for tick-constrained NMS stocks (assigned by whether the Time Weighted Average Quoted Spread over the evaluation period was ≤$0.015) [35]. The compliance date was the first business day of November 2025, then extended by SEC exemptive order to the **first business day of November 2026** [35]. A simulator built in 2026 that hard-codes a penny tick will be wrong within months.

### 2d. The blotter: what columns it actually shows

DAS Trader's manual gives a real, enumerated column set — the floor, not the ceiling [17]:

**Order window (working orders):** `X` (click to cancel), Status (Sending / Accepted / Canceling), Symb, Side (B/S), Qty (original), **Open (currently open)**, Price, Route, Type (L/M/S), Time, TIF, Broker, Account, OrderID, Triggers, Minimum, **Display (reserve/iceberg shown size)**, Notes, Sec Type, Expire Time, FIX Tags.

**Position window:** Symb, Account, Shares, **Avgcost**, **Realized**, **Unrealized**, Bid, Ask, Type (Cash/Margin/Short), Withhold BP, InitShare, MktVal, Diff (avg cost vs market), **Day Unreal** (vs prior close), PClose, Last, %Change, **VWAP** (including pre/post market).

**Account window:** Realized, Unrealized, Init BP, BP, **OverNight BP (field turns red when exceeded)**, Tickets, Shares, +LiqShr (shares that added liquidity), EcnFee, SecFee, NasdFee, Commission, **NetPL**, PL Daily, Unreal Daily, **EQ%** (equity ÷ market value × 100), **Max Total Loss** ("when max total loss reached, no new orders are allowed"), Curr Equity Lmt.

Those last two are the point: **a real blotter enforces limits, it doesn't just display them.**

**Order state should follow FIX.** OrdStatus (tag 39) carries the *current state* — New, Partially Filled, Filled, Done For Day, Canceled, Pending Cancel, Replaced, Rejected, Expired — while ExecType (tag 150) carries *what just happened*. On a partial fill: `ExecType=F` (Trade), `OrdStatus=1` (Partially Filled) [39]. Modelling both fields separately is what makes a fake blotter feel real, because it produces the correct message stream rather than a single mutating row.

Institutional blotters add columns DAS does not have — **(inference)** extrapolated from Charles River's and Bloomberg's feature lists rather than a screenshot: client/account, PM, parent/child order IDs, %complete, %ADV, arrival price, benchmark price, slippage in bps, algo/strategy and parameters, start/end time, capacity (agency vs principal), commission rate, compliance flags [13][3].

### 2e. Risk and P&L attribution screens

Cash equities risk is simpler than derivatives risk but the *screen* is the same idea: net position, notional, sector/factor exposure, distance-to-limit.

**Limits change behaviour before they are hit.** A 2025 Federal Reserve FEDS working paper on trading desk risk limits finds dealers "are more inclined to reduce their positions as they get closer to their internal risk limits, consistent with such limits being meaningful and costly for traders to breach," and that dealers approaching limits are "incentivized to adjust their quotes to realign their inventory" [33]. That is the Avellaneda–Stoikov result from theory: the dealer computes an inventory-skewed indifference price and quotes around it, producing "P&L profiles and final inventories that have significantly less variance" than symmetric quoting [36]. **If the market-making seat's optimal play is symmetric quoting, there is no inventory risk and no game.**

**P&L attribution** ("P&L explain") is the daily control ritual: decompose total P&L into **market moves, new trades, fees, funding**, then reconcile a theoretical P&L built from risk-factor moves against the ledger P&L and validate the unexplained residual. "P&L due to new trades done that day is a critically important metric for P&L control purposes" — which, for a market maker, is roughly the spread-capture line. For a cash equities MM seat the honest three-way split is: **spread captured on new trades / mark-to-market on carried inventory / fees and rebates**.

### 2f. TCA screens and their benchmarks

- **Arrival price** — the price when the order reached the desk; basis of **implementation shortfall**, which captures the cost of unfilled quantity as well as executed quantity.
- **Interval VWAP** — average price over the execution window, volume-weighted. Known weakness: a large order becomes a large share of the volume that defines the benchmark, making it self-referentially easy to beat.
- **TWAP** — equal weight per time slice; used where volume patterns are erratic.
- **Participation-weighted price (PWP)** — price of the first N× your size traded, where N is your target participation rate.
- **Close** — the benchmark for anything destined for the auction.
- **Reversion** — post-trade price move; Bloomberg cites "arrival, VWAP, five minute reversion" as the benchmarks it profiles broker-strategy combinations against [40].

Scale of a real TCA product: BTCA advertises "250+ purpose-built benchmarks" and a "peer network of 800+ firms"; the peer universe is "non-attributable order data collected from more than 800 buy-side firms, featuring routes, fills, timestamps and prices from millions of trades over the past 10 years" [2][1].

The workflow split is worth copying wholesale into a sim's scoring screen [1]:
- *Pre-trade*: estimate cost (`TCA`), evaluate liquidity (`AVAT`), choose speed (EMSX Order Profiling), choose destination (`ALGO`).
- *In-trade*: momentum and liquidity sourcing (`TP`), remaining balance vs expected volume (`AVAT`), real-time outlier alerts (`RBLD`).
- *Post-trade*: execution quality (`BTCA`), order/routes/fills on the chart (`IGPO`), fill venue vs market (`VENU`).

### 2g. Communications: how an order actually arrives

1. **Chat.** Bloomberg **Instant Bloomberg (IB)** is the default. The strongest evidence for how much business runs through free-text chat is Bloomberg's own June 2026 Options IOI launch: NLP "fine-tuned for the nuanced vocabulary of derivatives markets" detects IOIs **from a user's Instant Bloomberg chat rooms** and structures them, letting a trader "filter thousands of messages," sort by instrument, price level and counterparty, compare broker pricing with exchange data, and "navigate directly back to relevant conversations" [4]. Read backwards: before June 2026 that liquidity information lived as unstructured chat text and traders read it manually. **Symphony** is the compliant-chat challenger — 1,000+ firms; Bank of America alone runs 86,000 users across 38 countries; Symphony also owns **Cloud9** trader voice, up 16% YoY in active users H1 2025 [29].
2. **FIX.** Machine-readable orders from client OMS/EMS to broker over a managed FIX network [13][3]. The low-touch path, and by volume the largest.
3. **Voice, and the squawk.** The **turret** (dealerboard) lets a trader "visualize and prioritize incoming call activity" and reach counterparties instantly via dedicated point-to-point **ringdown** circuits [28]. The **hoot-n-holler / squawk box** is a *permanently open* circuit — not a phone call, a live always-on channel [28]. IPC reports 153,000+ turrets on 2,400 trading floors [28]. The morning meeting is broadcast over the hoots to the whole salesforce across regions [30].

**IOIs** are the sell side's advertising layer: a non-binding broadcast that a broker has axe or block interest, distributed over Bloomberg and LSEG Autex, categorised by whether the liquidity is **natural** (genuine client flow) or not. *Unreachable primary:* BNP Paribas' "Indications of Interest and Trade Advertisements" policy PDF timed out on fetch; it would give a bank's exact category taxonomy. Flagged for next pass.

### 2h. Multi-monitor layout

Institutional consoles are specified in monitor *arrays*: trading-floor console vendors describe **2+2, 3+3, 4+4** configurations on articulating arms with rear cable trac and sit/stand adjustment over a 26-inch range. Practically, **4–6 screens per position**; three is the retail default. *(Weakest-sourced claim in the brief.)*

**(inference)** A defensible allocation for a cash equities seat, extrapolated from what each tool needs rather than from a photograph:

| Screen | Contents |
|---|---|
| 1 (centre) | Execution: ladder/montage + order entry + working orders |
| 2 (centre-right) | Blotter + positions + P&L/risk |
| 3 | Bloomberg panel 1: watchlist / `MOST` / `IMAP`, index and futures monitor |
| 4 | Bloomberg panel 2: chat (IB), news (`TOP`/`CN`), IOIs |
| 5 | Charts: `IGPO`-style order/route/fill overlay, plus a longer-horizon `GP` |
| 6 | Analytics: TCA, `AVAT` volume curve, imbalance monitor into the close |

Labelled inference because vendor and console sources establish *how many* screens and *what tools exist*, not the canonical assignment.

---

## 3. Keyboard and hotkey workflow

Traders do not use sliders. Three layers.

**Layer 1 — the ladder as a keyboard-plus-mouse surface.** Both major DOM vendors treat keyboard trading as first-class and explicitly enabled: CQG's DOMTrader preferences include "**Enable keyboard trading** — allows you to use your keyboard, in addition to the mouse, to place orders," alongside fast-click, middle-click and sweep mode [15]. TT ships a dedicated "Keyboard trading in MD Trader" section [14]. Modifier keys carry meaning mid-gesture: **CTRL toggles between duration and stop order types** while placing [16].

**Layer 2 — arrow keys as order parameters.** DAS Trader's manual is explicit that arrow keys are hotkey functions, not navigation: forward/back arrows adjust the **share count**; up/down arrows adjust **price in $0.001 increments** — "Up adds $.001 to the best Level II Bid. Down removes $.001 from the best Level II Ask" [17]. Note the asymmetry: up works off the bid, down off the ask. That is a market-maker's mental model baked into a keybinding.

**Layer 3 — user-defined hotkeys and hotkey buttons.** DAS exposes a Hot Key dialog (Setup → Hot Key), notes "**Hotkey commands are case sensitive**," and lets you embed hotkey buttons directly into the montage layout (recommended layout items: "Level 1, Level 2, Trade, Hotkey") [17]. In practice these are scripted: cancel all open orders, read a stop price, compute share count from a fixed risk budget, set route and price, send, attach the stop — one keystroke.

**Specialised keyboards.** The Bloomberg keyboard is canonical: **red stop keys, green action keys, yellow market-sector keys**, Enter labelled **GO** and coloured green "deriving from the Monopoly game board" [32]. The 2008 *Freeboard* went wireless and relocated the biometric sensor; the current *Starboard* moved to a standard key mechanism because users wanted laptop feel, and carries a swipe biometric and a B-Unit dock [32]. Earlier redesigns put squawk-box and multimedia controls into the keyboard [32].

**What a trader does without a mouse:** change symbol, set size, set price relative to bid/ask, flip limit/stop, submit, replace, cancel one, cancel all, flatten. **(inference)** The mouse survives mainly for the ladder click and for arranging windows.

---

## 4. The rhythm of the day (US cash equities, all times ET)

**Pre-open, ~06:30–09:30.** Sales traders in around **06:30** to clear voicemail, email and overnight news [30]. The buy-side equivalent reviews overnight fills from Asia and Europe against a benchmark model. The **equities morning call at ~07:15** is where sales, trading and research recap markets and where the sales trader "finds out what's up to sell" — the axe list [30]. Broadcast across the hoots to every region [30]. Caveat: that Vault profile is **Lehman-era**, so treat the 16:30 finish and 19:00 client bar as period detail; the 06:30/07:15 structure is corroborated elsewhere.

Market-data phases: extended-hours orders executable **04:00 to 20:00**; regular-hours **09:30 to 16:00** [21].

**NYSE opening machinery** [20]: Pillar gateways open for order entry at **06:30**. Opening imbalance and paired-off information disseminated **every 1 second** from **08:00** until the stock opens. At **09:30** DMMs begin opening each security; those that can open within 10% of the reference price open algorithmically, otherwise the DMM opens them manually. Opening order types: Limit, Market, MOO, LOO, Opening D.

**Nasdaq opening machinery** [21]: NOII dissemination begins **09:25**. From 09:25–09:28, every **10 seconds**: Current Reference Price, Number of Paired Shares, Imbalance Shares, Imbalance Side (`B` / `S` / `N` none / `O` no marketable on-open orders). From **09:28–09:30, every 1 second**, adding **Near Indicative Clearing Price** (opening/closing book *plus* continuous book) and **Far Indicative Clearing Price** (opening/closing book only). MOO must be received before **09:28**; LOO until **09:29:30**; opening-cross orders modifiable or cancellable only before **09:25**.

**The open, 09:30.** Fastest pace of the day. Empirically the intraday volume curve is **U-shaped** — heavy at open and close, trough at midday — driven by information trading at the open and rebalancing into the close; on high-volume days it deforms toward an inverted J [37].

**Midday lull, ~11:30–14:00.** Volume trough. What changes is *what the trader looks at*: the sales trader is calling ~35 accounts and working the axe list [30]; the execution trader is monitoring algo progress against the expected volume curve (`AVAT`, remaining balance vs expected) rather than clicking [1].

**Run into the close, 15:00–16:00.** The highest-information window of the day.

*NYSE* [20]: **15:50** is the cutoff for MOC/LOC entry, at which point the **MOC/LOC Significant Imbalance** is published. After 15:50, MOC/LOC can be entered **only on the contra side** of that imbalance until 16:00, and **cannot be modified or cancelled at all**. From 15:50 until the close, an informational imbalance is disseminated **every 1 second if different from the previous publication**, containing "the paired quantity, unpaired quantity, total imbalance quantity, closing only interest price, and continuous book clearing price." Closing-auction-only order types include the **Closing D Order** (floor-broker-only, discretionary to an undisplayed price) and the **Closing Offset (CO)** order, which "executes only against the opposite side of an imbalance; never adds to an imbalance" and yields to all other interest. NYSE publishes a regulatory closing imbalance in any symbol with an imbalance of at least **500 round lots (generally 50,000 shares)**.

*Nasdaq* [21]: NOII from **15:50** — every 10 seconds until 15:55, then **every 1 second** from 15:55–16:00 with near/far indicative clearing prices added. **MOC cutoff is 15:55**, not 15:50. LOC must be received before **15:58**. Closing-cross orders modifiable or cancellable only before **15:50**. Imbalance-Only (IO) orders exist for the closing cross.

**Two exchanges, two cutoffs.** A simulator with one global 15:50 MOC cutoff is modelling NYSE only.

**Why the close matters numerically:** closing auction market share reached **9.13% of consolidated equity volume** at end-2024, with a Q2 2024 record of **9.44% of total notional**; exchanges matched roughly **$50bn of notional per day** in the close; and for S&P 500 names the closing auction has grown from ~4% of daily volume eight years ago to **more than 10%** [22][23]. The opening auction is far smaller — one study puts NYSE's opening auction near 1.6% of daily volume against ~6.2% for its close [37].

**Post-close, 16:00–20:00.** Extended-hours to 20:00 [21]. On the desk: P&L sign-off and the **P&L explain** reconciliation; buy-side runs post-trade TCA and files best-ex evidence [1][2].

---

## 5. Colour and information-design conventions

**Red/green is a locale setting, not a law.** LSEG Workspace's own service description lists, among first-time profile settings, "**Instrument movement selection** — This governs the colour templates for instrument movement... You can select from four templates: **American, European and Asian 1 & 2**" [31]. Separately, "Colour theme — Select from either a light or a dark theme" [31]. The underlying divergence is real: green-up/red-down in the US and Europe, red-up/green-down in mainland China, Japan, Korea and Taiwan, where red carries luck and prosperity; research finds mainland Chinese subjects implicitly associate red with up and green with down, while Hong Kong subjects — trading under the Western convention locally — hold a weaker red-gain association [38]. Build the convention as a config flag.

**Depth-side colour on a ladder is a separate convention from up/down colour.** CQG colours bid-side DOM sizes **green** and offer-side sizes **red** regardless of price direction [15]. So on a real ladder red and green mean *side*, while on a quote screen they mean *direction*. A sim using one palette for both loses information.

**Tick change is shown by arrows and transient highlight, not just colour.** CQG's price column carries a **last-trade indicator with arrows** showing whether the last trade moved up or down versus the previous, last traded volume adjacent, and **recent-trade-sequence circles whose size encodes recency** — "the larger the circle, the most recently that price was traded" [15]. Session extremes are drawn as **a green line at the high and a red line at the low**; average fill price can be a line, shading, or both [15]. **(inference)** The classic "flash on tick" — brief background highlight decaying over ~0.5–1s — is universal on quote monitors but no vendor spec for its exact duration was found; implement it, don't claim a number.

**Working orders and position are rendered in the ladder, not a separate list.** CQG shows working buy-order counts to the left of the position and sell counts to the right of OTE, plus a jump-to-order scroll marker when they scroll out of view [16]. TT adds average price of open position and **EPIQ**, an estimate of your place in the queue at your price level [14]. Queue position is a real, displayed quantity — worth modelling, since in a price-time book it is most of what determines whether a passive order fills.

**Watermarks as a mode indicator.** CQG repeats a watermark every fourth row showing current order size, Buy/Sell, and LMT/STP mode [15]. Solves "what will this click do" without a modal dialog. Cheap to copy; high realism.

**Why dense monospaced tables.** **(inference — reasoned, not sourced to a design document.)** (1) Tabular figures make digits align so the *shape* of a number is readable without parsing it, which is what lets a trader see a size change peripherally; (2) at fixed pitch, price and size columns stay aligned as values change width, so nothing reflows and the eye's saved position stays valid; (3) screen real estate is the binding constraint when six panes must be visible at once, and the alternative to density is scrolling — the one interaction a trader cannot afford. Bloomberg's black-background, amber-and-white fixed-pitch grid is the archetype, but no published Bloomberg design rationale was found — do not attribute a reason Bloomberg never gave.

---

## How this connects to the wiki

- **Strengthens:** [[sales-and-trading]] — currently a stub whose "fill as sources land" list names "desk types… buy-side vs sell-side differences… recent shifts (electronification)." This brief supplies the equities desk-type taxonomy (CRB / high-touch / low-touch / program), the buy-side counterparty, and the electronification evidence (Bloomberg exiting sell-side equities OMS; broker wheels; algo selectors). Promote from `stub` to `draft` on ingest.
- **Strengthens:** [[finance-career]] — the "measured on" table is the concrete answer to what an S&T seat is graded on.
- **Strengthens:** [[prospect-theory]] — blind principal bid selection is a documented real-money application of prospect theory in institutional equity trading [25]. A genuine bridge between the psychology thread and the finance thread.
- **Extends:** [[intelligence-to-profit-conversion]] and [[tradelens]] — P&L explain (market moves / new trades / fees / funding) is the pre-existing human institution those LLM-agent-attribution papers are re-deriving. Worth a cross-link noting the lineage.
- **New pages worth writing:** [[cash-equities-desk]] (four seats, who talks to whom, what each is measured on); [[market-microstructure]] (auctions, tick regimes, MPID/Level 2 vs full depth, queue position, U-shaped volume); [[transaction-cost-analysis]] (arrival / VWAP / TWAP / PWP / IS / reversion, and why VWAP is self-referential for large orders); [[oms-vs-ems]]; [[closing-auction]] (the NYSE/Nasdaq timetable divergence plus the ~9% volume share — date-stamp it, it has a shelf life); [[trading-simulator]] as an entity hub so future briefs have somewhere to attach.

## Where we're uncertain

- **Bloomberg mnemonics.** `QR`, `VAP`, `BLOT`, `IOIA`, `MSG` are widely repeated but unconfirmable from a Bloomberg-published page. Everything in the verified table came from Bloomberg's own PDF or product pages. Five minutes at a terminal at Seton Hall settles it permanently.
- **The trading-analytics fact sheet is dated 2018.** `TP`, `AVAT`, `IGPO`, `VENU`, `ALGO` may have been renamed since. `BTCA <GO>` is independently confirmed current [2].
- **Multi-monitor allocation is inference.** Vendor console specs establish 2+2/3+3/4+4 arrays; the per-screen assignment is mine.
- **The Vault sales-trader day is pre-2008** (references Lehman). The 06:30 arrival and 07:15 morning call are corroborated; the rest is period colour.
- **BNP Paribas' IOI policy PDF was unreachable** (timeout). Next pass.
- **Nasdaq NOII frequency was reported inconsistently** by secondary sources (one said every 5 seconds pre-open). Resolved against Nasdaq's own FAQ [21] — 10s then 1s — but a 2021 SEC rule filing on NOII dissemination exists that was not read, so the current state could differ from the FAQ's vintage.
- **Tick-size regime is in flux.** Half-penny ticks scheduled for the first business day of November 2026 [35]; further extension possible.
- **No primary-source screenshot of a bank's internal MM GUI.** Banks don't publish those. Every ladder/blotter detail here comes from third-party platforms (TT, CQG, DAS) or vendor OEMS marketing. Legitimate evidence for *what a screen contains*, but not the same as having seen a Goldman cash equities blotter.

## If Kenneth wants to push further

1. **"What is the minimum viable market-making model that makes the sell-side seat a real game?"** — a second pass on Avellaneda–Stoikov [36] plus the Fed desk-limits paper [33] would give the actual inventory-skew formula and a defensible risk-limit rule, so the MM seat has a *correct* answer to be measured against rather than vibes.
2. **"What exactly does an order look like on the wire?"** — a FIX-message-level pass (NewOrderSingle 35=D, ExecutionReport 35=8, OrderCancelReplaceRequest 35=G, plus tags 39/150/151/14/6) would let the blotter be generated from a real message stream. The single change that would make the sim's internals structurally rather than cosmetically correct — and a genuinely useful thing to have built when interviewing for an S&T seat.

## Sources

Accessed 2026-09-05. Tiers: **primary** (original work, vendor/exchange/regulator publication, employer posting), **trade** (established journalism, teaching material, secondary scholarship), **scraped** (aggregator / blog / forum / Wikipedia).

1. **Bloomberg — "Bloomberg's Trading Analytics" fact sheet (PDF, ©2018).** https://data.bloomberglp.com/professional/sites/10/2-Trading-analytics.pdf — verified source for `TCA`, `BTCA`, `TP`, `AVAT`, `VWAP`, `ALGO`, `RBLD`, `IGPO`, `VENU` and the pre/in/post-trade workflow; 800-firm/10-year peer universe. Primary.
2. **Bloomberg — Transaction Cost Analysis (BTCA) product page.** https://professional.bloomberg.com/products/trading/trade-analytics/btca/ — 250+ benchmarks, 800+ firm peer network, `BTCA <GO>` access. Primary.
3. **Bloomberg — EMSX API Server fact sheet (PDF) and Execution Management product page.** https://data.bloomberglp.com/professional/sites/10/2-EMSX-Fact-Sheet.pdf ; https://professional.bloomberg.com/products/trading/execution-management-system/ — EMSX capabilities, blotter analytics, broker/destination counts. Primary.
4. **Bloomberg press — "Bloomberg Streamlines Equity Derivatives Price Discovery on the Terminal," 1 June 2026.** https://www.prnewswire.com/news-releases/bloomberg-streamlines-equity-derivatives-price-discovery-on-the-terminal-302786061.html — Options IOI `{IOIO <GO>}`; NLP over Instant Bloomberg chat rooms. Primary.
5. **UT Dallas JSOM — "Bloomberg Common Commands" (PDF).** https://bpb-us-e2.wpmucdn.com/sites.utdallas.edu/dist/8/1090/files/2021/03/bloomberg_commands.pdf. Trade.
6. **NYU Libraries — Bloomberg Guide, Popular Commands.** https://guides.nyu.edu/bloombergguide/popular-commands. Trade.
7. **Corporate Finance Institute — Bloomberg functions list.** https://corporatefinanceinstitute.com/resources/equities/bloomberg-functions-shortcuts-list/. Scraped.
8. **Univ. of Delaware Lerner — Bloomberg Functions List.** https://lerner.udel.edu/seeing-opportunity/bloomberg-functions-list/. Scraped.
9. **Databento Microstructure Guide — "What is an order management system (OMS)?"** https://databento.com/microstructure/oms. Trade.
10. **Limina — Guide to Execution Management System (EMS).** https://www.limina.com/blog/execution-management-system-ems. Trade (vendor).
11. **A-Team Insight — "Bloomberg Plans to Withdraw SSEOMS and Exit the Equities OMS Market," 2 May 2019.** https://a-teaminsight.com/blog/bloomberg-plans-to-withdraw-sseoms-and-exit-the-equities-ems-and-oms-market/. Trade.
12. **ION — "ION wins Best Sell-Side OMS at Capital Markets Technology Awards APAC 2025."** https://iongroup.com/press-release/markets/ion-wins-best-sell-side-oms-at-capital-markets-technology-awards-apac-2025/. Primary (vendor).
13. **Charles River Development — Charles River Trader (OEMS).** https://www.crd.com/solutions/charles-river-trader. Primary (vendor).
14. **Trading Technologies — MD Trader help library.** https://library.tradingtechnologies.com/trade/mdt-overview.html — static price ladder; EPIQ, LTQ, VAP columns; keyboard-trading section. Primary (vendor).
15. **CQG — "Setting DOMTrader Display Preferences" (PDF).** https://www.cqg.com/sites/default/files/archive/docs/Instructions/DOMTrader_Columns_Function_Buttons.pdf — the most detailed ladder-design source here. Primary (vendor).
16. **CQG Help — "DOMTrader Ladder" and "Placing Orders on DOMTrader."** https://help.cqg.com/cqgic/25/Documents/domtraderladder.htm ; https://help.cqg.com/cqgic/25/Documents/placingordersondomtrader.htm. Primary (vendor).
17. **DAS Inc. — DAS Trader User Manual (PDF).** https://dastrader.com/wp-content/uploads/2020/07/DASTRADER-USER-MANUAL.pdf — montage anatomy, arrow-key hotkey semantics, full Position/Account/Order column lists incl. Max Total Loss hard block. Primary (vendor).
18. **Nasdaq — TotalView and Level 2 specifications.** https://www.nasdaq.com/articles/data/nasdaq-totalview ; https://www.nasdaqtrader.com/content/technicalsupport/specifications/dataproducts/Level2Specification.pdf. Primary.
19. **Databento Microstructure Guide — MPID.** https://databento.com/microstructure/mpid. Trade.
20. **NYSE — "NYSE opening and closing auctions" fact sheet (PDF, ©2024).** https://www.nyse.com/publicdocs/nyse/markets/nyse/NYSE_Opening_and_Closing_Auctions_Fact_Sheet.pdf. Primary.
21. **Nasdaq — "The Nasdaq Opening and Closing Crosses" FAQ (PDF).** https://nasdaqtrader.com/content/productsservices/trading/crosses/openclose_faqs.pdf. Primary.
22. **Rosenblatt / RBLT — "US Securities Volumes: 2024 Year-In-Review."** https://www.rblt.com/market-structure-reports/us-securities-volumes-2024-year-in-review. Trade.
23. **BMLL — "Into the Close: Unpacking U.S. Closing Auction Dynamics."** https://www.bmlltech.com/news/market-insight/into-the-close-unpacking-u-s-closing-auction-dynamics-and-the-impact-of-the-russell-reconstitution. Trade.
24. **J.P. Morgan — job posting, "Central Risk Book Trader / Program Trading Risk — APAC — Analyst."** https://careers.massfintechhub.com/companies/j-p-morgan-3/jobs/39463477-central-risk-book-trader-program-trading-risk-apac-analyst. Primary (employer).
25. **Traders Magazine / Portfolio Management Research / ScienceDirect — principal vs agency program trading and blind principal bids.** https://www.tradersmagazine.com/news/principal-blind-bidding-in-portfolio-trading/ ; https://www.pm-research.com/content/iijtrade/1/4/6 ; https://www.sciencedirect.com/science/article/pii/S1044028323000017. Trade / primary (journal).
26. **Coalition Greenwich — "Broker Vote Mechanics."** https://www.greenwich.com/equities/broker-vote-mechanics-valuing-sell-side-research-and-compensating-brokers. Trade.
27. **BNP Paribas — "Indications of Interest and Trade Advertisements" policy (PDF).** https://globalmarkets.cib.bnpparibas/app/uploads/sites/4/2022/11/indications-of-interest-and-trade-advertisements.pdf — **UNREACHABLE this pass (timeout).** Primary (unread).
28. **IPC — Unigy Pulse hoot/intercom page; Wikipedia — Trading turret / Hoot-n-holler.** https://www.ipc.com/trading-communications-systems/pulse/ ; https://en.wikipedia.org/wiki/Trading_turret ; https://en.wikipedia.org/wiki/Hoot-n-holler. Primary (vendor) + scraped.
29. **Symphony — "Symphony's Mid-2025 Recap."** https://symphony.com/insights/blog/symphony-mid-2025-review/. Primary (vendor).
30. **Vault — "A Day in the Life: Equities Sales-Trader."** https://legacy.vault.com/equities-sales-trader/day-in-the-life-of — **pre-2008 (references Lehman)**. Trade.
31. **LSEG — "LSEG Workspace Service Overview" (PDF).** https://www.lseg.com/content/dam/data-analytics/en_us/documents/support/workspace/service-description.pdf — verbatim four instrument-movement colour templates. Primary (vendor).
32. **Bloomberg LP — "A look back: The Bloomberg Keyboard"; WU Vienna — Bloomberg Keyboard 4 (Starboard) guide (PDF).** https://www.bloomberg.com/company/stories/look-back-bloomberg-keyboard/ ; https://www.wu.ac.at/fileadmin/wu/s/library/databases_info_image/Bloomberg_Keyboard4.pdf. Primary (vendor) + trade.
33. **Federal Reserve — FEDS working paper, "Risk-Averse Dealers in a Risk-Free Market: The Role of Trading Desk Risk Limits" (2025).** https://www.federalreserve.gov/econres/feds/files/2025034pap.pdf. Primary.
34. **NYSE — "Market Makers in Financial Markets / The NYSE DMM Difference," Poser, Sept 2021 (PDF).** https://www.nyse.com/publicdocs/nyse/NYSE_Paper_on_Market_Making_Sept_2021.pdf — DMM book-layering; DMMs responsible for opening, closing and reopening auctions. Primary.
35. **SEC — "Tick Sizes, Access Fees, and Transparency of Better Priced Orders" fact sheet; SEC press release 2025-130 (exemptive order).** https://www.sec.gov/files/rules/final/2024/34-101070-fact-sheet.pdf ; https://www.sec.gov/newsroom/press-releases/2025-130-sec-issues-exemptive-order-regarding-compliance-certain-rules-under-regulation-nms. Primary.
36. **Avellaneda, M. & Stoikov, S. — "High-frequency trading in a limit order book" (2006 preprint; Quantitative Finance, 2008).** Primary.
37. **arXiv 2505.08180, "Forecasting Intraday Volume in Equity Markets with Machine Learning"; arXiv 1802.01921, "Dynamical regularities of US equities opening and closing auctions"; SSRN 4792199.** Primary (preprint).
38. **"Up or Down? How Culture and Color Affect Judgments."** https://www.researchgate.net/publication/256252646_Up_or_Down_How_Culture_and_Color_Affect_Judgments. Trade.
39. **FIX Trading Community — FIXimate, ExecType (tag 150) and OrdStatus (tag 39).** https://fiximate.fixtrading.org/en/FIX.Latest/cds150.html. Primary.
40. **Bloomberg — "Using Transaction Cost Analysis to facilitate Trader-PM collaboration."** https://www.bloomberg.com/professional/insights/trading/using-transaction-cost-analysis-to-facilitate-trader-pm-collaboration/. Primary.

### Triangulation notes

- **OMS vs EMS**: [9], [10], [13] converge on the same axis set (lifecycle vs execution; PM/middle-office vs trader; off vs on the latency-critical path) and all note convergence into the OEMS. No disagreement.
- **Closing auction volume share**: [22] gives 9.13% of consolidated volume and ~$50bn/day; [23] gives a Q2 2024 record of 9.44% of notional and >10% for S&P 500; [37] gives ~6.2% for NYSE alone. Consistent once *consolidated* is separated from *single-venue* and *all names* from *S&P 500*. The spread is definitional, not a conflict — but a sim should pick one definition and label it.
- **Auction cutoff times**: NYSE [20] and Nasdaq [21] genuinely differ (15:50 vs 15:55 MOC cutoff; 1s-from-15:50 vs 10s-then-1s cadence). A real market-structure divergence, not a sourcing error. Secondary sources reporting a single "3:50 MOC cutoff" are describing NYSE and generalising wrongly.
- **Ladder colour semantics**: CQG [15] colours *depth* green/red by side; LSEG [31] colours *movement* green/red by direction, configurable by locale. Two different uses of the same two colours on the same floor. Both vendor-verified; the tension is a design fact.
- **Bloomberg mnemonics**: the ten verified appear in Bloomberg's own PDF [1], cross-checked against [2] and [4]. The disputed set appears only in aggregators [7][8] and forums — hence the explicit unverified flag.

---

## What my simulator is missing, ranked

Ranked by desk-realism gained per unit of build effort. Current layout: price chart, time & sales, headlines, depth ladder, control panel.

### Tier 1 — build first; high realism at low-to-moderate cost

**1. Kill the control panel. Replace it with hotkeys + click-on-ladder.** *Effort: low. Realism: maximum.* Sliders and buttons are the single biggest tell that a trading UI was built by someone who has not used one. Minimum viable: click bid column = buy limit at that level, click ask column = sell limit; CTRL toggles limit/stop [16]; arrow keys adjust size and price with the bid/ask asymmetry DAS uses [17]; a configurable hotkey map with a persistent "cancel all" key. Add CQG's **watermark** repeating every fourth row — current size, Buy/Sell, LMT/STP — so the mode is always visible [15].

**2. A blotter with FIX-correct order state.** *Effort: low-moderate. Realism: maximum.* Two panes: working orders and fills. Columns from [17]: X-to-cancel, Status, Symbol, Side, Qty, **Open**, Price, Route, Type, Time, TIF, OrderID, **Display (reserve)**. Drive state off OrdStatus/ExecType as separate fields, not one mutating status string [39]. A desk is organised around its blotter; a sim without one has no memory.

**3. Working orders drawn *inside* the ladder, plus queue position.** *Effort: low. Realism: high.* Working buy counts left of the position row, sell counts right, and a jump-marker when they scroll out of view [16]. Add an EPIQ-style queue-position estimate [14] — in a price-time book, queue position is most of what determines whether a passive order fills, and it is the mechanic that makes market making a real decision rather than a spread-width slider.

**4. Position / P&L / risk pane with a limit that actually blocks.** *Effort: low-moderate. Realism: maximum for the MM seat.* Net shares, avg cost, realized, unrealized, day-unrealized vs prior close, market value, VWAP [17]. Then the part that matters: a **max-loss / max-position rule that rejects new orders when breached**, exactly as DAS does ("when max total loss reached, no new orders are allowed") [17]. The Fed's finding that traders de-risk as they approach limits [33] is only reproducible if the limit exists and bites.

**5. Auction machinery with an imbalance feed.** *Effort: moderate. Realism: maximum for the closing phase.* The highest-value single feature in the list, because it turns the last ten minutes into a distinct game. Implement the Nasdaq NOII field set literally — Current Reference Price, Paired Shares, Imbalance Shares, Imbalance Side (B/S/N/O), Near and Far Indicative Clearing Price — published from 15:50, 10s cadence to 15:55 then 1s [21]. Add MOC/LOC order types with the correct cutoff for the venue modelled [20][21]. ~9% of daily volume prints in that window [22].

### Tier 2 — moderate effort, real payoff

**6. Order arrival as a message, not a spawn event.** *Effort: moderate. Realism: high — it is the whole difference between the two seats.* Buy-side: the PM's order arrives with a timestamp that becomes the **arrival price**, and that timestamp is the scoreboard. Sell-side: the client's request arrives as free-text chat in an IB-style pane to parse and respond to. Bloomberg's June 2026 Options IOI exists precisely because this information lives as unstructured chat [4]. A chat pane that generates orders is more faithful *and* cheaper than a modal dialog.

**7. TCA scorecard at session end.** *Effort: moderate.* Slippage in bps vs **arrival**, **interval VWAP**, **TWAP**, and **close**; plus %ADV, realised participation rate, 5-minute reversion [40]. Show the VWAP self-reference problem explicitly — when the user's own fills are >X% of interval volume, flag the benchmark as contaminated. That warning teaches more than the number.

**8. Expected-volume curve driving the schedule.** *Effort: moderate.* An `AVAT`-style U-shaped profile [37][1] with a "remaining balance vs expected volume" readout. Without it the midday lull cannot feel different from the open, and the buy-side seat has nothing to plan against.

**9. Multi-symbol market monitor.** *Effort: moderate.* A `MOST`-style most-active / advancers-decliners list and an `IMAP`-style sector heatmap [5][8]. One symbol is a chart; a market monitor is a desk.

**10. Order/route/fill overlay on the intraday chart.** *Effort: low-moderate. Realism: high.* Bloomberg's `IGPO <GO>` [1]. Own fills plotted on the price line, sized by quantity, coloured by side, with arrival marker and VWAP line. Cheapest way to make the chart stop being decorative.

**11. Level 2 montage with named participants** (sell-side seat). *Effort: moderate.* MPID-tagged quotes rather than anonymous aggregated depth [18][19][17]. It changes the decision: you are no longer trading against a size, you are trading against a *counterparty* with a reputation — the texture a futures ladder lacks.

### Tier 3 — polish; low effort each, cumulative effect large

**12. Tick-flash and last-trade arrows on the price column.** Up/down arrow vs previous trade, transient highlight, session high/low lines, average-fill-price line [15].

**13. Colour convention as a setting.** American / European / Asian templates, as LSEG ships [31].

**14. Dense monospaced tabular layout with no reflow.** Tabular figures, fixed column widths, no animated number transitions. *(Design inference.)*

**15. Alerts with triggers.** Price/imbalance/news alerts firing visual and audible notification, optionally arming a predefined order [17]. How a real trader covers eight symbols with two eyes.

**16. A 07:15 squawk.** A scripted morning-call drop listing the day's axes and the calendar [30][28]. Almost free, and it sets the day's narrative — what makes a trading day feel like a day rather than a random walk.

### Deliberately not recommended yet

- **Venue/route selection with per-venue fee-rebate economics.** Real [3][13], but high complexity and low pedagogical return until Tier 1 exists.
- **Half-penny tick regime.** Do build tick size as a per-symbol parameter rather than a constant [35], but do not model the TWAQS assignment test yet — compliance is November 2026 and could move again.
- **Broker wheel / algo selector** for the buy-side seat [1][13]. Correct, but only makes sense once TCA scoring exists to judge the wheel's output.
