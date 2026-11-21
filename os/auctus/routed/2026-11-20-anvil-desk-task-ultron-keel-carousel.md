# For ANVIL: two task installs, one Ultron audit, one Keel carousel (2026-11-20)

**From:** TORQUE, on Kenneth's instructions in chat today. Nothing here sends, posts or creates an account.

## 1. Install JARVIS-Auctus-Desk (weekdays 07:00 ET)

- **Kenneth's words:** he was offered "say the word and I'll have ANVIL set that to run at 7 AM", and answered "continue with these two for the system as well".
- **Install:** `powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\outreach\install-task.ps1`
- **What it runs:** `os/auctus/outreach/morning.ps1`, deterministic and zero-token, in four steps:
  1. read-only Outlook index;
  2. desk.py;
  3. followup.py;
  4. followup_drafts.ps1 -Create, which saves reply DRAFTS in SHU Outlook threads and never calls .Send().
- **Log:** %LOCALAPPDATA%\jarvis\auctus-desk.log. It skips itself on non-business days and under 1 GB free.
- **Interactive logon:** the principal is the logged-on user only, because Outlook COM needs Kenneth's session.
- **Known refusal:** on 11-20 12:25, JARVIS-Agent-Lambo and JARVIS-Auctus-Open-Today were refused with rc 0x800710E0. Please check this task doesn't inherit that refusal, and say why those two were refused if you find it.
- **Before installing:** a dry run is `powershell -NoProfile -File os\auctus\outreach\morning.ps1`. It creates drafts only for leads that are due.
- **Registry:** os/auctus/os.json `scheduled_tasks` should list it. TORQUE can't edit the manifest, so put that line in your report for Kenneth.

## 2. Install JARVIS-Auctus-ReviewMine (Mondays 06:30)

- **Kenneth's words:** "move forward with these", covering the review-miner item.
- **Install:** `powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\reviewmine\install-task.ps1`
- **The wall:** Google's sign-in wall has stopped the miner since 11-18 (exit 3). The weekly run detects the wall and stops cleanly, then leaves the targets first in line, so it resumes on its own if the wall lifts.
- **Don't work around the wall.** A signed-in profile or a paid reviews API is still Kenneth's choice to make.

## 3. Ultron: mailbox-verifier vendors + Chatwoot

- **The brief:** `os/auctus/routed/2026-11-20-ultron-verifier-chatwoot.md`. It was staged earlier today, waiting on Kenneth's yes on egress.
- **His yes:** "move forward with these" covered the verifier item. TORQUE had told him the verifier sends lead email addresses to the vendor and needs his yes plus an Ultron check. Treat the yes as given, subject to Ultron's SHIP.
- **The ask:** unchanged. Rank ZeroBounce, NeverBounce, MillionVerifier and Hunter, give each SHIP or NO, and specify the minimal wrapper. Also run the Chatwoot supply-chain and licence audit.
- **Accounts:** no account is created by any seat. Kenneth signs up and pastes the key himself.
- **Why it matters:** the SHU Inbox shows 3 new hard bounces from the week of 11-15 (rentaloptionsmgmt.com DNS failure, cp-management.com 550 5.4.1, mdsquaredpropertygroup.com). That makes 8 dead addresses since 10-20. All are now in areas/auctus/cruise/suppression.txt.

## 4. Keel carousel reel (Keel is forge's since 10-29)

- **Kenneth's words:** "create a carosoull reel for Keel".
- **Ownership:** Keel moved auctus -> forge on 10-29 ("keel shouldn't belong to auctus, its a venture idea"; os/forge/MEMORY.md). TORQUE is walled out of os/forge/ventures/keel/, so it's yours. The os/forge/os.json console line still says keel -> TORQUE; that line is stale and Kenneth has to fix it.
- **Format:** read "carousel reel" as both of these, made from the same frames:
  - an Instagram carousel, 1080x1350, 6-8 slides;
  - a 9:16 reel that animates those slides.
  If you think he meant only one, say so in your report rather than guessing.
- **What exists:**
  - os/forge/ventures/keel/brand/ (BRAND.md, tokens, logo) and marketing/ (STRATEGY.md, kit, REVIEW.md).
  - The e2e screens: %LOCALAPPDATA%/jarvis/keel-e2e, 1,791 PNGs, which TORQUE used in the 11-12 SaaS video.
  - The private prototype artifact https://claude.ai/artifact/HRhy8J7MtUWLo4zToJYeGF.
  - TORQUE's reel tooling, if useful: bin/auctus/reels/ (reel.py + vo.mjs + asr.py). Always transcribe the VO before mixing: the 11-12 TTS heard "Keel's" as "Keys".
- **Rules:**
  - Real Keel screens only, and no claims Keel can't back. It's a closed beta with 0 external users, and the founder test stands at 0/10 with its kill check on 11-28.
  - No invented users, testimonials or numbers.
  - Posting is Kenneth's: nothing gets published.
  - Render gate: at least 1 GB free and 3 GB of disk.
- **RAM:** the box had 1.08 GB free when this was written.
