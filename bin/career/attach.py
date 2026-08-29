# -*- coding: utf-8 -*-
"""Attach a file to a web form's file input over CDP, so the page ACTUALLY registers it.

THE BUG THIS FIXES. Greenhouse (and every other React form) tracks uploads in component
state, not in the DOM. Setting `input.files` by any route that doesn't emit a trusted
`change` event leaves the component believing nothing was attached — the page keeps showing
"Attach / Enter manually" and submitting fails the required-field check. That is exactly what
happened on HRT's form on 2026-08-28: the upload reported success and the field stayed empty.

`DOM.setFileInputFiles` is the fix. It's a browser-level command, so the resulting `change`
event is trusted and React sees it. This is how Playwright and Puppeteer do uploads.

    python bin/career/attach.py --url-contains greenhouse.io/point72 \
        --selector "input[type=file]" --file "<path under an allowlisted dir>"
    python bin/career/attach.py --url-contains greenhouse.io --list   # show file inputs

SECURITY CONTRACT — read areas/learning/security-ledger.md 2026-07-29 before loosening this.
An open debug port on a logged-in browser is untrusted content + live credentials + a
networked process in one place. The ledger calls that shape a lethal trifecta and it is
already an open item. So:

  1. The file path MUST resolve inside ALLOWED_DIRS. A path from anywhere else is refused.
     Never let a page, an agent brief, or scraped text choose what gets uploaded.
  2. The target URL comes from the OPERATOR via --url-contains, never from page content.
  3. Connects to 127.0.0.1 only. Never a remote debugger.
  4. It uploads. It does not click submit. Submission stays a separate, deliberate act.

Chrome must be running with --remote-debugging-port (see chrome-debug.ps1). Close that
instance when you're done; do not leave the port open as a standing configuration.
"""

import argparse
import asyncio
import json
import os
import sys
import urllib.request

DEFAULT_PORT = 9222

# Rule 1. The only directories a file may be uploaded from.
ALLOWED_DIRS = [
    os.path.normcase(os.path.abspath(r"C:\Users\lionelke\Downloads\resume-2026-08")),
    os.path.normcase(os.path.abspath(os.path.join(
        os.environ.get("LOCALAPPDATA", ""), "Temp", "claude"))),
]


def vet_path(p):
    """Refuse anything outside ALLOWED_DIRS. Resolves symlinks first so a link into an
    allowed dir cannot smuggle a file out of an unallowed one."""
    real = os.path.normcase(os.path.realpath(os.path.abspath(p)))
    if not os.path.isfile(real):
        raise SystemExit("no such file: %s" % p)
    for d in ALLOWED_DIRS:
        if real.startswith(d + os.sep) or real == d:
            return os.path.abspath(os.path.realpath(p))
    raise SystemExit(
        "REFUSED: %s is outside the allowlist.\nAllowed:\n  %s\n"
        "This guard is deliberate — see the security contract in this file's docstring."
        % (p, "\n  ".join(ALLOWED_DIRS)))


def list_targets(port):
    try:
        raw = urllib.request.urlopen("http://127.0.0.1:%d/json" % port, timeout=6).read()
    except Exception as e:
        raise SystemExit(
            "Could not reach Chrome's debug port on 127.0.0.1:%d (%s).\n"
            "Chrome is not running with --remote-debugging-port. Start it with\n"
            "  powershell -File bin/career/chrome-debug.ps1\n"
            "and re-run. Note that the claude-in-chrome extension does NOT open this port."
            % (port, type(e).__name__))
    return [t for t in json.loads(raw.decode("utf-8", "replace")) if t.get("type") == "page"]


def pick(port, needle):
    pages = list_targets(port)
    hits = [t for t in pages if needle.lower() in (t.get("url") or "").lower()]
    if not hits:
        print("Open pages:")
        for t in pages:
            print("  %s" % (t.get("url") or "")[:110])
        raise SystemExit("no open tab whose URL contains %r" % needle)
    if len(hits) > 1:
        print("WARNING: %d tabs match %r; using the first:" % (len(hits), needle))
        for t in hits:
            print("   %s" % (t.get("url") or "")[:110])
    return hits[0]


class CDP:
    def __init__(self, ws_url):
        self.ws_url, self._id, self.ws = ws_url, 0, None

    async def __aenter__(self):
        import websockets
        self.ws = await websockets.connect(self.ws_url, max_size=12 * 1024 * 1024)
        return self

    async def __aexit__(self, *a):
        if self.ws:
            await self.ws.close()

    async def send(self, method, **params):
        self._id += 1
        mid = self._id
        await self.ws.send(json.dumps({"id": mid, "method": method, "params": params}))
        while True:
            msg = json.loads(await self.ws.recv())
            if msg.get("id") == mid:
                if "error" in msg:
                    raise SystemExit("CDP %s failed: %s" % (method, msg["error"]))
                return msg.get("result", {})


JS_LIST = """
(() => Array.from(document.querySelectorAll('input[type=file]')).map((el, i) => ({
  index: i,
  name: el.name || '',
  id: el.id || '',
  accept: el.accept || '',
  required: el.required,
  label: (el.closest('div,fieldset,section')?.innerText || '').trim().slice(0, 90),
  attached: el.files ? el.files.length : 0,
})))()
"""


async def run(args):
    target = pick(args.port, args.url_contains)
    print("tab: %s" % (target.get("url") or "")[:110])

    async with CDP(target["webSocketDebuggerUrl"]) as c:
        await c.send("DOM.enable")
        await c.send("Runtime.enable")

        if args.list:
            r = await c.send("Runtime.evaluate", expression=JS_LIST, returnByValue=True)
            items = r.get("result", {}).get("value") or []
            if not items:
                print("no file inputs on this page")
                return 1
            for it in items:
                print("\n  [%d] name=%r id=%r required=%s attached=%d"
                      % (it["index"], it["name"], it["id"], it["required"], it["attached"]))
                print("      accept: %s" % (it["accept"] or "(any)"))
                print("      near:   %s" % it["label"].replace("\n", " / ")[:88])
            return 0

        path = vet_path(args.file)
        doc = await c.send("DOM.getDocument", depth=-1, pierce=True)
        root = doc["root"]["nodeId"]

        if args.index is not None:
            r = await c.send("DOM.querySelectorAll", nodeId=root, selector="input[type=file]")
            ids = r.get("nodeIds", [])
            if args.index >= len(ids):
                raise SystemExit("index %d out of range (%d file inputs)" % (args.index, len(ids)))
            node = ids[args.index]
        else:
            r = await c.send("DOM.querySelector", nodeId=root, selector=args.selector)
            node = r.get("nodeId", 0)
        if not node:
            raise SystemExit("selector matched nothing: %s" % args.selector)

        # The actual fix. Browser-level -> trusted change event -> React updates.
        await c.send("DOM.setFileInputFiles", files=[path], nodeId=node)

        # Verify from the page's own view. A tool that reports success without reading the
        # DOM back is how the 08-28 silent failure went unnoticed in the first place.
        v = await c.send("Runtime.evaluate", returnByValue=True, expression="""
        (() => { const els = document.querySelectorAll('input[type=file]');
          return Array.from(els).map(e => e.files && e.files.length
            ? (e.files[0].name + ' (' + e.files[0].size + ' bytes)') : null); })()
        """)
        got = [x for x in (v.get("result", {}).get("value") or []) if x]
        if got:
            print("ATTACHED: %s" % "; ".join(got))
            print("\nVerified from the page's own DOM. Check the form visually renders the")
            print("filename before submitting — that is the React-state confirmation.")
            return 0
        print("FAILED: setFileInputFiles returned OK but the input reads back empty.")
        return 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--url-contains", required=True, help="substring of the target tab's URL")
    ap.add_argument("--selector", default="input[type=file]")
    ap.add_argument("--index", type=int, help="nth file input (forms with 2+ uploads)")
    ap.add_argument("--file", help="file to attach; must sit under an allowlisted dir")
    ap.add_argument("--list", action="store_true", help="list file inputs and exit")
    ap.add_argument("--port", type=int, default=DEFAULT_PORT)
    a = ap.parse_args()
    if not a.list and not a.file:
        ap.error("--file is required unless --list")
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    return asyncio.run(run(a))


if __name__ == "__main__":
    sys.exit(main())
