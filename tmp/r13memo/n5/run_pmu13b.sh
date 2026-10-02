#!/bin/bash
# run_pmu13b.sh — r13-memo N5 RE-RUN (quiet mutex window; first matrix
# corrupted by concurrent xctrace: r1/r2 identical-input call counts +3.8%).
# 10 runs: call r1-2 mL1 x {base,h123,h4} (6) + branch r1-2 mL1h4 (2, first
# was 5x-partial) + l1d r2 mL1 x {h123,h4} (2, agreement pair). Own CSV.
P=${P:-/Volumes/NVME/r13pmu}
W=${W:-/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r13-memo}
CORP=${CORP:-$W/port/bench/corpus}
LOG=$P/runs13b.log
mkdir -p $P/exp $P/tsv
[ -f $P/cells13b.csv ] || echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells13b.csv
echo "metric-run13b start $(date -u +%FT%TZ)" | tee -a $LOG
run_one() {
  local mode=$1 cell=$2 raw=$3 level=$4 reps=$5 r=$6 loop=$7
  local tag="${mode}-${cell}${loop}-r${r}b"
  local bin=$P/enc_loop13$loop
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf $P/pmu-$tag.trace
  ( sleep 240; echo "WATCHDOG-FIRE $tag record" | tee -a $LOG;
    pkill -9 -f "pmu-$tag.trace" 2>/dev/null ) &
  local wd=$!
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $W/tmp/r13memo/n5/opts/$mode.json \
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
    python3 $W/tmp/r13memo/n5/agg_enc.py $P/exp/$tag.xml $tag $mode ${cell}${loop} $reps >> $P/cells13b.csv 2>>$LOG
  fi
  rm -rf $P/pmu-$tag.trace
  tail -1 $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}
M=$CORP/mixed-128k.bin
for r in 1 2; do
  run_one call mL1 $M 1 3000 $r base
  run_one call mL1 $M 1 3000 $r h123
  run_one call mL1 $M 1 3000 $r h4
done
run_one branch mL1 $M 1 3000 1 h4
run_one branch mL1 $M 1 3000 2 h4
run_one l1d mL1 $M 1 3000 2 h123
run_one l1d mL1 $M 1 3000 2 h4
echo "metric-run13b done $(date -u +%FT%TZ)" | tee -a $LOG
