# -*- coding: utf-8 -*-
"""Write assets/qr-apply.svg: the QR on poster #13 (r8, 2026-11-05) that opens the student
application form for the Dec 2 Nasdaq visit.

    py make_qr.py

The URL is the form's own short link from Microsoft Forms > Collect responses. Error level M
keeps the code at version 3 (29 modules), coarse enough to scan off a phone screen at 1080 px.
Dark modules on a cream plate (#p13 .qr13 in posters.tpl.html): an inverted code on the navy
board scans unreliably on some phone readers.
"""
import os
import segno

URL = "https://forms.cloud.microsoft/r/yhc58yDeh2"
HERE = os.path.dirname(os.path.abspath(__file__))

qr = segno.make(URL, error="m")
out = os.path.join(HERE, "assets", "qr-apply.svg")
# omitsize: write a viewBox instead of width/height="29", so the <img> scales the code to the
# plate. Without it the SVG paints at 29 px in the plate's corner.
qr.save(out, kind="svg", border=0, dark="#101014", light=None, xmldecl=False, omitsize=True)
print("version %s, %d modules, error %s -> %s" % (qr.version, qr.symbol_size(border=0)[0], qr.error, out))
