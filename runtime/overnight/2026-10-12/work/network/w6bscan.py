"""Scan saved pages: report files with trader words AND a personal own-domain email (plain, mailto, cf-decoded, data-email).
Usage: python -I w6bscan.py DIR [all]
"""
import os
import re
import sys

GEN = re.compile(r"^(info|contact|clientservices?|client\.services|marketing|careers|hr|compliance|ir|trading|operations|ops|admin|sales|name|user|email|example|press|media|investor|investors|support|service|help|office|jobs|recruiting)@", re.I)
TR = re.compile(r"trader|head of trading|director of trading|trading desk|trading associate", re.I)


def cfdecode(h):
    k = int(h[:2], 16)
    return "".join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


def main():
    d = sys.argv[1]
    show_all = len(sys.argv) > 2
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".html"):
            continue
        host = re.sub(r"\.(home|t\d+|p\d+|\d+)\.html$", "", fn)
        raw = open(os.path.join(d, fn), encoding="utf-8", errors="replace").read()
        t = len(TR.findall(raw))
        ems = set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", raw))
        for h in re.findall(r'data-cfemail="([0-9a-fA-F]+)"', raw) + re.findall(r"email-protection#([0-9a-fA-F]+)", raw):
            try:
                ems.add(cfdecode(h) + "[cf]")
            except ValueError:
                pass
        dom = host.split(".")[0]
        own = sorted(e for e in ems if dom.lower() in e.lower() and not GEN.match(e))
        if t and (own or show_all):
            print(fn, "trad=%d" % t, own[:12])


main()
