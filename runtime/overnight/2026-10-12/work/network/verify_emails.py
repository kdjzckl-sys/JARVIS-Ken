"""Re-fetch each accepted target's email_source_url and confirm the address is on the page
(plain text, mailto, or Cloudflare data-cfemail / email-protection hex). Also confirms the
title string appears on title_source_url. Usage: python -I verify_emails.py file1.json [file2.json ...]"""
import json, re, sys, subprocess

def fetch(url):
    try:
        r = subprocess.run(["curl", "-sL", "-m", "40", "-A", "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", url],
                           capture_output=True, timeout=60)
        return r.stdout.decode("utf-8", "ignore")
    except Exception as e:
        return ""

def cf_decode(h):
    k = int(h[:2], 16)
    return "".join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))

def emails_in(html):
    found = set(m.lower() for m in re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", html))
    for h in re.findall(r'data-cfemail="([0-9a-fA-F]+)"', html) + re.findall(r"email-protection#([0-9a-fA-F]+)", html):
        try:
            found.add(cf_decode(h).lower())
        except Exception:
            pass
    return found

cache = {}
for fn in sys.argv[1:]:
    for x in json.load(open(fn, encoding="utf-8")):
        u = x["email_source_url"]
        if u not in cache:
            cache[u] = fetch(u)
        html = cache[u]
        ok_e = x["email"].lower() in emails_in(html)
        tu = x["title_source_url"]
        if tu not in cache:
            cache[tu] = fetch(tu)
        t_html = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", cache[tu])).replace("&amp;", "&")
        first_tok = x["title_verbatim"].split(",")[0].strip()
        ok_t = first_tok.lower() in t_html.lower()
        ok_n = x["name"].split()[-1].lower() in t_html.lower()
        print(("OK  " if ok_e else "MISS") + " email  " + ("OK  " if ok_t else "MISS") + " title  " + ("OK  " if ok_n else "MISS") + " name  | " + x["name"] + " | " + x["email"] + " | bytes=" + str(len(html)))
