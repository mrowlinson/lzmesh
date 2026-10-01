#!/bin/bash
# job22.sh: P22-fix Air gate. base vs new(both-on) FULL+HOLDOUT+FRESH battery,
# units x2 modes x2 trees, then paired bench-ab n=70 (base vs c1b/c2/both,
# target cell text-256k L9) + full-matrix 0-slower sweep (both).
# Runs in ~/Projects/LZMESH-jobs; stage dir p22fix/ scp'd before submit.
# Evidence: p22fix/job22.log + p22fix/ev/** + p22fix/timing/** (raw TSVs).
set -u
J=$(pwd)
B=$J/p22fix
EV=$B/ev
TM=$B/timing
PIN="taskpolicy -t 0 -l 0"
CC="cc -O2 -std=c11 -Wall -Wextra"
LOG=$B/job22.log
exec >$LOG 2>&1
echo "== job22 start $(date) =="
uptime
sysctl -n machdep.cpu.brand_string 2>/dev/null; sw_vers -productVersion 2>/dev/null; cc --version 2>/dev/null | head -n 1
mkdir -p $EV $TM

echo "== build base/new CLIs + oracle_probe =="
$CC -I$B/base/port/include -o $B/cli-base $B/base/port/src/lzmesh_enc.c $B/base/port/src/lzmesh_dec.c $B/base/port/src/port_cli.c && echo BUILD-BASE-OK
$CC -Iport/include -o $B/cli-new port/src/lzmesh_enc.c port/src/lzmesh_dec.c port/src/port_cli.c && echo BUILD-NEW-OK
cc -O2 -o $B/oracle_probe port/tests/battery/oracle_probe.c && echo BUILD-ORACLE-OK

echo "== oracle-gate 24/24 (pinned post-update Air) =="
python3 $B/oraclegate.py $B/oracle_probe port/bench/corpus $B/oracle-now.bin
if cmp -s $B/oracle-now.bin $B/oracle-air.pinned; then echo ORACLE-GATE-24/24-PASS; else echo ORACLE-GATE-FAIL-HALT; exit 1; fi

echo "== smoke: text-256k e09 sizes + roundtrip + base/new IDENT =="
$B/cli-base enc e09 < port/bench/corpus/text-256k.bin > $B/smoke-base.e09
$B/cli-new enc e09 < port/bench/corpus/text-256k.bin > $B/smoke-new.e09
wc -c < $B/smoke-base.e09; wc -c < $B/smoke-new.e09
cmp $B/smoke-base.e09 $B/smoke-new.e09 && echo SMOKE-IDENT
DECODE_SIZE=263168 $B/cli-new dec e09 < $B/smoke-new.e09 > $B/smoke.dec && echo DEC-SMOKE-OK
cmp port/bench/corpus/text-256k.bin $B/smoke.dec && echo ROUNDTRIP-OK

echo "== FULL battery base vs new(both-on), 8 shards/side, -P8 =="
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
if command -v xargs >/dev/null 2>&1; then
  xargs -P 8 -n 4 bash -c 'runone "$@"' _ < $JOBS
else
  while read -r side tag off cnt; do runone "$side" "$tag" "$off" "$cnt"; done < $JOBS
fi
echo "== cmp22 FULL+HOLDOUT+FRESH =="
python3 $B/cmp22.py $EV | tee $EV/cmp22.txt
echo "cmp22 rc=$?"

echo "== units: new+base x default+scalar =="
(cd $J/port && make unit > $B/unit-new-default.log 2>&1; echo "unit-new-default rc=$?")
(cd $J/port && make clean >/dev/null 2>&1 && make LZMESH_SCALAR=1 unit > $B/unit-new-scalar.log 2>&1; echo "unit-new-scalar rc=$?")
(cd $B/base/port && make unit > $B/unit-base-default.log 2>&1; echo "unit-base-default rc=$?")
(cd $B/base/port && make clean >/dev/null 2>&1 && make LZMESH_SCALAR=1 unit > $B/unit-base-scalar.log 2>&1; echo "unit-base-scalar rc=$?")
grep -h 'PASS\|FAIL\|fail' $B/unit-*.log | tail -n 8

echo "== build bench bins + env wrappers =="
(cd $B/base/port && make bench >/dev/null 2>&1 && cp bench/bench $B/bench-base && echo BENCH-BASE-OK)
(cd $J/port && make bench >/dev/null 2>&1 && cp bench/bench $B/bench-new && echo BENCH-NEW-OK)
cat > $B/w-base.sh <<EOF
#!/bin/sh
exec $B/bench-base "\$@"
EOF
cat > $B/w-c1b.sh <<EOF
#!/bin/sh
LZMESH_P22_N2PRE=1 LZMESH_P22_FUSEDLOAD=0 exec $B/bench-new "\$@"
EOF
cat > $B/w-c2.sh <<EOF
#!/bin/sh
LZMESH_P22_N2PRE=0 LZMESH_P22_FUSEDLOAD=1 exec $B/bench-new "\$@"
EOF
cat > $B/w-both.sh <<EOF
#!/bin/sh
LZMESH_P22_N2PRE=1 LZMESH_P22_FUSEDLOAD=1 exec $B/bench-new "\$@"
EOF
chmod +x $B/w-*.sh
$B/w-both.sh -n 1 -l 9 port/bench/corpus/text-256k.bin | tee $TM/bench-smoke.tsv
$B/w-base.sh -n 1 -l 9 port/bench/corpus/text-256k.bin | tee -a $TM/bench-smoke.tsv

echo "== quiet-wait (load1 < 4, 5 tries) + cool-down 60s =="
tries=0
while [ $tries -lt 5 ]; do
  l1=$(uptime | sed -e 's/.*load averages*:[[:space:]]*//' -e 's/,//g' | awk '{print $1}')
  echo "try $tries load1=$l1 $(date)"
  if awk -v l="$l1" 'BEGIN{exit !(l < 4.0)}'; then break; fi
  tries=$((tries+1)); sleep 120
done
uptime; sleep 60; uptime

echo "== bench-ab n=70 target cell (text-256k L9) x3 arms =="
export BENCH_RUNS=10 BENCH_REPS=7 BENCH_LEVELS=9
for arm in c1b c2 both; do
  uptime
  sh port/bench/run_gated.sh --ab $TM/ab-$arm $B/w-base.sh $B/w-$arm.sh port/bench/corpus/text-256k.bin
  echo "ab-$arm rc=$?"
  python3 port/bench/cmp.py $TM/ab-$arm/bbase $TM/ab-$arm/bnew | tee $TM/cmp-$arm.txt
done

echo "== bench-ab n=70 FULL matrix (both, 0-slower sweep) =="
export BENCH_RUNS=10 BENCH_REPS=7 BENCH_LEVELS=""
uptime
sh port/bench/run_gated.sh --ab $TM/ab-full $B/w-base.sh $B/w-both.sh port/bench/corpus/*.bin
echo "ab-full rc=$?"
python3 port/bench/cmp.py $TM/ab-full/bbase $TM/ab-full/bnew | tee $TM/cmp-full.txt

echo "== job22 end $(date) =="
uptime
