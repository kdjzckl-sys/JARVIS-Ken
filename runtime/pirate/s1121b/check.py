import datetime as d
for s in ['2026-12-24', '2026-12-28', '2026-12-29', '2027-01-15', '2027-01-22',
          '2027-01-26', '2027-02-02', '2027-02-19', '2027-03-16', '2026-12-10',
          '2026-12-11', '2026-12-14']:
    print(s, d.date.fromisoformat(s).strftime('%a'))
m = [
    ('EA', 'Michael, thanks for connecting. Following up on Tue Jan 26 at 6pm ET: 30 min on Zoom with two Hall Street Fund analysts on the Seton Hall-to-Merrill advisor path. A 15-min call works too, and a no is fine. Kenneth Lionel, PM, Hall Street Fund'),
    ('EB', 'James, thanks for connecting. Following up on Tue Jan 26 at 6:45pm ET: 30 min on Zoom with two Hall Street Fund analysts on how a junior advisor works inside a Merrill team. A 15-min call works too, and a no is fine. Kenneth Lionel, PM, Hall Street Fund'),
    ('EC', 'Vincent, thanks for connecting. Following up on Tue Feb 2 at 6pm ET: 30 min on Zoom with two Hall Street Fund analysts on the Seton Hall-to-Merrill path in Melville. A 15-min call works too, and a no is fine. Kenneth Lionel, PM, Hall Street Fund'),
]
for k, v in m:
    print(k, len(v))
