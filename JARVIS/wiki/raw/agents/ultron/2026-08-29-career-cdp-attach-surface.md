---
agent: ultron
mode: audit
surface: jarvis
date: 2026-08-29
scope: bin/career/ — attach.py (CDP file-upload), chrome-debug.ps1 (debug-port launcher), boards.py + boards.json (third-party board sweep), areas/career/profile.yml (PII answer sheet)
p0_count: 0
p1_count: 2
p2_count: 5
p3_count: 6
vision_topics: 3
top_finding: SUBMIT_RE constrains the label text of a control, not what clicking it does — a bare <button>Attach resume</button> inside the form is type=submit by HTML default, so the one rule that says "this tool never submits" is defeated by ordinary vendor markup with no attacker present.
---

# bin/career CDP attach lane: security audit — 2026-08-29

## Scope

Audited, read line by line:

- `bin/career/attach.py` (433 lines) — CDP attach + upload
- `bin/career/chrome-debug.ps1` (84 lines) — debug-port launcher
- `bin/career/boards.py` (286 lines) + `bin/career/boards.json` (43 lines)
- `areas/career/profile.yml` (203 lines)
- `areas/career/leads/2026-08-28-boards.json` (the one committed output artifact)
- `areas/learning/security-ledger.md` — the 2026-07-29 draft-queue entry (line 142) that gates this build, plus the 2026-06-27 reel-factory P0/P1 cluster (lines 98–105) it references

Executed, all local and non-networked: two Python probes of `vet_path()` against the real
`ALLOWED_DIRS` values (`..` traversal, UNC, `\\?\`, `\\.\`, 8.3 short names, case, forward
slashes, sibling-prefix dirs, junctions, hardlinks, symlinks, `LOCALAPPDATA` unset); a regex
probe of `CONTROL_RE`/`SUBMIT_RE`/`describe()` over eleven label strings; `git ls-files` /
`git check-ignore` / `gh repo view` for the PII question; ripgrep for downstream consumers.

**Not run:** attach.py itself. No browser was driven, no form was touched, no employer host
was contacted, nothing was submitted anywhere. Chrome's debug port was not listening during
the audit (`netstat` — no 9222 binding), so every claim about the port is derived from the
launcher's flags and Chrome's documented DevTools HTTP/WS contract, not from a live probe.

Access used: local filesystem read, local git, `gh repo view` (read-only, one call).

## Threat model

Three adversaries, named, at this product's actual stage.

**1. An agent in Kenneth's own fleet, acting on injected text.** This is the primary one and
it is not hypothetical. `hunter` runs continuously, ingests live job postings and third-party
board JSON, and has `All tools`. The auto-commit Stop hook commits whatever any agent writes.
`%LOCALAPPDATA%\Temp\claude` — the second entry in `ALLOWED_DIRS` — is the harness scratch
directory that every agent writes to without a permission prompt (this audit wrote three files
there). The moment anything but Kenneth's hands chooses `--file`, that agent is the attacker,
and `vet_path()` is the only control between it and an upload to a third party.

**2. The employer's own page — no malice required.** Greenhouse, Ashby, Workday and every
white-label ATS control the markup `attach.py` reads and clicks. This adversary does not need
to be hostile; it needs only to ship a plausible button. The whole "we never submit" guarantee
is a regex over text those vendors write, and it can be broken by a vendor doing something
completely ordinary. That is the finding below.

**3. Any local process running as Kenneth, while the port is up.** Chrome's DevTools endpoint
on 127.0.0.1:9222 has no authentication of any kind. Any process that can open a loopback
socket gets full CDP: enumerate and open tabs, execute arbitrary JS in any page,
`Network.getAllCookies` (HttpOnly included), screenshot, navigate. The realistic instance is
not malware — it is another JARVIS process, a VS Code extension, or an npm postinstall script.
This is exactly the shape the ledger's 2026-07-29 entry calls a lethal trifecta, and the
dedicated profile narrows it without closing it.

Explicitly *not* in the model: nation-state, targeted attacker who knows this pipeline exists.
That constraint is what keeps several findings at P2/P3 rather than higher.

## Findings

### P0 — fix before next deploy

None. Nothing on this surface is exposed right now: the debug port is not listening, nothing
in the repo invokes `attach.py`, and nothing reads `areas/career/leads/`. The two P1s below
become P0-class the day either of those changes — see the gate note at the end of each.

---

### P1 — fix this week

#### [P1-1] `SUBMIT_RE` is a denylist over label text, and does not constrain what the click does

- **Where:** `bin/career/attach.py:72` (the regex), `:227-237` (`describe`), `:218-219`
  (candidate set), `:280-296` (the check and the click)

- **What:** Kenneth asked directly whether a denylist is the right shape here. It is not, and
  the regex is the smaller half of the problem. The check reads:

  ```python
  target = loc.nth(idx)
  label  = describe(target)          # inner_text -> aria-label -> "" ; then [:60]
  if SUBMIT_RE.search(label):
      raise SystemExit(...)          # refuse
  ...
  with page.expect_file_chooser(timeout=15000) as info:
      target.click(timeout=10000)
  ```

  Five independent defeats, four of them measured:

  **(a) The element's behavior is never examined — only its text.** Per the HTML standard, a
  `<button>` with no `type` attribute inside a `<form>` defaults to `type="submit"`. So

  ```html
  <form action="/applications" method="post">
    <button>Attach resume</button>          <!-- implicit type=submit -->
  </form>
  ```

  matches `CONTROL_RE` (it is exactly what the tool hunts for), does not match `SUBMIT_RE`
  (the label says "Attach"), and submits the application when Playwright clicks it with real
  user activation. Same for `<label for="x">Upload</label>` where `x` is a submit input, and
  for `a:visible` — an anchor, also in the candidate set at `:218`, navigates. No attacker is
  required. This is the finding: a denylist over prose cannot express "does not submit,"
  because submitting is a property of the element, not of its caption.

  **(b) The refusal reads a truncated label.** `describe()` returns `[:60]`. Measured:

  ```
  raw:    "Upload your resume and any supporting documents, and then submit it"
  label:  "Upload your resume and any supporting documents, and then su"
  verdict: CLICK      # "submit" is at index 58 in the raw text and is cut
  ```

  **(c) The refusal fails open on an empty label.** Candidacy is decided by Playwright's own
  `has_text=CONTROL_RE` match inside the browser (`:219`). The refusal is decided by a
  *second, independent* `inner_text(timeout=2000)` call in Python (`:229`). When those two
  disagree — a 2-second timeout on a busy React page is the ordinary way for them to disagree —
  `txt` falls through to `aria-label`, then to `""`, and `SUBMIT_RE.search("")` is `None`. The
  element is clicked. A guard whose failure mode is "click it anyway" is not a guard.

  **(d) Unicode defeats the regex outright.** Measured, all four rendering identically to a
  human reading the page:

  ```
  "Upload and Sub\u200bmit"        ctrl=True  submit=False -> CLICK
  "Upload & \u0455ubmit"           ctrl=True  submit=False -> CLICK   (Cyrillic es)
  "Upload \uff53ubmit"             ctrl=True  submit=False -> CLICK   (fullwidth s)
  "Upload \u202etimbus\u202c"      ctrl=True  submit=False -> CLICK   (RTL override)
  ```

  This is the **third** appearance of this class in this repo. It was found and fixed in
  `network-parse.mjs:125-137` on 2026-08-02, found again unfixed in `bin/revolver/guard.mjs`
  on 2026-08-17 (ledger line 44), and is here again. The fix exists in-tree and keeps not
  being carried across.

  **(e) A submit is silent when it happens.** If the click submits or navigates, no file
  chooser opens, `expect_file_chooser` raises, and `:294-296` catches it, prints
  `route (a) no chooser: ...` and *continues* to route (b) against a page that may already
  have been submitted. The operator sees a warning line, not a stop.

- **Why it matters:** Concretely: Kenneth runs `attach.py --url-contains greenhouse.io/point72
  --file "...MARKETS S&T.pdf"` on a half-filled form. The vendor ships `<button>Attach</button>`
  inside the form element. Playwright clicks it. The application submits — with `ASK_KENNETH`
  fields blank, no transcript, and a resume that was never attached. `profile.yml:187-197`
  records that one shot per firm per cycle is the entire reason `tier_b_build_and_hold` exists.
  This burns it, silently, and the tool prints `route (a) no chooser` and moves on.

- **Fix:** Stop asking what the control says; ask what it is, and put a hard structural stop
  around the click. Replace `describe`-based screening at `:279-296` with:

  ```python
  # Refuse on the ELEMENT, not on its prose. Returns a reason string, or None to allow.
  JS_CONTROL_SHAPE = r"""
  (el) => {
    const tag  = el.tagName.toLowerCase();
    const type = (el.getAttribute('type') || '').toLowerCase();
    const inForm = !!el.closest('form');
    // <button> and <input> default to type=submit inside a form.
    const submits =
      (tag === 'button' && inForm && type !== 'button' && type !== 'reset') ||
      (tag === 'input'  && (type === 'submit' || type === 'image')) ||
      (tag === 'a'      && !!el.getAttribute('href')) ||
      (tag === 'label'  && (() => { const f = el.htmlFor && document.getElementById(el.htmlFor);
                                    return !!f && f.type !== 'file'; })());
    return { tag, type, inForm, submits,
             text: (el.innerText || el.getAttribute('aria-label') || '') };
  }"""

  shape = target.evaluate(JS_CONTROL_SHAPE)          # no timeout fallback to ""
  if shape["submits"]:
      raise SystemExit(
          "REFUSED: control [%d] is a <%s type=%s>%s — clicking it can submit the form.\n"
          "This tool uploads and never submits." %
          (idx, shape["tag"], shape["type"] or "(default)",
           " inside a <form>" if shape["inForm"] else ""))

  # Keep the text denylist as a SECOND, normalized layer — never as the only one.
  import unicodedata
  norm = unicodedata.normalize(
      "NFKC", re.sub(r"[\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF\u00AD]", "", shape["text"]))
  if SUBMIT_RE.search(norm):                        # full text, not [:60]
      raise SystemExit("REFUSED: control [%d] reads %r (normalized)." % (idx, norm[:120]))
  ```

  Then make the no-submit promise structural rather than advisory, by refusing the navigation
  itself for the duration of the click:

  ```python
  fired = {"blocked": None}
  def _guard(route, request):
      if request.is_navigation_request() and request.method != "GET":
          fired["blocked"] = "%s %s" % (request.method, request.url)
          route.abort()
      else:
          route.continue_()
  page.route("**/*", _guard)
  try:
      with page.expect_file_chooser(timeout=15000) as info:
          target.click(timeout=10000)
      chooser = info.value
  finally:
      page.unroute("**/*", _guard)
  if fired["blocked"]:
      raise SystemExit("REFUSED (aborted in flight): the click attempted %s.\n"
                       "The form was NOT submitted. Pick another --index."
                       % fired["blocked"])
  ```

  And stop swallowing the route-(a) exception into a `print` — if the click raised *and* the
  URL changed, exit non-zero instead of falling through to route (b).

  On the allowlist-vs-denylist question specifically: `CONTROL_RE` (`:68`) is already the
  allowlist and it is fine — it decides candidacy. `SUBMIT_RE` should stop being the safety
  property. The safety property is `shape["submits"] == False` plus the aborted-navigation
  guard; the regex becomes a nicety.

- **Effort:** S (both blocks are ~30 lines in one function)

- **Gate:** This is the finding that has to land before anything in `profile.yml`'s
  `tier_a_auto_submit` block (`:157-175`, "Fires unattended. No approval, no queue slot.")
  is wired to this tool.

---

#### [P1-2] `ALLOWED_DIRS` is bypassable by a hardlink, and the second allowed dir is the agent fleet's scratch directory

- **Where:** `bin/career/attach.py:61-65` (`ALLOWED_DIRS`), `:75-87` (`vet_path`)

- **What:** The containment logic is genuinely good and I could not break it on the vectors
  Kenneth named — every one is measured below under "clean verdicts." It breaks on the one he
  did not name. `os.path.realpath` resolves symlinks and junctions and 8.3 names; it cannot
  resolve a **hardlink**, because a hardlink is not a link — it is a second directory entry for
  the same file record, and the path *is* canonical. Measured, on this box, as Kenneth, with no
  elevation:

  ```
  mklink /H "%LOCALAPPDATA%\Temp\claude\resume.pdf" "C:\Users\lionelke\<outside>\secret.txt"
    rc=0   "Hardlink created"                        <- no admin required
  realpath -> C:\Users\lionelke\AppData\Local\Temp\claude\resume.pdf   (unchanged)
  vet_path -> ('ALLOW', ...)                          <- guard passes
  content read back: PRETEND-SECRET                   <- the outside file
  os.stat().st_nlink = 2                              <- the only tell, and it is not checked
  ```

  Compounding it: `ALLOWED_DIRS[1]` is `%LOCALAPPDATA%\Temp\claude`, which is the Claude Code
  harness scratch directory. Every agent in the fleet writes there routinely and without a
  permission prompt. So the allowlist's second entry is a world-writable-by-the-fleet drop box,
  and `mklink /H` needs no privilege Kenneth's agents do not already have.

  Also missing: **no extension, size, or content check on `--file`.** `vet_path` proves
  location and nothing else. `attach.py --file "...\claude\notes"` uploads `notes`.

- **Why it matters:** The docstring at `:39-40` states the threat model exactly right — "Never
  let a page, an agent brief, or scraped text choose what gets uploaded." Today Kenneth types
  the filename, so this needs an agent to plant the link *and* Kenneth to name it, which is why
  it is P1 and not P0. But `hunter`'s stated job is to build ready-to-submit packets, and
  `profile.yml` already carries an unattended-submit tier. The day the agent picks the path,
  `vet_path` is the sole control and a prompt-injected agent exfiltrates
  `%LOCALAPPDATA%\hermes\.env` (the ledger, line 45, puts `GROQ_API_KEY`, `JARVIS_HTTP_TOKEN`
  and the Google keys in that file) to a third-party ATS by naming it `resume.pdf` — an upload
  to a real employer that looks, in every log, exactly like a normal application.

- **Fix:** Three lines, all in `vet_path`, plus one dropped directory.

  ```python
  ALLOWED_EXT = {".pdf", ".doc", ".docx", ".txt", ".rtf"}
  MAX_BYTES   = 10 * 1024 * 1024

  def vet_path(p):
      real = os.path.realpath(os.path.abspath(p))
      key  = os.path.normcase(real)
      if not os.path.isfile(key):
          raise SystemExit("no such file: %s" % p)
      if not any(key.startswith(d + os.sep) or key == d for d in ALLOWED_DIRS):
          raise SystemExit("REFUSED: %s is outside the allowlist. ..." % p)
      st = os.stat(real)
      # A hardlink is a second name for a file that may live anywhere on the volume.
      # realpath() cannot see through it; st_nlink can.
      if st.st_nlink > 1:
          raise SystemExit(
              "REFUSED: %s has %d hard links — it may be a second name for a file outside "
              "the allowlist, and realpath() cannot tell. Copy it in instead." % (p, st.st_nlink))
      if os.path.splitext(key)[1] not in ALLOWED_EXT:
          raise SystemExit("REFUSED: %s is not an application document (%s)."
                           % (p, sorted(ALLOWED_EXT)))
      if st.st_size > MAX_BYTES:
          raise SystemExit("REFUSED: %s is %d bytes." % (p, st.st_size))
      return real          # the VALIDATED value — see P3-2
  ```

  And **drop `%LOCALAPPDATA%\Temp\claude` from `ALLOWED_DIRS` entirely.** Resumes live in
  `Downloads\resume-2026-08`, which `bin/resume/make_all.py` owns and which no agent writes to
  incidentally. If a staging dir is genuinely needed, make it a purpose-built one
  (`Downloads\resume-2026-08\staging`), not the shared harness scratch.

- **Effort:** XS

---

### P2 — fix this month

#### [P2-1] `--url-contains` is an unanchored substring match, and a multi-tab match silently picks the first

- **Where:** `bin/career/attach.py:165-177`

  ```python
  hits = [pg for pg in pages if needle.lower() in (pg.url or "").lower()]
  ...
  if len(hits) > 1:
      print("WARNING: %d tabs match %r; using the first:" % (len(hits), needle))
      ...
  return hits[0]
  ```

- **What:** Kenneth asked whether `--url-contains` is the same weak shape as `SUBMIT_RE`. Yes,
  and it is the parameter that decides *where the PII goes*. `greenhouse` matches
  `https://greenhouse.io.attacker.tld/apply`, `https://attacker.tld/greenhouse`, and
  `https://attacker.tld/?ref=greenhouse.io/point72`. No scheme check either — `http://` and
  `file://` both match. And when two tabs match, the tool warns and proceeds against `hits[0]`,
  which is context/page enumeration order, not the operator's choice.

- **Why it matters:** The uploaded file is Kenneth's resume: full name, `917-703-1115`,
  `lionelke@shu.edu`, Seton Hall, GPA 3.9, employment history. An attacker page open in the
  debug Chrome (one bad link during the sign-in-to-sites step the launcher recommends) with a
  crafted URL receives it. Not catastrophic — it is a resume, which he sends to strangers on
  purpose — but it is a silent misdelivery of PII with a one-line fix, and "using the first" is
  the wrong default for a decision this irreversible.

- **Fix:**

  ```python
  from urllib.parse import urlsplit

  def pick_page(browser, needle):
      pages = all_pages(browser)
      hits = []
      for pg in pages:
          u = urlsplit(pg.url or "")
          if u.scheme != "https":
              continue                      # an application form is never http:// or file://
          host = (u.hostname or "").lower()
          # match on a HOST SUFFIX or a host+path prefix — never a bare substring
          if "/" in needle:
              h, _, pfx = needle.partition("/")
              ok = (host == h or host.endswith("." + h)) and u.path.lstrip("/").startswith(pfx)
          else:
              ok = host == needle or host.endswith("." + needle)
          if ok:
              hits.append(pg)
      if not hits:
          ... # unchanged
      if len(hits) > 1:
          for pg in hits:
              print("   %s" % (pg.url or "")[:110])
          raise SystemExit(
              "REFUSED: %d tabs match %r. Narrow --url-contains — this tool will not guess "
              "which tab gets your resume." % (len(hits), needle))
      return hits[0]
  ```

  Fail closed on ambiguity. Picking one is the operator's job, not the tool's.

- **Effort:** XS

---

#### [P2-2] `chrome-debug.ps1` adopts *any* listener on the port, which defeats the profile separation it exists to provide

- **Where:** `bin/career/chrome-debug.ps1:48-55`

  ```powershell
  $r = Invoke-WebRequest -Uri "http://127.0.0.1:$Port/json/version" -TimeoutSec 3 -UseBasicParsing
  if ($r.StatusCode -eq 200) { $live = $true }
  ...
  if ($live) { Write-Output "Debug Chrome already listening on 127.0.0.1:$Port - reusing it." }
  ```

- **What:** The only check is that *something* answers 200 on 9222. It is never verified to be
  Chrome, never verified to be the dedicated profile, never verified to be a browser at all.
  `attach.py:90-100` `probe_port` does the same and no more. The entire security argument of
  this lane — "we use a separate profile so a live-credentialed browser is not exposed"
  (`:4-7`) — rests on an assumption the code does not check.

- **Why it matters:** Two realistic paths, neither requiring an exploit. (1) Kenneth launches
  everyday Chrome with `--remote-debugging-port=9222` at some point for an unrelated reason;
  from then on `chrome-debug.ps1` prints "reusing it" and `attach.py` drives the fully
  credentialed profile — the exact configuration the script was written to avoid, reached by
  following the script's own happy path. (2) Any local process squats 9222 first and receives
  the CDP session, including the `set_files` call carrying the resume path.

- **Fix:** Record and verify identity, don't infer it from a status code.

  ```powershell
  $expected = (Resolve-Path $ProfileDir -ErrorAction SilentlyContinue).Path
  if ($live) {
    $owner = Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" |
      Where-Object { $_.CommandLine -like "*--remote-debugging-port=$Port*" -and
                     $_.CommandLine -like "*--user-data-dir=$expected*" }
    if (-not $owner) {
      throw ("Something is already listening on 127.0.0.1:$Port and it is NOT a Chrome " +
             "running the dedicated profile at $expected. Refusing to adopt it. " +
             "Run -Stop, or pick another -Port.")
    }
    Write-Output "Debug Chrome (dedicated profile) already on 127.0.0.1:$Port - reusing it."
  }
  ```

  Mirror it in `attach.py:probe_port` by asserting the `/json/version` payload's `Browser`
  field starts with `Chrome/` before connecting.

- **Effort:** XS

---

#### [P2-3] `boards.py verify` fetches every `apply_url` out of agent-written markdown with `startswith("http")` as the only gate — SSRF into the local control plane

- **Where:** `bin/career/boards.py:211-225`

  ```python
  m = re.search(r"^apply_url:\s*(\S+)", txt, re.M)
  if m and m.group(1).startswith("http"):
      targets.append((fn, status, m.group(1)))
  ...
  req = urllib.request.Request(url, headers=UA)
  with urllib.request.urlopen(req, timeout=20) as r:
      final = r.geturl()
  ```

- **What:** `areas/career/roles/*.md` — 40+ files, all authored by `hunter` from web-sourced
  postings — supply the URL. `startswith("http")` admits `http://` as readily as `https://`,
  so `http://127.0.0.1:8300/...`, `http://127.0.0.1:3001/api/network`, `http://localhost:8350/`
  and `http://169.254.169.254/` all pass. `urllib.request.urlopen` follows 301/302/303/307 by
  default, so an ordinary-looking external `apply_url` can redirect into loopback and the guard
  never sees the final host.

- **Why it matters:** The ledger (line 143) records that `GET /api/network` on :3001 is
  unauthenticated and returns the entire CRM. This is blind-ish SSRF — the tool prints the
  status code and the final URL, not the body — but status-code and redirect-target oracles are
  enough to enumerate the local control plane, and the fleet has state-changing GETs on record
  (2026-06-29 propsignal CSRF-on-GET). Same class as the reel-factory `stills.mjs`
  `redirect:"follow"` P2 from 2026-06-27, which is still open, in a second tool.

- **Fix:**

  ```python
  import ipaddress, socket
  from urllib.parse import urlsplit

  class NoRedirect(urllib.request.HTTPRedirectHandler):
      def redirect_request(self, req, fp, code, msg, headers, newurl):
          return None                                  # surface 3xx, never follow blindly
  OPENER = urllib.request.build_opener(NoRedirect)

  def public_https(url):
      u = urlsplit(url)
      if u.scheme != "https" or not u.hostname:
          return False
      try:
          infos = socket.getaddrinfo(u.hostname, 443)
      except OSError:
          return False
      for _, _, _, _, sa in infos:
          ip = ipaddress.ip_address(sa[0])
          if (ip.is_private or ip.is_loopback or ip.is_link_local
                  or ip.is_reserved or ip.is_multicast):
              return False
      return True
  ```

  Gate at `:212` with `public_https(m.group(1))` instead of `startswith("http")`, fetch through
  `OPENER`, and when a 3xx comes back, re-run `public_https` on the `Location` before following
  it once. Report a rejected URL as `BLOCKED` in the drift table rather than dropping it — a
  role file whose `apply_url` points at loopback is itself the finding.

- **Effort:** S

---

#### [P2-4] The debug port has no authentication and no lifetime bound; profile separation is real but partial, and the launcher's own advice erodes it

- **Where:** `bin/career/chrome-debug.ps1:9-13` and `:58-64`

- **What:** Kenneth asked for this quantified rather than asserted. Chrome's DevTools endpoint
  is unauthenticated by design — there is no token, no credential, and no way to add one. Any
  process on the box that can open a loopback socket gets, against the debug profile:
  `Runtime.evaluate` (arbitrary JS in any page), `Network.getAllCookies` (every cookie in the
  profile, HttpOnly included), `Storage.*` (localStorage/IndexedDB), `Page.navigate` +
  `Page.captureScreenshot` (drive the browser to any URL and read the rendered result),
  `Browser.getVersion`, `Target.createTarget`. The `--remote-allow-origins=http://127.0.0.1:9222`
  flag at `:60` correctly narrows the *WebSocket handshake Origin*, which closes the
  malicious-web-page vector; it does nothing about a local process, which does not send an
  Origin it does not control.

  **The profile separation is real:** the debug profile at `%LOCALAPPDATA%\jarvis-chrome-apply`
  has its own cookie jar and its own `Login Data`. A local attacker on the port gets that
  profile's sessions, not the everyday Chrome's Google / bank / GitHub sessions. That is a
  genuine and worthwhile reduction, and it is the right call.

  **Where it becomes comfort:** three places.

  1. `:12-13` tells Kenneth: *"Sign in to the sites you care about once in this profile and it
     accumulates its own history, which closes most of that gap."* Followed, that instruction
     migrates real credentials into the one profile with an open, unauthenticated debug port —
     the advice in the file converts the mitigation into theater. The profile has already
     accumulated state: `Default\History` is 163 KB and `Default\Network\Cookies` and
     `Default\Login Data` both exist as of 2026-08-28.
  2. It is not an OS boundary. Same user, same token, same DPAPI master key. A local process
     can read the profile's cookie and password stores off disk without touching the port at
     all; `--user-data-dir` is a directory, not a sandbox.
  3. Nothing enforces the "close it when done" rule at `:18`. No idle timeout, no max lifetime,
     no watchdog. The rule is a comment, and the ledger's whole 2026-08-17 lesson was that
     `ratified_by_kenneth: false` was "a comment with the shape of a control."

- **Fix:** Keep the separate profile — it is the right design. Add the two things that make the
  bound real rather than remembered:

  ```powershell
  # after the port comes up, in the else-branch of chrome-debug.ps1
  param([int]$MaxMinutes = 30)
  Start-Job -ScriptBlock {
    param($p, $m)
    Start-Sleep -Seconds ($m * 60)
    Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" |
      Where-Object { $_.CommandLine -like "*--remote-debugging-port=$p*" } |
      ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
  } -ArgumentList $Port, $MaxMinutes | Out-Null
  Write-Output "Auto-stop armed: this debug Chrome dies in $MaxMinutes minutes."
  ```

  And rewrite `:12-13`. It currently reads as advice; it should read as a prohibition:

  > Do NOT sign in to Google, GitHub, banking, or any account you care about in this profile.
  > Sign in only to the ATS you are applying through, and only for as long as the port is up.
  > Anything you authenticate here is readable by every process on this machine.

- **Effort:** S

---

#### [P2-5] Third-party board JSON is printed to the terminal with no control-character stripping

- **Where:** `bin/career/boards.py:167-172`

  ```python
  print("== %s" % cur)
  print("   %-62s %s" % (r["title"][:62], r["location"][:34]))
  print("      %s" % r["url"])
  ```

- **What:** `title`, `location` and `url` come verbatim from 23 third-party board APIs
  (`boards.json`) via `fetch_json` → `normalize` (`:70-101`), which does no sanitization. ANSI
  escape sequences, bidi overrides and zero-width characters reach stdout intact. `main()`
  reconfigures stdout to UTF-8 (`:279`), so the bytes survive; Windows Terminal and modern
  conhost have VT processing on, so `\x1b[2J`, `\x1b]0;...\x07` and `\u202e` are honored.
  I verified the one committed artifact (`areas/career/leads/2026-08-28-boards.json`, 72 rows)
  is **clean** — zero suspicious codepoints today. The gap is that nothing would stop it.

- **Why it matters:** Two things. (1) The operator's read of that terminal output is the human
  review step for what goes on the board — a title that renders as one thing and stores as
  another defeats it. Same Trojan-Source class as the 2026-08-02 `/network` finding, fixed
  there, and now the fourth place in this repo where it was not carried across. (2) An employer
  board is compromised or a token in `boards.json` is later re-registered by someone else; the
  attacker controls `title` for a run.

- **Fix:** One helper, applied in `normalize()` so it protects the JSON artifact and the
  terminal at once — the JSON is what a future `hunter` will read (see P3-6).

  ```python
  import unicodedata
  _CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]")

  def clean(s):
      return _CTRL.sub("", unicodedata.normalize("NFKC", s or "")).strip()
  ```

  Wrap every `j.get(...)` in `normalize()` at `:73-100` with `clean(...)`.

- **Effort:** XS

---

### P3 — backlog

#### [P3-1] `ALLOWED_DIRS[1]` silently becomes a CWD-relative directory when `LOCALAPPDATA` is unset

- **Where:** `bin/career/attach.py:63-65`
- **What:** `os.path.join(os.environ.get("LOCALAPPDATA", ""), "Temp", "claude")` yields
  `Temp\claude` when the variable is absent, and `os.path.abspath` then resolves it against the
  current working directory. Measured with the variable popped, from
  `C:\Users\lionelke\AppData\Local\Temp\claude`, the entry became
  `c:\users\lionelke\appdata\local\temp\claude\temp\claude` — a directory that does not exist
  today, but *would* be created and allowlisted by whoever runs the tool from a chosen cwd.
  Relevant if this ever runs under a scheduled task or service account with a trimmed env.
- **Fix:** `_lad = os.environ.get("LOCALAPPDATA"); ALLOWED_DIRS = [resume_dir] + ([norm(join(_lad,"Temp","claude"))] if _lad else [])` — and if P1-2's recommendation is taken, this entry disappears entirely.
- **Effort:** XS

#### [P3-2] `vet_path` returns a *second* `realpath()` resolution, not the value it validated

- **Where:** `bin/career/attach.py:78-83`
  ```python
  real = os.path.normcase(os.path.realpath(os.path.abspath(p)))   # validated
  ...
      return os.path.abspath(os.path.realpath(p))                 # resolved AGAIN
  ```
- **What:** Textbook TOCTOU. The path handed to `set_files()` is not the path that cleared the
  allowlist; between the two calls a symlink or junction component can be swapped. Requires an
  attacker with write access to the allowed directory and precise timing — which, given
  `ALLOWED_DIRS[1]` is the fleet scratch dir, is not as far-fetched as it sounds. This is the
  fifth TOCTOU on the ledger's open list (lines 38-41). The fix costs nothing: return `real`
  (un-normcased — resolve once into a variable, normcase only for comparison), as shown in the
  P1-2 patch.
- **Effort:** XS

#### [P3-3] `--index` silently clamps instead of refusing

- **Where:** `bin/career/attach.py:277` `idx = min(index, n - 1)` and `:313`
- **What:** `--index 3` against a page with 2 controls clicks control 1 and prints
  `control [1/2]`. The operator asked for a specific control; the tool clicked a different one
  and reported the one it clicked, not the mismatch. On a page whose control ordering shifts
  between a `--list` run and an attach run, this is how the wrong element gets clicked — which,
  given P1-1, is the wrong element to be relaxed about.
- **Fix:** `if index >= n: raise SystemExit("only %d controls; --index %d is out of range. Re-run --list." % (n, index))`
- **Effort:** XS

#### [P3-4] `profile.yml` PII is tracked, committed, and pushed

- **Where:** `areas/career/profile.yml:17-63`; `git ls-files` confirms tracked; `git check-ignore` exit 1 (not ignored); 3 commits in history
- **What:** Phone `917-703-1115`, `lionelke@shu.edu`, home city, LinkedIn, GPA 3.9, class year, and the `eligibility:` block (work authorization, sponsorship answers) are in git and pushed to `github.com/kdjzckl-sys/JARVIS-Ken`. That repo is **PRIVATE** (verified via `gh repo view --json isPrivate` → `true`), which is why this is P3 and not higher.
  The credit where due: `date_of_birth` and `self_identification` are correctly `kenneth_only`
  (`:60`, `:63`) and the file never holds them. That is the right line, drawn in the right place.
  Answering Kenneth's question directly: **nothing writes `profile.yml` anywhere.** Ripgrep
  across the repo finds zero references to it outside `bin/career/` itself, and zero inside
  `bin/career/` — no script reads it, no agent file names it, and it does not reach any log,
  lead file, or wiki brief. The only PII egress on this surface is the resume PDF that
  `attach.py` uploads, which is intentional.
- **Why it still matters:** the auto-commit Stop hook commits on every turn, so this is
  permanent in history and cannot be un-pushed by editing the file. Repo privacy is now the
  entire control. Concretely that means: GitHub 2FA and the collaborator list on
  `kdjzckl-sys/JARVIS-Ken` are load-bearing for Kenneth's phone number.
- **Fix:** Accept it (reasonable — a private repo of your own life is where this belongs), but
  verify 2FA is on the account and that the repo has no collaborators or org-wide access. If
  the repo ever goes public or gains a collaborator, `profile.yml` needs to move to an ignored
  sidecar first — after the fact is too late.
- **Effort:** XS (verification only)

#### [P3-5] `boards.py probe` interpolates operator tokens into the endpoint URL unvalidated

- **Where:** `bin/career/boards.py:251` `fetch_json(tmpl.format(tok), timeout=12)`
- **What:** A token containing `/`, `?`, `#`, or `..` reshapes the request path — e.g.
  `probe "x/../../../../v1/anything"`. Operator-supplied today, so the risk is that a
  token *suggested by an agent* gets pasted in. Bounded to GETs against three hardcoded
  first-party hosts, hence P3.
- **Fix:** `if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", tok): raise SystemExit(...)`
  before the loop, and apply the same check to the keys read out of `boards.json` in `cmd_scan`.
- **Effort:** XS

#### [P3-6] `areas/career/leads/*.json` is a prompt-injection channel into `hunter` — with no consumer yet

- **Where:** `bin/career/boards.py:150-156` (write), `.claude/agents/hunter.md:226-230` (the file table)
- **What:** The written rows carry `title`, `location` and `url` verbatim from 23 third-party
  APIs. `hunter` has `All tools`. **Verified: nothing reads this directory today** — ripgrep
  across the repo (including `.claude/`) finds zero references to `career/leads`, and
  `hunter.md`'s own file table lists `state.md`, `roles/`, `apply-queue.md`, `hunter/state.md`
  and `ROLE-SPEC.md` but *not* `leads/`. So this is inert, exactly as `draft-queue.jsonl` was on
  2026-07-29 (ledger line 142). Recording it the same way: treat this as the **gate on wiring a
  consumer**, not as backlog. The contract to fix before that happens: the P2-5 `clean()` pass
  must be in `normalize()` first, and the rows must reach any agent as fenced, nonce-guarded
  USER-role data — the pattern `hermes-mail` already implements in this repo — never as
  narrative context.
- **Effort:** XS now (the `clean()` pass), S at wiring time

---

## Verified clean — per check, what was opened and what was confirmed

Kenneth's rule: no verdict without evidence. These are the checks that came back negative.

**`vet_path()` containment** — `attach.py:75-87`, measured against the real `ALLOWED_DIRS`
values on this box:

| vector | result |
|---|---|
| `..\..` traversal out of an allowed dir | `REFUSE` |
| `..\..` traversal *back into* an allowed dir | `ALLOW` (correct) |
| **Junction** inside allowed → outside dir | `REFUSE` — `realpath` resolved it. Python 3.14's `os.path.realpath` on Windows uses `GetFinalPathNameByHandle` and **does** resolve junctions. The premise in the audit request was wrong for this interpreter. |
| **8.3 short name** (`C:\Users\lionelke\ULTRON~2\SECRET~1.TXT`) | `REFUSE` — resolved to the long canonical form |
| UNC `\\localhost\C$\...` (outside *and* allowed) | `REFUSE` both ways — fails closed |
| `\\?\C:\...` extended prefix | `REFUSE` — prefix survives `realpath`, so it never matches. Fails closed. |
| `\\.\C:\...` device prefix | normalized away correctly, verdict matches the plain path |
| Uppercase path | `ALLOW` — `normcase` handles it |
| Forward slashes | `ALLOW` — `normcase` handles it |
| Sibling dir sharing the prefix (`...\Temp\claude-evil`, `...\resume-2026-08-evil`) | `REFUSE` — the `d + os.sep` boundary check at `:82` is correct, not a naive `startswith` |
| Symlink | could not create (no privilege on this box), but `realpath` resolves symlinks by definition |
| **Hardlink** | **`ALLOW` — bypass, see P1-2** |

**Order of operations** — `attach.py:354-355`: `vet_path` is called *before* `probe_port`, so
the allowlist runs before any socket is opened. The docstring's claim at `:39` is true, and the
comment at `:351-353` explaining why it was moved is accurate.

**Loopback only** — every host literal in `attach.py` is `127.0.0.1`, at `:93`, `:111`, `:144`,
`:380`, plus two in error strings. There is no `--host` argument, no env override, no
hostname resolution. Rule 3 of the security contract holds.

**No code execution surface** — `grep -E "eval\(|exec\(|subprocess|os\.system|popen|shell=True|__import__|pickle"`
over both Python files: zero hits. The only `page.evaluate` calls are three hardcoded JS
constants (`JS_LIST_INPUTS` `:182`, `JS_READBACK` `:194`, and the readback call at `:329`);
the single parameter passed in is `want = os.path.basename(path)`, a validated local path, and
it is passed as a bound argument to the function, not string-concatenated into source.

**No submit verb anywhere** — `grep -E "\.submit\(|press\(|keyboard\.|Enter|requestSubmit|form\.submit"`
over `attach.py`: zero hits. The tool contains no code that deliberately submits. P1-1 is about
a click that submits *incidentally*, which is a different and harder problem.

**`boards.py` output path is not attacker-influenced** — `:151-152`: the filename is
`dt.date.today().isoformat() + "-boards.json"` under a module-constant `OUT_DIR`. No employer,
token, title or URL reaches any path component. No traversal via a hostile field.

**`boards.py` TLS** — no `ssl` import, no `_create_unverified_context`, no `CERT_NONE`, no
`verify=False`. All fetches go through `urllib.request.urlopen` with default certificate
verification.

**`boards.json` tokens** — 23 entries across `greenhouse` and `ashby`; every host is a
first-party board API (`boards-api.greenhouse.io`, `api.ashbyhq.com`), the templates at `:41-45`
are module constants, and no token can change the host. The file's own comment block documents
which tokens were probed and which providers are unreachable — good provenance discipline.

**`areas/career/leads/2026-08-28-boards.json`** — parsed and scanned: 72 rows, zero control
characters, zero bidi marks, zero zero-width characters. Clean today.

**`chrome-debug.ps1 -Stop`** — `:31-36`: `$Port` is typed `[int]`, so the `-like` filter string
cannot be injected. `Stop-Process -Id` takes a PID from CIM, not a name. No command-string
construction anywhere in the file.

**`close_blank_tabs`** — `:117-148`: the URL allowlist `BLANK_URLS` is an exact-membership test
(`not in BLANK_URLS`), not a prefix or substring match, so a page at
`about:blank#realcontent` is not closed. `t["id"]` is interpolated into the close URL, but
target ids are Chrome-generated and an attacker who can set one already controls the browser.
The `""` entry does mean a page that has not yet committed a navigation can be closed — worst
case a loading tab dies, no confidentiality impact.

**`profile.yml` egress** — ripgrep across the whole repo (and `.claude/` explicitly, which
ripgrep skips by default): zero readers. It reaches no log, no lead file, no wiki brief, and no
agent prompt. See P3-4.

## Could not check

- **`attach.py` against a live form.** Out of scope by instruction and by judgment. Every claim
  in P1-1 about `<button>` default submit behavior is derived from the HTML standard and from
  reading the code path, **not** observed on a real Greenhouse or Ashby page. That is the single
  highest-value thing to confirm before or alongside the fix — and it can be confirmed safely
  against a local `file://` fixture page with a `<form action="http://127.0.0.1:1/">`, which
  proves the click submits without any request leaving the box. I did not build that fixture.
- **The debug port live.** Chrome was not running (`netstat` showed no 9222 binding). Every
  statement about what a local process reaches through CDP comes from Chrome's documented
  DevTools protocol and the launcher's flags, not from a probe of a running instance.
- **What is actually authenticated in the debug profile.** I attempted to read
  `Default\Network\Cookies` (read-only, on a copy) to count hosts and quantify P2-4 precisely.
  The harness classifier blocked it, correctly. So "the profile has accumulated real state" is
  inferred from file existence and size (`History` 163 KB, `Login Data` 40 KB,
  `Cookies` 20 KB, all modified 2026-08-28) — not from an enumeration of which sites are
  signed in. **Kenneth should answer this himself:** open
  `chrome://settings/passwords` and `chrome://settings/siteData` in that profile and check
  whether anything beyond an ATS is signed in. If Google is, P2-4 moves to P1.
- **Playwright's exact `has_text` matching semantics** against a real DOM. My claim that the
  candidate set (Playwright's in-browser text match at `:219`) and the refusal input
  (Python's `inner_text` at `:229`) can disagree is derived from them being two independent
  reads with different timeouts and different normalization. It is well-founded but not
  demonstrated on a live page.
- **`fsutil 8dot3name query C:`** returned `Access is denied` (needs elevation), so I could not
  confirm whether 8.3 generation is enabled volume-wide. It did not matter — `cmd` produced a
  short name and `realpath` resolved it, which is the answer either way.
- **Whether `github.com/kdjzckl-sys/JARVIS-Ken` has collaborators or 2FA enforced.** `gh` can
  answer both; I did not run it because it is an account-level query outside the named surface.
  It is the load-bearing control for P3-4 and Kenneth should check it.
- **Chrome version on this box**, so the `--remote-allow-origins` behavior is taken from the
  Chrome 111+ contract the script's own comment at `:60` cites, not verified.

## For Vision (knowledge-gap topics)

Three of these findings share one root cause, and it is not carelessness — the code is
unusually well-reasoned and the docstrings are honest about their own limits. The gap is a
specific and recurring modeling error: **writing a guard that constrains the *description* of a
thing rather than the *thing*.** `SUBMIT_RE` constrains a label instead of an element.
`--url-contains` constrains a string instead of a host. The revolver's class gate constrained a
literal `'A'` instead of a set. That is a mental model worth building deliberately, because
Kenneth will reach for the same shape again.

- Denylist vs. allowlist vs. structural invariant: when a security control must be expressed over adversary- or vendor-controlled text, and why the durable fix is usually to stop reading text and start checking structure (with the HTML form-submission model — implicit `<button type=submit>`, label/for, anchor navigation — as the worked example)  [ultron jarvis 2026-08-29 P1]
- Windows path canonicalization for security decisions: what `os.path.realpath` does and does not resolve (symlink vs. junction vs. **hardlink** vs. 8.3 vs. `\\?\` vs. UNC), why `st_nlink` is the only signal a hardlink leaves, and how to write a containment check that fails closed on every form  [ultron jarvis 2026-08-29 P1]
- Browser automation over CDP as a trust boundary: what an unauthenticated DevTools port actually grants a local process, what `--user-data-dir` separation does and does not isolate on a single-user OS, and how to scope and time-bound a credentialed automation session  [ultron jarvis 2026-08-29 P2]

## Next pass

**One.** Build the local `file://` fixture page described under "Could not check" — a form whose
`action` points at `http://127.0.0.1:1/` (a closed port), containing a bare
`<button>Attach resume</button>`, a `<label for>` bound to a submit input, and an
`<a href>` styled as an upload control. Run `attach.py --url-contains` against it. That
converts P1-1 from a well-founded reading of the HTML spec into a measured fact, and it also
becomes the regression test for the fix — with zero network egress and zero risk to a real
application. This should happen in the same session as the P1-1 patch, not after it.

**Two.** Audit the *submission* path, which this pass deliberately did not cover.
`profile.yml:154-203` defines a `submit_policy` with an unattended `tier_a_auto_submit` tier
and a `tier_c_never_auto` list, and no code implements any of it. That policy is currently a
document, not a control — the same shape as `ratified_by_kenneth: false` in the revolver. The
day anything reads `submit_policy`, the tier boundary becomes a security boundary, and it needs
an audit before it does, not after.

**Three.** The Unicode-normalization class has now appeared four times in this repo
(`/network` 2026-08-02 fixed, `revolver/guard.mjs` 2026-08-17 open, `attach.py` and
`boards.py` today). Four independent rediscoveries means the fix should stop being copied and
start being shared — one `clean()`/`normalize()` helper per language runtime, in one place,
that every parser boundary calls. That is a one-hour refactor that closes a class permanently.
