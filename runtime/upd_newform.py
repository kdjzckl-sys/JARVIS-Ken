import io,re,pathlib
p=pathlib.Path('areas/career/roles/newform-bd-intern.md')
t=p.read_text(encoding='utf-8')
t=t.replace('status: open','status: closed',1)
t=t.replace('revisit: ""','revisit: "2027-06-01"   # NewForm reposts BD intern seats; re-check the Ashby board next cycle',1)
t=t.rstrip('\n')+"""
- 2026-09-22 — **CLOSED. The requisition is gone from NewForm's own Ashby board, and the controls
  are what make that conclusive rather than a failed fetch.** Posting ID
  `c3902487-fecc-4a9d-a7da-ee13f82161e4` is **absent from
  `api.ashbyhq.com/posting-api/job-board/newform`**, which returned **HTTP 200 with 22 live jobs**
  on the same request — so the board works, the tenant works, and the path shape works. **Five
  sibling boards were queried on the identical endpoint in the same run and every one resolved its
  exact target posting ID with `isListed: true`** (Quadrillion Labs, Auctor, Junior, Simular,
  Revise Robotics). The only intern seat NewForm still lists is **Creative Production Intern**.
  This is not `les-00003` territory: nothing 403'd and nothing failed to render. The endpoint
  answered, and the answer was that this requisition no longer exists.
  > **This is the SIXTH role to die on this board carrying a finished packet and zero submissions**
  > — after Pear VC, Dorm Room Fund, Prudential FIP, Houlihan Lokey and Optiver. **And it is the
  > third undated one in eight days.** It was `closes: ""`, score 70, packet drafted and reviewed
  > on 09-06, and it was never once rendered into the file Kenneth opens.
  >
  > **It is also the last one that can die this way.** `bin/career/undated.py` shipped today and
  > renders all eighteen undated qualifiers into `apply-queue.md` with a staleness column. NewForm
  > was **16 days** since its last touch when it was checked — and it was checked *because* the new
  > surface flagged it, on its first run.
"""
p.write_text(t+'\n',encoding='utf-8')
print('newform updated')
