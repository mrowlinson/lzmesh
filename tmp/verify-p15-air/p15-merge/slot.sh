#!/bin/bash
# p15-pack Air timing slot (FIRST): ONE gated smoke (fail-fast) then SINGLE n=70.
# Usage: slot.sh smoke|n70. Verdicts: cmp.py only. Gate refusals (exit 3)
# authoritative: 3x retry, then UNMEASURED with loadlog.
cd /tmp/p15merge || exit 1
MODE=$1
BASEBIN=/tmp/p15merge/port/bench/bench
NEWBIN=/tmp/p15merge/port-new/bench/bench
CORPUS="/tmp/p15merge/port/bench/corpus/text-256k.bin /tmp/p15merge/port/bench/corpus/mixed-128k.bin /tmp/p15merge/port/bench/corpus/zeros-64k.bin"
SH=/tmp/p15merge/port/bench/run_gated.sh
pre() {
  uptime
  pgrep -fl 'battery\.py|port_cli|bench/bench' | grep -v pgrep | head -5
  echo "--- bz:"; ps aux | grep -i bzfilelist | grep -v grep | head -3
  echo "--- p15:"; ls /tmp/p15pack /tmp/p15parse /tmp/p15close 2>/dev/null || echo "no-sibling-scratch"
}
if [ "$MODE" = "smoke" ]; then
  pre
  BENCH_RUNS=1 BENCH_REPS=2 sh $SH --ab /tmp/p15merge/ab-smoke $BASEBIN $NEWBIN $CORPUS
  echo SLOT-SMOKE-EXIT=$?
elif [ "$MODE" = "n70" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p15merge/ab-n70 $BASEBIN $NEWBIN $CORPUS
  echo SLOT-N70-EXIT=$?
else
  echo "usage: slot.sh smoke|n70"; exit 2
fi
