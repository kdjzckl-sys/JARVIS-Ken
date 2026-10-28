"""Build NOC_DCF_Source_Guide_v2.pdf: where every yellow cell on NOC_DCF_Template_v2.xlsx comes from.

    py -I guide_v2.py     # writes guide_v2.html and NOC_DCF_Source_Guide_v2.pdf next to this file

Links and page anchors are the ones guide.py (v1) checked on 2026-10-26/27, imported so there is one
copy of each URL; re-checked HTTP 200 on 2026-10-28.
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

from guide import ER, K, K_CF, K_DEBT, K_IS, K_LIQ, K_TAX, Q, Q_BS, Q_EPS, Q_IS, a

HERE = Path(__file__).parent
EDGAR = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001133421&type=&dateb=&owner=include&count=40"
IR = "https://investor.northropgrumman.com/"
YH = "https://finance.yahoo.com/quote/"
DAM = "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/"

SECTIONS = [
    ("A. History: rows 7-11, columns FY2023A to FY2025A",
     "All five lines come from the FY2025 10-K, which prints all three years side by side. Type them in $ millions, exactly as printed.",
     [
         ("A1", "Revenue", "Consolidated Statements of Earnings, p.48. Line: <b>Total sales</b>.",
          a(K_IS, "10-K p.48"), "Use Total sales, not Product or Service alone."),
         ("A2", "Operating income (EBIT)", "Same statement, p.48. Line: <b>Operating income</b>.", a(K_IS, "10-K p.48"),
          "Type it as reported, but know what's in it before you pick a margin: FY2023 has a $1,559mm B-21 loss provision, "
          "FY2025 has another $477mm plus a $231mm gain on selling the training business, and every year includes the "
          "FAS/CAS pension adjustment (MD&amp;A table, p.33)."),
         ("A3", "D&amp;A", "Consolidated Statements of Cash Flows, p.50. Line: <b>Depreciation and amortization</b>.",
          a(K_CF, "10-K p.50"), ""),
         ("A4", "Capex", "Cash flow statement, p.50, investing activities. Line: <b>Capital expenditures</b>.",
          a(K_CF, "10-K p.50"), "Printed in brackets. Type it <b>positive</b>; the template applies the sign."),
         ("A5", "Change in working capital",
          "Cash flow statement, p.50. Add the lines under <b>Changes in assets and liabilities</b> "
          "(Accounts receivable down to Income taxes payable, net). Keep the signs as printed.",
          a(K_CF, "10-K p.50"),
          "Leave out \"Other operating activities\". Self-check: FY2025 adds up to <b>-863</b>. It swings a lot year to "
          "year, so average it when you set D5."),
     ]),
    ("B. Market data: rows 37-43, column D",
     "Shares, debt and cash come from the latest filing: the Q3 2026 10-Q (quarter ended 2026-09-30, filed 2026-10-20).",
     [
         ("B1", "Valuation date", "The date of the closing price in B3. Use the same date for the Treasury yield (C1).", "", ""),
         ("B2", "FY2026 end", "Pre-filled 2026-12-31. Nothing to do.", a(K, "10-K cover"),
          "The template uses B1 and B2 to count only the part of FY2026 that's still ahead."),
         ("B3", "Share price", "NYSE close on the valuation date.", a(YH + "NOC/history/", "Yahoo: NOC price history"),
          "The close, not an intraday print."),
         ("B4", "Diluted shares",
          "10-Q cover: shares outstanding as of Oct 15, 2026 (in shares, so divide by 1,000,000), plus the dilutive "
          "stock awards in Note 2 (p.8, already in millions).",
          f"{a(Q, '10-Q cover')} · {a(Q_EPS, '10-Q Note 2, p.8')}",
          f"Cross-check against <b>weighted-average diluted shares</b> on the Q3 statement of earnings ({a(Q_IS, '10-Q p.1')}). "
          "You should be within a few tenths."),
         ("B5", "Total debt", "10-Q balance sheet, p.2: <b>Long-term debt, net of current portion</b> <b>plus</b> the current portion.",
          a(Q_BS, "10-Q p.2"),
          "Trap: the current portion has no line of its own. The amount is written inside the long-term debt label "
          "(\"net of current portion of $___\"). Add both."),
         ("B6", "Cash", "10-Q balance sheet, p.2. Line: <b>Cash and cash equivalents</b>.", a(Q_BS, "10-Q p.2"),
          "Use the 2026-09-30 column, not 2025-12-31."),
     ]),
    ("C. Cost of capital: rows 44-48, column D",
     "Type percentages as 4.2% or 0.042.",
     [
         ("C1", "Risk-free rate", "10-year US Treasury yield on the valuation date.",
          f"{a('https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve', 'Treasury: daily yield curve')} · "
          f"{a('https://fred.stlouisfed.org/series/DGS10', 'FRED: DGS10')}",
          "Treasury's \"10 Yr\" column posts same day; FRED lags a day."),
         ("C2", "Equity risk premium", "Damodaran's implied ERP for the S&amp;P 500, latest month.",
          a(DAM + "implpr.html", "Damodaran: implied ERP"), "Write the month you used in column L."),
         ("C3", "Beta", "Yahoo's \"Beta (5Y Monthly)\", or Damodaran's Aerospace/Defense industry beta. Pick one and name it.",
          f"{a(YH + 'NOC/key-statistics/', 'Yahoo: NOC statistics')} · {a(DAM + 'Betas.html', 'Damodaran: industry betas')}",
          "Defense primes have low betas (the customer is the US government). A very low beta can push WACC near the "
          "growth rate; the check row catches that."),
         ("C4", "Pre-tax cost of debt", "What NOC would pay to borrow today: the BBB corporate bond yield.",
          a("https://fred.stlouisfed.org/series/BAMLC0A4CBBBEY", "FRED: BBB corporate yield"),
          f"Sanity check: FY2025 interest expense (10-K p.48) / average 2024-25 debt (Note 9, {a(K_DEBT, 'p.68')})."),
         ("C5", "Tax rate", "One rate, used for both NOPAT and the debt tax shield. Either the 21% federal statutory rate "
          "or NOC's effective rate (FY2025: 17.5%). Say which in column L.",
          a(K_TAX, "10-K Note 6, p.62"), "Effective rate = income tax expense / earnings before income taxes, both on 10-K p.48."),
     ]),
    ("D. Forecast: rows 14-18, columns FY2026E to FY2030E",
     "Columns D-F of the same rows already show the historical ratio. Start there, adjust with guidance, and write one "
     "line of reasoning per row in column L.",
     [
         ("D1", "Revenue growth",
          "FY2026E: midpoint of 2026 sales guidance (\"2026 Guidance\" table) vs FY2025 revenue (A1). FY2027E-30E: your call; "
          "the release headline gives backlog ($110bn) and book-to-bill (1.5x).",
          a(ER, "Q3 2026 earnings release"), ""),
         ("D2", "EBIT margin", "The historical margin in row 15, adjusted for the one-offs listed under A2.",
          a(ER, "Q3 2026 earnings release"),
          "Guidance gives <b>segment</b> operating income, which excludes the FAS/CAS adjustment and corporate costs. "
          "Don't plug the segment margin in directly."),
         ("D3", "D&amp;A % of revenue", "Historical ratio, row 16.", "", ""),
         ("D4", "Capex % of revenue", "Historical ratio, row 17.", a(K_LIQ, "10-K Liquidity, p.38"),
          "Over five years capex and D&amp;A should land close together. Capex far below D&amp;A forever means a shrinking business."),
         ("D5", "Working-capital investment", "Share of each year's revenue increase tied up in working capital. "
          "Historical ratio, row 18. Use an average, not one year.", "", ""),
     ]),
    ("E. Terminal value: row 49, column D",
     "",
     [
         ("E1", "Terminal growth", "Growth forever after FY2030. Typically 2-3%. Must be below WACC.", "",
          "Above ~4% (long-run nominal GDP) is hard to defend for any company."),
     ]),
]

RULES = [
    "<b>One date.</b> Price, Treasury yield and anything else market-based from the same day (B1).",
    "<b>Units.</b> $ millions, except per-share ($) and shares (millions).",
    "<b>Signs.</b> Capex positive. Working capital exactly as printed.",
    "<b>Yellow only.</b> Black cells are formulas. If an output looks wrong, the fix is in a yellow cell.",
    "<b>Check rows read 0.</b> If one doesn't, stop and fix it before anything goes in the deck.",
    "<b>Column L.</b> Source and date for every number. No source, not in the pitch.",
]

LEFT_OUT = [
    "<b>Exit-multiple terminal value.</b> Perpetuity growth only. Cross-check it yourself: terminal value / FY2030 EBITDA "
    f"should sit near peer EV/EBITDA ({a(YH + 'LMT/key-statistics/', 'LMT')}, {a(YH + 'GD/key-statistics/', 'GD')}, "
    f"{a(YH + 'LHX/key-statistics/', 'LHX')}, {a(YH + 'RTX/key-statistics/', 'RTX')}).",
    "<b>Mid-year discounting.</b> Cash is treated as arriving at year end, which makes the answer slightly conservative.",
    "<b>Stock-based compensation.</b> About 0.3% of sales at NOC, so leaving it out moves value by roughly 1-2%.",
    "<b>Pension and leases.</b> NOC has a pension liability (10-Q p.2) that a fuller model treats as debt. Leases are "
    "left out on purpose: EBIT is already after rent.",
    "<b>The full version.</b> NOC_DCF_Template_v1.xlsx has all of the above if the team wants it.",
]

EXTRA = [
    (EDGAR, "SEC EDGAR: every NOC filing", "10-Ks, 10-Qs and 8-Ks in date order. Use it if a link above ever moves."),
    (IR, "NOC investor relations", "Earnings decks, call webcasts, the annual report."),
    (DAM + "vebitda.html", "Damodaran: EV/EBITDA by industry", "For the exit-multiple cross-check."),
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
    td.id { font-weight: 700; color: #1F3864; }
    td.name { font-weight: 700; }
    .watch { color: #7a4a00; font-size: 9pt; margin-top: 3pt; }
    a { color: #0645AD; text-decoration: none; }
    ul { margin: 4pt 0 0 14pt; padding: 0; } li { margin-bottom: 3pt; }
    .box { border: 0.8pt solid #1F3864; padding: 6pt 10pt; margin-top: 8pt; }
    """
    out = [f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>",
           "<h1>Northrop Grumman (NOC) simple DCF: where the numbers are</h1>",
           "<div class='sub'>For NOC_DCF_Template_v2.xlsx · built 2026-10-28 · links checked 2026-10-28</div>",
           "<p>Every yellow cell in the template has a guide # in column L. Find it below, click the link (SEC links jump "
           "straight to the right statement), and copy the number from the line named in bold. 46 cells in total; "
           "15 history, 6 market data, 5 cost of capital, 25 forecast, 1 terminal. Budget about an hour.</p>",
           "<div class='box'><b>The three documents you need</b><ul>"
           f"<li>{a(K, 'Form 10-K, fiscal year 2025')} (filed 2026-01-27): history, section A.</li>"
           f"<li>{a(Q, 'Form 10-Q, Q3 2026')} (filed 2026-10-20): shares, debt, cash, section B.</li>"
           f"<li>{a(ER, 'Q3 2026 earnings release')} (2026-10-20): 2026 guidance, section D.</li>"
           "</ul>Page numbers are the filing's own printed page numbers.</div>",
           "<h2>Rules</h2><ul>" + "".join(f"<li>{r}</li>" for r in RULES) + "</ul>"]
    cols = "<colgroup><col style='width:26pt'><col style='width:100pt'><col><col style='width:118pt'></colgroup>"
    for title, lead, rows in SECTIONS:
        trs = []
        for gid, name, where, link, watch in rows:
            w = f"<div class='watch'>{watch}</div>" if watch else ""
            trs.append(f"<tr><td class='id'>{gid}</td><td class='name'>{name}</td><td>{where}{w}</td><td>{link}</td></tr>")
        out.append("<div style='break-inside: avoid'>")
        out.append(f"<h2>{title}</h2>")
        if lead:
            out.append(f"<div class='lead'>{lead}</div>")
        out.append(f"<table>{cols}<tr><th>#</th><th>Input</th><th>Where exactly</th><th>Link</th></tr>{trs[0]}</table></div>")
        if trs[1:]:
            out.append(f"<table>{cols}{''.join(trs[1:])}</table>")
    out.append("<h2>F. Left out to keep it simple</h2><ul>" + "".join(f"<li>{x}</li>" for x in LEFT_OUT) + "</ul>")
    out.append("<h2>Other useful links</h2><ul>" +
               "".join(f"<li>{a(u, t)}: {d}</li>" for u, t, d in EXTRA) + "</ul>")
    out.append("</body></html>")
    return "\n".join(out)


def main():
    page_html = HERE / "guide_v2.html"
    page_html.write_text(html(), encoding="utf-8")
    pdf = HERE / "NOC_DCF_Source_Guide_v2.pdf"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(page_html.as_uri())
        pg.pdf(path=str(pdf), format="Letter", print_background=True,
               display_header_footer=True, header_template="<span></span>",
               footer_template="<div style='font-size:8px;color:#888;width:100%;text-align:center'>"
                               "NOC simple DCF source guide · page <span class='pageNumber'></span> of <span class='totalPages'></span></div>",
               margin={"top": "0.6in", "bottom": "0.7in", "left": "0.6in", "right": "0.6in"})
        b.close()
    print("wrote", pdf)


if __name__ == "__main__":
    main()
