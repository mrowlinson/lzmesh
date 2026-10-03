#!/bin/bash
# drain.sh — drain r17-memo inbox, saving full bodies to NVME. usage: drain.sh
set -u
R=/Volumes/NVME/lzmesh-cleanroom/waves/r17-memo
M=/Users/mrowlinson/Projects/LZMESH-cleanroom
cd $M
mkdir -p $R/msgs
n=0
while true; do
  out=$(python3 tmp/comms/waitmsg.py r17-memo 0 2>&1)
  rc=$?
  if [ $rc -eq 2 ]; then echo "drain: empty after $n"; break; fi
  if [ $rc -ne 0 ]; then echo "drain: rc=$rc out=$out"; break; fi
  js=$(echo "$out" | sed -n '/^{/,$p')
  id=$(echo "$js" | python3 -c 'import sys,json; print(json.load(sys.stdin)["id"])' 2>/dev/null || echo "unknown-$n")
  echo "$out" > $R/msgs/$id.txt
  echo "$js" | python3 -c 'import sys,json; d=json.load(sys.stdin); print("MSG",d["id"],"from",d.get("from"),"subj",d.get("subject"))'
  n=$((n+1))
  if [ $n -gt 20 ]; then echo "drain: cap"; break; fi
done
echo "--- queries:"; ls tmp/queries/ | grep -i r17 || true
echo "--- drops:"; ls -t tmp/hints/drops/ | head -n 5
