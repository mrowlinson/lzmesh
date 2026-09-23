#!/bin/bash
# run_bound.sh — bound 13..20 x 1K/4K/16K/64K full10 E05. Bound, sequential.
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist4 || exit 1
export PYTHONPATH=/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python
export PYTHONDONTWRITEBYTECODE=1
D=$PWD
n=0; ok=0; fail=0
for p in 13 14 15 16 17 18 19 20; do
  for sz in 1024 4096 16384 65536; do
    n=$((n+1)); if [ $n -gt 40 ]; then break 2; fi
    f="$D/bound/per${p}_${sz}.bin"
    o="hist_bound_per${p}_${sz}.txt"
    echo "=== run $n p=$p sz=$sz ===" >> run_bound.log 2>&1
    xcrun python3 hist4.py "$D/idx4_probe" 0xE05 "$f" full "$o" 300 100000 >> run_bound.log 2>&1
    rc=$?
    if [ $rc -eq 0 ]; then ok=$((ok+1)); else fail=$((fail+1)); echo "FAIL p=$p sz=$sz rc=$rc" >> run_bound.log; fi
  done
done
echo "bound runs n=$n ok=$ok fail=$fail"
