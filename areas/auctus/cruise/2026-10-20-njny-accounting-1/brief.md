# Cruise batch: 2026-10-20-njny-accounting-1

**Date:** 2026-10-20
**Routed by:** dyno (routing-2026-10-20-1043.md)
**Send gate status:** BLOCKED — DMARC not yet live on auctussystemsops.com (gate.config.json). MX, SPF, Google DKIM are live; add DMARC in Cloudflare before first send.
**Batch cap remaining:** 10/day; this batch is 2 messages.

---

## Lead 1: Fasten Halberstam LLP

**Decision-maker:** Efroim Fasten, Managing Partner (Tax & Consulting)
**To:** efasten@fhllp.com
**Source:** efasten@fhllp.com printed on NYC Comptroller Pre-Qualified Auditors list (Active_CPA_List-9.21.26.pdf). Dyno hand-overrode the provenance gate on this basis.
**Phone:** (212) 751-8337 x101
**Secondary ops contact:** Karolina Musialska, Director of Operations (if Fasten screens)

**Angle:** staff-manager-ratio
The firm publishes 60 staff accountants and 11 managers across 8 offices (33 Whitehall St Fl 27 NYC HQ; Brooklyn, Fresh Meadows, Inwood, South Fallsburg NY; Lakewood + Clifton NJ; Boca Raton FL). That is roughly 5.5 staff per manager. During peak the review bottleneck is the hook. No signal beyond name-only; the ratio is strong enough on its own.

**Subject:** Tax prep review across your 8 offices
**Template tag:** staff-manager-ratio
**Day/time ask:** Wednesday the 22nd at 10 or Thursday the 23rd at 2

---

## Lead 2: DDK & Company LLP

**Decision-maker:** Jeffrey S. Feinman, Managing Partner
**To:** jfeinman@ddkcpas.com
**Source:** Email verified on ddkcpas.com/staff-member/jeffrey-s-feinman/. Pattern confirmed by a second real address on the same domain (dneidle@ddkcpas.com on Comptroller list).
**Phone:** 516.277.9700
**HQ:** Jericho, NY. Second office: 1 Penn Plaza, NYC.
**Secondary contacts:** Raj Katyal (Director of IT Operations); Ellen Mege (Finance Operations Manager)

**Angle:** sister-brand-differentiation
DDKinfotech is the sister brand for managed IT/cyber. Pitch AI in DDK's own tax production workflow, not infrastructure. The framing explicitly distinguishes the two so Feinman does not route the message to DDKinfotech. Blog active (10-12-2026 post). Morison + DFK network member; no PE/merger.

**Subject:** Prep review at your Jericho office
**Template tag:** sister-brand-differentiation
**Day/time ask:** Tuesday the 27th at 11 or Wednesday the 28th at 2

---

## Pre-send checklist

- [ ] `python bin/outbound/human_voice.py areas/auctus/cruise/2026-10-20-njny-accounting-1/outbox.json`
- [ ] DMARC record live on auctussystemsops.com (Cloudflare)
- [ ] kenneth-auctus Chrome profile signed in as kenneth@auctussystemsops.com
- [ ] Both addresses confirmed absent from suppression.txt (verified: suppression list is empty)
- [ ] Batch is within daily_cap (2 messages of 10/day cap)
