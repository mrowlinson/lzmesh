#!/bin/bash
# p16-merge PHASE4 Air timing slot: ONE gated smoke (fail-fast) then SINGLE n=70.
# Usage: slot-cqm2.sh smoke|n70. Verdicts: cmp.py only.
cd /tmp/p16merge || exit 1
MODE=$1
BASEBIN=/tmp/p16merge/port/bench/bench
NEWBIN=/tmp/p16merge/port-cqm2/bench/bench
CORPUS="/tmp/p16merge/port/bench/corpus/text-256k.bin /tmp/p16merge/port/bench/corpus/mixed-128k.bin /tmp/p16merge/port/bench/corpus/zeros-64k.bin"
SH=/tmp/p16merge/port/bench/run_gated.sh
pre() {
  uptime
  pgrep -fl 'battery\.py|port_cli|bench/bench' | grep -v pgrep | head -5
  echo "--- bz:"; ps aux | grep -i bzfilelist | grep -v grep | head -3
}
if [ "$MODE" = "smoke" ]; then
  pre
  BENCH_RUNS=1 BENCH_REPS=2 sh $SH --ab /tmp/p16merge/ab2-smoke $BASEBIN $NEWBIN $CORPUS
  echo SLOT-SMOKE-EXIT=$?
elif [ "$MODE" = "n70" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p16merge/ab2-n70 $BASEBIN $NEWBIN $CORPUS
  echo SLOT-N70-EXIT=$?
else
  echo "usage: slot-cqm2.sh smoke|n70"; exit 2
fi
