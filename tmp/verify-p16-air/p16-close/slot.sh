#!/bin/bash
# p16-close Air timing slot (THIRD): ONE gated smoke (fail-fast) then SINGLE n=70.
# A/B pair: new-PGO bench vs base-default bench (README PGO-section design).
# Usage: slot.sh smoke|n70. Verdicts: cmp.py only. Gate refusals (exit 3)
# authoritative: 3x retry, then UNMEASURED with loadlog.
cd /tmp/p16close || exit 1
MODE=$1
BASEBIN=/tmp/p16close/port/bench/bench
NEWBIN=/tmp/p16close/port-new/build-pgo/bench
CORPUS="/tmp/p16close/port/bench/corpus/text-256k.bin /tmp/p16close/port/bench/corpus/mixed-128k.bin /tmp/p16close/port/bench/corpus/zeros-64k.bin"
SH=/tmp/p16close/port/bench/run_gated.sh
pre() {
  uptime
  pgrep -fl 'battery\.py|port_cli|bench/bench' | grep -v pgrep | head -5
  echo "--- bz:"; ps aux | grep -i bzfilelist | grep -v grep | head -3
  echo "--- sib:"; ls -d /tmp/p16* 2>/dev/null
}
# (pinning lives inside run_gated.sh: taskpolicy -t 0 -l 0, logged)
if [ "$MODE" = "smoke" ]; then
  pre
  BENCH_RUNS=1 BENCH_REPS=2 sh $SH --ab /tmp/p16close/ab-smoke $BASEBIN $NEWBIN $CORPUS
  echo SLOT-SMOKE-EXIT=$?
elif [ "$MODE" = "n70" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p16close/ab-n70 $BASEBIN $NEWBIN $CORPUS
  echo SLOT-N70-EXIT=$?
else
  echo "usage: slot.sh smoke|n70"; exit 2
fi
