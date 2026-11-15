import sys, json, urllib.parse
from f import get
for q in sys.argv[1:]:
    u='https://api.adviserinfo.sec.gov/search/firm?query='+urllib.parse.quote(q)+'&hl=true&nrows=6&start=0&r=25&sort=score+desc&wt=json'
    t=get(u)
    try:
        d=json.loads(t)
        for h in d['hits']['hits'][:6]:
            s=h['_source']
            print(q,'|',s.get('firm_source_id'),'|',s.get('firm_name'),'|',s.get('firm_ia_address_details','')[:160] if isinstance(s.get('firm_ia_address_details'),str) else s.get('firm_ia_address_details'),'|',s.get('firm_scope'),s.get('firm_ia_scope'))
    except Exception as e:
        print(q,'PARSE',e,t[:300])
