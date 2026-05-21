---
title: JC Rent Registry — OPRA Request Draft
type: manual
created: 2026-05-21
author: Kenneth (drafted by JARVIS)
status: draft-pending-submission
purpose: Unlock the JC Tyler-portal annual landlord registration database to surface the ~100+ named owner LLC principals behind walk-up multifamily — the bottleneck that capped the 2026-05-21 BMW Hudson list at 166 callable rows instead of 270+.
upstream: 2026-05-20-mercedes-real-estate, 2026-05-21-bmw-hudson-county-real-estate-call-ready
downstream: when response lands, ingest as `raw/manual/YYYY-MM-DD-jc-rent-registry-opra-response.csv` (or .pdf) and dispatch BMW to crosswalk against the 2026-05-21 call list.
---

# JC Rent Registry — OPRA Request Draft (2026-05-21)

## Submission target

- **Office:** Jersey City City Clerk's Office (central OPRA custodian; routes to Office of Landlord/Tenant Relations / Division of Housing Preservation as needed).
- **Online portal:** https://www.jerseycitynj.gov/cityhall/clerk/opra — JC operates a GovQA-style OPRA portal. The portal handles routing, fee estimates, and electronic delivery.
- **Paper fallback:** City Clerk, City Hall, 280 Grove St, Jersey City NJ 07302.
- **Statutory authority:** N.J.S.A. 47:1A-1 et seq. (NJ Open Public Records Act).

## Subject line

OPRA Request — Rent Control Registry / Annual Landlord Registration Database

## Request text (paste into "records requested")

> Pursuant to N.J.S.A. 47:1A-1 et seq. (Open Public Records Act), I request copies of the following records maintained by the Jersey City Office of Landlord/Tenant Relations / Division of Housing Preservation and submitted through the City's Tyler Technologies portal:
>
> 1. The complete Annual Landlord Registration database for calendar years 2024, 2025, and 2026 to date, in machine-readable format (CSV or Excel preferred; structured XML acceptable).
>
> 2. For each registered property, I request all data fields collected at the time of filing, including but not limited to:
>    - Property street address and ward
>    - Block and lot
>    - Total number of dwelling units
>    - Rent-controlled status (yes/no) and number of rent-controlled units
>    - Owning entity name (LLC / corporation / individual)
>    - Owning entity registered agent name and address
>    - Owning entity managing member, principal, or responsible party name
>    - Mailing address on file
>    - Phone number on file
>    - Email address on file (if collected)
>    - Property manager name and contact information (if listed separately from owner)
>    - Date of most recent filing
>
> 3. Records of any annual registrations rejected or returned for correction in 2024–2026, with the rejection reason coded or noted.
>
> 4. The data dictionary, schema, or field-definition documentation for the Tyler portal annual registration submission form, if one exists in writable form (custodian-maintained reference materials are within OPRA scope per Burnett v. County of Bergen).
>
> If the responsive records exist only in PDF or non-machine-readable form, I am willing to accept that format, but I request that the records be provided in their original electronic format rather than as scanned images, per N.J.S.A. 47:1A-5(d).
>
> I am willing to pay reasonable fees as set forth in the City's OPRA fee schedule. **Please provide a written fee estimate before processing if the total exceeds $25.** I prefer electronic delivery via the OPRA portal or email rather than paper copies.
>
> If any portion of this request is denied, please cite the specific OPRA exemption invoked and identify the specific records or fields withheld so that I may consider an appeal under N.J.S.A. 47:1A-6.
>
> Thank you.

## Portal form fields

- **Name:** Kenneth Lionel
- **Email:** astanwa@gmail.com
- **Phone:** [Kenneth to fill]
- **Delivery preference:** Electronic (PDF/CSV via portal or email)
- **Requestor type:** Individual (NOT commercial — see notes below)

## Expectations

- **Statutory response window:** 7 business days under NJ OPRA. Custodian may extend in writing if "voluminous" or requires special service.
- **2024 NJ OPRA amendments** (signed June 2024) restructured fees and added a "commercial requestor" category with higher fees. Push back if pushed into commercial — request standard fee schedule unless they identify a specific basis. The data dictionary request in §4 is the fallback if they refuse the bulk database.
- **Expected fee:** $0 if delivered as existing electronic file; $25–200 if extraction/formatting/redaction needed. If higher, ask for itemization.
- **Common denial pattern:** "personal contact info exempt under N.J.S.A. 47:1A-1.1 (privacy)." Counter: landlord registration is by statute a public record — the entire purpose of registration is public disclosure. Phone/email/principal-name fields are business-registration data, not personal contact data.
- **If denied entirely:** GRC complaint (Government Records Council, NJ) or Superior Court action under N.J.S.A. 47:1A-6.

## After the response lands

1. Save the response payload (CSV / PDF / Excel / whatever they deliver) at `raw/manual/2026-MM-DD-jc-rent-registry-opra-response.<ext>`.
2. `/dispatch bmw` with prompt: "Crosswalk the JC rent registry response against the 2026-05-21 call-ready list. Identify the net-new W1 named owners not already on the list, enrich each with a public-source-verified phone, and append to the CSV. Same column schema, same quality bar (no fakes)."
3. The 166 → 270+ callable W1 jump that today's run couldn't close lives here.

## Sources for the OPRA approach

- NJ OPRA statute: https://www.nj.gov/grc/index.html
- JC OPRA portal: https://www.jerseycitynj.gov/cityhall/clerk/opra
- JC Office of Landlord/Tenant Relations: https://www.jerseycitynj.gov/cityhall/HousingAndDevelopment/housingpreservation/landlordtenantrelations
- JC Landlord Registration page: https://www.jerseycitynj.gov/cityhall/clerk/landlordregistration
- Tyler Technologies civic-records platform (vendor for JC's filing portal): https://www.tylertech.com/
- 2024 NJ OPRA amendments overview (verify before submitting — law evolves): NJ Office of Information Privacy guidance, https://www.nj.gov/grc/

## Status log

- 2026-05-21: drafted by JARVIS, pending Kenneth's submission.
- [next: add submission date and request tracking number once portal returns them]
- [next: add fee-estimate amount once custodian responds]
- [next: add response date + payload location once records delivered]
