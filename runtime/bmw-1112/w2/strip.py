import sys, re
h = sys.stdin.read()
nl = chr(10)
t = re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S)
t = re.sub(r'<[^>]+>', nl, t)
t = re.sub(nl + r'\s*' + nl + r'+', nl, t)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
print(t[:n])
