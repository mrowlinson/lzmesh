#!/bin/bash
# run_pmu11.sh — r11-memo post-patch PMU (P22/xctrace recipe, R4/R10-adapted).
# new {branch,call,bottlenecks} x {text9,text5,text1} x r2 (18) +
# base {branch,call} x {text9,text5,text1} x r2 (12) = 30 runs.
# P scratch on NVME; small CSV copied to lane at end.
P=${P:-/Volumes/NVME/r11pmu}
CORP=${CORP:-/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r11-memo/port/bench/corpus}
REPS=${REPS:-1500}
LOG=$P/runs11.log
export TMPDIR=/Volumes/NVME/tmp
mkdir -p $P/exp $P/tsv
echo "metric-run11 start $(date -u +%FT%TZ)" | tee -a $LOG
echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells11.csv
run_one() { # mode cell blob raw level reps r loop
  local mode=$1 cell=$2 blob=$3 raw=$4 level=$5 reps=$6 r=$7 loop=$8
  local tag="${mode}-${cell}${loop}-r${r}"
  local bin=$P/dec_loop11$loop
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
    --launch -- $bin -n $reps -l $level $blob $raw >>$LOG 2>&1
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
  if [ -f $P/exp/$tag.xml ]; then
    python3 $P/agg_dec.py $P/exp/$tag.xml $tag $mode ${cell}${loop} $reps >> $P/cells11.csv 2>>$LOG
  fi
  rm -rf $P/pmu-$tag.trace
  tail -2 $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}
for r in 1 2; do
  for cell in "text9 9" "text5 5" "text1 1"; do
    set -- $cell
    run_one branch $1 $P/b.$1 $CORP/text-256k.bin $2 $REPS $r ""
  done
  for cell in "text9 9" "text5 5" "text1 1"; do
    set -- $cell
    run_one call $1 $P/b.$1 $CORP/text-256k.bin $2 $REPS $r ""
  done
  for cell in "text9 9" "text5 5" "text1 1"; do
    set -- $cell
    run_one bottlenecks $1 $P/b.$1 $CORP/text-256k.bin $2 $REPS $r ""
  done
  for cell in "text9 9" "text5 5" "text1 1"; do
    set -- $cell
    run_one branch $1 $P/b.$1 $CORP/text-256k.bin $2 $REPS $r "base"
  done
  for cell in "text9 9" "text5 5" "text1 1"; do
    set -- $cell
    run_one call $1 $P/b.$1 $CORP/text-256k.bin $2 $REPS $r "base"
  done
done
echo "metric-run11 done $(date -u +%FT%TZ)" | tee -a $LOG
