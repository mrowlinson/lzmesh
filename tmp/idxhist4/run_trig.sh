#!/bin/bash
# run_trig.sh — trig 20 files full10 E05. Bound, sequential.
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist4 || exit 1
export PYTHONPATH=/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python
export PYTHONDONTWRITEBYTECODE=1
D=$PWD
n=0; ok=0; fail=0
for f in "$D"/trig/*.bin; do
  n=$((n+1)); if [ $n -gt 30 ]; then break; fi
  b=$(basename "$f" .bin)
  o="hist_trig_${b}.txt"
  echo "=== run $n $b ===" >> run_trig.log 2>&1
  xcrun python3 hist4.py "$D/idx4_probe" 0xE05 "$f" full "$o" 300 100000 >> run_trig.log 2>&1
  rc=$?
  if [ $rc -eq 0 ]; then ok=$((ok+1)); else fail=$((fail+1)); echo "FAIL $b rc=$rc" >> run_trig.log; fi
done
echo "trig runs n=$n ok=$ok fail=$fail"
