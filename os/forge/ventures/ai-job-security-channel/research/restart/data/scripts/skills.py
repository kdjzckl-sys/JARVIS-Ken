"""Score candidate skills for ai-job-security-channel (restart). Class C, no model calls.

Inputs (all downloaded 2026-11-06):
  occupation-merge.csv  = BLS 2025-35 projections + BLS AI exposure category (XLSX, Aug 27 2026)
                          + Anthropic observed exposure (labor_market_impacts/job_exposure.csv, Mar 2026)
                          + Microsoft AI applicability (working-with-ai/ai_applicability_scores.csv)
  task_penetration.csv  = Anthropic labor_market_impacts task-level file

Rubric (documented in skills-exposure.md):
  R reach    : sum 2025 employment of listed occupations  >=5M:3  2-5M:2  0.5-2M:1  else 0
  X exposure : employment-weighted Anthropic observed exposure  >=0.5:3  >=0.35:2  >=0.2:1  else 0
  K task     : max Anthropic task penetration over matched O*NET task statements >=0.8:2  >0:1  0:0
               + EXT (1 if a primary study/benchmark/telemetry source measures AI on this exact task), cap 3
  B bls      : 1 if a BLS 2025-35 projection factor for one of the occupations names AI explicitly
  T teach    : JUDGMENT  Y:0  P:-1  N:excluded
  score = R + X + K + B + T  (max 10)
"""
import sys, csv, re
sys.stdout.reconfigure(encoding="utf-8")
merge_csv, task_csv, out_csv = sys.argv[1:4]
occ = {r["soc"]: r for r in csv.DictReader(open(merge_csv, encoding="utf-8"))}
tasks = [(r["task"], float(r["penetration"])) for r in csv.DictReader(open(task_csv, encoding="utf-8"))]

# id, name, SOC list, task regex, EXT, B, T
SKILLS = [
    ("S01", "Answer a customer complaint from the written policy",
     ["43-4051", "43-4171"], r"respond to customer inquiries or complaints|handle customer complaints", 1, 1, "Y"),
    ("S02", "Turn rough notes into a clear work email or memo",
     ["43-6014", "43-6011", "43-6013", "43-6012", "43-9061", "43-1011"],
     r"compos(e|ing) correspondence|prepare invoices, reports, memos, letters", 1, 1, "Y"),
    ("S03", "Turn a meeting transcript into minutes and an action-item list",
     ["43-6014", "43-6011", "43-6012", "43-6013", "13-1082", "43-1011"],
     r"minutes of meetings", 1, 1, "Y"),
    ("S04", "Build a spreadsheet summary (formulas + pivot table) from raw sales rows",
     ["13-2011", "43-3031", "13-2051", "13-1161", "13-1111", "13-1199", "11-3031"],
     r"spreadsheet", 1, 0, "Y"),
    ("S05", "Clean a messy customer list (dedupe, standardize, flag gaps)",
     ["43-9021", "43-9061", "13-1161", "15-1242"],
     r"data entry and cleaning|detect errors in arithmetic, data entry", 0, 1, "Y"),
    ("S06", "Key invoices or forms into a structured table",
     ["43-9021", "43-3021", "43-3031", "43-9041", "29-2072", "43-3051"],
     r"enter data in specific data fields|keep records of invoices|itemized statements, bills, or invoices", 0, 1, "Y"),
    ("S07", "Reconcile a bank statement to the books",
     ["43-3031", "13-2011"], r"reconcil", 0, 0, "Y"),
    ("S08", "Write a SQL query that answers a report question",
     ["15-2051", "15-1211", "15-1242", "15-1243", "13-2051", "13-1161", "15-2031"],
     r"querying databases|database queries", 1, 0, "Y"),
    ("S09", "Write a small script (with tests) that automates a chore",
     ["15-1252", "15-1251", "15-1253", "15-1254"],
     r"write new programs or modify existing programs|write, update, and maintain computer programs", 1, 1, "P"),
    ("S10", "Resolve an IT help-desk ticket and write the fix-it note",
     ["15-1232", "15-1231", "15-1244"],
     r"initial debugging procedures|troubleshoot", 0, 1, "P"),
    ("S11", "Research a prospect and write a first-touch sales email",
     ["41-4012", "41-4011", "41-3091", "41-3021", "41-3031", "41-9022"],
     r"develop new business by contacting potential clients|obtain and study information about clients' products", 1, 1, "Y"),
    ("S12", "Write marketing copy or a press release from a fact sheet",
     ["13-1161", "27-3031", "11-2021", "27-3043", "11-2011"],
     r"press releases", 1, 1, "Y"),
    ("S13", "Analyze survey or sales data and write a one-page findings memo",
     ["13-1161", "13-1111", "13-2051", "15-2051", "15-2031"],
     r"summaries and analyses of survey data|report results of statistical analyses", 1, 0, "Y"),
    ("S14", "Write a job-ready resume bullet set and a tailored cover letter",
     [], r"resume writing", 1, 0, "Y"),
    ("S15", "Screen resumes against a job's must-have criteria",
     ["13-1071", "43-4161", "11-3121"],
     r"establish criteria for classification, selection", 0, 0, "Y"),
    ("S16", "Turn a vague request into a project plan and status report",
     ["13-1082", "11-1021"],
     r"assign or schedule tasks to meet work priorities|prepare activity reports to inform management", 0, 0, "Y"),
    ("S17", "Build a lesson plan or training handout",
     ["25-2021", "25-2022", "25-2031", "13-1151", "25-3041"],
     r"lesson plans|develop instructional materials", 0, 1, "Y"),
    ("S18", "Assign diagnosis billing codes from a visit note",
     ["29-2072", "43-6013"],
     r"resolve or clarify codes or diagnoses|code patient data, using standard classification|diagnosis-related groups", 1, 1, "P"),
    ("S19", "Check an insurance claim against the policy and write the decision",
     ["13-1031", "43-9041"],
     r"examine claims forms and other records to determine insurance coverage|process and record new insurance policies and claims", 0, 1, "Y"),
    ("S20", "Write a budget-vs-actual variance analysis",
     ["13-2051", "11-3031", "13-2011", "13-2031"],
     r"financial position forecasts, annual budgets|analyze expenditures and other financial information", 0, 0, "Y"),
    ("S21", "Find and cite the rule for a legal question (research memo)",
     ["23-2011", "43-6012", "23-1011"],
     r"such as statutes, decisions, and legal articles|research case law or outcomes|sections of statutes or case law", 1, 1, "P"),
    ("S22", "Build a conflict-free weekly schedule from a stack of requests",
     ["43-6014", "43-6011", "43-6013", "43-4171"],
     r"manage calendars, and arrange appointments|arrange conference, meeting, or travel reservations", 0, 1, "Y"),
    ("S23", "Translate and localize a short document",
     ["27-3091"], r"translat", 1, 0, "N"),
]

TOTAL_OPENINGS_K = 17460.7  # BLS 2025-35 annual average openings, all 831 occupations (computed from XLSX)


def band(v, cuts):
    for c, pts in cuts:
        if v >= c:
            return pts
    return 0


out = []
for sid, name, socs, rx, ext, b, t in SKILLS:
    rows = [occ[s] for s in socs if s in occ]
    missing = [s for s in socs if s not in occ]
    emp = sum(float(r["emp2025_k"]) for r in rows)
    aei_rows = [r for r in rows if r["anthropic_observed_exposure"] not in ("", "None")]
    aei_emp = sum(float(r["emp2025_k"]) for r in aei_rows)
    aei = (sum(float(r["emp2025_k"]) * float(r["anthropic_observed_exposure"]) for r in aei_rows) / aei_emp) if aei_emp else None
    ms_rows = [r for r in rows if r["msft_ai_applicability"] not in ("", "None")]
    ms_emp = sum(float(r["emp2025_k"]) for r in ms_rows)
    ms = (sum(float(r["emp2025_k"]) * float(r["msft_ai_applicability"]) for r in ms_rows) / ms_emp) if ms_emp else None
    chg = (sum(float(r["emp2025_k"]) * float(r["chg_2025_35_pct"]) for r in rows) / emp) if emp else None
    openings = sum(float(r["openings_k"]) for r in rows)
    exp_heads = sum(float(r["emp2025_k"]) * float(r["anthropic_observed_exposure"]) for r in aei_rows)
    pat = re.compile(rx, re.I)
    hits = [(tx, p) for tx, p in tasks if pat.search(tx)]
    tmax = max((p for _, p in hits), default=None)
    if not socs:  # job-search skill: reach = all job openings, no occupation exposure
        emp_for_r = TOTAL_OPENINGS_K
    else:
        emp_for_r = emp
    R = band(emp_for_r / 1000, [(5, 3), (2, 2), (0.5, 1)])
    X = band(aei, [(0.5, 3), (0.35, 2), (0.2, 1)]) if aei is not None else 0
    Kt = 0 if tmax is None else (2 if tmax >= 0.8 else (1 if tmax > 0 else 0))
    K = min(3, Kt + ext)
    T = {"Y": 0, "P": -1, "N": None}[t]
    score = None if T is None else R + X + K + b + T
    out.append(dict(id=sid, name=name, socs=";".join(socs), missing=";".join(missing), emp_k=round(emp, 1),
                    openings_k=round(openings, 1), chg=None if chg is None else round(chg, 1),
                    aei=None if aei is None else round(aei, 3), ms=None if ms is None else round(ms, 3),
                    exp_heads_k=round(exp_heads, 1), n_task_hits=len(hits),
                    task_max=None if tmax is None else round(tmax, 3), R=R, X=X, K=K, B=b, T=t, score=score))

ranked = sorted([o for o in out if o["score"] is not None], key=lambda o: (-o["score"], -o["exp_heads_k"]))
print(f"{'rk':>2} {'id':4} {'score':>5} R X K B T  {'emp_k':>8} {'aei':>5} {'ms':>5} {'chg%':>6} {'expH_k':>7} {'tmax':>5} hits  name")
for i, o in enumerate(ranked, 1):
    print(f"{i:2d} {o['id']:4} {o['score']:5d} {o['R']} {o['X']} {o['K']} {o['B']} {o['T']}  {o['emp_k']:8.1f} "
          f"{o['aei'] if o['aei'] is not None else 'n/a':>5} {o['ms'] if o['ms'] is not None else 'n/a':>5} "
          f"{o['chg'] if o['chg'] is not None else 'n/a':>6} {o['exp_heads_k']:7.1f} "
          f"{o['task_max'] if o['task_max'] is not None else 'n/a':>5} {o['n_task_hits']:4d}  {o['name']}"
          + (f"  [missing SOC {o['missing']}]" if o["missing"] else ""))
for o in out:
    if o["score"] is None:
        print("excluded:", o["id"], o["name"], "emp_k", o["emp_k"], "aei", o["aei"], "ms", o["ms"])
with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    for o in ranked + [o for o in out if o["score"] is None]:
        w.writerow(o)
print("wrote", out_csv)
