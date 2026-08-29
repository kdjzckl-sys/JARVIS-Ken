# -*- coding: utf-8 -*-
"""Attach a file to a web application form by driving a running Chrome with Playwright.

WHICH PLAYWRIGHT APPROACH WORKED, AND WHY (2026-08-28, verified on a live Greenhouse form).
Route (a) — `page.expect_file_chooser()` wrapped around a real `locator.click()` — is the one
that works, and it is what this file uses first. It succeeds because Playwright's click is not
a synthetic `el.click()`: it scrolls the element into the viewport itself, waits for
actionability (visible / stable / receives-events / enabled), and then dispatches real CDP
`Input.dispatchMouseEvent` calls that carry user activation. Chrome therefore agrees to open a
file chooser, Playwright intercepts it instead of the OS dialog, and `set_files()` writes
through the browser so the resulting `change` event is TRUSTED and React sees it.

That is precisely the set of problems the hand-rolled CDP version could not solve. Recorded so
nobody re-derives them: (1) `nodeId`s from `DOM.getDocument` go stale and `setFileInputFiles`
then returns OK while attaching nothing; (2) Greenhouse keeps NO persistent `input[type=file]`
— `document.querySelectorAll('input[type=file]').length` is 0 until the control is clicked, so
there is usually no node to target; (3) the two iframes on the page are reCAPTCHA, not the
form, so cross-frame was a dead end; (4) a synthetic `el.click()` carries no user activation
and Chrome refuses to open a chooser for it; (5) the Attach button reported
`getBoundingClientRect().y == -682` against `innerHeight` 638 and `scrollIntoView` would not
move it, so the dispatched click landed off-target. Playwright's actionability layer handles
all five without any of them being special-cased here.

Route (b) — `locator.set_input_files()` against the hidden `#resume` input — is kept as a
fallback for forms that DO keep a persistent input. It is tried only if (a) finds no chooser.

    python bin/career/attach.py --url-contains greenhouse.io/point72 \
        --file "<path under an allowlisted dir>"
    python bin/career/attach.py --url-contains greenhouse.io --list   # show inputs + controls

Requires: playwright (pip). It does NOT need `playwright install` — this connects over CDP to
the Chrome that chrome-debug.ps1 already launched, it never launches a bundled browser.

SECURITY CONTRACT — read areas/learning/security-ledger.md 2026-07-29 before loosening this.
An open debug port on a logged-in browser is untrusted content + live credentials + a
networked process in one place. The ledger calls that shape a lethal trifecta and it is
already an open item. So:

  1. The file path MUST resolve inside ALLOWED_DIRS. A path from anywhere else is refused.
     Never let a page, an agent brief, or scraped text choose what gets uploaded.
  2. The target URL comes from the OPERATOR via --url-contains, never from page content.
  3. Connects to 127.0.0.1 only. Never a remote debugger.
  4. It uploads. It does NOT click submit — SUBMIT_RE below is an explicit refusal, so a
     control whose text reads like a submit button can never be clicked even if the page
     labels it "Attach". Submission stays a separate, deliberate, human act.

Chrome must be running with --remote-debugging-port (see chrome-debug.ps1). Close that
instance when you're done; do not leave the port open as a standing configuration.
"""

import argparse
import os
import re
import sys
import time
import urllib.request

DEFAULT_PORT = 9222

# Rule 1. The only directories a file may be uploaded from.
ALLOWED_DIRS = [
    os.path.normcase(os.path.abspath(r"C:\Users\lionelke\Downloads\resume-2026-08")),
    os.path.normcase(os.path.abspath(os.path.join(
        os.environ.get("LOCALAPPDATA", ""), "Temp", "claude"))),
]

# Controls we are willing to click to open a file chooser.
CONTROL_RE = re.compile(r"attach|upload|choose file|browse|add file|select file", re.I)

# Rule 4. Controls we refuse to click, no matter what else they say. This is a hard stop,
# not a heuristic: an "Attach and submit" button matches both, and the refusal wins.
SUBMIT_RE = re.compile(r"submit|send application|apply now|finish|continue|next\b", re.I)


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


def probe_port(port):
    """Fail with the fix, not with a stack trace, when the debug port isn't up."""
    try:
        urllib.request.urlopen("http://127.0.0.1:%d/json/version" % port, timeout=6).read()
    except Exception as e:
        raise SystemExit(
            "Could not reach Chrome's debug port on 127.0.0.1:%d (%s).\n"
            "Chrome is not running with --remote-debugging-port. Start it with\n"
            "  powershell -File bin/career/chrome-debug.ps1\n"
            "and re-run. Note that the claude-in-chrome extension does NOT open this port."
            % (port, type(e).__name__))


# Page targets that are safe to close because they hold no user state. Nothing else is
# ever closed — see close_blank_tabs.
BLANK_URLS = ("chrome://newtab/", "chrome://new-tab-page/", "about:blank", "")


def cdp_targets(port):
    import json as _json
    try:
        raw = urllib.request.urlopen("http://127.0.0.1:%d/json/list" % port, timeout=8).read()
        return _json.loads(raw.decode("utf-8", "replace"))
    except Exception:
        return []


def close_blank_tabs(port):
    """Close ONLY empty new-tab pages, and report what was closed.

    WHY THIS EXISTS (observed 2026-08-28). `connect_over_cdp` completed its websocket
    handshake and then hung indefinitely — no error, no output — twice in a row, while an
    open `chrome://newtab/` PAGE target was present alongside the omnibox-popup browser_ui
    targets. Closing that page target made connect succeed instantly. Playwright auto-attaches
    to every target, so one that never answers stalls the whole handshake.

    STATED HONESTLY: the exact trigger is NOT fully pinned down. Re-opening chrome://newtab/
    afterwards did not reproduce the hang, so the newtab page alone is not sufficient — some
    additional omnibox state was involved. What is established is that the hang happened, that
    closing the chrome:// page target cleared it, and that the real defect is an UNBOUNDED
    wait. The bounded timeout at the call site is the actual fix; this function is the
    cheap recovery step between retries.

    A new-tab page holds nothing the operator can lose. Real pages are NEVER touched.

    The URL must be in BLANK_URLS exactly."""
    closed = []
    for t in cdp_targets(port):
        if t.get("type") != "page":
            continue
        if (t.get("url") or "") not in BLANK_URLS:
            continue
        try:
            urllib.request.urlopen(
                "http://127.0.0.1:%d/json/close/%s" % (port, t["id"]), timeout=8).read()
            closed.append(t.get("url") or "(blank)")
        except Exception:
            pass
    return closed


def all_pages(browser):
    out = []
    for ctx in browser.contexts:
        for pg in ctx.pages:
            try:
                if pg.is_closed():
                    continue
                pg.url  # a crashed target raises here; skip it rather than dying
            except Exception:
                continue
            out.append(pg)
    return out


def pick_page(browser, needle):
    pages = all_pages(browser)
    hits = [pg for pg in pages if needle.lower() in (pg.url or "").lower()]
    if not hits:
        print("Open pages:")
        for pg in pages:
            print("  %s" % (pg.url or "")[:110])
        raise SystemExit("no open tab whose URL contains %r" % needle)
    if len(hits) > 1:
        print("WARNING: %d tabs match %r; using the first:" % (len(hits), needle))
        for pg in hits:
            print("   %s" % (pg.url or "")[:110])
    return hits[0]


# JS below is r-string on purpose. It contains \n and \. that must reach the browser
# intact; a non-raw literal collapses them and silently breaks the regexes.
JS_LIST_INPUTS = r"""
() => Array.from(document.querySelectorAll('input[type=file]')).map((el, i) => ({
  index: i,
  name: el.name || '',
  id: el.id || '',
  accept: el.accept || '',
  required: el.required,
  label: (el.closest('div,fieldset,section') ? el.closest('div,fieldset,section').innerText : '').trim().slice(0, 90),
  attached: el.files ? el.files.length : 0,
}))
"""

JS_READBACK = r"""
(want) => { const inputs = [];
  document.querySelectorAll('input[type=file]').forEach(e => {
    if (e.files && e.files.length)
      inputs.push({ id: e.id || e.name || '?', name: e.files[0].name, size: e.files[0].size });
  });
  // On Greenhouse the input is REMOVED from the DOM once the upload takes, so
  // input.files is empty on a SUCCESSFUL attach. Verified 2026-08-28: after a good
  // upload, querySelectorAll('input[type=file]') returns []. The rendered filename in
  // the form is therefore the only available proof, and it is the React-state proof.
  const form = document.querySelector('form') || document.body;
  const t = form.innerText || '';
  const m = t.match(/[^\n]*\.(pdf|docx?|txt|rtf)[^\n]*/i);
  return {
    inputs: inputs,
    matched: !!want && t.indexOf(want) !== -1,
    nearest: m ? m[0].trim().slice(0, 90) : '',
  }; }
"""


def control_candidates(page):
    """Visible clickable things whose text/aria-label reads like an upload control, minus
    anything that reads like a submit. Returns a Playwright locator plus its count."""
    loc = (page.locator("button:visible, [role=button]:visible, label:visible, a:visible")
               .filter(has_text=CONTROL_RE))
    try:
        n = loc.count()
    except Exception:
        n = 0
    return loc, n


def describe(loc_nth):
    try:
        txt = (loc_nth.inner_text(timeout=2000) or "").strip()
    except Exception:
        txt = ""
    if not txt:
        try:
            txt = (loc_nth.get_attribute("aria-label") or "").strip()
        except Exception:
            txt = ""
    return " ".join(txt.split())[:60]


def do_list(page):
    items = page.evaluate(JS_LIST_INPUTS) or []
    if items:
        print("\nfile inputs:")
        for it in items:
            print("\n  [%d] name=%r id=%r required=%s attached=%d"
                  % (it["index"], it["name"], it["id"], it["required"], it["attached"]))
            print("      accept: %s" % (it["accept"] or "(any)"))
            print("      near:   %s" % it["label"].replace("\n", " / ")[:88])
    else:
        print("\nfile inputs: none in the DOM right now.")
        print("  (normal for Greenhouse/Ashby — the input is created on click. See the")
        print("   attach controls below; --index selects among those.)")

    loc, n = control_candidates(page)
    print("\nattach controls (--index picks one of these):")
    if not n:
        print("  none found")
    for i in range(n):
        print("  [%d] %s" % (i, describe(loc.nth(i)) or "(no text)"))

    # After a SUCCESSFUL attach, Greenhouse removes both the input and the Attach button
    # and renders the filename instead — so "none found" above is what a fully-attached
    # form looks like, which reads exactly like a broken page. Say which one it is.
    rb = page.evaluate(JS_READBACK, "") or {}
    if rb.get("nearest"):
        print("\nalready attached: %s" % rb["nearest"])
        print("  (that is why the control list may be empty — nothing left to attach to)")
    return 0 if (items or n or rb.get("nearest")) else 1


def do_attach(page, path, index, selector):
    loc, n = control_candidates(page)
    approach = None
    chooser = None

    if n:
        idx = min(index, n - 1)
        target = loc.nth(idx)
        label = describe(target)
        if SUBMIT_RE.search(label):
            # Rule 4. Hard stop, before any click happens.
            raise SystemExit(
                "REFUSED: control [%d] reads %r, which matches the submit denylist.\n"
                "This tool uploads and never submits. Pick another --index." % (idx, label))
        print("control [%d/%d]: %r" % (idx, n, label))

        # ROUTE (a): real click + chooser interception. Playwright scrolls, waits for
        # actionability, and dispatches input events that carry user activation.
        try:
            with page.expect_file_chooser(timeout=15000) as info:
                target.click(timeout=10000)
            chooser = info.value
            approach = "expect_file_chooser + click"
        except Exception as e:
            print("route (a) no chooser: %s: %s"
                  % (type(e).__name__, str(e).splitlines()[0][:140]))
    else:
        print("no attach control matched %r on this page" % CONTROL_RE.pattern)

    if chooser is not None:
        chooser.set_files(path)
    else:
        # ROUTE (b): a persistent (often hidden) file input. set_input_files works on
        # hidden inputs and still emits a trusted change event.
        print("falling back to route (b): set_input_files on %r" % selector)
        try:
            inp = page.locator(selector)
            cnt = inp.count()
            if not cnt:
                raise SystemExit(
                    "No file chooser opened and no element matches %r.\n"
                    "Run with --list to see what this page actually exposes." % selector)
            inp.nth(min(index, cnt - 1)).set_input_files(path, timeout=10000)
            approach = "locator.set_input_files"
        except SystemExit:
            raise
        except Exception as e:
            raise SystemExit("route (b) failed: %s: %s"
                             % (type(e).__name__, str(e).splitlines()[0][:200]))

    print("route: %s" % approach)
    page.wait_for_timeout(1800)  # let the component re-render

    # Verify from the page's own view, and verify the SPECIFIC file. A tool that reports
    # success without reading the DOM back is how the 08-28 silent failure went unnoticed.
    # Matching any *.pdf line would have been almost as bad — it would go green on some
    # unrelated link — so success requires the basename we actually uploaded.
    want = os.path.basename(path)
    rb = page.evaluate(JS_READBACK, want) or {}
    inputs = rb.get("inputs") or []
    hit_input = [i for i in inputs if i.get("name") == want]

    for i in inputs:
        print("input[%s]: %s (%s bytes)" % (i.get("id"), i.get("name"), i.get("size")))
    if rb.get("matched"):
        print("rendered in form: %s" % want)
    elif rb.get("nearest"):
        print("nearest filename-ish text in form: %s" % rb["nearest"])

    if rb.get("matched") or hit_input:
        print("\nATTACHED (verified): %s" % want)
        print("Read back from the page's own DOM. Nothing was submitted — review the form")
        print("and submit it yourself.")
        return 0
    print("\nFAILED: the upload call returned OK but the page does not show %r." % want)
    print("Nothing above is proof of an attachment. Do not treat this as shipped.")
    return 1


def run(args):
    # Vet the path BEFORE touching the network. The first version checked the port first,
    # so an out-of-allowlist path died on a connection error instead of on the guard —
    # which meant the guard was never actually exercised by its own test.
    path = vet_path(args.file) if not args.list else None
    probe_port(args.port)

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise SystemExit(
            "playwright is not installed for this interpreter.\n"
            "  %s -m pip install playwright\n"
            "You do NOT need `playwright install` — this connects to the Chrome that\n"
            "chrome-debug.ps1 already started." % sys.executable)

    with sync_playwright() as p:
        # ALWAYS pass an explicit timeout. Without one this call hangs indefinitely with
        # zero output when a dead target is attached (see close_blank_tabs) — the operator
        # just watches a frozen terminal. A bounded failure with a diagnostic beats that.
        #
        # Two distinct failures were observed on 2026-08-28 and both are retried here:
        #   - "Connection closed while reading from the driver" — node driver startup race
        #     when two runs begin back to back; succeeded immediately on retry.
        #   - a hang past the websocket connect — a chrome://newtab/ page target that never
        #     answers auto-attach. Closing it fixes it, so we do that between attempts.
        browser = None
        for attempt in (1, 2, 3):
            try:
                browser = p.chromium.connect_over_cdp(
                    "http://127.0.0.1:%d" % args.port, timeout=20000)
                break
            except Exception as e:
                if attempt == 3:
                    stuck = ["%s | %s" % (t.get("type"), (t.get("url") or "")[:70])
                             for t in cdp_targets(args.port)]
                    raise SystemExit(
                        "Playwright could not attach to Chrome on 127.0.0.1:%d after 3 "
                        "tries.\nLast error: %s: %s\n\nThe debug port answers, so Chrome is "
                        "up — this is the CDP attach, not the browser.\nOpen targets:\n  %s\n\n"
                        "A target that never answers auto-attach stalls the handshake. Close "
                        "extra\ntabs in the debug Chrome and re-run."
                        % (args.port, type(e).__name__, str(e).splitlines()[0][:160],
                           "\n  ".join(stuck) or "(none)"))
                print("CDP attach failed (attempt %d): %s" % (attempt, type(e).__name__))
                gone = close_blank_tabs(args.port)
                if gone:
                    print("  closed idle new-tab target(s): %s" % ", ".join(gone))
                time.sleep(1.5)
        try:
            page = pick_page(browser, args.url_contains)
            print("tab: %s" % (page.url or "")[:110])
            if args.list:
                return do_list(page)
            return do_attach(page, path, args.index or 0, args.selector)
        finally:
            browser.close()  # disconnects from Chrome; does not close Chrome


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--url-contains", required=True, help="substring of the target tab's URL")
    ap.add_argument("--selector", default="input[type=file]",
                    help="route (b) fallback selector for a persistent file input")
    ap.add_argument("--index", type=int, help="nth attach control (forms with 2+ uploads)")
    ap.add_argument("--file", help="file to attach; must sit under an allowlisted dir")
    ap.add_argument("--list", action="store_true", help="list file inputs + controls, exit")
    ap.add_argument("--port", type=int, default=DEFAULT_PORT)
    a = ap.parse_args()
    if not a.list and not a.file:
        ap.error("--file is required unless --list")
    # stderr too: SystemExit messages (the allowlist refusal among them) are printed by
    # the interpreter to stderr, so reconfiguring only stdout mojibakes the guard's own
    # error text — the one message that most needs to be readable.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    return run(a)


if __name__ == "__main__":
    sys.exit(main())
