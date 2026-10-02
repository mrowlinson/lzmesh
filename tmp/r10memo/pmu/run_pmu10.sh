#!/bin/bash
# run_pmu10.sh — r10-memo PMU triangulation (P22/xctrace recipe, R4-adapted).
# {branch,call,bottlenecks} x {text9,text5,text1} x r2, decode-only looper.
# P scratch on NVME (root vol full); small TSV/CSV copied to lane at end.
P=${P:-/Volumes/NVME/r10pmu}
CORP=${CORP:-/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r10-memo/port/bench/corpus}
LOOP=${LOOP:-$P/dec_loop10}
REPS=${REPS:-1500}
LOG=$P/runs10.log
export TMPDIR=/Volumes/NVME/tmp
echo "metric-run10 start $(date -u +%FT%TZ)" | tee -a $LOG
echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells10.csv
run_one() { # mode cell blob raw level reps r
  local mode=$1 cell=$2 blob=$3 raw=$4 level=$5 reps=$6 r=$7
  local tag="${mode}-${cell}-r${r}"
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf $P/pmu-$tag.trace
  ( sleep 300; echo "WATCHDOG-FIRE $tag record" | tee -a $LOG;
    pkill -9 -f "pmu-$tag.trace" 2>/dev/null ) &
  local wd=$!
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $P/opts/$mode.json \
    --output $P/pmu-$tag.trace \
    --target-stdout $P/tsv/$tag.tsv \
    --env DEC_LOOP_QUIET=1 \
    --launch -- $LOOP -n $reps -l $level $blob $raw >>$LOG 2>&1
  echo "record-rc=$? $tag" | tee -a $LOG
  kill -9 $wd 2>/dev/null
  if [ ! -d $P/pmu-$tag.trace ]; then
    echo "VOID $tag (no trace)" | tee -a $LOG
    return 0
  fi
  ( sleep 300; echo "WATCHDOG-FIRE $tag export" | tee -a $LOG;
    pkill -9 -f "pmu-$tag.trace" 2>/dev/null ) &
  wd=$!
  xctrace export $P/pmu-$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export-rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  kill -9 $wd 2>/dev/null
  python3 $P/agg_dec.py $P/exp/$tag.xml $tag $mode $cell $reps >> $P/cells10.csv 2>>$LOG
  rm -rf $P/pmu-$tag.trace
  tail -2 $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}
for r in 1 2; do
  run_one branch text9 $P/b.text9 $CORP/text-256k.bin 9 $REPS $r
  run_one branch text5 $P/b.text5 $CORP/text-256k.bin 5 $REPS $r
  run_one branch text1 $P/b.text1 $CORP/text-256k.bin 1 $REPS $r
  run_one call text9 $P/b.text9 $CORP/text-256k.bin 9 $REPS $r
  run_one call text5 $P/b.text5 $CORP/text-256k.bin 5 $REPS $r
  run_one call text1 $P/b.text1 $CORP/text-256k.bin 1 $REPS $r
  run_one bottlenecks text9 $P/b.text9 $CORP/text-256k.bin 9 $REPS $r
  run_one bottlenecks text5 $P/b.text5 $CORP/text-256k.bin 5 $REPS $r
  run_one bottlenecks text1 $P/b.text1 $CORP/text-256k.bin 1 $REPS $r
done
echo "metric-run10 done $(date -u +%FT%TZ)" | tee -a $LOG
