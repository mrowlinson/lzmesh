#!/bin/bash
# run_pmu13.sh — R13-L0RES pricing PMU: full cell + region micros (branch mode).
W=${W:-/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r13-l0res}
P=${P:-/Volumes/NVME/r13pmu}
M=/Users/mrowlinson/Projects/LZMESH-cleanroom
CORP=$W/port/bench/corpus
OPT=$M/tmp/r12memo/pmu/opts/branch.json
LOG=$P/runs13.log
CSV=$W/tmp/r13l0res/cells13.csv
[ -f $CSV ] || echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $CSV
run_one() {
  local tag=$1 side=$2 reps=$3 want=$4; shift 4
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf $P/pmu-$tag.trace
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $OPT \
    --output $P/pmu-$tag.trace \
    --target-stdout $P/tsv/$tag.tsv \
    --env ENC_LOOP_QUIET=1 \
    --launch -- "$@" >>$LOG 2>&1
  echo "record_rc=$? $tag" | tee -a $LOG
  [ -d $P/pmu-$tag.trace ] || { echo "VOID $tag (no trace)" | tee -a $LOG; return 0; }
  xctrace export $P/pmu-$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export_rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  [ -f $P/exp/$tag.xml ] && python3 $W/tmp/r13l0res/agg13.py $P/exp/$tag.xml $tag branch $side $reps $want >> $CSV 2>>$LOG
  rm -rf $P/pmu-$tag.trace
}
DUMP=/tmp/r13dump-m.bin
run_one full-mL0 fullm 4000 loop-base $P/loop-base -n 4000 -l 0 $CORP/mixed-128k.bin
run_one micro-huff huff 22000 bench_regions $P/bench_regions $DUMP huff 22000
run_one micro-rank rank 50000 bench_regions $P/bench_regions $DUMP rank 50000
run_one micro-bitc bitc 25000 bench_regions $P/bench_regions $DUMP bitc 25000
run_one micro-hist hist 12000 bench_regions $P/bench_regions $DUMP hist 12000
run_one full-mL0-r2 fullm2 4000 loop-base $P/loop-base -n 4000 -l 0 $CORP/mixed-128k.bin
echo PMU13-DONE
