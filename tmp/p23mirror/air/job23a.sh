#!/bin/bash
# job23a.sh: P23-mirror Air cliff bed. Oracle-vs-port in-process timing on
# dense-K inputs straddling port's lazy-skip edge (duel@K=39, skip@K=40).
# Q: does oracle's per-take time CLIFF at 39|40 (same nice-cutoff strategy)
#    or stay FLAT (duel-and-hold: same bytes, more work)?
# Runs in ~/Projects/LZMESH-jobs; stage dir p23a/ scp'd before submit.
# Evidence: p23a/job23a.log + p23a/timing/** (raw TSVs) + p23a/cmp-cliff.txt.
set -u
J=$(pwd)
B=$J/p23a
TM=$B/timing
CC="cc -O2 -std=c11 -Wall -Wextra"
LOG=$B/job23a.log
exec >$LOG 2>&1
echo "== job23a start $(date) =="
uptime
sysctl -n machdep.cpu.brand_string 2>/dev/null; sw_vers -productVersion 2>/dev/null; cc --version 2>/dev/null | head -n 1
mkdir -p $TM $B/inputs

echo "== quiet-wait (load1 < 3, 30s x 20) + cool-down 60s =="
for i in $(seq 1 20); do
  L1=$(uptime | sed -e 's/.*load averages*:[[:space:]]*//' -e 's/,//g' | awk '{print $1}')
  echo "quiet-try $i load1=$L1 $(date +%H:%M:%S)"
  if awk -v l="$L1" 'BEGIN{exit !(l+0 < 3.0)}'; then break; fi
  sleep 30
done
uptime
sleep 60
echo "cool-down done $(date)"

echo "== build ploop/oloop/oracle_probe/port_cli =="
$CC -Iport/include -o $B/ploop $B/ploop.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c && echo BUILD-PLOOP-OK
cc -O2 -o $B/oloop $B/oloop.c && echo BUILD-OLOOP-OK
cc -O2 -o $B/oracle_probe port/tests/battery/oracle_probe.c && echo BUILD-ORACLE-OK
$CC -Iport/include -o $B/port_cli port/src/lzmesh_enc.c port/src/lzmesh_dec.c port/src/port_cli.c && echo BUILD-CLI-OK

echo "== oracle-gate 24/24 (pinned 1e627ce5 local==Air) =="
python3 $B/oraclegate.py $B/oracle_probe port/bench/corpus $B/oracle-now.bin
if cmp -s $B/oracle-now.bin $B/oracle-air.pinned; then echo ORACLE-GATE-24/24-PASS; else echo ORACLE-GATE-FAIL-HALT; exit 1; fi

echo "== gen dense-K inputs =="
python3 -c "
import sys; sys.path.insert(0,'$B')
import mkdense as M
for K in [20,39,40,60]:
    open('$B/inputs/dense-%d.bin'%K,'wb').write(M.dense(K))
print('GEN-OK')
"
cp port/bench/corpus/text-256k.bin $B/inputs/text-256k.bin
ls -la $B/inputs/

echo "== smoke: sizes + port-vs-oracle IDENT + local-sha transfer =="
for f in $B/inputs/*.bin; do
  n=$(basename $f)
  $B/port_cli enc e09 < $f > $B/smoke-port-$n.e09
  $B/oracle_probe enc e09 < $f > $B/smoke-orc-$n.e09
  if cmp -s $B/smoke-port-$n.e09 $B/smoke-orc-$n.e09; then st=IDENT; else st=DIV; fi
  echo "$n port=$(wc -c < $B/smoke-port-$n.e09) orc=$(wc -c < $B/smoke-orc-$n.e09) $st"
done
(cd $B && sha256sum smoke-port-*.e09 smoke-orc-*.e09 > air-sha.txt; echo SHA-DONE)
echo "-- local-sha diff (empty = Air bytes == local bytes both sides) --"
diff <(sed 's|smoke-||;s|\.e09||' $B/dense-sha-local.txt | sort) <(sed 's|smoke-||;s|\.e09||' $B/air-sha.txt | sort) && echo TRANSFER-IDENT || echo TRANSFER-NOTE-ABOVE
DECODE_SIZE=262144 $B/port_cli dec e09 < $B/smoke-port-text-256k.bin.e09 | cmp - port/bench/corpus/text-256k.bin && echo ROUNDTRIP-OK

echo "== timing: --ab ploop vs oloop, L9, n=35 (5x7), interleaved, gated =="
export BENCH_RUNS=5 BENCH_REPS=7 BENCH_LEVELS=9
sh port/bench/run_gated.sh --ab $TM/ab $B/ploop $B/oloop $B/inputs/dense-20.bin $B/inputs/dense-39.bin $B/inputs/dense-40.bin $B/inputs/dense-60.bin $B/inputs/text-256k.bin
echo "gated-rc=$?"
python3 port/bench/cmp.py $TM/ab/bbase $TM/ab/bnew | tee $B/cmp-cliff.txt
echo "== job23a end $(date) =="
uptime
