# Coding Task Template

Use when the rough prompt is about writing or modifying code.

## Optimized Prompt skeleton

Task: [one-line goal]
Stack: [language/framework/version]
Files to edit: [exact paths; mark `(new)` if creating]
Behavior:
- [bullet 1]
- [bullet 2]
Constraints: [perf, deps, style — only if non-default]
Acceptance criteria:
- [observable outcome 1]
- [observable outcome 2]

## Rules

- Always name exact files. No "somewhere in the codebase."
- Specify behavior as observable outcomes, not implementation steps.
- Skip framework explanations Claude already knows.
- Omit error handling instructions unless the task is about error handling.
- No "make it clean" — replace with concrete constraint or drop.
