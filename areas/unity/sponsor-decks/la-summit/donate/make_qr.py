"""Build the LA Summit donation QR codes (the QR goes straight to PayPal, not to the page).

    py make_qr.py

Writes, next to this file:
    assets/donate-qr.svg       page copy: ink modules, transparent ground, no quiet zone (the card supplies it)
    Unity-LA-Donate-QR.png     print/slides: ink on white, 4-module quiet zone, 1 module = 24 px
    Unity-LA-Donate-QR.svg     same, vector, for anything printed at size
"""
import os
import segno

URL = "https://www.paypal.com/donate/?hosted_button_id=F6FVT34YW294A"
INK = "#0F0E0D"
HERE = os.path.dirname(os.path.abspath(__file__))

# Q (25%) keeps the code coarse enough to scan off a projector from the back of a room.
qr = segno.make(URL, error="q", micro=False)
qr.save(os.path.join(HERE, "assets", "donate-qr.svg"), kind="svg", border=0, dark=INK, light=None, omitsize=True)
qr.save(os.path.join(HERE, "Unity-LA-Donate-QR.png"), scale=24, border=4, dark=INK, light="#FFFFFF")
qr.save(os.path.join(HERE, "Unity-LA-Donate-QR.svg"), scale=24, border=4, dark=INK, light="#FFFFFF")
print("encoded:", URL)
print("version:", qr.version, "| modules:", qr.symbol_size(border=0)[0], "| error: Q")
