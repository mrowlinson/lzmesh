#!/bin/bash
# pull23b.sh: pull job23b artifacts + instant verdicts. Run from worktree root.
set -u
W=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p23-mirror
export PATH="$HOME/.easy-ssh:$PATH"
cd $W || exit 1
easy-ssh pull p23c/job23b.log >/dev/null 2>&1
easy-ssh pull p23c/ev/cmp22.txt >/dev/null 2>&1
easy-ssh pull p23c/timing >/dev/null 2>&1
R=$W/tmp/p23mirror/air/remote
mkdir -p $R/job23b
mv -f p23c/job23b.log p23c/ev/cmp22.txt $R/job23b/ 2>/dev/null
mkdir -p $R/job23b/timing && mv -f p23c/timing/timing/* $R/job23b/timing/ 2>/dev/null
rm -rf p23c
echo "== pulled =="
ls $R/job23b/ $R/job23b/timing/ 2>/dev/null
echo "== gate verdicts =="
grep -E 'ORACLE-GATE|SMOKE|ROUNDTRIP|cmp22 rc|TOTAL NEW|unit-.*rc|BENCH-.*-OK' $R/job23b/job23b.log
echo "== cmp22 =="
cat $R/job23b/cmp22.txt 2>/dev/null | tail -12
for t in target dense60 full; do
  echo "== cmp-$t =="
  cat $R/job23b/timing/cmp-$t.txt 2>/dev/null | grep -vE 'missing|L0:|L1:|L5:|dec ---|^---' | head -40
done
