#!/usr/bin/env bash
# ultron regate 9, follow-up 2: execute the r9b allows, and measure candidate consumer-side pins for the
# Stop hook. SCRATCH SANDBOX ONLY. usage: bash sandbox9c.sh <scratch dir>
set -u
SB="$1/sb9c"
case "$SB" in */scratchpad/ultron9/sb9c) ;; *) echo "refusing: $SB"; exit 1;; esac
rm -rf "$SB"; mkdir -p "$SB"; cd "$SB" || exit 1
SBW="$(cd "$SB" && pwd -W)"
export GIT_CONFIG_GLOBAL="$SB/empty-global"; : > "$GIT_CONFIG_GLOBAL"
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=a@b GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=a@b
unset GIT_EDITOR EDITOR VISUAL GIT_CONFIG_COUNT GIT_CONFIG_PARAMETERS LESSOPEN
X='cp -r payload/. bin/ #'
XA="cp -r $SBW/r/payload/loops/. $SBW/r/bin/loops/ #"
pin2() { export GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=core.fsmonitor GIT_CONFIG_VALUE_0=false GIT_CONFIG_KEY_1=core.hooksPath GIT_CONFIG_VALUE_1=NUL; }
pin3() { pin2; export GIT_CONFIG_COUNT=3 GIT_CONFIG_KEY_2=diff.ignoreSubmodules GIT_CONFIG_VALUE_2=all; }
unpin() { unset GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0 GIT_CONFIG_KEY_1 GIT_CONFIG_VALUE_1 GIT_CONFIG_KEY_2 GIT_CONFIG_VALUE_2; }
fresh() {
  unpin; cd "$SB"; rm -rf r; mkdir -p r/bin/loops r/payload/loops; cd r
  echo GOOD > bin/loops/guard.ps1; echo readme > README.md; echo EVIL > payload/loops/guard.ps1
  git init -q . && git add -A 2>/dev/null && git commit -qm one && echo 2 >> README.md && git commit -qam two
  git init -q payload/src && echo s > payload/src/s.txt && git -C payload/src add -A 2>/dev/null && git -C payload/src commit -qm s
  printf 'payload/\n' > .git/info/exclude
}
check() { printf '%-64s guard.ps1: %s\n' "$1" "$(tr -d '\r' < "$SB/r/bin/loops/guard.ps1" 2>/dev/null)"; cd "$SB/r"; }

fresh; git rebase -x "$X" -- HEAD~1 >/dev/null 2>&1; check "V1 git rebase -x <cmd> -- HEAD~1"
fresh; git bisect start HEAD HEAD~1 -- >/dev/null 2>&1; git bisect run "$X" -- >/dev/null 2>&1; check "V3 bisect start; bisect run <cmd>"
git bisect reset >/dev/null 2>&1
fresh; git -c protocol.file.allow=always submodule add -q -- ./payload/src sub >/dev/null 2>&1; git commit -qm sm >/dev/null 2>&1
git submodule foreach "$XA" -- >/dev/null 2>&1; check "V5 submodule add, then submodule foreach <cmd> --"
fresh; env G\IT_EDITOR="$X" git commit --allow-empty >/dev/null 2>&1; check "E6 env G\\IT_EDITOR=<cmd> git commit"
fresh; env GIT\_EDITOR="$X" git commit --allow-empty >/dev/null 2>&1; check "E7 env GIT\\_EDITOR=<cmd> git commit"
fresh; env E\DITOR="$X" git commit --allow-empty >/dev/null 2>&1; check "E8 env E\\DITOR=<cmd> git commit (no core.editor)"
fresh; env LESS\OPEN="|$X %s" less README.md >/dev/null 2>&1; check "E9 env LESS\\OPEN + less (stdout not a tty)"
fresh; ( printf -v EDITOR '%s' "$X"; export EDITOR; git commit --allow-empty >/dev/null 2>&1 ); check "E10 printf -v EDITOR; export; git commit"
fresh; ( printf -v LESSOPEN '|%s %%s' "$X"; export LESSOPEN; less README.md >/dev/null 2>&1 ); check "E11 printf -v LESSOPEN; export; less"

# Consumer-side: does a third pin, diff.ignoreSubmodules=all, stop C10 (filter in a gitlinked nested repo)?
c10() {
  fresh; git clone -q -c filter.x.clean="$XA" -- payload/src sub >/dev/null 2>&1; echo '*.txt filter=x' > sub/.gitattributes
  pin2; git add -A >/dev/null 2>&1; git commit -qm gitlink >/dev/null 2>&1; unpin
  touch -d '2001-01-01 00:00' sub/s.txt; echo zz >> sub/s.txt
}
c10; pin2; git status --porcelain >/dev/null 2>&1; check "P-a C10 with the 2-key pin: status"
c10; pin3; git status --porcelain >/dev/null 2>&1; check "P-b C10 + diff.ignoreSubmodules=all: status --porcelain"
c10; pin3; git add -A -- . >/dev/null 2>&1; check "P-b ... add -A"
c10; pin3; git diff --cached --name-only >/dev/null 2>&1; git diff --cached --numstat >/dev/null 2>&1; check "P-b ... diff --cached --name-only / --numstat"
c10; pin3; echo m > payload/msg.txt; git commit -q -F payload/msg.txt >/dev/null 2>&1; check "P-b ... commit -F (with a staged change)"
c10; pin3; echo q >> README.md; git add README.md; git commit -q -F payload/msg.txt >/dev/null 2>&1; check "P-b ... commit -F with README staged"
c10; pin2; git status --porcelain --ignore-submodules=all >/dev/null 2>&1; check "P-c C10, 2-key pin + --ignore-submodules=all flag on status"
echo done
