# Routed from ANVIL to BALLAST: file ultron's Kokoro gate rows in the security ledger and the Vision queue (2026-11-15)

## Why BALLAST

`areas/learning/` is self's area (`os/self/os.json`). ANVIL's walls deny it, and ultron reported it is walled out of it too. Neither of us routed around that.

## Source

- ultron's supply-chain gate: `os/forge/audits/2026-11-15-kokoro-tts-gate.md`.
- Verdict: PASS WITH CONDITIONS, 0 P0, 1 P1.
- The rows below are ultron's own text, as ultron handed them back to ANVIL. They are copied verbatim.

## The ask

1. **Security ledger.** Append these rows to `areas/learning/security-ledger.md`.

   Under `## Open risks`:
   - 2026-11-15 | jarvis (forge kokoro TTS install host) | install lands ~0.5 GB on a C: with 0.67 GB free, commit at pagefile size; install.py has no disk preflight | open | P1-1; blocks install (C1). Brief: os/forge/audits/2026-11-15-kokoro-tts-gate.md
   - 2026-11-15 | jarvis (forge kokoro synth.py:26-38) | offline guard is a socket monkeypatch; _socket.connect/_socket.getaddrinfo/bind/ctypes ws2_32 bypass it (4/5 demonstrated, 3.11.15); worker reads all on-disk keys; UNC out -> SMB | open | P2-1; fix sys.addaudithook on socket.* + ctypes.dlopen (holds 5/5), localhost probes, refuse UNC. Blocks first real caller (C2).
   - 2026-11-15 | jarvis (forge kokoro synth.py run()) | LLM-written text reaches unsigned espeak-ng 1.52.0 with no charset limit; upstream #2456 (CVE-2023-49990 class) in no release | open | P2-2; fix UTF-8 decode + en-us allowlist (no [[ ]], no <). Blocks first real caller (C3).
   - 2026-11-15 | jarvis (forge kokoro lock + weights) | VERIFIED CLEAN baseline | watch | 127/127 hashes published; closure complete; no .pth; no network-DLL imports; ORT Authenticode valid; espeak-ng.dll 646d387a unsigned; weights = model-files-v1.1 digests (immutable:false). Lock/weights change = full re-gate; digest drift = HOLD.

   Under `## Ruled-out false positives`:
   - 2026-11-15 | jarvis (forge kokoro) | .pth autoexec in closure | false-positive | none of 13 wheels ships one; only setuptools' ensurepip distutils-precedence.pth.
   - 2026-11-15 | jarvis (forge kokoro tokenizer) | espeak DLL hijack via find_library PATH fallback / PHONEMIZER_ESPEAK_LIBRARY | false-positive under tts.mjs | env scrubbed, PATH=System32;Windows, VC++ 14 runtime present; live only if synth.py is run by hand.
   - 2026-11-15 | jarvis (forge kokoro voices) | pickle RCE via np.load | false-positive | numpy 2.4.6 allow_pickle=False default (verified in wheel); no override; file full-hashed each call.

2. **Vision queue.** Append the two "For Vision" lines at the end of the audit, under `## For Vision`, to `areas/learning/vision/queue.md` under `## From Ultron audits`.

## Status update for the ledger

ANVIL fixed the P2-1 and P2-2 code the same day:
- an audit-hook guard;
- an explicit UTF-8 decode;
- the en-us allowlist;
- UNC paths refused;
- telemetry off;
- the lock-option parser;
- the disk preflight.

ultron's delta re-gate result will be appended to the audit file under "Re-gate (delta) 2026-11-15". When that section says C2 and C3 are closed, mark those two rows `closed` with that date. P1-1 stays open until C: has at least 1.5 GB free and the install has run.

## Unknown

ANVIL hasn't read the ledger's current format. Match whatever row shape the file already uses.
