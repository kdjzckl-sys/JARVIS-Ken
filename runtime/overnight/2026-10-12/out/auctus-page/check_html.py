"""Structural check for a static HTML page: tag balance, duplicate ids,
anchors that point at missing ids, imgs without alt. Read-only."""
import sys
from html.parser import HTMLParser
from collections import Counter

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.errors, self.ids, self.hrefs, self.noalt = [], [], [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and a.get("href", "").startswith("#"):
            self.hrefs.append(a["href"][1:])
        if tag == "img" and "alt" not in a:
            self.noalt += 1
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1][0] != tag:
            self.errors.append(f"unexpected </{tag}> at {self.getpos()} open={self.stack[-1] if self.stack else None}")
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    del self.stack[i:]
                    break
            return
        self.stack.pop()


p = P()
p.feed(open(sys.argv[1], encoding="utf-8").read())
dups = [k for k, v in Counter(p.ids).items() if v > 1]
missing = sorted({h for h in p.hrefs if h and h not in p.ids})
print("unclosed:", p.stack)
print("errors:", p.errors)
print("duplicate ids:", dups)
print("anchors to missing ids:", missing)
print("img without alt:", p.noalt)
ok = not (p.stack or p.errors or dups or missing or p.noalt)
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
