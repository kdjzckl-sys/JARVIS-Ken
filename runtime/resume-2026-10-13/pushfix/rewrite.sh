#!/usr/bin/env bash
# Backup repair, step 1 (2026-10-13, Kenneth: "yes go on the github fix").
# Rewrites ONLY origin/main..main into refs/forge-backup/rewritten-main with
# .remotion/, .cache/ and bmw/_pm/*.json dropped, then verifies. Touches no branch,
# no index, no working tree. Swap is step 2 (swap.sh).
set -u
REPO=/c/Users/lionelke/Downloads/JARVIS
S="$(cd "$(dirname "$0")" && pwd)"
BASE=13b6a6ef5cebab6fd32768a39f5715fc3bd395a7
SRC=refs/forge-backup/rewrite-src
DST=refs/forge-backup/rewritten-main
DROP_RE='^D[[:space:]]+(\.remotion/|\.cache/|JARVIS/wiki/raw/agents/bmw/_pm/[^/]+\.json$)'

[ "$(git -C "$REPO" rev-parse origin/main)" = "$BASE" ] || { echo "FAIL: origin/main moved off BASE"; exit 2; }
OLD=$(git -C "$REPO" rev-parse refs/heads/main)
echo "OLD=$OLD" > "$S/rewrite.env"
git -C "$REPO" update-ref "$SRC" "$OLD"
git -C "$REPO" update-ref -d "$DST" 2>/dev/null

t0=$(date +%s)
git -C "$REPO" fast-export --no-data --reference-excluded-parents --signed-tags=strip "^$BASE" "$SRC" \
  | py -I "$S/filter.py" "$SRC" "$DST" \
  | git -C "$REPO" fast-import --quiet || { echo "FAIL: fast-export/import pipeline"; exit 3; }
echo "rewrite took $(( $(date +%s) - t0 ))s"

NEW=$(git -C "$REPO" rev-parse "$DST") || { echo "FAIL: no rewritten ref"; exit 3; }
echo "BASE=$BASE OLD=$OLD NEW=$NEW"
git -C "$REPO" merge-base --is-ancestor "$BASE" "$NEW" || { echo "FAIL: NEW does not descend from BASE"; exit 4; }

C_OLD=$(git -C "$REPO" rev-list --count "$BASE..$OLD"); C_NEW=$(git -C "$REPO" rev-list --count "$BASE..$NEW")
echo "commits BASE..OLD=$C_OLD BASE..NEW=$C_NEW"; [ "$C_OLD" = "$C_NEW" ] || { echo "FAIL: commit count differs"; exit 4; }

git -C "$REPO" log --format='%an|%ae|%at|%cn|%ce|%ct|%s' "$BASE..$OLD" > "$S/meta-old.txt"
git -C "$REPO" log --format='%an|%ae|%at|%cn|%ce|%ct|%s' "$BASE..$NEW" > "$S/meta-new.txt"
cmp -s "$S/meta-old.txt" "$S/meta-new.txt" || { echo "FAIL: author/date/subject sequence differs"; exit 4; }
echo "author/committer/date/subject: identical for all $C_NEW commits"

git -C "$REPO" diff --name-status "$OLD" "$NEW" > "$S/oldnew.diff"
if grep -v -E "$DROP_RE" "$S/oldnew.diff" | grep -q .; then
  echo "FAIL: OLD vs NEW differs beyond the dropped paths:"; grep -v -E "$DROP_RE" "$S/oldnew.diff" | head -20; exit 5
fi
echo "tip tree diff: $(wc -l < "$S/oldnew.diff") path(s), all deletions of dropped paths"
STILL=$(git -C "$REPO" ls-tree -r --name-only "$NEW" | grep -E '^(\.remotion/|\.cache/|JARVIS/wiki/raw/agents/bmw/_pm/[^/]+\.json$)')
[ -z "$STILL" ] || { echo "FAIL: NEW still tracks dropped paths:"; echo "$STILL" | head; exit 5; }
echo "NEW tip tracks none of the dropped paths"

BIG=$(git -C "$REPO" rev-list --objects "$BASE..$NEW" | git -C "$REPO" cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' | awk '$1=="blob" && $2>50000000')
[ -z "$BIG" ] || { echo "FAIL: blobs over 50 MB remain:"; echo "$BIG"; exit 6; }
echo "blobs over 50 MB in BASE..NEW: 0"
echo "REWRITE OK"
