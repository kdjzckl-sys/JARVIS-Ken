import re, sys
for f in sys.argv[1:]:
    t = open(f, encoding="utf8", errors="ignore").read()
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    t = re.sub(r"<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "\n", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    print("=====", f, len(t))
    print(t[:3500])
    print(sorted(set(re.findall(r"linkedin\.com/in/[^\"' ]+", open(f, encoding="utf8", errors="ignore").read()))))
