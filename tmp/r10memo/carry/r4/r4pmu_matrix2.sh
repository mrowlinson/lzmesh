#!/bin/bash
# r4pmu_matrix2.sh — lighter decres-2b PMU: {branch,call,bottlenecks} x
# {text9,mix5} x r2, short reps, per-phase watchdog (VOID on wedging).
P=/tmp/r4pmu
CORP=/Users/mrowlinson/Projects/LZMESH-cleanroom/port/bench/corpus
LOG=$P/runs2.log
echo "metric-run2 start $(date -u +%FT%TZ)" | tee -a $LOG
echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells2.csv
run_one() { # mode cell blob raw level reps r
  local mode=$1 cell=$2 blob=$3 raw=$4 level=$5 reps=$6 r=$7
  local tag="${mode}-${cell}-r${r}"
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf /tmp/pmu-$tag.trace
  ( sleep 300; echo "WATCHDOG-FIRE $tag record" | tee -a $LOG;
    pkill -9 -f "pmu-$tag.trace" 2>/dev/null ) &
  local wd=$!
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $P/opts/$mode.json \
    --output /tmp/pmu-$tag.trace \
    --target-stdout $P/tsv/$tag.tsv \
    --env DEC_LOOP_QUIET=1 \
    --launch -- /tmp/dec_loop -n $reps -l $level $blob $raw >>$LOG 2>&1
  echo "record-rc=$? $tag" | tee -a $LOG
  kill -9 $wd 2>/dev/null
  if [ ! -d /tmp/pmu-$tag.trace ]; then
    echo "VOID $tag (no trace)" | tee -a $LOG
    return 0
  fi
  ( sleep 300; echo "WATCHDOG-FIRE $tag export" | tee -a $LOG;
    pkill -9 -f "pmu-$tag.trace" 2>/dev/null ) &
  wd=$!
  xctrace export /tmp/pmu-$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export-rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  kill -9 $wd 2>/dev/null
  python3 $P/agg_dec.py $P/exp/$tag.xml $tag $mode $cell $reps >> $P/cells2.csv 2>>$LOG
  rm -rf /tmp/pmu-$tag.trace
  cat $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}
for r in 1 2; do
  run_one branch text9 /tmp/b.text-256k.E09 $CORP/text-256k.bin 9 1500 $r
  run_one branch mix5 /tmp/b.mixed-128k.E05 $CORP/mixed-128k.bin 5 8000 $r
  run_one call text9 /tmp/b.text-256k.E09 $CORP/text-256k.bin 9 1500 $r
  run_one call mix5 /tmp/b.mixed-128k.E05 $CORP/mixed-128k.bin 5 8000 $r
  run_one bottlenecks text9 /tmp/b.text-256k.E09 $CORP/text-256k.bin 9 1500 $r
  run_one bottlenecks mix5 /tmp/b.mixed-128k.E05 $CORP/mixed-128k.bin 5 8000 $r
done
echo "metric-run2 done $(date -u +%FT%TZ)" | tee -a $LOG
