#!/bin/bash
# run_matrix.sh — P22-PMU sequential xctrace matrix (no parallel: cache-contention).
# Usage: ./run_matrix.sh   (run from worktree root)
# Cells: {bottlenecks,l1d,branch,call} x {port,orc} + {bottlenecks,l1d} x nolazy; r=1..3 interleaved.
set -u
WT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p22-pmu
cd "$WT" || exit 1
P=tmp/p22pmu
mkdir -p $P/exp $P/tsv $P/opts
CORPUS=port/bench/corpus/text-256k.bin
LOG=$P/runs.log

python3 - "$P/opts" <<'EOF'
import json,sys
base=json.load(open('/tmp/pmu-opts-base.json'))
modes={'bottlenecks':('bottleneck','bottlenecks','CPU Bottlenecks'),
 'l1d':('metrics','l1d_metrics','L1D Cache Metrics'),
 'branch':('characteristics','branch_simd_vector_instructions','Branch and Advanced SIMD Vector Instructions'),
 'call':('characteristics','call_branch_instructions','Call and Branch Instructions')}
for m,(a,c,disp) in modes.items():
    o=json.loads(json.dumps(base))
    o['CPU Counters']['selectedCountingMode']={'analysisMode':a,'countingMode':c}
    o['CPU Counters']['selectedCountingModeDisplayName']=disp
    json.dump(o,open('%s/%s.json'%(sys.argv[1],m),'w'))
    print('opts',m)
EOF

run_one() { # mode side bin reps r
  local mode=$1 side=$2 bin=$3 reps=$4 r=$5
  local tag="${mode}-${side}-r${r}"
  echo "=== $tag $(date -u +%FT%TZ) load=$(uptime | sed 's/.*averages: //')" | tee -a $LOG
  rm -f /tmp/pmu-$tag.trace
  taskpolicy -t 0 -l 0 xctrace record --template 'CPU Counters' \
    --recording-options $P/opts/$mode.json \
    --output /tmp/pmu-$tag.trace --time-limit 120s \
    --target-stdout $P/tsv/$tag.tsv \
    --launch -- ./$bin -n $reps -l 9 $CORPUS >>$LOG 2>&1
  echo "record-rc=$? $tag" | tee -a $LOG
  xctrace export /tmp/pmu-$tag.trace \
    --xpath '/trace-toc/run/data/table[@schema="MetricTable"]' \
    --output $P/exp/$tag.xml >>$LOG 2>&1
  echo "export-rc=$? $tag size=$(stat -f%z $P/exp/$tag.xml 2>/dev/null)" | tee -a $LOG
  python3 $P/agg_one.py $P/exp/$tag.xml $tag $mode $side $reps >> $P/cells.csv
  rm -f /tmp/pmu-$tag.trace
  tail -1 $P/tsv/$tag.tsv 2>/dev/null | tee -a $LOG
}

echo "metric-run start $(date -u +%FT%TZ)" | tee -a $LOG
echo "tag,mode,side,reps,metric,display,nbuckets,sum" > $P/cells.csv
for r in 1 2 3; do
  run_one bottlenecks port tmp/p22pmu/port_loop 200 $r
  run_one bottlenecks orc  tmp/p22pmu/orc_loop 1200 $r
  run_one bottlenecks nolazy tmp/p22pmu/port_loop_nolazy 200 $r
  run_one l1d port tmp/p22pmu/port_loop 200 $r
  run_one l1d orc  tmp/p22pmu/orc_loop 1200 $r
  run_one l1d nolazy tmp/p22pmu/port_loop_nolazy 200 $r
  run_one branch port tmp/p22pmu/port_loop 200 $r
  run_one branch orc  tmp/p22pmu/orc_loop 1200 $r
  run_one call port tmp/p22pmu/port_loop 200 $r
  run_one call orc  tmp/p22pmu/orc_loop 1200 $r
done
echo "metric-run done $(date -u +%FT%TZ)" | tee -a $LOG
