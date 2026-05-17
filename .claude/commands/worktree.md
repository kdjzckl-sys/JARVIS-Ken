---
description: Spin up an isolated git worktree for risky/parallel work; clean up when done.
---

# /worktree [enter | exit | list] [branch-or-name]

Use a git worktree when you want a clean parallel branch — a long refactor, a spike, work that might be thrown away. Worktrees let you keep the main checkout pristine and switch instantly between two states.

## Modes

### `enter <branch-name>`

1. Confirm the repo is a git repo. If not, stop and say so.
2. Create a worktree at `.worktrees/<branch-name>` for branch `<branch-name>` (create the branch from current HEAD if it doesn't exist).
3. Print the absolute path. Suggest opening it in a new Claude Code session.

### `exit <branch-name>`

1. Verify the worktree is clean (`git status` empty). If not, abort and tell Kenneth what's uncommitted.
2. Run `git worktree remove .worktrees/<branch-name>`.
3. Confirm the branch still exists. Don't delete it — that's a separate explicit call.

### `list`

`git worktree list` — show all active worktrees with their paths and HEADs.

## Rules

- Never force-remove a worktree with uncommitted changes. Always abort and surface what's pending.
- Never modify the main checkout while in worktree mode — keep the diffs isolated.
- If the user typed `/worktree exit` from inside the worktree itself, refuse and tell them to `cd` out first.
