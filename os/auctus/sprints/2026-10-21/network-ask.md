# Network ask: send tonight (Wed 10-21), by text, one person at a time

Who gets it: people who already know you and either own a business or know someone who does. That means family friends, parents of friends, your old bosses, Seton Hall people with family businesses, and anyone who has ever said "if you need anything." Don't send it to Primerica contacts. That's a separate lane and mixing the two burns both.

Target 30 sends. These are drafts, so you send them, and change the first line so each one sounds like you talking to that person.

---

**A. To someone who owns a business**

> Hey [name], quick one. I'm doing free 20-minute calls this Friday and Saturday with owners, looking at one workflow that eats your team's week and telling you honestly if it's worth automating. No pitch if it isn't. Would you take one? Fri 2:00 or Sat 11:00 work?

**B. To someone who knows owners**

> Hey [name], small ask. I'm doing free 20-minute workflow calls this Friday and Saturday for owners of 5-50 person businesses. Anyone come to mind who'd be open to it? I'll keep it to 20 minutes and tell them straight if there's nothing worth fixing.

**C. When they name someone**

> Thanks, really appreciate it. Mind sending them my number, or a quick group text? Easier coming from you than cold from me.

---

Log each send and each reply as a row in `areas/auctus/lambo/log.csv` with event `note` and source `network`. A booking from this lane goes to `inbound.py` with channel `network`.
