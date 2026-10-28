import sys, os, json, glob
sys.stdout.reconfigure(encoding="utf-8")
SP=sys.argv[1]
for acct in sys.argv[2:]:
    bad=0
    for f in glob.glob(os.path.join(SP,'meta',acct,'*.json')):
        if os.path.basename(f).startswith('_'): continue
        with open(f,encoding='utf-8',errors='strict') as h:
            try: s=h.read()
            except Exception: s=''
        try: json.loads(s)
        except Exception:
            os.remove(f); bad+=1
    for f in glob.glob(os.path.join(SP,'media',acct,'*')): os.remove(f)
    for f in glob.glob(os.path.join(SP,'frames',acct,'_*')): os.remove(f)
    print(acct,'removed_bad',bad)
