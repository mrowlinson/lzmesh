#!/bin/bash
# run_pmu.sh — R2-decode xctrace counter matrix (sequential; retired-event
# focus, load-immune). Usage: ./run_pmu.sh <worktree-root>  (from anywhere)
set -u
WT="$1"
cd "$WT" || exit 1
P=tmp/r2decode/pmu
mkdir -p $P/exp $P/tsv
CORPUS=port/bench/corpus/text-256k.bin
ENC=tmp/r2decode/pmu/text-256k-l9.bin
LOG=$P/runs.log
REPS=300
if [ ! -f "$ENC" ]; then
  ./tmp/r2decode/base/port_cli-base enc e09 < $CORPUS > $ENC 2>/dev/null || exit 1
fi

run_one() { # mode side bin r
  local mode=$1 side=$2 bin=$3 r=$4
  local tag="${mode}-${side}-r${r}"
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf /tmp/r2pmu-$tag.trace
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options tmp/p22pmu/opts/$mode.json \
    --output /tmp/r2pmu-$tag.trace --time-limit 180s \
    --target-stdout $P/tsv/$tag.tsv \
    --launch -- ./$bin -n $REPS -l 9 $CORPUS $ENC >>$LOG 2>&1
  echo "record-rc=$? $tag" | tee -a $LOG
  xctrace export /tmp/r2pmu-$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export-rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  python3 tmp/r2decode/agg_dec.py $P/exp/$tag.xml $tag $mode $side $REPS >> $P/cells.csv
  rm -rf /tmp/r2pmu-$tag.trace
  tail -1 $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}

echo "metric-run start $(date -u +%FT%TZ)" | tee -a $LOG
echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells.csv
for r in 1 2 3; do
  run_one branch base tmp/r2decode/r2dec_base $r
  run_one branch v1   tmp/r2decode/r2dec_v1 $r
  run_one l1d    base tmp/r2decode/r2dec_base $r
  run_one l1d    v1   tmp/r2decode/r2dec_v1 $r
done
echo "metric-run done $(date -u +%FT%TZ)" | tee -a $LOG
