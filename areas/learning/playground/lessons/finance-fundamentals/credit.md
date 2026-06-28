# Credit & structured products

Lend money to a company instead of the government and you face a new risk the government doesn't have: they might not pay you back. **Credit** is the market that prices that risk — the chance of default, and what you recover if it happens. This builds straight on Fixed Income: a corporate bond is a government bond plus a default premium, and that premium is the whole game.

## The credit spread — and why it exists

A risk-free government bond yields, say, 4%. A company's bond of the same maturity yields 6%. That extra **2% (200 basis points) is the credit spread** — the compensation lenders demand for taking on default risk.

The spread exists to cover an expected loss. Two ingredients drive it:

- **Probability of default** — how likely the borrower fails to pay.
- **Recovery rate** — if they default, how many cents on the dollar you get back (bondholders rarely lose everything; they have a claim on the company's assets). The flip side, `1 − recovery`, is your **loss given default**.

A useful first-principles approximation:

```
Credit spread ≈ probability of default × (1 − recovery rate)
```

The spread is the market charging you, in yield, for the average loss it expects you to eat. Riskier borrower → higher default probability → wider spread → higher yield. And because price and yield move inversely (from the Fixed Income lesson), when a company's credit deteriorates and its spread *widens*, its existing bonds *fall* in price — even if rates haven't moved at all. That's **credit risk**, distinct from the interest-rate risk duration measures.

## HY vs IG — the great divide

Rating agencies sort borrowers by creditworthiness, and the market splits at one line:

- **Investment grade (IG)** — strong credits (rated BBB−/Baa3 and above). Low default risk, tight spreads — think tens to low-hundreds of basis points.
- **High yield (HY)** — weaker credits below that line (BB+ and down), also called "junk." Higher default risk, wider spreads — hundreds of basis points and up, blowing out in stress.

The two trade as different worlds. IG behaves more like rates (interest-rate-sensitive, default a remote worry); HY behaves more like equity (you're really betting on the company surviving). When spreads widen across the board, it signals the market pricing in more defaults — a recession warning that credit desks watch as closely as any equity index.

## A worked example — pricing the spread

A 5-year corporate bond has an estimated **3% annual default probability** and, in default, a **40% recovery rate**. Roughly what spread should it pay over the risk-free bond?

```
Loss given default = 1 − 0.40 = 0.60
Credit spread ≈ default probability × loss given default
             ≈ 0.03 × 0.60
             ≈ 0.018 = 1.8% = 180 basis points
```

So this bond should yield ~180bp over the equivalent government bond just to break even on expected losses — anything *less* and you're not being paid for the risk; anything *more* and you're earning a premium (for bearing the uncertainty and illiquidity on top of the raw expected loss). That comparison — spread offered vs spread *deserved* — is the core of credit trading.

## CLOs and tranches — the one-line intuition

You can pool hundreds of risky loans and then *re-slice the pool by who absorbs losses first*. That's a **CLO** (collateralized loan obligation) and the slices are **tranches**:

- The **equity / junior** tranche absorbs the *first* losses from defaults. Highest yield, highest risk — it gets wiped out before anyone above it is touched.
- **Mezzanine** tranches sit in the middle.
- The **senior** tranche absorbs losses *last* — only after every junior layer below has been exhausted. Lowest yield, but safe enough to earn a top rating, because a lot of the pool has to fail before it loses a cent.

The one-line intuition: **the senior tranche is protected by the junior tranches sitting beneath it as a loss buffer.** You're not changing the pool's total risk — you're redistributing *who eats losses in what order*, which lets one risky pool manufacture both a very-safe security and a very-risky one. (Done carelessly with bad correlation assumptions, this same machinery — on mortgages, as CDOs — is what detonated in 2008: the "senior" tranches turned out far less safe than their ratings claimed once defaults hit all at once.)

## Why you care (S&T)

- Credit is one of the biggest S&T businesses — IG, HY, distressed, and structured-credit desks all trade exactly this. The spread is the instrument.
- Kenny's macro and credit reads ("spreads gapped wider," "HY is screaming risk-off," "the IG-HY decompression") are this vocabulary. Spread direction is one of the cleanest reads on market stress there is.
- Interviewers probe whether you understand a spread is *compensation for expected loss* (default × loss-given-default), the IG/HY divide, and the tranche waterfall — and whether you can connect it back to the 2008 failure of those assumptions.

## You now know

- A **credit spread** is the extra yield over the risk-free rate that compensates for default risk: `spread ≈ default probability × (1 − recovery)`.
- Spread widening makes existing bonds *fall* in price (price↔yield) — **credit risk**, separate from the interest-rate risk duration captures.
- **IG** = strong credits, tight spreads, trades like rates; **HY** = weaker credits, wide spreads, trades like equity. Broad spread widening is a recession signal.
- A **CLO** re-slices a pool of risky loans into **tranches** by loss priority: the senior tranche absorbs losses *last* (protected by the junior buffer beneath it), the equity tranche *first* — same total risk, redistributed.
