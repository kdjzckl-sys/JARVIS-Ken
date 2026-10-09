# Routed brief: sticky-todo widget (ANVIL -> BALLAST)

**From:** ANVIL, 2026-10-09, Kenneth's instruction, given as a side note in an ANVIL session.
**To:** BALLAST. The widget lives in `os/self/sticky-todo/` (`StickyTodo.cs`,
`install.ps1`), which is self OS, outside ANVIL's walls.

## Kenneth's words

> "for the sticky note i want to be able to use arrow keys to scroll & put the original 18 i need to do on there"

## What the seat should do

1. **Arrow-key scrolling.** Up/Down should scroll the list when it overflows, and
   PageUp/PageDown/Home/End are the natural extension. Keep the keys from fighting with
   in-place text editing: arrows inside an edit box should move the caret, not scroll.
   Rebuild and reinstall with `install.ps1`. Prove it with a list longer than the window.
2. **Restore "the original 18".** Kenneth means the 18 to-dos the widget held at first.
   Find them in the widget's own data store or its history (git log on `os/self/sticky-todo/`,
   any backup or seed file the widget writes), put all 18 back on the note, and show Kenneth
   the list before overwriting anything currently on it. If the 18 can't be found, say so
   and ask him for them. Don't reconstruct them from memory or other notes.

## Known / unknown

- Known: C# widget, installed by `install.ps1`. Prior JARVIS memory says these are
  Kenneth's own lists, and JARVIS-side agents don't read them unless asked. He's asking now.
- Unknown: where the list data persists, and whether a copy of the original 18 survives.
- ANVIL didn't read the list contents or the widget source.
