# -*- coding: utf-8 -*-
import pathlib, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
p = pathlib.Path("areas/career/roles/verition-investment-internship-2027.md")
t = p.read_text(encoding="utf-8")
start = t.index("- 2026-09-22 - **FALSE ALARM")
new = """- 2026-09-22 - **FALSE ALARM, CAUGHT BY A CONTROL - AND THE ANSWER WAS ALREADY IN THIS FILE.**
  A probe of `boards-api.greenhouse.io/v1/boards/veritionfundmanagement/jobs/5214825007` returned
  **`{"status":404,"error":"Job not found"}`** - the Optiver shape exactly. **It was wrong.**
  Verition's real Greenhouse board token is **`veritiongroupllc`**, and on that board the **index returns
  HTTP 200 with 29 live jobs** and **jid 5214825007 resolves**: *"2027 Investment Internship (US)"*,
  `updated_at 2026-09-02`, seven US locations including New York and Norwalk. **HELD, unchanged.**
  > **The defect was mine, and it is worth naming precisely because the fix is free.** The board token was
  > guessed from the employer's name after reading `apply_url` (`verition.com/open-positions?gh_jid=...`),
  > which does not contain it. **`source_urls` on this very file already carried
  > `boards-api.greenhouse.io/v1/boards/veritiongroupllc/jobs/5214825007`** - line 18, recorded when the role
  > was sourced. **A pass that reads `apply_url` and not `source_urls` is re-deriving what the gate already
  > verified**, and here that re-derivation produced a 404 on a live requisition.
  >
  > The control is what stopped it becoming a false death: **all four guessed tokens 404'd on the BOARD
  > INDEX, not just on the job.** A 404 on a job under a token whose index also 404s proves nothing at all.
  > **The control must return 200 before the failure means anything** - the discipline that cleared Amex and
  > condemned Houlihan Lokey, applied one level up, to the board rather than the requisition.
"""
p.write_text(t[:start] + new, encoding="utf-8")
print("verition log corrected")

# SIG: add the API surface that actually answers
q = pathlib.Path("areas/career/roles/sig-discovery-program.md")
s = q.read_text(encoding="utf-8")
s = s.replace("source_urls:\n  - https://careers.sig.com/jobs/11259?lang=en-us",
              "source_urls:\n  - https://careers.sig.com/api/jobs          # 2026-09-22: the surface that ANSWERS; the iCIMS apply host is WAF-walled and 405s on every path\n  - https://careers.sig.com/jobs/11259?lang=en-us", 1)
q.write_text(s, encoding="utf-8")
print("sig source_urls updated")
