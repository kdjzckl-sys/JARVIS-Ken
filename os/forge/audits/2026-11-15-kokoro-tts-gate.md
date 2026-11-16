---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-15
scope: Kokoro-82M local TTS supply chain before first install (requirements.lock, weights.json, install.py, synth.py, the kokoro section and synth() routing of vendors/tts.mjs, the kokoro block of voices.json; bin/auctus/reels/vo.mjs read-only)
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 5
vision_topics: 2
top_finding: The supply chain is clean (127/127 lock hashes are published PyPI digests, closure complete, weights match GitHub's server-side digests), but C: has 0.68 GB free and the install lands about 0.5 GB on it. Separately, the synth.py offline guard is bypassable (4 of 5 probes, demonstrated).
---

# Kokoro-82M local TTS (forge): supply-chain gate, 2026-11-15

**Verdict: PASS WITH CONDITIONS.** The supply chain is clean:
- every hash in the lock is a published PyPI digest for its exact version;
- the closure is complete for cp311 win_amd64;
- no sdist can be selected;
- every selected wheel predates the cooldown cutoff;
- the weights match GitHub's own release-asset digests;
- no native module in the closure imports a network library.

There is no P0.

The one P1 is the state of the box, not the code. The two P2s are controls that don't do what their comments say. Neither is exploitable with the pinned bytes, and both need fixing before a real caller uses `engine: "kokoro"`.

**May ANVIL run `py -3 -I install.py` now? No.**
- C: has 0.683 GB free (0.756 GB at audit start, falling).
- The install lands about 0.5 GB, on the same drive the pagefile has to grow into.
- **Yes, as soon as C: shows at least 1.5 GB free, measured right before the run (C1).** Nothing in the supply chain blocks the install itself.

## Scope and pinned bytes

These are the bytes this verdict covers. They were hashed at audit start and again at close, and matched both times.

| file | sha256 |
|---|---|
| `vendors/kokoro/requirements.lock` | `5baae8b951b937a7333adfa3180957c56cf03bed193ff6a03f0a43513d6c1c4e` |
| `vendors/kokoro/weights.json` | `49838ff329dbc9b80b1eab7e6ba1fd2eebba2018281a5f8a317bcef3c412fcbd` |
| `vendors/kokoro/install.py` | `243bf673839284210686c8538fbd3a5a6e14746b277fe68d6d9543a89d8c950c` |
| `vendors/kokoro/synth.py` | `75d43ceeb6581242f3e18c5524e63cb344bf6d4be3b0de2bc0c7daf8229db723` |
| `vendors/tts.mjs` | `6b820c2bd8e314e9268d9968b0c22fc862e9c6192e2235dc9aa679e713830614` |
| `pipeline/voices.json` | `8644c2ba18ab9a77c3899e5365177f234d43ea7e4a7cffbde73432e17f63840a` |
| `bin/auctus/reels/vo.mjs` (read-only) | `050538df247bc522f2a740829b65f23e3815192484188dd5f2a3a5045015ed14` |
| `vendors/kokoro/README.md`, `smoke.mjs` (context) | `5f86db54…`, `e301158c…` |

**Method.** Two stdlib verifiers run with `py -3 -I`, using public read endpoints only: pypi.org JSON, files.pythonhosted.org, api.github.com and huggingface.co/api.
- The 13 selected wheels (37.0 MB) went into a fresh, empty `%TEMP%\ultron-kokoro-wheels-c3s6jx_w\`.
- Each was re-hashed against both PyPI and the lock, then opened in memory with `zipfile`. Nothing was installed, imported or executed.
- Four PE files were written out only so `Get-AuthenticodeSignature` could read them.
- The guard and encoding behaviour were reproduced in my own scripts on the same uv CPython 3.11.15 that will back the venv, against localhost only.

None of the files under review were edited. The 354 MB weights were not downloaded.

## Threat model

1. **One upstream identity.** One GitHub/PyPI user account, thewh1teagle, is the origin of four of the critical artifacts:
   - kokoro-onnx;
   - espeakng-loader, which carries the unsigned native DLL;
   - the ONNX export of the model;
   - the voices file.

   kokoro-onnx has 2.9k stars, which makes it a worthwhile mass supply-chain target. A takeover lands at install time or at the next re-gate, not before: the pins freeze today's bytes.
2. **Whoever shapes the script text.** Fable writes the reel scripts, so anyone who influences what it reads (trend pages, comments, client copy) influences the text that reaches espeak-ng's C parser.
3. **The box itself.** C: has 0.68 GB free, and available commit (2.49 GB) is about equal to available RAM (2.40 GB), so the pagefile is at its current size and can only grow into free disk. The most likely outage today is self-inflicted.

What the worker can reach matters for all three. It runs as Kenneth, with read access to:
- `%LOCALAPPDATA%\hermes`;
- `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env`;
- every `.env.local` in the repo.

The env scrub keeps keys out of its environment. It does not keep them out of reach.

## Findings

### P0

None.

### P1

#### [P1-1] The install would leave about 0.15 to 0.2 GB free on the system drive
- **Where:** `install.py` `main()`, which has no disk preflight. Box state: C: had 0.756 GB free at audit start and 0.683 GB about 20 minutes later.
- **What:** I measured the footprint from the selected wheels' zip headers.

  | Item | Size |
  |---|---|
  | Wheel downloads | 37.0 MB |
  | Wheels unpacked | 105.2 MB |
  | Bytecode compile, plus the ensurepip pip 24.0 and setuptools 79.0.1 that land in every venv | about 45 MB more |
  | Weights | 353.7 MB |
  | pip temp while installing (`--no-cache-dir`) | about 37 MB, transient |
  | **Total** | **about 0.50 to 0.55 GB** |

  Commit available is 2.49 GB against 2.40 GB of available RAM, so any further commit growth has to come out of free disk. The memory index records the pagefile reaching 19.3 GB under pressure on 11-07, and C: running full as the cause of the WSL SIGBUS crashes.
- **Why it matters:** this is about availability. With C: near zero:
  - the pagefile can't grow;
  - the next memory spike becomes failed allocations across every loop, the auto-commit hook and open sessions, not just this venture.

  It is P1 because the conditions that trigger it are routine on this box, not hypothetical.
- **Fix:**
  - (a) Free C: to at least 1.5 GB and measure immediately before the run.
  - (b) Make it impossible to repeat: add a preflight to `install.py`, right after `names` is computed and before the venv is created:
    ```python
    # disk preflight: what is still to fetch + venv/pip headroom, leaving a 1 GB floor for the pagefile
    to_fetch = sum(w["files"][n]["size"] for n in names if not (h / "models" / n).is_file())
    need = to_fetch + (0 if py.is_file() else 250_000_000)
    free = shutil.disk_usage(h.resolve().anchor).free
    if free < need + 1_000_000_000:
        raise SystemExit(f"FAIL disk: {free / 1e9:.2f} GB free on {h.resolve().anchor}, "
                         f"need {need / 1e9:.2f} GB + 1.00 GB floor")
    ```
  - (c) Optional: an int8-only install saves 211 MB. That needs `default_variant` changed in `weights.json`, which means a trivial re-gate, and Kenneth would have to accept the voice by ear.
- **Effort:** XS for the code. The disk cleanup is Kenneth's or ANVIL's call.

### P2

#### [P2-1] The offline guard is a monkeypatch: 4 of 5 probes walk around it, and the worker can read every key on the box
- **Where:**
  - `synth.py:26-38` (the guard);
  - `synth.py:189-213` (`--selftest-offline`);
  - the docstring, which says "Any connect, DNS lookup or create_connection from Python code raises";
  - the README section "Offline at synthesis time".
- **What:** the guard sets attributes on `socket.socket`, the pure-Python subclass, and on functions in `socket.py`. Three things are left open:
  - the C module `_socket` underneath it;
  - `bind`/`listen`;
  - ctypes.

  I reproduced lines 26-38 verbatim on CPython 3.11.15, using localhost targets:

  | probe | synth.py guard | audit-hook guard (below) |
  |---|---|---|
  | `socket.create_connection` | held | held |
  | `_socket.socket().connect(("127.0.0.1", 9))` | **bypass**: WinError 10061, a real connect syscall | held |
  | `_socket.getaddrinfo("localhost", 80)` | **bypass**: resolved `::1` and `127.0.0.1` | held |
  | `socket.socket().bind(...)` + `listen` | **bypass**: listening on 127.0.0.1:60766 | held |
  | `ctypes.WinDLL("ws2_32")` | **bypass**: loaded | held |

  The shipped self-test has the same blind spot. All four of its probes hit names the guard patched, so 4/4 proves the patch was applied, not that the network is closed. Two of those probes also aim at pypi.org and 1.1.1.1, so a regression would egress for real.

  `out` also accepts UNC paths (`synth.py:167` checks only that the path is absolute and ends in `.wav`). Writing to `\\host\share\x.wav` would make the Windows SMB redirector authenticate to that host, outside any in-process guard.
- **Why it matters:** as the threat model notes, the worker can read every key file on the box, which makes this guard the only egress control between a compromised component and those files.

  Today the pinned closure has no network code on its runtime path:
  - no PE file in any of the 13 wheels imports ws2_32, wsock32, winhttp, wininet, urlmon or dnsapi, or even names them as strings;
  - the only `.py` network imports are joblib's loky reduction helpers and `func_inspect`, numpy's `DataSource` (and one test), packaging's `direct_url`/`pylock`, one onnxruntime transformers conversion script, and typing_extensions reading `_socket.CAPI`; none of them opens a connection on this worker's path.

  So it isn't exploitable now. It is a control that doesn't do what its docstring says, and the next person to bump the lock will take the docstring at its word.
- **Fix:** replace the monkeypatch with a PEP 578 audit hook. The hook fires inside the C socket module too, and it can't be removed once added. I verified that it holds all five probes above.
  ```python
  import sys

  _NET_EVENTS = {"socket.connect", "socket.bind", "socket.sendto", "socket.sendmsg", "socket.getaddrinfo",
                 "socket.gethostbyname", "socket.gethostbyaddr", "socket.getnameinfo"}
  _NET_DLLS = ("ws2_32", "wsock32", "winhttp", "wininet", "urlmon", "dnsapi", "mswsock")


  def _offline(event, args):
      if event in _NET_EVENTS:
          raise OSError(f"kokoro synth.py: network is disabled in this process ({event})")
      if event == "ctypes.dlopen" and any(d in str(args[0]).lower() for d in _NET_DLLS):
          raise OSError(f"kokoro synth.py: network is disabled in this process (ctypes {args[0]})")


  sys.addaudithook(_offline)
  ```
  Also:
  - point every self-test probe at `127.0.0.1`/`localhost`, and add `_socket.socket().connect`, `_socket.getaddrinfo`, `bind` and `ctypes.WinDLL("ws2_32")` probes;
  - reject UNC output in `run()`: `if str(out).startswith(("\\\\", "//")): raise ValueError("out must be a local path")`;
  - reword the docstring and README to: "Python-level egress is denied by an audit hook. Native code is not covered; verified 2026-11-15 that no DLL or PYD in the pinned closure imports a network library."

  An OS-level block isn't worth it today. A per-program firewall rule would have to target uv's base `python.exe`, because the venv's `Scripts\python.exe` is a redirector that launches the base interpreter as a child, and other tools share that interpreter.
- **Effort:** S.

#### [P2-2] Fable-written text goes straight into an unsigned espeak-ng 1.52.0 DLL with no charset limit
- **Where:**
  - `synth.py:157-177`: `run()` only does `strip()` and a 2000-character cap;
  - from there the text flows through `kokoro_onnx` `Tokenizer.phonemize`, then `phonemizer`, then `espeak-ng.dll`.
- **What:** espeak-ng is a C text parser, and fuzzing has hit it before.
  - **The 2023 CVEs.** CVE-2023-49990 through 49993 are rated high, and 49994 medium:
    - a global buffer overflow in `SetUpPhonemeTable`;
    - a stack underflow in `CountVowelPosition`;
    - an overflow in `ReadClause`;
    - a stack overflow in `RemoveEnding`;
    - a floating-point exception, which is the medium one.

    Their issues (#1823 to #1827) closed on 2023-12-17, a year before the `1.52.0` tag (2024-12-12) that espeakng-loader's CI clones and builds, and the DLL's version string reads `1.52.0`. So they should be fixed in it. I did not trace each fix commit into the tag.
  - **The open follow-up.** Upstream #2456 (2026-07-22) fixes a stale-pointer read in the CVE-2023-49990 code path. The read happens after a phoneme-table switch mid-word, which malformed input triggers when it decodes into a foreign script. That fix is in **no release**: 1.52.0 is still the latest, and it sits 371 commits behind the fix. It is a read of stale but valid memory that produces a wrong phoneme. It is not a write.
- **Why it matters:** if any write primitive exists in that parser, it is native code running in a process that can read every key on the box and load ws2_32 itself, and no in-process guard (P2-1) touches that. The likelihood is low, the consequence is total, and the fix is XS, which is why this is P2 and not P3.
- **Fix:** an allowlist in `run()`, applied **after** correct UTF-8 decoding (see P3-2). It leaves out `[ ] { } < > \ | ^ _ ~` and the backtick. `[[ ]]` is espeak's phoneme-input syntax and `<` opens SSML, so those two must never reach it.
  ```python
  # en-us script text only: no [[ ]] phoneme input, no SSML, no control or foreign-script characters
  TEXT_OK = re.compile(r"[A-Za-z0-9À-ÿ \n.,!?;:'\"()%$&/+=@#*\-‘’“”–—…]+")
  ...
      if not TEXT_OK.fullmatch(text):
          bad = sorted({c for c in text if not TEXT_OK.fullmatch(c)})[:8]
          raise ValueError(f"text has characters outside the en-us allowlist: {bad!r}")
  ```
  While there, clamp the one unbounded request field. `threads` is not passed by tts.mjs today:
  `threads = max(0, min(int(req.get("threads") or 0), os.cpu_count() or 4))`
- **Effort:** XS. **It has to ship together with P3-2.** Without that fix, every curly apostrophe arrives as `â€™`, and the allowlist correctly rejects the `€`.

### P3

#### [P3-1] onnxruntime's official Windows build has telemetry on by default
- **Where:** `synth.py` `load()`.
- **Evidence:**
  - `onnxruntime.dll` contains the TraceLogging provider `Microsoft.ML.ONNXRuntime`.
  - `onnxruntime/__init__.py` exports `disable_telemetry_events`.
  - ORT's own `docs/Privacy.md` at tag v1.28.0 says: "Currently telemetry is only implemented for Windows builds and is turned **ON** by default in the official builds… based on user consent, this data may be periodically sent to Microsoft servers."
- **What leaves:** the events go to the Windows diagnostic pipeline, not to a socket in this process. ORT never sees the script text, only phoneme token ids and style vectors, and the doc doesn't list the payload fields. It's P3 because nothing sensitive is in reach. It still breaks the "offline" promise, and it costs one line.
- **Fix:**
  ```python
  import onnxruntime as rt
  rt.disable_telemetry_events()
  ```
  Put it right after the import, before `InferenceSession`.
- **Effort:** XS.

#### [P3-2] `-I` silently cancels the UTF-8 settings that tts.mjs passes, so curly quotes and em dashes arrive as mojibake
- **Where:**
  - `tts.mjs:265-266`, which sets `PYTHONIOENCODING` and `PYTHONUTF8`;
  - `tts.mjs:272`, which spawns with `-I`;
  - `synth.py:219`, which calls `sys.stdin.read()`.
- **Evidence:** `-I` implies `-E`, which ignores every `PYTHON*` variable. Piping `{"text":"It’s — café Á"}` into 3.11.15 with both variables set shows:
  - stdin and stdout encoding `cp1252`;
  - `utf8_mode 0`;
  - the text received as `Itâ€™s â€” cafÃ© Ã\udc81`.

  espeak then reads "€" as "euro", and the lone surrogate fails when phonemizer encodes it. LLM scripts are full of `’` and `—`. `smoke.mjs` didn't catch this because its LINE uses ASCII apostrophes.

  P3, because it is mostly a correctness bug. It matters for security only because it feeds garbage into espeak and it blocks P2-2.
- **Fix:** in `synth.py`, `req = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")`. This works whoever spawns the worker. Optionally add `-X utf8` to the spawn argv; I verified that it yields `It’s — café Á` intact. Drop the two dead env vars, and add a smoke line containing `’` and `—`.
- **Effort:** XS.

#### [P3-3] The 0.6 GB RAM guard has not been measured against an fp32 load
- **Where:** `voices.json` `kokoro.min_free_ram_gb: 0.6`, checked at `tts.mjs:295-297`.
- **What:**
  - **Load size.** The fp32 graph is a 325.5 MB protobuf. ORT parses it and materializes its initializers, so peak resident memory during load is very likely well above 0.6 GB once Python, numpy and espeak are counted.
  - **Race.** The guard is checked once, before spawn, so two callers can pass it together.
  - **Box.** This box runs at 1 to 2.4 GB free, with commit pinned near the pagefile size (see P1-1).
- **Fix:** after the install, run `smoke.mjs` once and read `engine_stats.peak_mb`, which synth.py already reports. Set `min_free_ram_gb` to 1.3 times the measured peak. If the fp32 peak exceeds about 0.9 GB, make `int8` this box's variant.
- **Effort:** XS, after the install.

#### [P3-4] install.py doesn't refuse option lines in the lock
- **Where:** `install.py` `lock_pins()`, which only harvests `name==ver`.
- **What:** pip honours options inside a requirements file, for example `--extra-index-url`, `-f`, `--trusted-host`, `-e`, `-r` and `-c`. Hash mode would still fail closed on any unhashed file, so this is defense in depth against a lock edit that slips past re-gate.
- **Fix:**
  ```python
  for raw in LOCK.read_text(encoding="utf-8").splitlines():
      s = raw.strip()
      if not s or s.startswith("#") or s.startswith("--hash=sha256:"):
          continue
      if s.startswith("-"):
          raise SystemExit(f"FAIL lock: option line refused: {s[:60]}")
      m = re.match(r"^([A-Za-z0-9_.-]+)==([^\s\\]+)", s)
      if not m:
          raise SystemExit(f"FAIL lock: unparseable line: {s[:60]}")
      pins[norm(m.group(1))] = m.group(2)
  ```
- **Effort:** XS.

#### [P3-5] One maintainer identity is the trust root for four artifacts, and the weights release is mutable
- **Evidence:**
  - **One account behind four artifacts.** kokoro-onnx, espeakng-loader, the ONNX export and the voices file all trace back to thewh1teagle's user account.
  - **The release is mutable.**
    - The model-files-v1.1 release reports `immutable: false`.
    - Seven of its eight assets, including all three pinned files, were uploaded on 2026-08-18 from that user account, not by CI.
    - The release's earlier v1.0 sibling held a different `kokoro-v1.0.onnx` (325,532,387 bytes, against 325,505,369 now).
  - **The espeakng-loader publish chain is weak.**
    - It uses a long-lived `UV_PUBLISH_TOKEN`.
    - It has no PyPI Trusted Publishing attestation. The provenance endpoint returns 404, as it does for kokoro-onnx, phonemizer and onnxruntime; only numpy has one.
    - Its `pypi.yml` downloads the `latest` release asset rather than a pinned one.
- **Why it's only P3:** the pins make all of this fail closed. A swapped asset breaks the install; it does not substitute bytes. The risk arrives at re-gate time, and with whoever re-pins next.
- **Fix:**
  - (a) Once there's disk space, keep a cold copy of the verified wheels and weights (`pip download -r requirements.lock --require-hashes --only-binary=:all: --no-deps`, plus `models\`), so a rebuild never depends on a mutable release.
  - (b) Adopt a re-gate protocol:
    - a digest drift on model-files-v1.1 means **HOLD, never "update the pin to match"**;
    - any change to the kokoro-onnx or espeakng-loader pin means diffing the wheel contents against the baseline below, DLL hash included.
- **Effort:** XS, as a protocol.

## Answers to the seven asks

**1. Lock integrity: verified.**
- **Hashes.** 13 pins carry 127 hashes, and all 127 are published PyPI digests for that exact version. None are unknown.
- **Selected wheels.** Each pin's selected wheel was picked by pip's tag priority for cp311 win_amd64, downloaded, re-hashed, and matched both PyPI and the lock.
- **Closure.** I evaluated each selected wheel's own `Requires-Dist` (from its METADATA, not PyPI's summary) with cp311/win_amd64 markers. Nothing is missing, no specifier is unsatisfied, and no pin is locked without being required. `--no-deps` is safe.
  - onnxruntime 1.28.0 requires only flatbuffers, numpy, packaging and protobuf.
  - phonemizer 3.4.0 requires joblib, attrs, dlinfo and typing-extensions.
  - joblib requires cloudpickle.
- **Sdists.** Ten pins carry their sdist hash in the lock. `--only-binary=:all:` makes those unselectable, and every pin has a compatible wheel, so the flag never forces a failure.
- **Cooldown.** The newest selected wheel is protobuf (2026-09-17). Every selected file predates the 2026-11-01 cutoff.
- **phonemizer.** 3.4.1, 3.5.0 and 3.6.0 landed 2026-11-02 at 15:42, 21:02 and 23:28 UTC, three releases in under eight hours. Holding 3.4.0 (2026-07-31) is right. Clearing the window on 11-16 or 11-17 is not a reason to bump.
- **Advisories.** PyPI's OSV `vulnerabilities` field is empty for all 13 pins, and none are yanked.
- **Wheel contents.** No wheel ships a `.pth` file, and RECORD matches the zip contents in all 13. The only console scripts (`f2py`, `numpy-config`, `onnxruntime_test`, `phonemize`) are never invoked.

**2. Weights: verified, and the provenance is acceptable.**
- **The release.** All three pinned files are assets of `model-files-v1.1` (release id 203169879) of thewh1teagle/kokoro-onnx. URL, byte size and GitHub's `digest` match exactly for `kokoro-v1.0.onnx` (`beb0d184…3a`), `voices-v1.0.bin` (`bca610b8…7d`) and the optional int8 file.
- **Second origin.** `voices-v1.0.bin` also matches on Hugging Face (`fastrtc/kokoro-onnx`). The pinned ONNX export has a single origin; that mirror holds the older export (`7d5df8ec…`).
- **Upstream card.** hexgrad/Kokoro-82M is at sha `f3ff3571…`, which matches weights.json. The license is apache-2.0 and the repo is not gated.
- **Why the conversion is acceptable:**
  - the ONNX file is a graph that a Microsoft-signed runtime interprets;
  - `synth.py` registers no custom-op library and uses `CPUExecutionProvider` only, so the file can't bring code with it;
  - its integrity is pinned to GitHub's server-side digest;
  - the residual risk is ORT parser memory safety against a hostile model, bounded by trusting one maintainer's upload, which has been public for 89 days.
- **License position.** The converter is MIT code over Apache-2.0 weights, and local use creates no attribution obligation.

**3. Native code: espeakng-loader is acceptable at this pin; onnxruntime is clean apart from P3-1.**
- **espeakng-loader wheel contents** (9.44 MB packed, 18.8 MB unpacked):
  - one 46-line `__init__.py` with path helpers, `ctypes.CDLL` and `os.add_dll_directory`;
  - one `espeak-ng.dll`, 419,328 bytes, sha256 `646d387acbc7ac2aa45e3625aa00a6835ae5d446ff8b0748298c3900b4dde258`;
  - 364 espeak-ng-data files;
  - no `.pth`, no scripts, no entry points;
  - no license metadata.
- **The DLL:**
  - Authenticode status: **NotSigned**;
  - version string `1.52.0`;
  - imports only KERNEL32, ADVAPI32 and the MSVC/UCRT runtime;
  - no network DLL in its imports or delay-imports, and no network DLL name among its strings.

  CI builds it from `git clone -b 1.52.0`. That matches the version string, but there is no build attestation, and it has been on PyPI unchanged since 2025-01-17. It is acceptable at this exact hash: the bundled DLL loads by absolute path, and the VC++ 14 runtime it needs is in System32. Any version change means full re-inspection (P3-5).
- **onnxruntime:**
  - `onnxruntime.dll`, `onnxruntime_providers_shared.dll` and `onnxruntime_pybind11_state.pyd` all carry **valid Microsoft Corporation Authenticode signatures**;
  - none imports a network DLL;
  - telemetry is the only item (P3-1).

**4. install.py: all requested checks hold. Gaps are P1-1 and P3-4.**
- **pip flags.** `--isolated` is set, so pip ignores `PIP_*` env and pip.ini as well as the strip. Also set: `--require-hashes`, `--no-deps`, `--only-binary=:all:`, `--no-cache-dir`, and `--index-url https://pypi.org/simple`, with no extra index.
- **Environment.** pip receives the parent env minus `PIP_*`. A wheels-only install runs no package code, so no key is exposed.
- **Downloads.**
  - Streamed re-hash with a per-chunk size cap (at most 1 MiB of overshoot before unlink).
  - Exact final size and sha256, with `.part` unlinked on mismatch and swapped in by `os.replace` in the same directory.
  - `install.json` is written through a tmp file and replace.
  - The final URL's scheme is checked before any body bytes are read. The redirect host isn't checked, which is fine, because the hash is the control.
- **URL regex.** It is anchored, pinned to the release, and limited to the filename charset, and it is enforced on every entry, including optional ones.
- **Subprocesses.** No `shell=True` anywhere.
- **`--check`.** It touches no network. It does start the venv interpreter, which processes `.pth` files; the only one that will exist is setuptools' own `distutils-precedence.pth` from ensurepip, which is benign.
- **Base interpreter.** `py -3.11` does not resolve on this box. `uv python find 3.11` resolves to uv-managed CPython 3.11.15, whose ensurepip ships pip 24.0 and setuptools 79.0.1, which is exactly `EXTRA_OK`.
- **Shadowing.** Run as `py -3 -I` (3.14.3 here), the script directory is excluded from `sys.path`, so nothing in the vendor folder can shadow a stdlib module.

**5. synth.py: weight verification and input validation are sound. The offline guard is weak (P2-1).**
- **Weights.**
  - The repo pins are the truth, and `install.json` may only repeat them; a mismatch raises.
  - The model's fast path is size plus mtime plus stamp, with a full re-hash on any mismatch or on `verify: "full"`.
  - The voices file is fully hashed on every call.
  - Trusting mtime on the fast path, and the time-of-check to time-of-use gap before ORT opens the file, both need same-user write access. Anyone who has that can already rewrite `site-packages`. Both are accepted.
- **Input validation:**
  - **voice:** regex plus membership in the pinned voices file;
  - **out:** absolute and ending in `.wav` (the UNC gap is in P2-1);
  - **text:** 2000-character cap;
  - **speed:** bounded to 0.5–2.0, and the NaN and Infinity values Python's json accepts fail the comparison;
  - **variant:** checked against weights.json;
  - **threads:** unbounded (see the P2-2 clamp).
- **np.load.** numpy 2.4.6 defines `load(file, mmap_mode=None, allow_pickle=False, ...)`; I verified this in the wheel's `numpy/lib/_npyio_impl.py`. `Kokoro._setup` calls `np.load(voices_path)` with no override, so object arrays raise, and `max_header_size` guards against a header DoS.
- **from_session.** Confirmed: it reads `session._model_path`, so it needs a path-based session.
- **Two kokoro-onnx overrides to know about:**
  - `PHONEMIZER_ESPEAK_LIBRARY` replaces the DLL path;
  - if the bundled DLL fails to load, `ctypes.util.find_library` searches PATH.

  Under tts.mjs both are dead: the env is scrubbed and PATH is System32 plus the Windows directory. Run by hand from a normal shell, both are live. Cheap close: `os.environ.pop("PHONEMIZER_ESPEAK_LIBRARY", None)` at the top of synth.py.

**6. tts.mjs: no argument injection, and the engine is genuinely opt-in.**
- **Env scrub.** Eleven named variables pass through, plus `PATH` set to System32 and the Windows directory. No key, token or proxy variable gets through; the two `PYTHON*` variables are dead under `-I` (P3-2).
- **Spawn.** The argv is fixed, there is no shell, and the request goes in as JSON on stdin. Every caller-controlled field is validated in Python.
- **Opt-in:**
  - `pickProvider()` never returns kokoro;
  - `synth()` routes to it only when `engine` or `settings.engine` is `"kokoro"`;
  - unknown engine names throw.
- **Callers:**
  - `vo.mjs` passes no engine, so it still gets gemini-tts;
  - `make.mjs` spreads `spec.voice[speaker]` into settings, so a spec can opt in explicitly, but no JSON in the venture sets `engine` today;
  - `acceptance.mjs` sets none;
  - `smoke.mjs` is the only kokoro caller.
- **RAM guard:** see P3-3.

**7. Licenses: confirmed for local use, with one boundary.**

| Component | License |
|---|---|
| phonemizer 3.4.0 | GPL-3.0-or-later (per its classifier) |
| espeak-ng | GPL-3.0-or-later upstream |
| espeakng-loader | MIT (GitHub repo; the wheel carries no license field) |
| kokoro-onnx | MIT (GitHub repo; the wheel carries no license field) |
| onnxruntime | MIT |
| numpy | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 |
| protobuf, cloudpickle, joblib | BSD-3-Clause |
| flatbuffers | Apache-2.0 |
| attrs, dlinfo | MIT |
| packaging | Apache-2.0 OR BSD-2-Clause |
| typing-extensions | PSF-2.0 |
| Kokoro weights | Apache-2.0 |

The espeakng-loader wheel also ships no espeak COPYING file. That is the maintainer's compliance gap when redistributing, not Kenneth's as a user.

- **Local use is fine.** GPLv3 §2 lets you run the unmodified program for any purpose, commercial included, with no conditions. Obligations attach only to conveying it.
- **The audio is fine.** The generated audio is not a covered work: espeak computes phonemes, and Kokoro, under Apache-2.0, voices them.
- **Nothing GPL is in the repo.** The venv lives off-repo, so the auto-commit hook can't commit GPL binaries into git.
- **The boundary.** Never convey the venv, the DLL, or a pipeline bundle that includes them:
  - to an Auctus client;
  - into Alt. Ego's app, where GPLv3 is a known app-store conflict;
  - into any repo shared outside Kenneth.

  A hosted service is not conveying under GPLv3, which is not the AGPL.

This is the standard reading, not legal advice.

## Conditions

| # | Blocks | Condition |
|---|---|---|
| C1 | **the install** | C: shows ≥ 1.5 GB free measured immediately before `py -3 -I install.py` (P1-1); add the preflight in the same change |
| C2 | first real caller of `engine: "kokoro"` (TORQUE flipping vo.mjs, or any spec) | P2-1: audit-hook guard, localhost self-test probes including `_socket`/bind/ctypes, UNC refusal, reworded docstring/README |
| C3 | first real caller | P2-2 **with** P3-2: UTF-8 stdin decode, then the charset allowlist; smoke line with `’` and `—` |
| ride-along | this month | P3-1 (one line), P3-4 (XS), the `PHONEMIZER_ESPEAK_LIBRARY` pop; P3-3 right after the first smoke run; P3-5 as standing protocol |

**What gets re-gated.** C2 and C3 touch `synth.py`, `tts.mjs` and `install.py`, so they get a delta re-gate of those three files only. `requirements.lock` and `weights.json` stay cleared at the hashes above. Any byte change to either of them means a full supply-chain re-gate.

## Baseline for the next re-gate

These are the selected wheels; the full digests are the ones already in the lock.

| pin | selected file | sha256 (prefix) | uploaded |
|---|---|---|---|
| attrs 26.1.0 | attrs-26.1.0-py3-none-any.whl | c647aa4a12dfbad9 | 2026-03-19 |
| cloudpickle 3.1.2 | cloudpickle-3.1.2-py3-none-any.whl | 9acb47f6afd73f60 | 2025-11-03 |
| dlinfo 2.0.0 | dlinfo-2.0.0-py3-none-any.whl | b32cc18e3ea67c0c | 2025-01-16 |
| espeakng-loader 0.2.4 | espeakng_loader-0.2.4-py3-none-win_amd64.whl | 41f1e08ac9deda2e | 2025-01-17 |
| flatbuffers 25.12.19 | flatbuffers-25.12.19-py2.py3-none-any.whl | 7634f50c427838bb | 2025-12-19 |
| joblib 1.6.0 | joblib-1.6.0-py3-none-any.whl | 3dbbf9f6e4b592a2 | 2026-08-31 |
| kokoro-onnx 0.6.1 | kokoro_onnx-0.6.1-py3-none-any.whl | 50c8de4950d601df | 2026-08-19 |
| numpy 2.4.6 | numpy-2.4.6-cp311-cp311-win_amd64.whl | 1e254a00cdf42b1e | 2026-05-18 |
| onnxruntime 1.28.0 | onnxruntime-1.28.0-cp311-cp311-win_amd64.whl | 0d650aeee2936841 | 2026-07-25 |
| packaging 26.3 | packaging-26.3-py3-none-any.whl | d7193f7c8e4e93f4 | 2026-08-04 |
| phonemizer 3.4.0 | phonemizer-3.4.0-py3-none-any.whl | 5ff1215d0efa3606 | 2026-07-31 |
| protobuf 7.36.2 | protobuf-7.36.2-cp310-abi3-win_amd64.whl | a300819d441e078a | 2026-09-17 |
| typing-extensions 4.16.0 | typing_extensions-4.16.0-py3-none-any.whl | 481caa481374e813 | 2026-07-02 |

The wheel set has no `.pth` files and no network-DLL imports. `espeak-ng.dll` is `646d387a…` and unsigned. All three ORT binaries carry a valid Microsoft signature.

## Not security, worth fixing

- **vo.mjs (TORQUE).** Its cache key is `sha1(voice|text)` and doesn't include provider or engine. When vo.mjs switches to kokoro, the cached Gemini mp3s will be reused silently.
- **Child crash.** `runKokoro` has no `p.stdin.on("error", …)`. If the child dies before it reads stdin, the EPIPE can crash the Node parent.
- **Interpreter drift.** The base interpreter path is uv's minor-version link (`cpython-3.11-windows-x86_64-none`). A uv patch upgrade silently changes what the venv runs, and `uv python uninstall` breaks it.

## Not checked

- **The weights themselves.** The 354 MB weights were not downloaded: the release-download host is off this gate's endpoint list, and C: is short. Integrity rests on GitHub's server-side digest, plus a second-origin match for the voices file. The ONNX graph was not inspected for custom-op domains or external-data references; its size (325.5 MB, about 82M fp32 parameters) implies the weights are embedded.
- **The espeak DLL's build.** I did not compare `espeak-ng.dll` against espeakng-loader's GitHub release tarball (off-list host, and pre-June-2025 assets carry no digest), and I did not attempt a reproducible build. I also did not trace each 2023 CVE fix commit into the `1.52.0` tag.
- **Nothing was run.** I didn't run `install.py`, `synth.py` or `--selftest-offline`, because nothing could be installed. The guard was reproduced verbatim in my own script on the same interpreter.
- **Unmeasured:**
  - the fp32 peak RSS, which needs the install;
  - the ORT telemetry payload, which the docs don't list;
  - this SHU-managed Enterprise box's Windows diagnostic-data policy;
  - whether the venv redirector's job object kills the interpreter child when tts.mjs's timeout fires.
- **pip-audit.** It was not run. OSV data via PyPI JSON shows nothing for the 13 pins, but ORT advisories are not reliably filed on PyPI.

## For Vision

- In-process network denial in Python: what monkeypatching `socket` covers vs PEP 578 audit hooks vs OS-level egress control on Windows (per-program firewall rules, AppContainer, job objects), and why a Windows venv's `Scripts\python.exe` redirector defeats per-exe rules.  [ultron jarvis 2026-11-15 P2]
- Generated content as untrusted input to native parsers (espeak-ng here; ffmpeg and image libraries across the reels stack): where LLM output crosses into C code, and when a charset or format allowlist is the cheapest attack-surface cut.  [ultron jarvis 2026-11-15 P2]

## Next pass

1. A delta re-gate of the C2/C3 changes. Then, from the installed venv:
   - the new `--selftest-offline` run;
   - `install.py --check` exiting 0, with a venv listing of exactly the 13 pins plus pip and setuptools;
   - the first `smoke.mjs` `peak_mb` reading, to set P3-3.
2. Gate TORQUE's diff when vo.mjs moves to `engine: "kokoro"`: the cache key, and where the script text comes from.

kokoro-verdict: PASS WITH CONDITIONS

## Re-gate (delta) 2026-11-15

**Verdict: PASS. C2 and C3 are closed. C1 stays open.**

- **The install is still blocked on C1 alone.** C: had 0.71 GB free at 20:40 EST. install.py's new preflight now enforces C1 mechanically, and it is stricter than C1: a fresh fp32 install needs 0.60 GB plus the 1.00 GB floor, so 1.60 GB.
- **Nothing in the code blocks the first real caller** once the install has run and `smoke.mjs` passes.
- **The delta added no P0, P1 or P2.** It has two new P3s (D1, D2) to ship this month. Both trace to wording or code I supplied in P2-1.

Scope: a delta re-gate of `synth.py`, `tts.mjs` and `install.py`, dispatched by ANVIL. `README.md` and `smoke.mjs` were read for context. Read-only. Nothing installed, nothing downloaded, and every probe went to localhost only.

### Bytes gated

| file | baseline (first gate) | now | status |
|---|---|---|---|
| `vendors/kokoro/requirements.lock` | `5baae8b951b937a7333adfa3180957c56cf03bed193ff6a03f0a43513d6c1c4e` | same | **unchanged**, still cleared |
| `vendors/kokoro/weights.json` | `49838ff329dbc9b80b1eab7e6ba1fd2eebba2018281a5f8a317bcef3c412fcbd` | same | **unchanged**, still cleared |
| `vendors/kokoro/install.py` | `243bf673…8c950c` | `784a56bcd742287004ca2be5edd61b556261233c98fc66207c1deb5d4117f4d0` | changed, gated here |
| `vendors/kokoro/synth.py` | `75d43cee…b723` | `60f860ea13cf25fe9d6d2ab90a866d73cf73c423959a828b9efac9fc42dc05f0` | changed, gated here |
| `vendors/tts.mjs` | `6b820c2b…0614` | `75dddccb7626b2be7de52efac9e48520814d019ddb6a5f4afbf0b2171dae40ec` | changed, gated here |
| `pipeline/voices.json`, `bin/auctus/reels/vo.mjs` | `8644c2ba…`, `050538df…` | same | unchanged |
| `vendors/kokoro/README.md`, `smoke.mjs` (context) | `5f86db54…`, `e301158c…` | `e9f34b04…`, `01d77353…` | changed, read |

Two notes on the bytes:
- **They were stable throughout.** I hashed them at start and at close, and they matched.
- **The auto-commit landed mid-audit.** The Stop hook committed them as `02ba3569` (20:33 EST). At audit start HEAD was still the first-gate bytes, so I read the delta against those bytes before the commit moved HEAD.

The delta is exactly what ANVIL described, and nothing else.

### ANVIL's evidence, re-run rather than trusted

- **`--selftest-offline`:** 10/10, exit 0, on both py 3.14.3 and uv CPython 3.11.15 (the venv's base), run as `-I -B -X utf8`.
- **The preflight:** `install.py`, with `JARVIS_KOKORO_HOME` pointed at a scratch dir and a bogus `--python` as a second stop, printed `FAIL disk: 0.71 GB free on C:\, need 0.60 GB + 1.00 GB floor`, exit 1. The scratch home was not created, and `%LOCALAPPDATA%\jarvis\kokoro` does not exist. The preflight runs before mkdir, `uv python find`, venv creation and any network call.
- **The lock parser:** `--plan` parses the real lock to the same 13 pins. I loaded `lock_pins()` by path and pointed it at 7 crafted locks: `--extra-index-url`, an indented `--index-url`, `-f`, `-e`, `-r`, `--trusted-host`, and a `name @ URL` line. **All 7 were refused**, and a clean 6-pin lock was accepted.

### What I added beyond ANVIL's probes

- **Socket API: the hook holds everywhere** on both interpreters:
  - `connect_ex`, a UDP `sendto` and `gethostbyname_ex`, all to localhost;
  - `gethostbyaddr("127.0.0.1")`;
  - `socket.socketpair()`;
  - `asyncio.new_event_loop()`. It dies on `socket.bind` in the self-pipe, so nothing asyncio-based can even build a loop in this process.
- **Two stdlib paths walk around it** (D2, below):
  - the `_overlapped` C module raises no audit events;
  - ctypes obtained `ws2_32.connect` via `kernel32.LoadLibraryW` + `WinDLL(handle=)`, with no `ctypes.dlopen` event.
- **End to end through the real `main()`.** I piped raw UTF-8 requests in, spawned with tts.mjs's argv:
  - `It’s … — “watch”` passed `check_text` and reached `load()`, both with and without `-X utf8`. Mojibake would carry `€`, which the allowlist refuses, so this proves the decode.
  - `[[ ]]` was refused.
  - Invalid UTF-8 failed closed (`UnicodeDecodeError`).
- **Allowlist edges.** Refused: `\ [ ] { } < > | ^ _ ~`, the backtick, CR, tab, NBSP, a combining accent, U+2028, NUL, U+202E and the BOM. Allowed: `’ — … “ é × ÷`.
- **The ride-alongs are confirmed by reading:**
  - `rt.disable_telemetry_events()` runs before `InferenceSession`;
  - `threads` is clamped to 0..`cpu_count`;
  - `PHONEMIZER_ESPEAK_LIBRARY` and `PHONEMIZER_ESPEAK_PATH` are popped before any third-party import;
  - the PYTHON* variables are gone from tts.mjs, and its stdin is written as a UTF-8 Buffer.

### Conditions

| # | Status | Evidence |
|---|---|---|
| C1 | **OPEN** | C: has 0.71 GB free (676 MiB). It closes when `py -3 -I install.py` prints `disk … OK`: the preflight needs 1.60 GB for a fresh fp32 install and refuses before touching anything. |
| C2 | **CLOSED** 2026-11-15 | The hook is in, and the self-test's localhost probes hold 10/10. The docstring and README are reworded. UNC is refused for every path tts.mjs can produce: Node's `path.resolve` canonicalizes mixed slashes to `\\host\…`, and make.mjs builds `outPath` from the run dir. D1 and D2 are P3 tightenings, not reopeners. |
| C3 | **CLOSED** 2026-11-15 | The UTF-8 decode lands before the allowlist, and both are verified end to end. smoke.mjs now carries `’` and `—`, plus a `[[ ]]` refusal check. |
| ride-along | P3-1 done, P3-4 done, env pop done, P1-1 preflight done | **Still pending:** P3-3 (`peak_mb` from the first smoke run sets `min_free_ram_gb`). P3-5 stays standing protocol. |

### New findings

#### [P3-D1] `check_out` refuses UNC by string prefix, and two spellings parse as UNC anyway
- **Where:** `synth.py` `check_out()`. This is the prefix check I gave in P2-1.
- **What:** `\/127.0.0.1/share/x.wav` and `/\127.0.0.1\share\x.wav` pass the check. pathlib parses both with drive `\\127.0.0.1\share`, both are absolute, and both carry the `.wav` suffix. I confirmed it on both interpreters, and in the real entrypoint, where both reached `load()`. `\\?\UNC\…`, `//…` and `\??\…` are refused.
- **Why it's only P3:** it can't be reached through tts.mjs, the only spawner, because `path.resolve` rewrites both spellings to `\\host\share\…`, and that form is refused. It matters only to a direct spawner with a crafted `out`. Even so, the worker is the trust boundary, and its validation shouldn't depend on the caller canonicalizing the path.
- **Fix:** validate the parsed drive, not the string. This refuses every UNC, `\\?\` and `\\.\` form:
  ```python
  def check_out(raw: str) -> Path:
      out = Path(str(raw or ""))
      if os.name == "nt" and not re.fullmatch(r"[A-Za-z]:", out.drive):
          raise ValueError("out must be on a local drive letter (UNC and device paths refused)")
      if not out.is_absolute() or out.suffix.lower() != ".wav":
          raise ValueError("out must be an absolute .wav path")
      return out
  ```
  Add `"UNC out, mixed slashes": lambda: check_out("\\/127.0.0.1/share/x.wav")` to the self-test's refusal dict, and change the expected total to `len(probes) + len(refusals) + 1`, so it is no longer a hard-coded `+ 4`.
- **Effort:** XS.

#### [P3-D2] The audit hook is a tripwire for the socket API, not a Python-level sandbox, and the docs say otherwise
- **Where:** the `synth.py` docstring ("Python-level egress is denied…", "ctypes loading a network DLL") and the README section "Offline at synthesis time". This is the wording I supplied in P2-1.
- **What I demonstrated**, on both interpreters, against 127.0.0.1:9:
  - **`_overlapped`.** The stdlib module asyncio uses on Windows raises no audit events. `_overlapped.WSAConnect` made a real connect syscall (WinError 10061). `BindLocal`, `ConnectEx` and a UDP `WSASendTo` all issued.
  - **ctypes.** `kernel32.LoadLibraryW("ws2_32.dll")` followed by `ctypes.WinDLL("ws2_32", handle=h)` produced a callable `connect` pointer, and no `ctypes.dlopen` event fired.
- **Why it's only P3:**
  - **What it does block:** everything that reaches the network through the `socket` API, which is the path of every accidental-egress source: urllib, http.client, asyncio (which can't even build a loop here), requests-style clients and telemetry SDKs.
  - **What gets past it:** only code written to evade it. That class is equivalent to native code, which the docs already exclude.
  - **The pinned closure:** it has no network code on the runtime path (first gate).

  So the control does its job. The claim overstates it, and the next person to bump the lock will read the claim.
- **Fix:** reword, in the synth.py docstring and the same text in the README:
  > Network: a PEP 578 audit hook, installed before any third-party import, refuses socket connect/bind/sendto/sendmsg and DNS at both the Python and C `_socket` level, which is the path urllib, http.client, asyncio and pip-installable HTTP clients take. It is a tripwire for accidental egress, not a sandbox. Code written to evade it can do so through ctypes (`LoadLibraryW` + `handle=`) or the stdlib `_overlapped` module, which raises no audit events, and so can native code. ultron verified on 2026-11-15 that no DLL or PYD in the pinned closure imports a network library.

  **Do not "close" this by blocking the `_overlapped` import.** asyncio imports it eagerly on Windows, and kokoro-onnx very likely imports asyncio at module top for `create_stream`. I recalled that from its source; I did not verify it against the pinned wheel. Blocking the import would break synthesis.
- **Effort:** XS.

### Not security, worth fixing

- **Script whitespace fails closed.** CR, tab and NBSP are refused, so a CRLF or NBSP in a Fable script fails the reel instead of voicing it. Normalize before `check_text`, since all of them map to allowed whitespace: `\r\n`/`\r` to `\n`, and `\t`, U+00A0 and U+202F to a space.
- **The preflight can undercount.** It counts a present but wrong-size model file as nothing to fetch, and an existing venv as no pip work. The 1 GB floor absorbs both: the worst case is about 0.33 GB plus 0.15 GB.
- **Carried from the first gate and still open:**
  - `runKokoro` has no `p.stdin.on("error")`;
  - the vo.mjs cache key doesn't include engine or provider (TORQUE);
  - the base interpreter is uv's minor-version link.

### Not checked

- **The full synthesis path under the hook.** It needs the install: onnxruntime, kokoro-onnx and phonemizer importing and running with `socket.bind` and network-DLL loads refused. The first smoke run is that test.
- **ORT's first event.** I didn't check whether ORT emits a process-info event when it creates its environment, before `disable_telemetry_events()` takes effect. That needs an ETW trace on the installed venv.
- **Direct `_overlapped` use in the 13 wheels.** The first gate's wheel dir is gone, and re-fetching 37 MB was skipped under the disk rule. Any asyncio-based use dies at loop construction (verified).
- **The `threads` clamp at runtime.** It runs only after weight verification, so I checked it by reading.

### Ledger and Vision

- **For BALLAST** (per `os/forge/routed/2026-11-15-ballast-kokoro-security-ledger.md`): mark the P2-1 and P2-2 open-risk rows **closed 2026-11-15**. P1-1 stays open.
- **No new ledger rows.** Both new findings are P3.
- **No new Vision topics.** D1 and D2 are slips in my own recommended text, and the existing in-process-network-denial topic already covers D2's lesson.

kokoro-delta-verdict: PASS. C2 CLOSED, C3 CLOSED, C1 OPEN (C: 0.71 GB, enforced by install.py's preflight); 0 P0 / 0 P1 / 0 P2 / 2 P3 new (D1, D2).

## ANVIL post-gate changes (2026-11-15, after the delta verdict)

ANVIL made these edits after the delta verdict. They only tighten behaviour or fix wording. `requirements.lock` and `weights.json` are untouched (`5baae8b9…` / `49838ff3…`).

- **P3-D1.** `check_out` now refuses anything that isn't a drive letter (`re.fullmatch(r"[A-Za-z]:", out.drive)` on nt). Both mixed-slash spellings are self-test probes.
- **P3-D2.** The docstring and README use ultron's tripwire wording verbatim in substance, covering both the `_overlapped` route and the ctypes `handle=` route.
- **Whitespace (from "Not security, worth fixing").** `check_text` now converts CRLF and CR to LF, and tab, U+00A0 and U+202F to a space, before the allowlist. The self-test asserts this.
- **Self-test total.** The expected total is computed as `len(probes) + len(refusals) + 1`.
- **`runKokoro`.** It now has `p.stdin.on("error")`.

Self-test: 12/12, exit 0, on py 3.14 and on uv CPython 3.11.15.

| File | sha256 now | was (at the delta gate) |
|---|---|---|
| `synth.py` | `568872ffa4927092d7858e292e894dff36936618faac5c63b117067e24366fd3` | `60f860ea…` |
| `tts.mjs` | `4da37aea738440107c3dc6bdf4831c25901a0332bafc09809f0cddbc50ee751d` | `75dddccb…` |
| `install.py` | unchanged, `784a56bc…` | |

**Still open, on purpose:** the vo.mjs cache key. It belongs to TORQUE and has been told. The uv minor-version link for the base interpreter is still open too.

**ultron:** confirm these two hashes at the post-install P3-3 check.
