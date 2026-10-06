# Cruise — First-Touch Cold Email Batch
# NJ/NY P&C Insurance Agencies — Runway Vertical

**Date:** 2026-10-06
**Channel:** Email (cruise)
**Batch ID:** 2026-10-06-njny-pc-insurance-runway
**Source:** bmw:2026-10-06-njny-pc-insurance-runway → dyno cadence routing
**Input:** Drawn from deals.json (dyno routing record wiki/raw/agents/dyno/routing-2026-10-06-0637.md was not found on disk; all four leads read from deals.json which dyno wrote on 2026-10-06)
**Status:** DRAFT — runs through bin/outbound/auctus_autosend.py → send_gate.py → human_voice.py before transmit. Nothing sent by cruise.

Vertical: independent P&C insurance agencies, NJ/NY. Four leads cleared email by dyno. Addresses:
- Benson Thomson: own-site provenance (first-party homepage)
- Newbrook: own-site provenance (first-party agency site, extension x109)
- Eidman: own-site provenance (scott@ listed on site)
- Puharic: Nationwide agent page provenance — bounce = phone-only, no replacement

HELD and not drafted (per routing brief): Allan M. Block, Merwin Paolazzi, Conklin & Kraft, LaFontaine Budd, Bogle, Rand Feuer Klein, Kaled, Blue Owl.

---

## 1) Benson Thomson Agency Inc — Jay Thomson, Principal
**Lead slug:** benson-thomson-agency-inc
**To:** JThomson@BensonThomson.com (verified, own-site provenance)
**Phone:** 973-366-0010 (call-first #1 — this email SUPPORTS the call, does not replace it)
**LinkedIn:** https://www.linkedin.com/in/jaythomson07869
**Signal:** name-only (no signal)
**Location:** Dover, NJ (Morris County)
**Angle:** family-shop-ops-layer — 105 years independent, running on experience; ops layer handles the recurring manual work each renewal cycle
**Subject:** Benson Thomson and the operations side

Jay,

Benson Thomson has been running since 1921, and you've been there since 1986. A shop that independent, that long, tends to run on experience more than on systems. Renewals, the follow-up calls, the report cycle. It works until it doesn't scale or someone key gets pulled.

I set up the operations layer for agencies like yours. The parts that run on repetition but still require a person to do them by hand each cycle. Are you around Tuesday the 13th at 10 or Thursday the 15th at 2?

Kenneth
Auctus Systems & Ops

**Word count (body + greeting + signature):** ~90 words

---

## 2) Newbrook Insurance Agency — David Levine, President
**Lead slug:** newbrook-insurance-agency
**To:** david@newbrookins.com (verified, own-site provenance — name/title/ext x109 all first-party)
**Phone:** (631) 473-7059 x109
**Signal:** name-only (no signal)
**Location:** Port Jefferson Station, NY (Suffolk County)
**Notes:** Est. 1969, site leads with personal lines — commercial depth unconfirmed. NY Part 500 applies.
**Angle:** part-500-compliance-calendar — Part 500 annual cert sits on top of the renewal calendar; each cycle is manual overhead with nothing to show for it except the signature
**Subject:** Part 500 and the annual cert cycle

David,

Newbrook has been operating since 1969, and NY Part 500 annual certification is now sitting on top of the renewal calendar you already run. The incident response plan, the vendor review, the access control audit. Each one is a few hours by hand, every year, with nothing to show for it besides the signature on the cert.

I run the compliance tracking and renewal management cycle for independent agencies. Does Monday the 12th at 11 or Wednesday the 14th at 2 work?

Kenneth
Auctus Systems & Ops

**Word count (body + greeting + signature):** ~84 words

---

## 3) Eidman Agency Inc — Scott Eidman, President
**Lead slug:** eidman-agency-inc
**To:** scott@eidmanagency.com (verified, own-site provenance)
**Phone:** (845) 353-4940
**Signal:** name-only (no signal)
**Location:** Nanuet, NY (Rockland County)
**Notes:** 3rd-gen family agency est. 1950. 1,500+ business clients, 5,000+ households. 3-person commercial desk. Landlords/Lessors Risk lines. NY Part 500 vendor clause applies. BMW fit 5 — strongest lead in batch.
**Angle:** commercial-desk-renewal-volume — 3 people running 1,500+ commercial accounts; renewal cycle is about staying ahead of expirations, not underwriting; Landlords/Lessors book adds complexity worth understanding before assuming fit
**Subject:** The renewal calendar on three people

Scott,

A three-person commercial desk running 1500 business accounts means the renewal cycle is mostly about staying ahead of expiration dates, not the underwriting work. The certificate requests, the follow-up calls, the status checks. That's what fills the calendar without moving a client relationship forward.

I build the renewal tracking and client-comms layer for commercial agencies. With the Landlords and Lessors book on top of your standard lines, I want to understand the mix before assuming it fits. Are you free Tuesday the 13th at 9 or Thursday the 15th at 3?

Kenneth
Auctus Systems & Ops

**Word count (body + greeting + signature):** ~93 words

---

## 4) Puharic and Associates Inc — Adam Puharic, Principal
**Lead slug:** puharic-and-associates-inc
**To:** adam@puharicassociates.com (Nationwide agent page provenance — NOT own site. On bounce: mark phone-only, never guess a replacement address)
**Phone:** 732-655-6200
**Signal:** name-only (no signal)
**Location:** Manasquan, NJ (Monmouth County)
**Notes:** Est. 2019 — young shop, likely AMS-light. Insures 29 engineering/environmental firms. Jersey Shore Chamber Treasurer/past president. PO Box in Wall NJ on site.
**Angle:** specialty-commercial-young-shop — specialty E&P/environmental commercial niche on a 7-year-old lean shop; renewal complexity per account is high; probably still running manual
**Subject:** 29 engineering firms and the renewal book

Adam,

Insuring 29 engineering and environmental firms out of a shop you started in 2019 means the renewal cycle for each account is more complex than a standard commercial book, and you're probably still running most of it by hand. Professional liability renewals, pollution certificates, the client follow-up cycle. It compounds fast on a lean team.

I put together the renewal and account management layer for specialty commercial shops. Are you around Tuesday the 13th at 2 or Thursday the 15th at 11?

Kenneth
Auctus Systems & Ops

**Word count (body + greeting + signature):** ~84 words

---

## Gate checklist before release

- [ ] `python bin/outbound/human_voice.py areas/auctus/cruise/2026-10-06-njny-pc-insurance-runway/outbox.json` — run and confirm all 4 pass
- [ ] Suppression check: suppression.txt is empty (no addresses listed) — all 4 addresses clear
- [ ] Puharic bounce protocol confirmed in outbox notes: on bounce → phone-only, never re-guess
- [ ] Benson Thomson is call-first #1: dial Jay Thomson at 973-366-0010 before or in parallel with email
- [ ] No send verb called by cruise. Release only via bin/outbound/auctus_autosend.py

## Held (not drafted — routing brief exclusions)

Allan M. Block, Merwin Paolazzi, Conklin & Kraft, LaFontaine Budd, Bogle, Rand Feuer Klein — pattern or stale addresses; Kaled; Blue Owl.
