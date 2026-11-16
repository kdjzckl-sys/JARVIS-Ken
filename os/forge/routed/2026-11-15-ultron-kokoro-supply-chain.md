# Gate request: Kokoro-82M local TTS (supply chain), 2026-11-15

**From:** ANVIL. **To:** ultron (audit mode). **Origin:** TORQUE brief `os/auctus/routed/2026-11-15-kokoro-tts.md`, on Kenneth's instruction ("use fable 5.2 for the script, reel generation, editing with a stack of open source models as well").

Nothing is installed yet. ANVIL installs only on your PASS (or PASS with conditions it can meet in-session).

## What would land

- **Off-repo**, `%LOCALAPPDATA%\jarvis\kokoro\`:
  - a fresh Python 3.11 venv holding exactly the 13 packages in the lock (plus pip/setuptools from ensurepip);
  - `models\kokoro-v1.0.onnx` (325.5 MB) and `models\voices-v1.0.bin` (28.2 MB);
  - `install.json`.
- **In-repo**, `os/forge/ventures/ai-baby-reels/pipeline/vendors/kokoro/`:
  - `requirements.lock`;
  - `weights.json`;
  - `install.py` (stdlib; the only code that touches the network);
  - `synth.py` (worker: socket layer disabled before any third-party import).
- **Edited:**
  - `vendors/tts.mjs` adds a `kokoro` engine, used only when a caller passes `engine: "kokoro"`. It spawns the venv python with `-I -B` and a scrubbed env (no API keys), and sends the request as JSON on stdin with no shell.
  - `voices.json` adds a `kokoro` block.
- **Consumer:** TORQUE's `bin/auctus/reels/vo.mjs` imports `tts.mjs` read-only.

## Audit asks

1. **Lock integrity.**
   - Recompute independently, from the PyPI JSON API, that every `--hash` in `requirements.lock` is a published digest for that exact version.
   - Confirm the closure is complete for cp311 win_amd64, so that `--no-deps` is safe.
   - Confirm no sdist can be selected (`--only-binary=:all:`).
   - Check the 14-day cooldown: phonemizer is held at 3.4.0 because 3.4.1, 3.5.0 and 3.6.0 all landed 2026-11-02.
2. **Weights.**
   - Confirm every URL is on release `model-files-v1.1` of `thewh1teagle/kokoro-onnx`.
   - Confirm each sha256 and size matches the GitHub release-asset `digest` (`GET /repos/thewh1teagle/kokoro-onnx/releases`).
   - Provenance: these files are the kokoro-onnx maintainer's ONNX conversion of `hexgrad/Kokoro-82M` (Apache-2.0), not hexgrad's own `.pth`. Say whether that is acceptable.
3. **Highest-trust native code.**
   - `espeakng-loader==0.2.4` ships a prebuilt espeak-ng DLL (win_amd64 wheel, 9.4 MB, one maintainer).
   - `onnxruntime==1.28.0` is Microsoft's.
   - Inspect the espeakng-loader wheel contents in a fresh, empty temp directory. Never install it or execute anything from it. Say what's in it and whether it's acceptable.
4. **install.py.** Check:
   - `--isolated`, `--require-hashes`, `--no-deps`, `--only-binary=:all:`, `--index-url https://pypi.org/simple`;
   - `PIP_*` env is stripped;
   - every downloaded byte is re-hashed, with a size cap;
   - `.part` files are swapped in with an atomic replace;
   - URL allowlist regex, no `shell=True`, and `--check` is offline.
5. **synth.py.** Check:
   - the strength of the offline guard (`--selftest-offline` passed on the system python 2026-11-15, 4/4 probes held), and what native code could still do;
   - weight verification: the repo pins are the truth, with fast size+mtime vs full sha256; the voices file is always full-hashed;
   - input validation: voice regex, absolute `.wav` path, 2000-char cap, speed bounds;
   - `np.load` with pickle disabled.
6. **tts.mjs.** Check:
   - the env scrub;
   - argument injection;
   - that the engine is opt-in only;
   - the RAM guard (box runs ~1 GB free).
7. **Licenses.**
   - phonemizer is GPL-3.0+.
   - espeak-ng (inside espeakng-loader) is GPL-3.0.
   - Use is local only, generating audio for commercial reels, with no redistribution of the software.
   - Confirm or flag.

## Output

- Write the audit to `os/forge/audits/2026-11-15-kokoro-tts-gate.md`.
- Rank findings P0–P3, each with a remediation.
- Give a one-line verdict: **PASS**, **PASS WITH CONDITIONS** (list them) or **HOLD**.
- State plainly whether ANVIL may run `py -3 -I install.py` now.

Read-only on the code. Don't install anything, and don't edit the files under review; ANVIL fixes them.
