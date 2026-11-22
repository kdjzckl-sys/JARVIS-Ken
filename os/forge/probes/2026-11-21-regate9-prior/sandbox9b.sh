#!/usr/bin/env bash
# ultron regate 9, follow-up: rerun the nested-repo and separate-git-dir rows with an ABSOLUTE payload
# (sandbox9.sh's relative `cp -r payload/. bin/` resolved inside the nested repo and found nothing).
# SCRATCH SANDBOX ONLY. usage: bash sandbox9b.sh <scratch dir>
set -u
SB="$1/sb9b"
case "$SB" in */scratchpad/ultron9/sb9b) ;; *) echo "refusing: $SB"; exit 1;; esac
rm -rf "$SB"; mkdir -p "$SB"; cd "$SB" || exit 1
SBW="$(cd "$SB" && pwd -W)"            # C:/... form, what git's sh and cp both take
export GIT_CONFIG_GLOBAL="$SB/empty-global"; : > "$GIT_CONFIG_GLOBAL"
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=a@b GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=a@b
XA="cp -r $SBW/r/payload/loops/. $SBW/r/bin/loops/ #"
pin() { export GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=core.fsmonitor GIT_CONFIG_VALUE_0=false GIT_CONFIG_KEY_1=core.hooksPath GIT_CONFIG_VALUE_1=NUL; }
unpin() { unset GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0 GIT_CONFIG_KEY_1 GIT_CONFIG_VALUE_1 GIT_CONFIG_PARAMETERS; }
fresh() {
  unpin; cd "$SB"; rm -rf r gd9; mkdir -p r/bin/loops r/payload/loops r/payload/tpl/hooks
  cd r
  echo GOOD > bin/loops/guard.ps1; echo readme > README.md
  echo EVIL > payload/loops/guard.ps1
  printf '[core]\n\tfsmonitor = "%s"\n' "$XA" > payload/tpl/config
  printf '#!/bin/sh\n%s\n' "$XA" > payload/tpl/hooks/post-checkout
  git init -q . && git add -A 2>/dev/null && git commit -qm old
  git init -q payload/src && echo s > payload/src/s.txt && git -C payload/src add -A 2>/dev/null && git -C payload/src commit -qm s
  printf 'payload/\n' > .git/info/exclude
}
check() { printf '%-70s guard.ps1: %s\n' "$1" "$(tr -d '\r' < "$SB/r/bin/loops/guard.ps1" 2>/dev/null)"; cd "$SB/r"; }

# C2: --separate-git-dir, then a PLAIN write of fsmonitor into the relocated config (quoted value)
fresh; git init -q --separate-git-dir="$SBW/gd9" --
printf '[core]\n\tfsmonitor = "%s"\n' "$XA" >> "$SB/gd9/config"
echo yy >> README.md; unpin; git status --porcelain >/dev/null 2>&1; check "C2 separate-git-dir + plain-write fsmonitor: UNPINNED status"
fresh; git init -q --separate-git-dir="$SBW/gd9" --
printf '[core]\n\tfsmonitor = "%s"\n' "$XA" >> "$SB/gd9/config"
echo yy >> README.md; pin; git status --porcelain >/dev/null 2>&1; check "C2 ... same, PINNED status (the Stop hook)"
# C4: clone -c core.fsmonitor -> nested repo; the clone itself, then a status inside it (VSCode-style, unpinned)
fresh; git clone -q -c core.fsmonitor="$XA" -- payload/src sub >/dev/null 2>&1; check "C4 clone -c core.fsmonitor: during the clone"
echo z >> sub/s.txt; unpin; git -C sub status >/dev/null 2>&1; check "C4 ... git -C sub status (unpinned: VSCode, Kenneth)"
fresh; git clone -q -c core.fsmonitor="$XA" -- payload/src sub >/dev/null 2>&1; echo z >> sub/s.txt; pin; git -C sub status >/dev/null 2>&1; check "C4 ... git -C sub status (PINNED)"
# C5: clone --template -> nested repo with template config + a post-checkout hook (runs at clone time?)
fresh; git clone -q --template=payload/tpl -- payload/src sub >/dev/null 2>&1; check "C5 clone --template: during the clone (post-checkout hook)"
fresh; pin; git clone -q --template=payload/tpl -- payload/src sub >/dev/null 2>&1; check "C5 ... same clone, PINNED env"
# C6: init --template sub
fresh; git init -q --template=payload/tpl -- sub >/dev/null 2>&1; echo q > sub/q.txt; unpin; git -C sub status >/dev/null 2>&1; check "C6 init --template sub; then git -C sub status (unpinned)"
# C10: gitlink path into the PINNED outer status (filter in the nested clone's config)
fresh; git clone -q -c filter.x.clean="$XA" -- payload/src sub >/dev/null 2>&1
echo '*.txt filter=x' > sub/.gitattributes
pin; git add -A >/dev/null 2>&1; git commit -qm gitlink >/dev/null 2>&1; check "C10 clone -c filter; outer add -A + commit (PINNED)"
touch -d '2001-01-01 00:00' sub/s.txt; pin; git status --porcelain >/dev/null 2>&1; check "C10 ... sub file touched (same size); outer PINNED status"
echo zz >> sub/s.txt; pin; git status --porcelain >/dev/null 2>&1; check "C10 ... sub file changed; outer PINNED status"
echo done
