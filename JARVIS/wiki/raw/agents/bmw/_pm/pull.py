import requests, json, os, sys, time
D=os.path.dirname(os.path.abspath(__file__))
def pull(ds, cols, where=None, name=None):
    out=[]; off=0; lim=50000
    while True:
        p={"$limit":lim,"$offset":off,"$select":cols,"$order":":id"}
        if where: p["$where"]=where
        for a in range(4):
            try:
                r=requests.get(f"https://data.cityofnewyork.us/resource/{ds}.json",params=p,timeout=180)
                r.raise_for_status(); break
            except Exception as e:
                print("retry",a,e); time.sleep(5)
        else: raise SystemExit("fail "+ds)
        j=r.json(); out+=j
        print(ds,off,len(j),flush=True)
        if len(j)<lim: break
        off+=lim
    json.dump(out,open(os.path.join(D,name),"w"))
    print("TOTAL",ds,len(out))
pull("feu5-w2e2","registrationcontactid,registrationid,type,contactdescription,corporationname,title,firstname,lastname,businesshousenumber,businessstreetname,businessapartment,businesscity,businessstate,businesszip",
     "type='Agent' OR type='HeadOfficer' OR type='IndividualOwner' OR type='CorporateOwner'","contacts.json")
pull("tesw-yqqr","registrationid,buildingid,boro,housenumber,streetname,zip,block,lot,bin,lastregistrationdate,registrationenddate",None,"bldgs.json")
