"""ANVIL follow-up (2026-11-13): the close-kit agreement DRAFTS tie the Diagnostic readout to Fridays/Saturdays.
Auctus call hours are now Mon-Fri 12-5pm + Sat 3-5pm ET (Kenneth 11-12/11-13). These are unsigned templates,
so the clause is updated to the real hours. Kenneth reviews any agreement before it goes to a client. Class C.
"""
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'csuite/2026-10-19-hour/close-kit'
OLD = ("Auctus holds client calls on Fridays and Saturdays, so the readout call takes place on the first Friday or "
       "Saturday on or after day 7, and no later than 8 calendar days after kickoff.")
NEW = ("Auctus holds client calls Monday to Friday from 12:00 to 5:00 pm ET and on Saturday from 3:00 to 5:00 pm ET, "
       "so the readout call takes place in the first of those windows on or after day 7, and no later than 8 calendar "
       "days after kickoff.")
for name in ('02-diagnostic-agreement-DRAFT.txt', '02a-agreement-on-call-DRAFT.txt'):
    p = D / name
    s = p.read_text(encoding='utf-8')
    if OLD in s:
        p.write_text(s.replace(OLD, NEW), encoding='utf-8')
        print('fixed', name)
    else:
        print('clause not found, left alone:', name)
