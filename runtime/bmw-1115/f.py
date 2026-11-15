import sys, urllib.request, json, time
UA={'User-Agent':'Mozilla/5.0 (research-script)','Accept':'application/json,text/html,*/*'}
def get(url, t=40):
    for i in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t).read().decode('utf-8','ignore')
        except Exception as e:
            err=e; time.sleep(2)
    return 'ERR '+str(err)
if __name__=='__main__':
    print(get(sys.argv[1])[:int(sys.argv[2]) if len(sys.argv)>2 else 20000])
