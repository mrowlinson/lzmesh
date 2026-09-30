#!/bin/bash
# p16-merge PHASE4 README-fold timing campaigns (run INSIDE slot, back-to-back).
# Usage: fold-cqm2.sh port|apple|pgoab. cwd=/tmp/p16merge/port-cqm2.
cd /tmp/p16merge/port-cqm2 || exit 1
MODE=$1
CORPUS="bench/corpus/text-256k.bin bench/corpus/mixed-128k.bin bench/corpus/zeros-64k.bin"
SH=bench/run_gated.sh
pre() {
  uptime
  pgrep -fl 'battery\.py|port_cli|bench/bench' | grep -v pgrep | head -5
  echo "--- bz:"; ps aux | grep -i bzfilelist | grep -v grep | head -3
}
if [ "$MODE" = "port" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH /tmp/p16merge/gated2-port ./bench/bench $CORPUS
  echo FOLD-PORT-EXIT=$?
elif [ "$MODE" = "apple" ]; then
  pre
  ORACLE_PROBE=/tmp/p16merge/oracle_probe BENCH_RUNS=10 BENCH_REPS=7 sh $SH /tmp/p16merge/gated2-apple ./bench/oracle-bench.py $CORPUS
  echo FOLD-APPLE-EXIT=$?
elif [ "$MODE" = "pgoab" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p16merge/gated2-pgoab ./bench/bench ./build-pgo/bench $CORPUS
  echo FOLD-PGOAB-EXIT=$?
else
  echo "usage: fold-cqm2.sh port|apple|pgoab"; exit 2
fi
