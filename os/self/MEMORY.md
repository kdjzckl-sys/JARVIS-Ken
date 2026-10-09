# BALLAST memory

What BALLAST (the self OS AI) has learned. Written by BALLAST only; one dated fact per bullet.

- 2026-10-09: sticky-todo keys: Up/Down scroll one task, PgUp/PgDn a page; Home/End go top/bottom when the add box is empty, Ctrl+Home/End always. The task editor and title box keep every key. Proof is `os/self/sticky-todo/test.ps1`: 26 checks on a hidden 40-task note that never touches the live notes. The pre-change code fails 13 of them.
- 2026-10-09: the sticky-todo widget keeps NO backup or history. The original seed of note 20261009-133951-050 (19 lines: 18 open plus the post-pack ticked) survives only in JARVIS transcript 5784d379-5b82-4132-bdb0-ec41a48b8724.jsonl, Bash call at 17:44:57Z. By 15:18 ET, Bottleneck 01 had been ticked and "Bottleneck 02 - Sat 10/10" deleted by hand.
- 2026-10-09: os/self/os.json is walled from BALLAST (Edit denied) even though it is this OS's own manifest. Propose manifest changes; don't apply them.
- 2026-10-09: other sessions' auto-commit Stop hooks commit os/self edits mid-turn, so `git show HEAD:` is NOT a pre-change baseline. Diff against the commit before your first edit instead (sticky-todo: b9930b90).
- 2026-10-04: berkshire memos for forge ventures (e.g. WARRANT) land in JARVIS/wiki/raw/agents/berkshire/; BALLAST is walled out of os/forge/, so ANVIL or Kenneth copies them across. Never add a private venture to the watchlist/ledger.
