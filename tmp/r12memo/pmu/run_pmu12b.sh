#!/bin/bash
# run_pmu12b.sh — r12-memo PMU round B: l1d r3 + branch r2 (median-of-N, P22).
P=${P:-/Volumes/NVME/r12pmu}
W=${W:-/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r12-memo}
CORP=${CORP:-$W/port/bench/corpus}
LOG=$P/runs12.log
echo "metric-run12b start $(date -u +%FT%TZ)" | tee -a $LOG
run_one() {
  local mode=$1 cell=$2 raw=$3 level=$4 reps=$5 r=$6 loop=$7
  local tag="${mode}-${cell}${loop}-r${r}"
  local bin=$P/enc_loop12$loop
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf $P/pmu-$tag.trace
  ( sleep 240; echo "WATCHDOG-FIRE $tag record" | tee -a $LOG;
    pkill -9 -f "pmu-$tag.trace" 2>/dev/null ) &
  local wd=$!
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $W/tmp/r12memo/pmu/opts/$mode.json \
    --output $P/pmu-$tag.trace \
    --target-stdout $P/tsv/$tag.tsv \
    --env ENC_LOOP_QUIET=1 \
    --launch -- $bin -n $reps -l $level $raw >>$LOG 2>&1
  echo "record-rc=$? $tag" | tee -a $LOG
  kill -9 $wd 2>/dev/null
  if [ ! -d $P/pmu-$tag.trace ]; then
    echo "VOID $tag (no trace)" | tee -a $LOG
    return 0
  fi
  ( sleep 240; echo "WATCHDOG-FIRE $tag export" | tee -a $LOG;
    pkill -9 -f "pmu-$tag.trace" 2>/dev/null ) &
  wd=$!
  xctrace export $P/pmu-$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export-rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  kill -9 $wd 2>/dev/null
  if [ -f $P/exp/$tag.xml ]; then
    python3 $W/tmp/r12memo/pmu/agg_enc.py $P/exp/$tag.xml $tag $mode ${cell}${loop} $reps >> $P/cells12.csv 2>>$LOG
  fi
  rm -rf $P/pmu-$tag.trace
  tail -1 $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}
M=$CORP/mixed-128k.bin
T=$CORP/text-256k.bin
run_one l1d mL1 $M 1 3000 3 base
run_one l1d mL1 $M 1 3000 3 h123
run_one l1d tL1 $T 1 1500 3 base
run_one l1d tL1 $T 1 1500 3 h123
run_one branch mL1 $M 1 3000 2 base
run_one branch mL1 $M 1 3000 2 h123
run_one branch tL1 $T 1 1500 2 base
run_one branch tL1 $T 1 1500 2 h123
echo "metric-run12b done $(date -u +%FT%TZ)" | tee -a $LOG
