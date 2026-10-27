"""Build NOC_DCF_Source_Guide_v1.pdf: where every input on the template's Inputs tab comes from.

    py -I guide.py        # writes guide.html and NOC_DCF_Source_Guide_v1.pdf next to this file

Every link was checked (HTTP 200) on 2026-10-26/27; SEC anchors were checked against the documents' own ids.
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
K = "https://www.sec.gov/Archives/edgar/data/1133421/000113342126000003/noc-20251231.htm"
KA = K + "#ib10441a31eb34c2d93ec4d6414de7bb3_"
Q = "https://www.sec.gov/Archives/edgar/data/1133421/000113342126000038/noc-20260930.htm"
QA = Q + "#i4265f6b59d8149609cf05e66144c1917_"
ER = "https://www.sec.gov/Archives/edgar/data/1133421/000113342126000037/noc-09302026xearningsrelea.htm"

K_IS, K_BS, K_CF = KA + "94", KA + "97", KA + "100"
K_TAX, K_DEBT, K_LIQ = KA + "124", KA + "133", KA + "79"
Q_IS, Q_BS, Q_EPS = QA + "16", QA + "19", QA + "34"


def a(url, text):
    return f'<a href="{url}">{text}</a>'


SECTIONS = [
    ("A. Historicals: FY2023, FY2024, FY2025 (three columns)",
     "All from the FY2025 10-K, which shows all three years side by side. Type them in $ millions, exactly as printed.",
     [
         ("A1", "Revenue", f"10-K, Consolidated Statements of Earnings, p.48. Line: <b>Total sales</b>.",
          a(K_IS, "10-K p.48"), "Use Total sales, not Product or Service alone."),
         ("A2", "Operating income (EBIT)", "Same statement, p.48. Line: <b>Operating income</b>.",
          a(K_IS, "10-K p.48"),
          "Three things distort it. (1) 2023 is depressed by a $1,559mm B-21 loss provision (2025 carries another $477mm; "
          "both appear on the cash flow statement, p.50). (2) 2025 includes a $231mm gain on selling the training business. "
          "(3) It includes the FAS/CAS pension adjustment, which swings by hundreds of millions (MD&amp;A table, p.33). "
          "Type the reported number, then remember these when you pick a margin in section D."),
         ("A3", "Depreciation &amp; amortization", "10-K, Consolidated Statements of Cash Flows, p.50. Line: <b>Depreciation and amortization</b>.",
          a(K_CF, "10-K p.50"), ""),
         ("A4", "Capital expenditures", "Cash flow statement, p.50, Investing activities. Line: <b>Capital expenditures</b>.",
          a(K_CF, "10-K p.50"), "Printed in brackets (an outflow). Type it as a <b>positive</b> number; the template applies the sign."),
         ("A5", "Stock-based compensation", "Cash flow statement, p.50. Line: <b>Stock-based compensation</b>.",
          a(K_CF, "10-K p.50"), ""),
         ("A6", "Change in working capital",
          "Cash flow statement, p.50. Add the eight lines under <b>Changes in assets and liabilities:</b> "
          "(Accounts receivable through Income taxes payable, net). Keep the signs as printed.",
          a(K_CF, "10-K p.50"),
          "Don't include \"Other operating activities\". Self-check: FY2025 adds up to <b>-863</b>. "
          "This line swings a lot year to year (income taxes payable alone moves by $1bn+), which is why the DCF tab averages it."),
         ("A7", "Earnings before income taxes", "Statement of Earnings, p.48. Line: <b>Earnings before income taxes</b>.",
          a(K_IS, "10-K p.48"), ""),
         ("A8", "Income tax expense", "Statement of Earnings, p.48. Line: <b>Federal and foreign income tax expense</b>.",
          a(K_IS, "10-K p.48"),
          f"The DCF tab turns A7 and A8 into an effective tax rate. MD&amp;A explains the 2024 to 2025 move (16.8% to 17.5%), p.32. "
          f"Detail in Note 6, {a(K_TAX, 'p.62')}."),
     ]),
    ("B. Market data: one column, all on the same date",
     "Balance-sheet items come from the latest filing, the Q3 2026 10-Q (quarter ended 2026-09-30, filed 2026-10-20).",
     [
         ("B1", "Valuation date", "The date of the closing price you use in B3. Use the same date for B3 and C1.", "", ""),
         ("B2", "End of fiscal year 2026", "Type <b>2026-12-31</b>. NOC's fiscal year is the calendar year (10-K cover).",
          a(K, "10-K cover"), "The template uses B1 and B2 to count only the part of 2026 that's still ahead."),
         ("B3", "Share price", "NYSE closing price on the valuation date.",
          a("https://finance.yahoo.com/quote/NOC/history/", "Yahoo Finance: NOC history"),
          "Use the close, not an intraday price, and write the date in column M."),
         ("B4", "Diluted shares outstanding",
          "10-Q cover page: shares outstanding as of Oct 15, 2026 (in shares; divide by 1,000,000). "
          "Add the dilutive effect of stock awards from Note 2 (p.8), given in millions.",
          f"{a(Q, '10-Q cover')} · {a(Q_EPS, '10-Q Note 2, p.8')}",
          f"Cross-check: <b>Weighted-average diluted shares outstanding</b> on the Q3 statement of earnings, {a(Q_IS, '10-Q p.1')}. "
          "Your number should be within a few tenths of it."),
         ("B5", "Total debt", "10-Q, Statement of Financial Position, p.2. Line: <b>Long-term debt, net of current portion</b>, "
          "<b>plus</b> the current portion.",
          a(Q_BS, "10-Q p.2"),
          "Trap: the current portion has no line of its own. It's inside Other current liabilities, and the amount is "
          "written in the long-term debt line's label (\"net of current portion of $___ for 2026\"). Add both."),
         ("B6", "Cash and cash equivalents", "10-Q, Statement of Financial Position, p.2. Line: <b>Cash and cash equivalents</b>.",
          a(Q_BS, "10-Q p.2"), "Use the 2026-09-30 column, not 2025-12-31."),
     ]),
    ("C. Cost of capital",
     "Type percentages as decimals or with a % sign (4.2% or 0.042).",
     [
         ("C1", "Risk-free rate", "10-year US Treasury yield on the valuation date.",
          f"{a('https://fred.stlouisfed.org/series/DGS10', 'FRED: DGS10')} · "
          f"{a('https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve', 'Treasury: daily par yield curve')}",
          "FRED posts with a one-day lag. Treasury's table, column \"10 Yr\", has the same number sooner."),
         ("C2", "Equity risk premium", "Damodaran's implied ERP for the S&amp;P 500, latest month.",
          a("https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/implpr.html", "Damodaran: implied ERP"),
          "Write the month you used in column M. Any published ERP is fine if you name it."),
         ("C3", "Equity beta", "Pick one source and write which in column M: Yahoo's \"Beta (5Y Monthly)\", or Damodaran's "
          "industry beta for Aerospace/Defense.",
          f"{a('https://finance.yahoo.com/quote/NOC/key-statistics/', 'Yahoo: NOC statistics')} · "
          f"{a('https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html', 'Damodaran: industry betas')}",
          "Defense primes have low betas because most revenue is the US government. A very low beta can push WACC "
          "close to the growth rate; the check row on the DCF tab catches that."),
         ("C4", "Pre-tax cost of debt", "Preferred: what NOC would pay to borrow today, i.e. a BBB corporate bond yield.",
          a("https://fred.stlouisfed.org/series/BAMLC0A4CBBBEY", "FRED: BBB corporate yield"),
          f"Sanity check: FY2025 interest expense (10-K p.48) divided by the average of 2024 and 2025 total debt "
          f"(Note 9, {a(K_DEBT, 'p.68')}) gives the cost of the debt NOC already has. A current yield above it is normal."),
         ("C5", "Marginal tax rate", "US federal statutory rate: <b>21%</b>.", a(K_TAX, "10-K Note 6, p.62"),
          "This rate is only for the debt tax shield in WACC. The tax on operating profit is D7."),
     ]),
    ("D. Projection assumptions: FY2026E to FY2030E (five columns)",
     "Start from the historical ratios at the top of the DCF tab, then adjust with guidance. Write your reason for each row in column M.",
     [
         ("D1", "Revenue growth",
          "FY2026: the midpoint of 2026 sales guidance in the Q3 earnings release (\"2026 Guidance\" table) against FY2025 revenue (A1). "
          "FY2027-30: your call. The release headline gives backlog ($110bn) and book-to-bill (1.5x).",
          a(ER, "Q3 2026 earnings release"), "The release also has segment sales guidance (\"2026 Segment Guidance\")."),
         ("D2", "EBIT margin", "Historical EBIT margin (DCF tab, row 7), adjusted for the distortions in A2.",
          a(ER, "Q3 2026 earnings release"),
          "The guidance gives <b>segment</b> operating income, which is not GAAP operating income: it leaves out the FAS/CAS "
          "adjustment and unallocated corporate costs. Don't plug the segment margin straight in."),
         ("D3", "D&amp;A, % of revenue", "Historical ratio on the DCF tab (row 8).", "", ""),
         ("D4", "Capex, % of revenue", "Historical ratio on the DCF tab (row 9).", f"{a(K_LIQ, '10-K Liquidity, p.38')}",
          "Over five years D&amp;A and capex should land close to each other. Capex well below D&amp;A forever means the business is shrinking."),
         ("D5", "Stock-based compensation, % of revenue", "Historical ratio on the DCF tab (row 10).", "",
          "It's small for NOC (~0.3% of sales), but it's a real cost, so it stays in."),
         ("D6", "Working-capital investment, % of revenue increase", "Historical ratio on the DCF tab (row 11). Use an average, not one year.", "", ""),
         ("D7", "Tax rate on EBIT", "Effective tax rate on the DCF tab (row 12) or the 21% statutory rate. Say which.",
          a(K_TAX, "10-K Note 6, p.62"), ""),
     ]),
    ("E. Terminal value",
     "",
     [
         ("E1", "Perpetual growth rate", "Long-run growth after 2030, typically 2-3%. It must be below WACC.", "",
          "Above ~4% (long-run nominal GDP) is hard to defend for any company."),
         ("E2", "Exit EV/EBITDA multiple", "The median EV/EBITDA of the defense peers: Lockheed Martin, General Dynamics, L3Harris, RTX.",
          f"{a('https://finance.yahoo.com/quote/LMT/key-statistics/', 'LMT')} · {a('https://finance.yahoo.com/quote/GD/key-statistics/', 'GD')} · "
          f"{a('https://finance.yahoo.com/quote/LHX/key-statistics/', 'LHX')} · {a('https://finance.yahoo.com/quote/RTX/key-statistics/', 'RTX')} · "
          f"{a('https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/vebitda.html', 'Damodaran: industry EV/EBITDA')}",
          "On Yahoo, use \"Enterprise Value/EBITDA\" under Valuation Measures. Take the same date for every peer, and use the median."),
     ]),
]

RULES = [
    "<b>One date.</b> Price, risk-free rate and peer multiples all from the same day. Write it in B1.",
    "<b>Units.</b> $ millions everywhere except per-share values and shares (millions). The 10-Q cover gives shares in units, so divide by 1,000,000.",
    "<b>Signs.</b> Type capex positive. Type working capital exactly as printed.",
    "<b>Don't type over black or green cells.</b> They're formulas. If a number looks wrong, the fix is on the Inputs tab.",
    "<b>Every check row shows 0.</b> If one doesn't, stop and find out why before you send anything.",
    "<b>Column M.</b> For every input, write the source and date you used. A number with no source doesn't go in the pitch.",
]

LEFT_OUT = [
    "<b>Pension.</b> NOC carries a pension/OPB liability on the balance sheet (10-Q p.2) and its operating income includes "
    "pension accounting (A2). A fuller model treats the after-tax deficit as debt.",
    "<b>Operating leases.</b> Left out of debt on purpose: EBIT is already after rent, so adding leases to debt would double-count them.",
    "<b>Mid-quarter balance sheet.</b> Debt and cash are at 2026-09-30, the price is from your valuation date. Fine for a pitch.",
]


def html():
    css = """
    @page { size: Letter; margin: 0.6in 0.6in 0.7in; }
    body { font-family: Calibri, 'Segoe UI', Arial, sans-serif; color: #1a1a1a; font-size: 10pt; line-height: 1.38; }
    h1 { font-size: 20pt; margin: 0 0 2pt; color: #1F3864; }
    .sub { color: #555; margin-bottom: 12pt; }
    h2 { font-size: 12.5pt; color: #fff; background: #1F3864; padding: 4pt 8pt; margin: 16pt 0 4pt; break-after: avoid; }
    .lead { color: #444; margin: 2pt 0 6pt; }
    table { width: 100%; border-collapse: collapse; table-layout: fixed; }
    th { text-align: left; font-size: 9pt; color: #555; border-bottom: 1.2pt solid #1F3864; padding: 3pt 5pt; }
    td { vertical-align: top; padding: 5pt; border-bottom: 0.5pt solid #d0d0d0; }
    tr { break-inside: avoid; }
    td.id { font-weight: 700; color: #1F3864; width: 26pt; }
    td.name { font-weight: 700; width: 108pt; }
    td.link { width: 112pt; }
    .watch { color: #7a4a00; font-size: 9pt; margin-top: 3pt; }
    a { color: #0645AD; text-decoration: none; }
    ul { margin: 4pt 0 0 14pt; padding: 0; } li { margin-bottom: 3pt; }
    .box { border: 0.8pt solid #1F3864; padding: 6pt 10pt; margin-top: 8pt; }
    """
    out = [f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>",
           "<h1>Northrop Grumman (NOC) DCF: Source Guide</h1>",
           "<div class='sub'>For NOC_DCF_Template_v1.xlsx · built 2026-10-26 · every link checked 2026-10-26/27</div>",
           "<p>Each yellow cell on the template's <b>Inputs</b> tab has a Guide # in column M. Find it below, click the link "
           "(SEC links jump straight to the right statement), and copy the number from the line named in bold.</p>",
           "<div class='box'><b>The three filings</b><ul>"
           f"<li>{a(K, 'Form 10-K, fiscal year 2025')}: filed 2026-01-27. Historicals (section A).</li>"
           f"<li>{a(Q, 'Form 10-Q, Q3 2026')}: filed 2026-10-20. Shares, debt, cash (section B).</li>"
           f"<li>{a(ER, 'Q3 2026 earnings release')} (8-K exhibit 99, 2026-10-20): 2026 guidance (section D).</li>"
           "</ul>Page numbers are the filing's own printed page numbers.</div>",
           "<h2>Rules for everyone</h2><ul>" + "".join(f"<li>{r}</li>" for r in RULES) + "</ul>"]
    cols = "<colgroup><col style='width:26pt'><col style='width:108pt'><col><col style='width:112pt'></colgroup>"
    for title, lead, rows in SECTIONS:
        trs = []
        for gid, name, where, link, watch in rows:
            w = f"<div class='watch'>{watch}</div>" if watch else ""
            trs.append(f"<tr><td class='id'>{gid}</td><td class='name'>{name}</td><td>{where}{w}</td><td class='link'>{link}</td></tr>")
        # heading + lead + column header + first row never split across pages; the rest flows after
        out.append("<div style='break-inside: avoid'>")
        out.append(f"<h2>{title}</h2>")
        if lead:
            out.append(f"<div class='lead'>{lead}</div>")
        out.append(f"<table>{cols}<tr><th>#</th><th>Input</th><th>Where exactly</th><th>Link</th></tr>{trs[0]}</table></div>")
        if trs[1:]:
            out.append(f"<table>{cols}{''.join(trs[1:])}</table>")
    out.append("<h2>F. Left out of this simple version, on purpose</h2><ul>" + "".join(f"<li>{x}</li>" for x in LEFT_OUT) + "</ul>")
    out.append("</body></html>")
    return "\n".join(out)


def main():
    page_html = HERE / "guide.html"
    page_html.write_text(html(), encoding="utf-8")
    pdf = HERE / "NOC_DCF_Source_Guide_v1.pdf"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(page_html.as_uri())
        pg.pdf(path=str(pdf), format="Letter", print_background=True,
               display_header_footer=True, header_template="<span></span>",
               footer_template="<div style='font-size:8px;color:#888;width:100%;text-align:center'>"
                               "NOC DCF Source Guide · page <span class='pageNumber'></span> of <span class='totalPages'></span></div>",
               margin={"top": "0.6in", "bottom": "0.7in", "left": "0.6in", "right": "0.6in"})
        b.close()
    print("wrote", pdf)


if __name__ == "__main__":
    main()
