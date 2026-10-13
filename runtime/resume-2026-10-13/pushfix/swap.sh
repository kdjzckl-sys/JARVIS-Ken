#!/usr/bin/env bash
# Backup repair, step 2: swap live main onto the rewritten history. Adapted from ANVIL's
# os/forge/proposals/2026-10-09-offbox-backup-repair-swap.sh (same CAS + index-only reset),
# widened to .remotion/ and .cache/. Does not push.
set -u
REPO=/c/Users/lionelke/Downloads/JARVIS
S="$(cd "$(dirname "$0")" && pwd)"
. "$S/rewrite.env"                                   # OLD = main when rewrite.sh ran
NEW=$(git -C "$REPO" rev-parse refs/forge-backup/rewritten-main)
LIVE=$(git -C "$REPO" rev-parse refs/heads/main)
git -C "$REPO" update-ref refs/forge-backup/pre-rewrite-main "$LIVE"   # old history stays reachable
echo "OLD=$OLD NEW=$NEW LIVE=$LIVE"

if [ "$LIVE" = "$OLD" ]; then
  TARGET="$NEW"
else
  git -C "$REPO" merge-base --is-ancestor "$OLD" "$LIVE" || { echo "FAIL: live main does not descend from OLD"; exit 6; }
  N=$(git -C "$REPO" rev-list --count "$OLD..$LIVE")
  DBIG=$(git -C "$REPO" rev-list --objects "$OLD..$LIVE" | git -C "$REPO" cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' \
    | awk '$1=="blob" && $2>50000000 && $3 !~ /^(\.remotion\/|\.cache\/|JARVIS\/wiki\/raw\/agents\/bmw\/_pm\/[^\/]+\.json$)/')
  [ -z "$DBIG" ] || { echo "FAIL: new blob(s) over 50 MB outside the dropped paths since the rewrite:"; echo "$DBIG"; exit 6; }
  IDX="$REPO/.git/pushfix-swap.index"; rm -f "$IDX"
  GIT_INDEX_FILE="$IDX" git -C "$REPO" read-tree "$LIVE"
  GIT_INDEX_FILE="$IDX" git -C "$REPO" rm -r --cached --ignore-unmatch -q -- .remotion .cache 'JARVIS/wiki/raw/agents/bmw/_pm/*.json'
  T=$(GIT_INDEX_FILE="$IDX" git -C "$REPO" write-tree); rm -f "$IDX"
  TARGET=$(git -C "$REPO" commit-tree "$T" -p "$NEW" -m "chore: re-parent $N auto-commit(s) made during the backup repair onto the rewritten history

.remotion/, .cache/ and bmw/_pm/*.json dropped from unpushed history (over GitHub's 100 MB limit).
Original commits kept at refs/forge-backup/pre-rewrite-main.")
  echo "re-parented $N auto-commit(s) made since the rewrite as $TARGET"
fi

for i in 1 2 3 4 5 6 7 8 9 10; do [ -e "$REPO/.git/index.lock" ] || break; sleep 1; done
[ -e "$REPO/.git/index.lock" ] && { echo "RETRY: .git/index.lock held for 10s; nothing changed"; exit 7; }
git -C "$REPO" update-ref -m "backup repair: strip .remotion/.cache/_pm json from unpushed history" refs/heads/main "$TARGET" "$LIVE" \
  || { echo "RETRY: main moved during the swap; nothing changed"; exit 8; }
git -C "$REPO" reset -q                                # index only; working tree untouched
echo "SWAPPED main $LIVE -> $TARGET"
echo "tracked dropped paths now: $(git -C "$REPO" ls-files .remotion .cache 'JARVIS/wiki/raw/agents/bmw/_pm/*.json' | wc -l)"
echo "files still on disk: $(ls -la "$REPO/JARVIS/wiki/raw/agents/bmw/_pm/contacts.json" "$REPO/.remotion/chrome-headless-shell/win64/chrome-headless-shell-win64/chrome-headless-shell.exe" 2>&1 | awk '{print $5}' | tr '\n' ' ')"
echo "ahead of origin: $(git -C "$REPO" rev-list --count origin/main..main)"
BIG=$(git -C "$REPO" rev-list --objects origin/main..main | git -C "$REPO" cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' | awk '$1=="blob" && $2>50000000')
[ -z "$BIG" ] && echo "push gate: no blob over 50 MB in origin/main..main. The watchdog's next tick pushes it." || { echo "push gate FAIL:"; echo "$BIG"; }
