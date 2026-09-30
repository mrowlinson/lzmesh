#!/bin/bash
# p19-red variant bed: build + smoke one stub variant. Usage: variant.sh <name>
# Assumes /tmp/p19red/port (base, built). Leaves /tmp/p19red/port-new = variant.
# STALE-GUARD (P19 lesson): macOS make 3.81 has 1s mtime granularity; sub-second
# cp+patch+make silently no-ops ("up to date"). ALWAYS rm objects first AND
# assert enc.c recompiled (grep build log) before trusting any binary.
cd /tmp/p19red || exit 1
V=$1
rm -rf port-new
cp -r port port-new
python3 stage/apply_bed.py "$V" port-new/src/lzmesh_enc.c || exit 1
(cd port-new && rm -f src/*.o port_cli bench/bench liblzmesh.a tests/unit/test_* && make port_cli bench > /tmp/p19red/build-$V.log 2>&1)
brc=$?
warns=$(grep -ci warn /tmp/p19red/build-$V.log)
rebuilt=$(grep -c '\-c -o src/lzmesh_enc.o' /tmp/p19red/build-$V.log)
echo "BUILD-$V rc=$brc warns=$warns enc-rebuilt=$rebuilt"
[ $brc -ne 0 ] && { tail -20 /tmp/p19red/build-$V.log; exit 1; }
[ "$rebuilt" -ge 1 ] || { echo "STALE-BUILD-ABORT $V"; exit 1; }
bash stage/smoke.sh > /tmp/p19red/smoke-$V.log 2>&1
grep -E 'DIFF|FAIL' /tmp/p19red/smoke-$V.log | head -20
tail -1 /tmp/p19red/smoke-$V.log
echo "SMOKE-$V-EXIT=$?"
