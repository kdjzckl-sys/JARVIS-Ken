"""Generate the exit-table QR for The Journey survey.

Usage:
    uv run --with segno python make-qr.py <form-url>

Produces, next to this file:
    the-journey-survey-qr.png   large, plain, transparent-safe (for slides/print)
    the-journey-survey-qr.svg   vector, for anything printed at size
"""
import sys
import os

import segno


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    url = sys.argv[1].strip()
    if not url.startswith("http"):
        print("Refusing: that does not look like a URL:", url)
        sys.exit(1)

    here = os.path.dirname(os.path.abspath(__file__))
    png = os.path.join(here, "the-journey-survey-qr.png")
    svg = os.path.join(here, "the-journey-survey-qr.svg")

    # error correction 'h' so it still scans with a logo or a coffee ring on it
    qr = segno.make(url, error="h")
    qr.save(png, scale=16, border=3, dark="#0f2b3d", light="#ffffff")
    qr.save(svg, scale=16, border=3, dark="#0f2b3d", light="#ffffff")

    print("URL encoded:", url)
    print("PNG:", png)
    print("SVG:", svg)
    print("Version:", qr.version, "| error correction: H (30%)")


if __name__ == "__main__":
    main()
