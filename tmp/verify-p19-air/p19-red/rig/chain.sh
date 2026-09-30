#!/bin/bash
# p19-red variant FULL chain: rebuild variant + FULL+HF new-only + cmp vs base.
# STALE-GUARD: rm objects before make; abort unless enc.c recompiled (see variant.sh).
cd /tmp/p19red || exit 1
V=$1
rm -rf port-new
cp -r port port-new
python3 stage/apply_bed.py "$V" port-new/src/lzmesh_enc.c || exit 1
(cd port-new && rm -f src/*.o port_cli bench/bench liblzmesh.a tests/unit/test_* && make port_cli bench > /tmp/p19red/build-$V.log 2>&1) || { tail -5 /tmp/p19red/build-$V.log; exit 1; }
rebuilt=$(grep -c '\-c -o src/lzmesh_enc.o' /tmp/p19red/build-$V.log)
[ "$rebuilt" -ge 1 ] || { echo "STALE-BUILD-ABORT $V"; exit 1; }
echo "BUILD-$V enc-rebuilt=$rebuilt"
rm -rf ev-$V; cp -r ev-base ev-$V
EV=/tmp/p19red/ev-$V PNEW=/tmp/p19red/port-new bash stage/batt.sh stage/jobs-new-full.txt 2>&1 | tail -9
EV=/tmp/p19red/ev-$V PNEW=/tmp/p19red/port-new bash stage/batt.sh stage/jobs-new-hf.txt 2>&1 | tail -3
python3 stage/cmp-batt.py /tmp/p19red/ev-$V
echo "CHAIN-$V-EXIT=$?"
