#!/bin/bash
# run_pmu13.sh — r13-memo N5 (mixed-slope miss) PMU differential.
# JOB: price H4 mixed +5.2/+5.8 vs slope-0 branch model: calls? fetch? L1D?
# matrix: call r1-2 mL1 x {base,h123,h4} (6) + branch r1 mL1/mL5 x {h123,h4} (4)
#         + l1d r1 mL1 x {h123,h4} (2) + bottlenecks r1 mL1 x {h123,h4} (2) = 14.
# bins: NVME scratch (excluded-regen). CSV copied to lane at end.
P=${P:-/Volumes/NVME/r13pmu}
W=${W:-/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r13-memo}
CORP=${CORP:-$W/port/bench/corpus}
LOG=$P/runs13.log
mkdir -p $P/exp $P/tsv
[ -f $P/cells13.csv ] || echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells13.csv
echo "metric-run13 start $(date -u +%FT%TZ)" | tee -a $LOG
run_one() { # mode cell raw level reps r loop
  local mode=$1 cell=$2 raw=$3 level=$4 reps=$5 r=$6 loop=$7
  local tag="${mode}-${cell}${loop}-r${r}"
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
    python3 $W/tmp/r13memo/n5/agg_enc.py $P/exp/$tag.xml $tag $mode ${cell}${loop} $reps >> $P/cells13.csv 2>>$LOG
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
run_one branch mL1 $M 1 3000 1 h123
run_one branch mL1 $M 1 3000 1 h4
run_one branch mL5 $M 5 3000 1 h123
run_one branch mL5 $M 5 3000 1 h4
run_one l1d mL1 $M 1 3000 1 h123
run_one l1d mL1 $M 1 3000 1 h4
run_one bottlenecks mL1 $M 1 3000 1 h123
run_one bottlenecks mL1 $M 1 3000 1 h4
echo "metric-run13 done $(date -u +%FT%TZ)" | tee -a $LOG
