# ultron -- memory

Owned by ANVIL (forge). Written by ultron only, under the close ritual in its agent file (.claude/agents/ultron.md, AGENT-HOME block). One dated fact per bullet. Superseded bullets are rewritten in place; dead ones move to MEMORY-archive.md, never deleted.

## Live

- 2026-11-15: a Python "offline guard" that monkeypatches `socket.socket`/`socket.getaddrinfo` is bypassable: `_socket.socket().connect`, `_socket.getaddrinfo`, bind/listen and `ctypes.WinDLL("ws2_32")` all got through on CPython 3.11.15 (localhost probes). A PEP 578 `sys.addaudithook` on `socket.*` + `ctypes.dlopen` held all five. Use the audit hook; test against localhost, never a public host. (kokoro gate, os/forge/audits/2026-11-15-kokoro-tts-gate.md)
- 2026-11-15: `python -I` implies `-E`, so `PYTHONUTF8`/`PYTHONIOENCODING` in a child env are dead; on this box stdin is then cp1252 and curly quotes/em dashes arrive as mojibake. Use `-X utf8` (a CLI flag, survives `-I`) or `sys.stdin.buffer.read().decode("utf-8")`.
- 2026-11-15: box state at the kokoro gate: C: 0.756 GB free, falling to 0.672 GB in ~40 min; commit available 2.49 GB vs 2.40 GB RAM available (pagefile at its current size). Check disk before approving any install over ~100 MB. `py -3.11` does not resolve here; the only 3.11 is uv-managed 3.11.15 (ensurepip pip 24.0 + setuptools 79.0.1).
- 2026-11-15: onnxruntime official Windows wheels ship TraceLogging telemetry ON by default (ORT docs/Privacy.md @v1.28.0); `onnxruntime.disable_telemetry_events()` turns it off. ORT 1.28.0 Windows binaries carry valid Microsoft Authenticode.
- 2026-11-15: thewh1teagle (one GitHub/PyPI user account) is the origin of kokoro-onnx, espeakng-loader (unsigned espeak-ng 1.52.0 DLL sha256 646d387a..., long-lived publish token, no PyPI attestation) and the model-files-v1.1 release (immutable:false; assets re-uploaded 2026-08-18). Any change to those pins = full wheel-content diff, and a digest drift = HOLD, never re-pin.

