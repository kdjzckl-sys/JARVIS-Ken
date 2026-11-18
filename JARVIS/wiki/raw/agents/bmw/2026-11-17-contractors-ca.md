---
agent: bmw (os/auctus/leadsources, deterministic adapter run by JARVIS)
run: 2026-11-17
slug: contractors-ca
delivered: 40 verified
csv: 2026-11-17-contractors-ca.csv
---

# CA contractors with a new license, owner or principal (CSLB) (CA)

**Funnel.**
- CSLB License Master: 224,895 rows, PARTIAL, cut by the server after license 951878 (cached copy)
- CSLB Personnel: 385,203 rows, PARTIAL, cut by the server after license 1148501 (cached copy); licenses above #1,148,500 have no named principal this run
- 224,895 licenses read; 207,355 CLEAR, unexpired, mailing address in CA
- 102,878 with employees (workers' comp or a leasing firm; Exempt one-person shops, self-insured corporates and joint ventures dropped)
- 102,317 after dropping government, tribal, utility, nonprofit, national-builder and franchise names; 100,642 with a dialable non-toll-free phone
- 93,017 not already in the pipeline; 92,140 after dropping phones shared by 3+ licenses (expediters, license services, parent offices); 91,965 after dropping names also licensed from another state (multi-state operators)
- 4,255 skipped because their personnel is past the server's cut; 156 dropped as corporate (over 10 current people, 4+ RMEs or 15+ people ever on the license); 48 dropped because a current owner seat is held by a corporate parent, franchisor, public body or PE acquisition vehicle (holdco, buyer, acquisition, rollover blocker); 154 with no owner-level principal on file
- 85,924 established firms with no dated change in the last 365 days (not shipped)
- 1,428 shipped with a named principal and a dated signal: 596 new licenses, 7 ownership changes, 825 new principals; 1423 after one row per firm and per phone

**Top of the list.**
- **Care Stone Builders LLC**, Vacaville, CA: Jonathan Cadorin (Responsible Managing Member), 916-661-0323. Ownership change: 10X15 LLC became LLC Member of the license on 2026-10-20 (firm licensed since 2025); a company taking an ownership seat is often an acquisition, a roll-up or a holding-company restructure
- **C5 Plumbing And Piping Services LLC**, Stockton, CA: Caresa Campos (LLC Manager), 209-463-2517. Ownership change: Fusion Ventures Construction Group LLC became LLC Manager of the license on 2026-09-08 (firm licensed since 1989); a company taking an ownership seat is often an acquisition, a roll-up or a holding-company restructure
- **Professional Asbestos & Lead Services LLC**, Stockton, CA: Joel Leineke (Chief Executive Officer/President), 209-244-7106. Ownership change: Precizion Partners LLC became LLC Member of the license on 2026-06-12 (firm licensed since 1994); a company taking an ownership seat is often an acquisition, a roll-up or a holding-company restructure
- **Bouchard Communications INC**, North Hollywood, CA: April Porter (Chief Executive Officer/President), 818-761-2154. New principal: April Porter added as Chief Executive Officer/President on 2026-11-09 (firm licensed since 1982)
- **Ginno's Kitchen & Appliance Systems INC**, Chico, CA: Scott Dilg (Responsible Managing Officer/Chief Executive Officer/President), 530-342-2181. New principal: Scott Dilg added as Responsible Managing Officer/Chief Executive Officer/President on 2026-11-05 (firm licensed since 1992)

**Honest limits.**
- No headcount in the source: size is inferred from people on the license.
- Big-brand, PE add-on and franchise filters are pattern lists: review before promoting at scale.

Sources: CSLB License Master (DataPortal MasterLicenseData, partial, fetched 2026-11-17); CSLB Personnel (DataPortal PersonnelData, partial, fetched 2026-11-17)
