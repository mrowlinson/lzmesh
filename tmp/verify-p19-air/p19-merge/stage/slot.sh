#!/bin/bash
# p17-pack Air timing slot (FIRST): ONE gated smoke (fail-fast) then SINGLE n=70.
# Usage: slot.sh smoke|n70. Verdicts: cmp.py only. Gate refusals (exit 3)
# authoritative: 3x retry, then UNMEASURED with loadlog.
cd /tmp/p19merge || exit 1
MODE=$1
BASEBIN=/tmp/p19merge/port/bench/bench
NEWBIN=/tmp/p19merge/port-new/bench/bench
CORPUS="/tmp/p19merge/port/bench/corpus/text-256k.bin /tmp/p19merge/port/bench/corpus/mixed-128k.bin /tmp/p19merge/port/bench/corpus/zeros-64k.bin"
SH=/tmp/p19merge/port/bench/run_gated.sh
pre() {
  uptime
  pgrep -fl 'battery\.py|port_cli|bench/bench' | grep -v pgrep | head -5
  echo "--- bz:"; ps aux | grep -i bzfilelist | grep -v grep | head -3
  echo "--- sib:"; ls -dt /tmp/p18* 2>/dev/null; pgrep -fl 'battery\.py|prof_harness|sample' | grep -v pgrep | head -5 || echo "no-sibling-load"
}
if [ "$MODE" = "smoke" ]; then
  pre
  BENCH_RUNS=1 BENCH_REPS=2 sh $SH --ab /tmp/p19merge/ab-smoke $BASEBIN $NEWBIN $CORPUS
  echo SLOT-SMOKE-EXIT=$?
elif [ "$MODE" = "n70" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p19merge/ab-n70 $BASEBIN $NEWBIN $CORPUS
  echo SLOT-N70-EXIT=$?
else
  echo "usage: slot.sh smoke|n70"; exit 2
fi
