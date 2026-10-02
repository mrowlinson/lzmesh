#!/bin/bash
# r4pmu_matrix.sh — decres-2b PMU matrix. 4 modes x 2 cells x r3.
P=/tmp/r4pmu
CORP=/Users/mrowlinson/Projects/LZMESH-cleanroom/port/bench/corpus
LOG=$P/runs.log
echo "metric-run start $(date -u +%FT%TZ)" | tee -a $LOG
echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells.csv
run_one() { # mode cell blob raw level reps r
  local mode=$1 cell=$2 blob=$3 raw=$4 level=$5 reps=$6 r=$7
  local tag="${mode}-${cell}-r${r}"
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf /tmp/pmu-$tag.trace
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $P/opts/$mode.json \
    --output /tmp/pmu-$tag.trace \
    --target-stdout $P/tsv/$tag.tsv \
    --env DEC_LOOP_QUIET=1 \
    --launch -- /tmp/dec_loop -n $reps -l $level $blob $raw >>$LOG 2>&1
  echo "record-rc=$? $tag" | tee -a $LOG
  xctrace export /tmp/pmu-$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export-rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  python3 $P/agg_dec.py $P/exp/$tag.xml $tag $mode $cell $reps >> $P/cells.csv 2>>$LOG
  rm -rf /tmp/pmu-$tag.trace
  cat $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}
for r in 1 2 3; do
  run_one bottlenecks text9 /tmp/b.text-256k.E09 $CORP/text-256k.bin 9 3000 $r
  run_one bottlenecks mix5 /tmp/b.mixed-128k.E05 $CORP/mixed-128k.bin 5 15000 $r
  run_one l1d text9 /tmp/b.text-256k.E09 $CORP/text-256k.bin 9 3000 $r
  run_one l1d mix5 /tmp/b.mixed-128k.E05 $CORP/mixed-128k.bin 5 15000 $r
  run_one branch text9 /tmp/b.text-256k.E09 $CORP/text-256k.bin 9 3000 $r
  run_one branch mix5 /tmp/b.mixed-128k.E05 $CORP/mixed-128k.bin 5 15000 $r
  run_one call text9 /tmp/b.text-256k.E09 $CORP/text-256k.bin 9 3000 $r
  run_one call mix5 /tmp/b.mixed-128k.E05 $CORP/mixed-128k.bin 5 15000 $r
done
echo "metric-run done $(date -u +%FT%TZ)" | tee -a $LOG
