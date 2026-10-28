import re, html, sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

path = sys.argv[1]
needle = sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
after = int(sys.argv[4]) if len(sys.argv) > 4 else 300

raw = open(path, encoding="utf-8", errors="replace").read()
raw = re.sub(r"(?is)<script[^>]*>.*?</script>", " ", raw)
raw = re.sub(r"(?is)<style[^>]*>.*?</style>", " ", raw)
text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw))
text = re.sub(r"[ " + chr(9) + r"]+", " ", text)
text = re.sub(r"\n\s*\n+", "\n", text)

i = text.find(needle)
if i < 0:
    print("NEEDLE NOT FOUND: " + needle)
    sys.exit(2)
print(text[max(0, i - before):i + after])
