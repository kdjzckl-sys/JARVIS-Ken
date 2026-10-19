# Proposal: claim goal `wall-street-os` in the forge manifest

**From:** ANVIL, 2026-10-19. **Needs:** Kenneth. ANVIL is walled out of its own `os/forge/os.json` (Edit denied, and auto-mode blocks it as self-modification), so ANVIL proposes the change and doesn't make it.

`python os/registry.py check --strict` exits 1 on one finding, `[ORPHAN] goals: 1 owned by nobody -> wall-street-os`. This predates the reels work. On 2026-10-15 you reopened `goals/wall-street-os.md` from `goals/done/`, and no manifest re-claimed it. Its loop `wall-street-os` is already forge's (operator stark, verify ultron).

The change, one line in `os/forge/os.json`, line 147:

```diff
-  "goals": [],
+  "goals": ["wall-street-os"],
```

Then run `python os/registry.py check --strict`, which should exit 0.
