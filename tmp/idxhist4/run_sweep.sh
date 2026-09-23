#!/bin/bash
# run_sweep.sh — sweep per1..20 @4K full10 E05. Bound, sequential.
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist4 || exit 1
export PYTHONPATH=/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python
export PYTHONDONTWRITEBYTECODE=1
D=$PWD
n=0; ok=0; fail=0
for p in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do
  n=$((n+1)); if [ $n -gt 25 ]; then break; fi
  f="$D/sweep/per${p}_4096.bin"
  o="hist_sweep_per${p}.txt"
  echo "=== run $n p=$p ===" >> run_sweep.log 2>&1
  xcrun python3 hist4.py "$D/idx4_probe" 0xE05 "$f" full "$o" 300 100000 >> run_sweep.log 2>&1
  rc=$?
  if [ $rc -eq 0 ]; then ok=$((ok+1)); else fail=$((fail+1)); echo "FAIL p=$p rc=$rc" >> run_sweep.log; fi
done
echo "sweep runs n=$n ok=$ok fail=$fail"
