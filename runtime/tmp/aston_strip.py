import re, html, sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

path = sys.argv[1]
needle = sys.argv[2] if len(sys.argv) > 2 else ""
span = int(sys.argv[3]) if len(sys.argv) > 3 else 3000

raw = open(path, encoding="utf-8", errors="replace").read()
raw = re.sub(r"(?is)<script[^>]*>.*?</script>", " ", raw)
raw = re.sub(r"(?is)<style[^>]*>.*?</style>", " ", raw)
text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw))
text = re.sub(r"[ \t]+", " ", text)
text = re.sub(r"\n\s*\n+", "\n", text)

if needle:
    i = text.find(needle)
    if i < 0:
        print("NEEDLE NOT FOUND: " + needle)
        sys.exit(2)
    print(text[i:i + span])
else:
    print(text[:span])
