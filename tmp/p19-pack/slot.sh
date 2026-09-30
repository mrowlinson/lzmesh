#!/bin/sh
# p19-pack Air timing slot (SECOND): ONE gated smoke (fail-fast) then SINGLE n=70.
# Usage: slot.sh smoke|n70 [newdir]. Verdicts: cmp.py only. Gate refusals (exit 3)
# authoritative: 3x retry, then UNMEASURED with loadlog.
# newdir default port-combo (T0LAZY+ESCLAZY); selection smoke may switch to port-new.
cd /tmp/p19pack || exit 1
MODE=$1
NEWDIR=${2:-port-combo}
BASEBIN=/tmp/p19pack/port/bench/bench
NEWBIN=/tmp/p19pack/$NEWDIR/bench/bench
CORPUS="/tmp/p19pack/port/bench/corpus/text-256k.bin /tmp/p19pack/port/bench/corpus/mixed-128k.bin /tmp/p19pack/port/bench/corpus/zeros-64k.bin"
SH=/tmp/p19pack/port/bench/run_gated.sh
pre() {
  uptime
  pgrep -fl 'battery\.py|port_cli|bench/bench' 2>/dev/null | grep -v pgrep | head -5
  echo "--- bz:"; ps aux | grep -i bzfilelist | grep -v grep | head -3
  echo "--- sib:"; ls -dt /tmp/p19* 2>/dev/null; pgrep -fl 'battery\.py|prof_harness|sample' 2>/dev/null | grep -v pgrep | head -5 || echo "no-sibling-load"
  echo "--- bins:"; ls -la $BASEBIN $NEWBIN
}
if [ "$MODE" = "smoke" ]; then
  pre
  BENCH_RUNS=1 BENCH_REPS=2 sh $SH --ab /tmp/p19pack/ab-smoke-$NEWDIR $BASEBIN $NEWBIN $CORPUS
  echo SLOT-SMOKE-EXIT=$?
elif [ "$MODE" = "n70" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p19pack/ab-n70-$NEWDIR $BASEBIN $NEWBIN $CORPUS
  echo SLOT-N70-EXIT=$?
else
  echo "usage: slot.sh smoke|n70 [newdir]"; exit 2
fi
