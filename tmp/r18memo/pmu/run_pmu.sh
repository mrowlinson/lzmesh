#!/bin/bash
# run_pmu.sh — r18-memo sequential xctrace matrix (NVME-only, lzpack hygiene).
# usage: run_pmu.sh <listfile>   (lines: tag mode bin reps level corpus)
set -u
R=/Volumes/NVME/lzmesh-cleanroom/waves/r18-memo
PMU=$R/pmu
LZ=/Volumes/NVME/lzmesh-cleanroom/waves/r18-memo/bin/lzpack
mkdir -p $PMU/raw $PMU/exp $PMU/tsv $PMU/tlz $R/opts
LOG=$PMU/runs.log
[ -f $PMU/cells.csv ] || echo "tag,mode,bin,reps,metric,display,nbuckets,sum" > $PMU/cells.csv
export ENC_LOOP_QUIET=1
run_one() { # tag mode bin reps level corpus
  local tag=$1 mode=$2 bin=$3 reps=$4 level=$5 corpus=$6
  local binname=$(basename $bin)
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -rf $PMU/raw/$tag.trace
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $R/opts/$mode.json \
    --output $PMU/raw/$tag.trace --time-limit 120s \
    --target-stdout $PMU/tsv/$tag.tsv \
    --launch -- $bin -n $reps -l $level $corpus >>$LOG 2>&1
  rrc=$?
  echo "record_rc=$rrc $tag" | tee -a $LOG
  if [ $rrc -ne 0 ]; then echo "VOID $tag (record failed, raw deleted)" | tee -a $LOG; rm -rf $PMU/raw/$tag.trace; tail -1 $PMU/tsv/$tag.tsv 2>/dev/null | tee -a $LOG; return; fi
  xctrace export $PMU/raw/$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $PMU/exp/$tag.xml >>$LOG 2>&1
  erc=$?
  echo "export_rc=$erc $tag xml_bytes=$(stat -f%z $PMU/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  if [ $erc -ne 0 ]; then echo "VOID $tag (export failed, raw deleted)" | tee -a $LOG; rm -rf $PMU/raw/$tag.trace; return; fi
  python3 $R/agg_r18.py $PMU/exp/$tag.xml $tag $mode $binname $reps >> $PMU/cells.csv 2>>$LOG
  $LZ c $PMU/raw/$tag.trace $PMU/tlz/$tag.tlz >>$LOG 2>&1
  tlz_bytes=$(stat -f%z $PMU/tlz/$tag.tlz 2>/dev/null || echo 0)
  echo "pack $tag tlz_bytes=$tlz_bytes" | tee -a $LOG
  if [ "$tlz_bytes" -gt 0 ]; then rm -rf $PMU/raw/$tag.trace; else echo "PACK-FAIL $tag (raw kept)" | tee -a $LOG; fi
  tail -1 $PMU/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}
while read -r tag mode bin reps level corpus; do
  case "$tag" in ""|\#*) continue;; esac
  run_one "$tag" "$mode" "$bin" "$reps" "$level" "$corpus"
done < "$1"
echo "chunk done $(date -u +%FT%TZ)" | tee -a $LOG
