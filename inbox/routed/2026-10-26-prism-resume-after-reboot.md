# PRISM: resume after the 23:04 reboot (Mon 10-26)

**Kenneth (10-26, ~23:24):** "Continue all the threads/powershells that you were working on before you shut down, continue them & resume them under the OS's they were working under with the agents, memory, context working"

The box rebooted at 23:04. Your last writes were around 16:20-16:26 (the stock reel family builds plus `os/altego/MEMORY.md`). Verify against disk first. Prior briefs still hold: `inbox/routed/2026-10-26-prism-resume-since-fri.md` and the PRISM section of `inbox/routed/2026-10-26-kenneth-answers.md`.

## Thread 1: Resend paste list (NOT written yet, JARVIS checked)
Kenneth is creating the Resend account, key and domain. Write him the exact 3-step paste list: `RESEND_API_KEY` + `AUTH_MAIL_FROM` on the Render backend env, then the DNS records (DKIM/SPF/MX) on alt-ego.org, then a verify step. Route it through ultron before he uses it, since it turns on email sign-in. The generic version in `os/altego/beta-launch/MONDAY-CHECKLIST.md` (10-04) says "yourdomain"; make this one specific.

## Thread 2: stock-footage reel family, full renders blocked
Built: `os/altego/reels/2026-10-26-hero-blocks`, `-warrior-weight`, `-lover-period` (template `os/altego/reels/2026-10-26-loom-runway/reel-template/build`). The full renders were blocked on RAM and disk at 16:40. The reboot freed disk (9.7 GB), but RAM is still ~350 MB free. **Render only once free RAM is over ~1.5 GB, one reel at a time.** Kenneth still has to pick per lane from `stock/SHORTLIST.md`. Don't render all three before he picks.
- Free open-model video (LTX) is below his bar ("they look horrible"). Don't offer it again.

## Thread 3: ep24 / ep41
Kenneth posts ep24 himself. Have ep41 staged for the next day. Track the numbers per template from ep24 onward, under `decisions/2026-10-26-reels-autopost-after-proven-template.md`.

## Standing
No Anthropic key: the AI-read eval stays off. Don't ask again this week. Propose a $0 path to the accuracy problem if there is one.
