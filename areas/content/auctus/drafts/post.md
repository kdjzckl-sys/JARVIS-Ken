You paid a vendor's list-price rate for eight months after your own purchase volume had already crossed their contract's next discount tier, because half of that volume was posting to a second vendor record for the same company.

Someone set up a new vendor record two years ago instead of finding the existing one left over from before that vendor's name change. Every purchase order after that point posted to whichever record the buyer happened to pick. Combined spend crossed the 250-unit-per-quarter discount tier in month three. Accounts payable never saw it, because neither record on its own ever crossed the line.

They thought they had a pricing problem. They had a vendor-master problem.

Nobody reconciles vendor records against each other before a contract renewal, only within a single record. The rate schedule was sitting in the same contract PDF both records were billing against, printed in black and white, the whole time. Fourteen purchase orders posted at the higher rate before the two records ever got compared side by side, and the discount schedule itself never got any harder to read in that stretch. Every one of them would have qualified for the lower tier the day volume combined.

We built a vendor-consolidation agent that matches vendor records by tax ID and remit-to address, flags a split before the next PO cuts against it, and checks combined volume against every discount tier in the contract.

Ninety days in: overpaid spend on that one vendor relationship dropped from $19,800 to $1,200. That $1,200 is one purchase order that legitimately predates the tier crossing.

Reply "TIER" and I'll walk you through the three pieces: the tax-ID match that catches a duplicate record, the volume rollup across matched records, and the list of vendors already split in your own AP file right now.
