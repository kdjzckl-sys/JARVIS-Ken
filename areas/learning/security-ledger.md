# Security ledger — shared Ultron ↔ Vision memory

> Append-only within each section. Ultron reads this before every audit (to skip
> already-settled findings) and appends after (confirmed vulns, fixes that held,
> ruled-out false positives). Vision reads this when applying a topic to Kenneth's
> stack, to bias toward recurring weak spots over abstract theory.
>
> Format per entry: `- YYYY-MM-DD | <surface> | <class> | <status> | <one-line note>`
> Status: open | fixed | wontfix | false-positive | watch
>
> Wire 3 of the Ultron↔Vision grounded-findings wire.

## Confirmed vuln classes (Ultron found, fix shipped)

> Ultron appends here after a P0/P1 is confirmed and remediated.
> Vision reads this to anchor "how this applies to Kenneth's stack" sections.

<!-- entries land here -->

## Open risks (identified, not yet remediated)

> Ultron appends here for P1/P2 findings that need a future pass.
> Ultron reads this before each new audit — skip re-flagging anything already tracked.

<!-- entries land here -->

## Ruled-out false positives

> Ultron appends here for findings it initially raised and then confirmed are not
> exploitable in this specific context. Prevents the same non-issue surfacing every audit.

<!-- entries land here -->

## Vision-informed watches (patterns worth an Ultron pass)

> Vision appends here (via inbox.md → Wire 2) when a brief names a live surface
> and describes an active attack class. Ultron reads this at audit-start to pick
> the most pressing topic for a mini-audit if Kenneth hasn't specified one.

<!-- entries land here -->
