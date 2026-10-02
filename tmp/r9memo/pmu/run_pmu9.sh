#!/bin/bash
# run_pmu9.sh — SUPERADD-WHY PMU matrix (r9-memo). adapted from
# tmp/r2decode/run_pmu.sh (p22pmu recipe). usage: ./run_pmu9.sh <wt-root> [modes]
# sides base/l9/mix1/union x modes branch/l1d/bottlenecks x r1..3, 300 reps.
set -u
WT="$1"
MODES="${2:-branch l1d bottlenecks}"
cd "$WT" || exit 1
P=tmp/r9memo/pmu
mkdir -p $P/exp $P/tsv $P/traces
CORPUS=port/bench/corpus/mixed-128k.bin
LOG=$P/runs.log
REPS=300
BIN=tmp/r9memo/var/build

run_one() { # mode side r
  local mode=$1 side=$2 r=$3
  local tag="${mode}-${side}-r${r}"
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf $P/traces/$tag.trace
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options tmp/p22pmu/opts/$mode.json \
    --output $P/traces/$tag.trace --time-limit 180s \
    --target-stdout $P/tsv/$tag.tsv \
    --launch -- ./$BIN/bench-$side -n $REPS -l 1 $CORPUS >>$LOG 2>&1
  echo "record-rc=$? $tag" | tee -a $LOG
  xctrace export $P/traces/$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export-rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  python3 tmp/r9memo/pmu/agg9.py $P/exp/$tag.xml $tag $mode $side $REPS >> $P/cells.csv 2>>$LOG
  rm -rf $P/traces/$tag.trace
  head -1 $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}

echo "metric-run start $(date -u +%FT%TZ) modes=[$MODES]" | tee -a $LOG
echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells.csv
for r in 1 2 3; do
  for mode in $MODES; do
    for side in base l9 mix1 union; do
      run_one $mode $side $r
    done
  done
done
echo "metric-run done $(date -u +%FT%TZ)" | tee -a $LOG
