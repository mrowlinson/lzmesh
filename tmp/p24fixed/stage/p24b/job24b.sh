#!/bin/bash
# job24b.sh: P24-fixed V6b-alone SHIP GATE. FULL battery base vs new(V6b-alone) +
# holdout + fresh + units x2 modes x2 trees + SINGLE n=70 target
# (text-256k L9 enc) + n=70 dense-60 + n=70 full-matrix 0-slower sweep.
# Stack = V6b-alone (V6a fully reverted after job24a SEP-slower): call-diet
# p24_ twins + lazy_on snapshot + L9 store load fusion.
# Ship bar: FULL/HOLDOUT/FRESH NEW=0 + units rc=0 + matrix 0 SEPARATED-slower
# (target hoped faster: ~200k calls + ~3.3M loads deleted per enc).
# Runs in ~/Projects/LZMESH-jobs; stage dir p24b/ scp'd before submit.
# Evidence: p24b/job24b.log + p24b/ev/** + p24b/timing/** (raw TSVs).
set -u
J=$(pwd)
B=$J/p24b
EV=$B/ev
TM=$B/timing
CC="cc -O2 -std=c11 -Wall -Wextra"
LOG=$B/job24b.log
exec >$LOG 2>&1
echo "== job24b start $(date) =="
uptime
sysctl -n machdep.cpu.brand_string 2>/dev/null; sw_vers -productVersion 2>/dev/null; cc --version 2>/dev/null | head -n 1
mkdir -p $EV $TM

echo "== build base/new CLIs + oracle_probe =="
$CC -I$B/base/port/include -o $B/cli-base $B/base/port/src/lzmesh_enc.c $B/base/port/src/lzmesh_dec.c $B/base/port/src/port_cli.c && echo BUILD-BASE-OK
$CC -Iport/include -o $B/cli-new port/src/lzmesh_enc.c port/src/lzmesh_dec.c port/src/port_cli.c && echo BUILD-NEW-OK
cc -O2 -o $B/oracle_probe port/tests/battery/oracle_probe.c && echo BUILD-ORACLE-OK

echo "== oracle-gate 24/24 (pinned 1e627ce5) =="
python3 $B/oraclegate.py $B/oracle_probe port/bench/corpus $B/oracle-now.bin
if cmp -s $B/oracle-now.bin $B/oracle-air.pinned; then echo ORACLE-GATE-24/24-PASS; else echo ORACLE-GATE-FAIL-HALT; exit 1; fi

echo "== smoke: new sizes + roundtrip + base/new record =="
$B/cli-base enc e09 < port/bench/corpus/text-256k.bin > $B/smoke-base.e09
$B/cli-new enc e09 < port/bench/corpus/text-256k.bin > $B/smoke-new.e09
wc -c < $B/smoke-base.e09; wc -c < $B/smoke-new.e09
cmp -s $B/smoke-base.e09 $B/smoke-new.e09 && echo SMOKE-IDENT || echo SMOKE-DIV-RECORDED
DECODE_SIZE=262144 $B/cli-new dec e09 < $B/smoke-new.e09 | cmp - port/bench/corpus/text-256k.bin && echo ROUNDTRIP-OK

echo "== FULL battery base vs new(V6b-alone), 8 shards/side, -P8 =="
JOBS=$B/jobs.txt
: > $JOBS
for side in base new; do
  i=0
  for off in 0 10 20 30 40 50 60 70; do
    cnt=10; [ "$off" -eq 70 ] && cnt=7
    echo "$side full-s$i $off $cnt" >> $JOBS
    i=$((i+1))
  done
  echo "$side hold-s0 1000 4" >> $JOBS
  echo "$side fresh-s0 2000 4" >> $JOBS
done
echo "jobs: $(wc -l < $JOBS)"
runone() {
  side=$1; tag=$2; off=$3; cnt=$4
  out=$EV/batt-$side-$tag
  cli=$B/cli-$side
  (cd $J/port && python3 tests/battery/battery.py --oracle $B/oracle_probe --port $cli --out $out --seeds $cnt --seed-offset $off --selectors e00,e01,e05,e09 --tier full > $out.stdout.log 2>&1)
  rc=$?
  sum=$(python3 -c "import json;s=json.load(open('$out/summary.json'));print('cells=%d fail=%d %s %ss'%(s['cells'],s['fail_cells'],s['buckets'],s['seconds']))" 2>/dev/null || echo NOSUMMARY)
  echo "DONE $side-$tag rc=$rc $sum"
}
export -f runone
export B J EV
uptime
xargs -P 8 -n 4 bash -c 'runone "$@"' _ < $JOBS
echo "== cmp22 FULL+HOLDOUT+FRESH (exit 0 iff NEW==0) =="
python3 $B/cmp22.py $EV | tee $EV/cmp22.txt
echo "cmp22 rc=$?"

echo "== units: new+base x default+scalar (vectors staged) =="
cp -r $B/vectors port/tests/unit/vectors
cp -r $B/vectors $B/base/port/tests/unit/vectors
(cd $J/port && make unit > $B/unit-new-default.log 2>&1; echo "unit-new-default rc=$?")
(cd $J/port && make clean >/dev/null 2>&1 && make LZMESH_SCALAR=1 unit > $B/unit-new-scalar.log 2>&1; echo "unit-new-scalar rc=$?")
(cd $B/base/port && make unit > $B/unit-base-default.log 2>&1; echo "unit-base-default rc=$?")
(cd $B/base/port && make clean >/dev/null 2>&1 && make LZMESH_SCALAR=1 unit > $B/unit-base-scalar.log 2>&1; echo "unit-base-scalar rc=$?")
grep -h 'fail=' $B/unit-*.log | tail -n 8

echo "== build bench bins =="
(cd $B/base/port && make bench >/dev/null 2>&1 && cp bench/bench $B/bench-base && echo BENCH-BASE-OK)
(cd $J/port && make bench >/dev/null 2>&1 && cp bench/bench $B/bench-new && echo BENCH-NEW-OK)
cat > $B/w-base.sh <<EOF
#!/bin/sh
exec $B/bench-base "\$@"
EOF
cat > $B/w-new.sh <<EOF
#!/bin/sh
exec $B/bench-new "\$@"
EOF
chmod +x $B/w-base.sh $B/w-new.sh
$B/w-new.sh -n 1 -l 9 port/bench/corpus/text-256k.bin | tee $TM/bench-smoke.tsv
$B/w-base.sh -n 1 -l 9 port/bench/corpus/text-256k.bin | tee -a $TM/bench-smoke.tsv
python3 -c "import sys; sys.path.insert(0,'$B'); import mkdense as M; open('$B/dense-60.bin','wb').write(M.dense(60)); print('DENSE60-OK')"

echo "== quiet-wait (load1 < 4, 5 tries x 120s) + cool-down 60s =="
tries=0
while [ $tries -lt 5 ]; do
  l1=$(uptime | sed -e 's/.*load averages*:[[:space:]]*//' -e 's/,//g' | awk '{print $1}')
  echo "try $tries load1=$l1 $(date)"
  if awk -v l="$l1" 'BEGIN{exit !(l < 4.0)}'; then break; fi
  tries=$((tries+1)); sleep 120
done
uptime; sleep 60; uptime

echo "== bench-ab SINGLE n=70 target cell (text-256k L9 enc) =="
export BENCH_RUNS=10 BENCH_REPS=7 BENCH_LEVELS=9
uptime
sh port/bench/run_gated.sh --ab $TM/ab-target $B/w-base.sh $B/w-new.sh port/bench/corpus/text-256k.bin
echo "ab-target rc=$?"
python3 port/bench/cmp.py $TM/ab-target/bbase $TM/ab-target/bnew | tee $TM/cmp-target.txt

echo "== bench-ab n=70 dense-60 L9 enc (slope arm) =="
sh port/bench/run_gated.sh --ab $TM/ab-dense60 $B/w-base.sh $B/w-new.sh $B/dense-60.bin
echo "ab-dense60 rc=$?"
python3 port/bench/cmp.py $TM/ab-dense60/bbase $TM/ab-dense60/bnew | tee $TM/cmp-dense60.txt

echo "== bench-ab n=70 FULL matrix (0-slower sweep) =="
export BENCH_RUNS=10 BENCH_REPS=7 BENCH_LEVELS=""
uptime
sh port/bench/run_gated.sh --ab $TM/ab-full $B/w-base.sh $B/w-new.sh port/bench/corpus/*.bin
echo "ab-full rc=$?"
python3 port/bench/cmp.py $TM/ab-full/bbase $TM/ab-full/bnew | tee $TM/cmp-full.txt

echo "== job24b end $(date) =="
uptime
