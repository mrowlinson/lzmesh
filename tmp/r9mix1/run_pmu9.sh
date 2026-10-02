#!/bin/bash
# run_pmu9.sh -- minimal xctrace PMU cell (r9-mix1 pricing). Reuses p22pmu opts+agg.
# Usage: run_pmu9.sh <tag> <mode:branch|l1d> <bin> <reps> <level> <corpus>
set -u
WT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r9-mix1
cd "$WT" || exit 1
TAG=$1 MODE=$2 BIN=$3 REPS=$4 LEVEL=$5 CORPUS=$6
P=tmp/p22pmu
OUT=tmp/r9mix1/pmu
mkdir -p $OUT/exp $OUT/tsv
LOG=$OUT/runs.log
echo "=== $TAG $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
rm -rf /tmp/pmu-$TAG.trace
taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
  --recording-options $P/opts/$MODE.json \
  --output /tmp/pmu-$TAG.trace --time-limit 180s \
  --target-stdout $OUT/tsv/$TAG.tsv \
  --launch -- $BIN -n $REPS -l $LEVEL $CORPUS >>$LOG 2>&1
echo "record_rc=$? $TAG" | tee -a $LOG
xctrace export /tmp/pmu-$TAG.trace \
  --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
  --output $OUT/exp/$TAG.xml >>$LOG 2>&1
echo "export_rc=$? $TAG size=$(stat -f%z $OUT/exp/$TAG.xml 2>/dev/null)" | tee -a $LOG
python3 $P/agg_one.py $OUT/exp/$TAG.xml $TAG $MODE port $REPS >> $OUT/cells.csv 2>>$LOG
echo "agg_rc=$? $TAG" | tee -a $LOG
rm -rf /tmp/pmu-$TAG.trace
tail -1 $OUT/tsv/$TAG.tsv 2>/dev/null | tee -a $LOG
