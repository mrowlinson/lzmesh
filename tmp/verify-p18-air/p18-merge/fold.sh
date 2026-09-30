#!/bin/bash
# p18-merge README-fold timing campaigns (run INSIDE slot, back-to-back).
# Usage: fold.sh port|apple|pgoab. cwd=/tmp/p18merge/port-ship (relative bin paths).
cd /tmp/p18merge/port-ship || exit 1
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
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH /tmp/p18merge/gated-port ./bench/bench $CORPUS
  echo FOLD-PORT-EXIT=$?
elif [ "$MODE" = "apple" ]; then
  pre
  ORACLE_PROBE=/tmp/p18merge/oracle_probe BENCH_RUNS=10 BENCH_REPS=7 sh $SH /tmp/p18merge/gated-apple ./bench/oracle-bench.py $CORPUS
  echo FOLD-APPLE-EXIT=$?
elif [ "$MODE" = "pgoab" ]; then
  pre
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p18merge/gated-pgoab ./bench/bench ./build-pgo/bench $CORPUS
  echo FOLD-PGOAB-EXIT=$?
else
  echo "usage: fold.sh port|apple|pgoab"; exit 2
fi
