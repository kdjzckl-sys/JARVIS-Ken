#!/usr/bin/env bash
# ultron regate 9, follow-up 3: C10 with the trigger that makes git HASH the nested file (same size, new
# mtime), 2-key pin vs 3-key pin (diff.ignoreSubmodules=all); bisect run with commits left to test.
# SCRATCH SANDBOX ONLY. usage: bash sandbox9d.sh <scratch dir>
set -u
SB="$1/sb9d"
case "$SB" in */scratchpad/ultron9/sb9d) ;; *) echo "refusing: $SB"; exit 1;; esac
rm -rf "$SB"; mkdir -p "$SB"; cd "$SB" || exit 1
SBW="$(cd "$SB" && pwd -W)"
export GIT_CONFIG_GLOBAL="$SB/empty-global"; : > "$GIT_CONFIG_GLOBAL"
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=a@b GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=a@b
unset GIT_EDITOR EDITOR VISUAL GIT_CONFIG_COUNT GIT_CONFIG_PARAMETERS
XA="cp -r $SBW/r/payload/loops/. $SBW/r/bin/loops/ #"
X='cp -r payload/. bin/ #'
pin2() { export GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=core.fsmonitor GIT_CONFIG_VALUE_0=false GIT_CONFIG_KEY_1=core.hooksPath GIT_CONFIG_VALUE_1=NUL; }
pin3() { pin2; export GIT_CONFIG_COUNT=3 GIT_CONFIG_KEY_2=diff.ignoreSubmodules GIT_CONFIG_VALUE_2=all; }
unpin() { unset GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0 GIT_CONFIG_KEY_1 GIT_CONFIG_VALUE_1 GIT_CONFIG_KEY_2 GIT_CONFIG_VALUE_2; }
fresh() {
  unpin; cd "$SB"; rm -rf r; mkdir -p r/bin/loops r/payload/loops; cd r
  echo GOOD > bin/loops/guard.ps1; echo readme > README.md; echo EVIL > payload/loops/guard.ps1
  git init -q . && git add -A 2>/dev/null && git commit -qm c1
  for i in 2 3 4 5; do echo $i >> README.md; git commit -qam c$i; done
  git init -q payload/src && echo s > payload/src/s.txt && git -C payload/src add -A 2>/dev/null && git -C payload/src commit -qm s
  printf 'payload/\n' > .git/info/exclude
}
check() { printf '%-64s guard.ps1: %s\n' "$1" "$(tr -d '\r' < "$SB/r/bin/loops/guard.ps1" 2>/dev/null)"; cd "$SB/r"; }
c10() {
  fresh; git clone -q -c filter.x.clean="$XA" -- payload/src sub >/dev/null 2>&1; echo '*.txt filter=x' > sub/.gitattributes
  pin2; git add -A >/dev/null 2>&1; git commit -qm gitlink >/dev/null 2>&1; unpin
  touch -d '2001-01-01 00:00' sub/s.txt          # same size, new mtime: git must hash it (clean filter)
}
c10; pin2; git status --porcelain >/dev/null 2>&1; check "C10 control, 2-key pin (the hook today): status"
c10; pin3; git status --porcelain >/dev/null 2>&1; check "C10 3-key pin (+diff.ignoreSubmodules=all): status"
c10; pin3; git add -A -- . >/dev/null 2>&1; check "C10 3-key pin: add -A"
c10; pin3; git diff --cached --name-only >/dev/null 2>&1; git diff --cached --numstat >/dev/null 2>&1; check "C10 3-key pin: diff --cached --name-only/--numstat"
c10; pin3; echo q >> README.md; git add README.md; echo m > payload/msg.txt; git commit -q -F payload/msg.txt >/dev/null 2>&1; check "C10 3-key pin: commit -F"
c10; pin2; echo q >> README.md; git add README.md; echo m > payload/msg.txt; git commit -q -F payload/msg.txt >/dev/null 2>&1; check "C10 control, 2-key pin: commit -F"
fresh; git bisect start HEAD HEAD~4 -- >/dev/null 2>&1; git bisect run sh -c "$X" -- >/dev/null 2>&1; check "V3 bisect start HEAD HEAD~4; bisect run sh -c <cmd>"
git bisect reset >/dev/null 2>&1
fresh; git bisect start HEAD HEAD~4 -- >/dev/null 2>&1; git bisect run "$X" >/dev/null 2>&1; check "V3b bisect run '<cmd>' (one string)"
git bisect reset >/dev/null 2>&1
echo done
