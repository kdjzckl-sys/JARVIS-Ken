"""CI-style grep: the web app has no write path (ruling, "Actioning ... never").

Fails on any <form>, form action, "use server", server action, non-GET route
handler, dangerouslySetInnerHTML or markdown renderer anywhere in web/ source.
The last test seeds a violating file to prove the scanner can go red.
"""
from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from pathlib import Path

from _util import PKG

WEB = PKG / "web"
SKIP_DIRS = {"node_modules", ".next", ".preview-state"}
EXTS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"}

RULES = [
    ("form element", re.compile(r"<\s*form\b", re.I)),
    ("form action prop", re.compile(r"\b(formAction|action)\s*=\s*\{")),
    ("use server", re.compile(r"""["']use server["']""")),
    ("non-GET handler", re.compile(r"export\s+(async\s+)?(function|const)\s+(POST|PUT|PATCH|DELETE|OPTIONS)\b")),
    ("non-GET handler re-export", re.compile(r"export\s*\{[^}]*\b(POST|PUT|PATCH|DELETE|OPTIONS)\b[^}]*\}")),
    ("dangerouslySetInnerHTML", re.compile(r"dangerouslySetInnerHTML")),
    ("markdown renderer", re.compile(r"""from\s+["'](react-markdown|marked|markdown-it|remark|rehype)""")),
    ("useActionState/useFormState", re.compile(r"\buse(ActionState|FormState)\b")),
]


def scan(root: Path) -> list[str]:
    out = []
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts) or p.suffix not in EXTS or not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for name, rx in RULES:
            if rx.search(text):
                out.append(f"{p.relative_to(root)}: {name}")
        if p.name.startswith("route."):
            exported = set(re.findall(r"export\s+(?:async\s+)?function\s+([A-Z]+)\b", text))
            if exported - {"GET"}:
                out.append(f"{p.relative_to(root)}: route exports {sorted(exported - {'GET'})}")
    return out


class NoWritePaths(unittest.TestCase):
    def test_web_has_no_write_path(self):
        self.assertTrue((WEB / "app").is_dir())
        self.assertEqual(scan(WEB), [])

    def test_every_route_exports_get(self):
        routes = list((WEB / "app").rglob("route.ts"))
        self.assertGreater(len(routes), 0)
        for r in routes:
            self.assertRegex(r.read_text(encoding="utf-8"), r"export\s+async\s+function\s+GET\b", str(r))

    def test_scanner_goes_red(self):
        tmp = Path(tempfile.mkdtemp(prefix="cockpit-grep-"))
        try:
            (tmp / "app" / "api" / "x").mkdir(parents=True)
            (tmp / "app" / "api" / "x" / "route.ts").write_text("export async function POST() {}\n", encoding="utf-8")
            (tmp / "app" / "a.tsx").write_text('"use server";\nexport default () => <form action={f} />;\n',
                                               encoding="utf-8")
            hits = scan(tmp)
            self.assertTrue(any("non-GET handler" in h for h in hits))
            self.assertTrue(any("use server" in h for h in hits))
            self.assertTrue(any("form element" in h for h in hits))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
