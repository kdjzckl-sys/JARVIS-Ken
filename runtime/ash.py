import json,urllib.request,sys
UA={'User-Agent':'Mozilla/5.0'}
want={'quadrillion-labs':'a4acc44c-31ce-41a0-ab44-2500487b4d05','auctor':'9d67c881-3ca7-4616-a059-e94c03e19607',
'junior':'23ee686b-d305-4ac9-860d-16c99ddb4891','simular':'0597dd82-d5e7-4d3d-b434-7396a81c91d4',
'reviserobotics':'406e99a2-51df-4229-adb9-451755691e77','newform':'c3902487-fecc-4a9d-a7da-ee13f82161e4'}
for board,jid in want.items():
    try:
        r=urllib.request.urlopen(urllib.request.Request('https://api.ashbyhq.com/posting-api/job-board/%s'%board,headers=UA),timeout=30)
        d=json.loads(r.read())
    except Exception as e:
        print('%-16s FETCH FAIL %s'%(board,e)); continue
    hit=[j for j in d.get('jobs',[]) if j.get('id')==jid]
    if hit:
        j=hit[0]
        print('%-16s FOUND  isListed=%s  %-55s loc=%s  updated=%s'%(board,j.get('isListed'),j.get('title')[:55],j.get('location'),j.get('publishedAt') or j.get('updatedAt')))
    else:
        print('%-16s *** ID NOT IN BOARD ***  (board returns %d jobs -> endpoint works, this req is gone)'%(board,len(d.get('jobs',[]))))
        for j in d.get('jobs',[]):
            if 'intern' in (j.get('title') or '').lower(): print('        sibling intern:', j.get('id'), j.get('title'))
