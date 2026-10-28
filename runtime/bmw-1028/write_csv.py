import csv
OUT="JARVIS/wiki/raw/agents/bmw/2026-10-28-njny-accounting.csv"
COLS=["company","industry","hq_city","hq_state","revenue_band","headcount","decision_maker_name","title","phone","phone_confidence","linkedin_url","twitter","instagram","referral_intro_path","referral_mutuals","email_pattern","email_confidence","sms_consent","signal","signal_source","fit","signal_score","reachability","notes","signal_date"]
row=dict(company="Magone & Company, P.C.",industry="Accounting",hq_city="Parsippany",hq_state="NJ",
 revenue_band="$5M-$10M (inference from headcount; no published figure)",
 headcount="~40 (combined firm after 2024-05-01 Wurdemann Pinto merger, per CPA Practice Advisor 2024; firm's own postings say 'under 40')",
 decision_maker_name="Nick Magone",title="Managing Partner",phone="973-301-2300",phone_confidence="main-line",
 signal="name-only (no signal) - no dated 2026 signal; site now brands as 'Magone Advisors' (rebrand undated); audit-manager and accounting-manager postings seen but undated; last dated event = 2024-05-01 merger with Wurdemann, Pinto & Co. (stale)",
 signal_source="https://www.magoneadvisors.com/",fit="3",signal_score="1",reachability="3",
 notes="Family-owned, independent; Alliott Global Alliance member (independent network, not a sponsor). Phone + Parsippany HQ (4 Century Dr Ste 260) on firm site magoneadvisors.com (magonecpas.com 301s there). DM 2 sources: franchiseexpo.com speaker profile + Patch release; CPA licensed NJ/NY, CFP. Older listings show Roseland/Florham Park - Parsippany is current per own site. Name collision: a Nicholas Magone at World Investment Advisors (Parsippany) is listed as also a partner here - likely same person, confirm on the call. 'Firm Manager' posting from a prior run NOT confirmed. No email/LinkedIn found -> bosch.",
 signal_date="")
with open(OUT,"w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=COLS); w.writeheader(); w.writerow(row)
print("ok")
