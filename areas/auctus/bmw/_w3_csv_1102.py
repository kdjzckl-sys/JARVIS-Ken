import csv
H="company,industry,hq_city,hq_state,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,twitter,instagram,referral_intro_path,referral_mutuals,email,email_pattern,email_confidence,sms_consent,signal,signal_date,signal_source,fit,signal_score,reachability,notes".split(",")
with open(r'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-nightly/re-1102-w3.csv','w',newline='',encoding='utf-8') as f:
    csv.writer(f).writerow(H)
