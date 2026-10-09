#!/usr/bin/env bash
# Backup repair, step 2: swap the live `main` onto the rewritten history (ANVIL, 2026-10-09).
# Kenneth approved ("yes apply everything"). The rewrite itself ran in a shared bare scratch clone:
#   git clone --bare --shared ... && git filter-branch --index-filter
#     "git rm --cached --ignore-unmatch -q -- 'JARVIS/wiki/raw/agents/bmw/_pm/*.json'" -- BASE..main
# This script: verifies the rewrite, re-parents any auto-commits made since the clone, keeps a
# backup ref, swaps main with a compare-and-swap update-ref, and resets ONLY the index (the
# working tree, other sessions' uncommitted edits included, is never touched). It does not push.
# Usage: bash 2026-10-09-offbox-backup-repair-swap.sh <scratch-dir-holding-jr.git-and-rewrite.env>
set -u
REPO=/c/Users/lionelke/Downloads/JARVIS
S="$1"
BASE=13b6a6ef5cebab6fd32768a39f5715fc3bd395a7          # origin/main on GitHub since 2026-09-22
PM='JARVIS/wiki/raw/agents/bmw/_pm/*.json'
. "$S/rewrite.env"                                      # OLD = main at clone time
NEW=$(git -C "$S/jr.git" rev-parse refs/heads/main)
cd "$REPO" || exit 2
echo "BASE=$BASE OLD=$OLD NEW=$NEW"

# 0. verify the rewrite
git -C "$S/jr.git" merge-base --is-ancestor "$BASE" "$NEW" || { echo "FAIL: NEW does not descend from BASE"; exit 2; }
git -C "$S/jr.git" diff --name-status "$OLD" "$NEW" > "$S/oldnew.diff"
if grep -v -E '^D[[:space:]]+JARVIS/wiki/raw/agents/bmw/_pm/[^/]+\.json$' "$S/oldnew.diff" | grep -q .; then
  echo "FAIL: OLD..NEW differs beyond _pm deletions:"; head -20 "$S/oldnew.diff"; exit 3
fi
echo "tree diff OLD vs NEW: $(wc -l < "$S/oldnew.diff") path(s), all _pm/*.json deletions"
BIG=$(git -C "$S/jr.git" rev-list --objects "$BASE..$NEW" | git -C "$S/jr.git" cat-file --batch-check='%(objecttype) %(objectsize)' | awk '$1=="blob" && $2>100000000' | wc -l)
[ "$BIG" = "0" ] || { echo "FAIL: $BIG blob(s) over 100 MB remain in BASE..NEW"; exit 4; }
echo "blobs over 100 MB in BASE..NEW: 0"

# 1. bring the rewritten commits into the live repo (new commit/tree objects only)
git fetch -q "$S/jr.git" refs/heads/main:refs/forge-backup/rewritten-main || { echo "FAIL: fetch"; exit 5; }

# 2. target: NEW, or NEW plus one commit carrying whatever auto-commits landed since the clone
LIVE=$(git rev-parse refs/heads/main)
git update-ref refs/forge-backup/pre-rewrite-main "$LIVE"    # nothing is lost: old history stays reachable
if [ "$LIVE" = "$OLD" ]; then
  TARGET="$NEW"
else
  git merge-base --is-ancestor "$OLD" "$LIVE" || { echo "FAIL: live main does not descend from OLD"; exit 6; }
  N=$(git rev-list --count "$OLD..$LIVE")
  DBIG=$(git rev-list --objects "$OLD..$LIVE" | git cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' | awk '$1=="blob" && $2>100000000 && $3 !~ /_pm\/[^\/]+\.json$/' | wc -l)
  [ "$DBIG" = "0" ] || { echo "FAIL: $DBIG new blob(s) over 100 MB outside _pm in OLD..LIVE"; exit 6; }
  export GIT_INDEX_FILE=.git/forge-swap.index
  rm -f "$GIT_INDEX_FILE"
  git read-tree "$LIVE"
  git rm --cached --ignore-unmatch -q -- "$PM"
  T=$(git write-tree)
  unset GIT_INDEX_FILE
  rm -f .git/forge-swap.index
  TARGET=$(git commit-tree "$T" -p "$NEW" -m "chore: re-parent $N auto-commit(s) made during the backup repair onto the rewritten history

bmw/_pm/*.json dropped (149.6 MB contacts.json blocked every GitHub push since 2026-09-22).
Original commits kept at refs/forge-backup/pre-rewrite-main.")
  echo "re-parented $N auto-commit(s) since the clone as $TARGET"
fi

# 3. compare-and-swap: refuses if main moved since step 2
[ -e .git/index.lock ] && { echo "RETRY: .git/index.lock present (another git op in flight)"; exit 7; }
git update-ref -m "forge backup repair: strip bmw/_pm/*.json from unpushed history" refs/heads/main "$TARGET" "$LIVE" \
  || { echo "RETRY: main moved during the swap; nothing changed"; exit 8; }

# 4. index to the new HEAD; the working tree is untouched
git reset -q
echo "SWAPPED main $LIVE -> $TARGET (backup: refs/forge-backup/pre-rewrite-main)"
echo "pending tracked changes after swap (other sessions' uncommitted edits):"
git status --short --untracked-files=no | head -15
git check-ignore -q "JARVIS/wiki/raw/agents/bmw/_pm/contacts.json" && echo "contacts.json is ignored: yes"
