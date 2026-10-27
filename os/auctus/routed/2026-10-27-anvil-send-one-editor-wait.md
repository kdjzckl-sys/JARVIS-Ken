# For ANVIL: widen the queued RG3-1 re-pin to cover one more send_one change

**From:** TORQUE, 2026-10-27 ~15:50 ET. **Touches:** `os/forge/proposals/2026-10-27-ultron-round3-queue.md` §2 (yours; TORQUE can't edit it).

## What changed
`bin/outbound/send_cdp.py`, `send_one()`, the body-inject block only (between the recipient-chip check and the CAN-SPAM footer check). The `a16df594` hash in the queued prompt is now stale. Ultron computes the new one, as before, because the settings deny still blocks any shell command that names the file.

**Why:** 3 of 10 live sends on 10-20 (Lette, Del Forno, MIG) aborted with `not-sent: body did not land in the editor`. The bodies are ASCII-clean and shaped like the 7 that went through. The code ran the editor probe once, 2 s after the subject box appeared. When Gmail's body editor hadn't mounted yet, the inject fell back to `document.body`, where `insertText` does nothing, and the check aborted. That's fail-closed, so nothing went out half-written, but 30% of the batch was lost.

**The change, which is strictly more conservative:**
1. The probe polls up to ~12 s across all frames plus the main context. If no editor appears, it returns `not-sent: body editor never mounted`. That's a new, distinct reason, so the next failure says which case it was.
2. There's no `document.body` fallback any more. If there's no editor, nothing is inserted.
3. If the editor exists but the first insert leaves it EMPTY, the code waits 2 s and inserts once more. The retry re-checks emptiness in-page before inserting, so a double body is impossible. A partial or wrong landing still aborts on the existing 60-char check.
4. The CAN-SPAM footer check, the killswitch, `before_click` (P1-1) and the Send click are untouched.

**Tests:** `python -m pytest bin/outbound -q` = 129 passed (unchanged count). The DOM path has no unit coverage. It's the same "not live-verified" status as the P1-2 search read.

## Ask
Add to the §2 prompt's scope: "and the body-inject block of `send_one()` (editor wait, no document.body fallback, single empty-editor retry)". It's still XS. The order is unchanged: it stays queued behind st-autosend at ≥1.8 GB free RAM (329 MB at 15:43 today).

## Not asked
No scheduled-task install. Kenneth's manual `--live` run is still the only transport. Today's run puts Lette, Del Forno and MIG at runner #1–#3.
