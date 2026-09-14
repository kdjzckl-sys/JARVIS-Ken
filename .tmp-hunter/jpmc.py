# -*- coding: utf-8 -*-
import os, re
os.chdir(r'C:\Users\lionelke\Downloads\JARVIS\areas\career\roles')
p = 'jpmorganchase-career-edyou-academy.md'
t = open(p, encoding='utf-8').read()
print([l for l in t.split('\n')[:30] if l.startswith(('date_confidence','closes','opens','eligible','class_years'))][:5])
t = re.sub(r'^date_confidence: stated$', 'date_confidence: estimated', t, count=1, flags=re.M)
log = """
- 2026-09-14 - **THE HOLD IS RESOLVED IN THE ONLY DIRECTION THAT COSTS NOTHING, AND THE DATE IS
  DEMOTED TO `estimated`.**
  **What was re-checked first-party today:** JPMorganChase's own programme page
  (`jpmorganchase.com/careers/explore-opportunities/programs/career-edyou`) HTTP 200, 122,258 bytes,
  **full prose extracted**. It states the population verbatim - *"Career.edYOU Academy is a selective,
  virtual educational program designed for **college sophomores** in the United States"* and *"This
  virtual program is designed for college sophomores studying in the United States"* - and it states
  **no deadline anywhere on the page.** Its only call to action is a Register button pointing at the
  Yello form.
  **The Yello form still cannot be read.** `jpmc.recsolu.com/app/collect/event/HgFqy1_UgpzWpb1C54nl3g/registration`
  returns HTTP 200 and **529 bytes of SPA shell**. Five candidate Yello API paths were probed: four
  return **401**, and the one that returns 200 (`/app/collect/api/event/...`) serves the same 529-byte
  shell, i.e. it is the client-side catch-all, not an API. **There is no permitted way left.**
  Rendering it in a browser is forbidden - no headless browser against an application surface.
  > **So: `date_confidence` goes `stated` -> `estimated`.** 2026-09-18 was read off a 09-10 render
  > that two subsequent passes have failed to reproduce. **A date hunter cannot re-retrieve is not a
  > stated date, whatever it was when it was captured.** Keeping it labelled `stated` was the quiet
  > error in this file.
  > **And the operational consequence is the opposite of a demotion.** An unconfirmable near deadline
  > on a free virtual sophomore programme is an argument for doing it *today*, not for deferring it:
  > registration is a short form, the downside of being early is zero, and the downside of the date
  > being real and passing is a whole semester of the programme. **It stays in the queue at slot 2
  > and the instruction is "register today", not "plan around 09-18".**
  **Eligibility is the part that is solid and it got stronger:** *"designed for college sophomores"*,
  retrieved first-party twice now. He is a sophomore. That is the gate, and it is stated.
"""
t = t.rstrip('\n') + '\n' + log.strip('\n') + '\n'
open(p, 'w', encoding='utf-8').write(t)
print('ok')
