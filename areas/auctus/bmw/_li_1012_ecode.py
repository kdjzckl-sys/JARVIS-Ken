import re, json, time, html, sys
import requests
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
CODES = {
 "Village of Amityville": "AM0762", "Town of Babylon": "BA0924", "Village of Babylon": "BA0592",
 "Village of Bellport": "BE0526", "Village of Brightwaters": "BR0326", "Town of Brookhaven": "BR0012",
 "Village of Cedarhurst": "CE1549", "Village of East Hampton": "EA0361", "Village of East Rockaway": "EA0899",
 "Village of Farmingdale": "FA0311", "Village of Floral Park": "FL0046", "Village of Freeport": "FR0651",
 "Village of Garden City": "GA0634", "City of Glen Cove": "GL1564", "Village of Great Neck": "GR0590",
 "Town of Hempstead": "HE0207", "Village of Hempstead": "HE0909", "Town of Huntington": "HU0566",
 "Village of Islandia": "IS1122", "Town of Islip": "IS0324", "Village of Lawrence": "LA1034",
 "Village of Lindenhurst": "LI0062", "Village of Lynbrook": "LY0558", "Village of Malverne": "MA0211",
 "Village of Massapequa Park": "MA0905", "Village of Mineola": "MI0069", "Town of North Hempstead": "NO0081",
 "Village of Northport": "NO0083", "Town of Oyster Bay": "OY1221", "Village of Patchogue": "PA0323",
 "Village of Port Jefferson": "PO0346", "Town of Riverhead": "RI0508", "Village of Rockville Centre": "RO0303",
 "Town of Smithtown": "SM0115", "Village of Southampton": "SO0841", "Town of Southold": "SO0452",
 "Village of Valley Stream": "VA0219", "Village of Westbury": "WE0136", "Village of Westhampton Beach": "WE0779",
 "Village of Williston Park": "WI1739",
}
only = sys.argv[1:]
s = requests.Session(); s.headers.update(UA)
for n, c in CODES.items():
    if only and c not in only:
        continue
    txt = ''
    for attempt in range(3):
        try:
            r = s.get("https://ecode360.com/%s/laws" % c, timeout=40)
            txt = r.text
            if 'Just a moment' in txt[:3000]:
                time.sleep(4); continue
            break
        except Exception as e:
            txt = 'ERR ' + str(e); time.sleep(3)
    if 'Just a moment' in txt[:3000]:
        print('##', n, c, 'CF-BLOCK'); continue
    t = re.sub(r'<script.*?</script>', '', txt, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t); t = html.unescape(t); t = re.sub(r'\s+', ' ', t)
    dates = [(m.start(), m.group(0)) for m in re.finditer(r'20\d\d-\d\d-\d\d', t)]
    rows = []
    for pos, d in dates:
        if d >= '2026-01-01':
            rows.append((d, t[max(0, pos-60):pos+170]))
    print('##', n, c, 'dates', len(dates), 'rows2026', len(rows))
    for d, ctx in rows[:25]:
        print('   ', d, '|', ctx)
    time.sleep(0.6)
