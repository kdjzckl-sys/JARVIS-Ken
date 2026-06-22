# Connect your phone to JARVIS — the free email channel

The zero-cost way to text JARVIS from your phone: use your phone's native **Mail**
app. You email a dedicated mailbox JARVIS owns; the daemon polls it over IMAP,
runs your message through the same orchestrator as voice, and replies to you
over SMTP. No new app, no tunnel, no inbound exposure, $0.

- **Latency:** ~20s (IMAP poll), not instant.
- **Security:** two gates — a From-address allowlist, and a DMARC/SPF check on
  the sender (anti-spoof, since email From is forgeable). Fail-closed.
- **Why a dedicated mailbox, not astanwa@:** JARVIS reads the mailbox's whole
  INBOX and replies *as* it. Pointing it at your personal Gmail would let it read
  all your mail and reply from your identity. So it gets its own throwaway inbox.

---

## What only you can do (3 steps, ~5 min)

1. **Create a dedicated Gmail** — e.g. `jarvis.kenneth@gmail.com`. This is the
   mailbox JARVIS owns. Don't reuse `astanwa@gmail.com`.
2. **Turn on 2-Step Verification** on that account
   (myaccount.google.com → Security). App Passwords require it.
3. **Generate an App Password**: myaccount.google.com/apppasswords → name it
   "JARVIS" → copy the 16-character password (shown once).

Then hand me the 16-char app password (or paste it into `jarvis-voice/.env`
yourself as `JARVIS_EMAIL_PASSWORD=...`) and tell me the mailbox address.

## What I wire once you do (already staged)

- `jarvis-voice/.env`: `JARVIS_EMAIL_PASSWORD=<the 16-char app password>`
- `jarvis-voice/config.yaml` → `email:` block:
  - `address: "jarvis.kenneth@gmail.com"`  ← the dedicated mailbox
  - `allowed_senders: ["astanwa@gmail.com"]`  ← already set; the address your
    phone sends FROM. Add more if you mail from iCloud etc.
  - `enabled: true`
- Restart the `JarvisVoice` daemon (or let the watchdog revive it).

IMAP/SMTP hosts are already set for Gmail (`imap.gmail.com` / `smtp.gmail.com`).

## Using it from your phone

Email the dedicated mailbox from an allowed address. **Subject is ignored — the
body is the message.** Examples that route through the orchestrator:

- "what's my top 3 today"
- "park alt-ego"
- "dispatch mercedes: scan real estate AI gaps"
- "capture: idea — gamified onboarding for Astra"

JARVIS replies in-thread. Converse modes (`decide` / `coach`) stay voice-only.

## Notes

- `config.yaml` is gitignored (machine-local), so the live address + enable flag
  live on the box, not in the repo.
- If a reply never arrives: check the From address is on `allowed_senders`, that
  the app password is the 16-char one (not your account password), and
  `runtime/` logs for the email poller.
