import json, sys
d = json.load(open("C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010/keep.json", encoding="utf-8"))
keys = ["ORBIT INTERNATIONAL", "Morris County Surgical", "Eve Nexus", "Acuitive", "Smash", "Vulcan Infrastructure",
        "Royal Oak Recycling", "Fairfield Bio", "OceanTailer", "Compass Management", "213 Management", "Kiddieprise",
        "Atmos Clinic", "HTD Health", "Vital Holdings", "AmorSui", "Sky Holdco", "Ritrova", "Liife", "GevRx",
        "Trimtab", "Prevalence", "Optimize Mind", "Futures Music"]
for acc, r in d.items():
    nm = r.get("name", "")
    if any(k.lower() in nm.lower() for k in keys):
        ppl = "; ".join(p["n"] + "(" + ",".join(p["r"]) + ("|" + p["c"] if p.get("c") else "") + ")" for p in r.get("people", []))
        sig = "; ".join(s[0] + "/" + s[1] for s in r.get("sig", []))
        print("== %s | acc %s | cik %s | form %s | fdate %s" % (nm, acc, r.get("cik"), r.get("form"), r.get("fdate")))
        print("   %s, %s %s %s | ph %s | ent %s | ind %s | rev %s" % (r.get("street"), r.get("city"), r.get("state"), r.get("zip"), r.get("phone"), r.get("entType"), r.get("industry"), r.get("rev")))
        print("   sold %s / offered %s / remain %s | first sale %s | ninv %s | yoi %s" % (r.get("sold"), r.get("offered"), r.get("remain"), r.get("dateFirstSale"), r.get("ninv"), r.get("yoi")))
        print("   people: " + ppl)
        print("   sig: " + sig)
