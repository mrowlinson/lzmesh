#!/bin/bash
# P13-PACK1 rank-only batteries: FULL (8 shards) + holdout + fresh, new side only.
# Base ev/ reused from full-batch run (same base 0199f229, same oracle gate).
ORACLE=/tmp/p13-pack1/oracle_probe
EV=/tmp/p13-pack1/ev
runone() {
  side=$1; tag=$2; off=$3; cnt=$4
  out=$EV/batt-$side-$tag
  pdir=/tmp/p13-pack1/rankonly/port
  (cd $pdir && python3 tests/battery/battery.py --oracle $ORACLE --port ./port_cli --out $out --seeds $cnt --seed-offset $off --selectors e00,e01,e05,e09 --tier full > $out.stdout.log 2>&1)
  rc=$?
  sum=$(python3 -c "import json;s=json.load(open('$out/summary.json'));print('cells=%d fail=%d %s %ss'%(s['cells'],s['fail_cells'],s['buckets'],s['seconds']))" 2>/dev/null || echo NOSUMMARY)
  echo "DONE $side-$tag rc=$rc $sum"
}
export -f runone
export ORACLE EV
JOBS=/tmp/p13-pack1/jobs-rank.txt
: > "$JOBS"
i=0
for off in 0 10 20 30 40 50 60 70; do
  cnt=10; [ "$off" -eq 70 ] && cnt=7
  echo "new full-s$i $off $cnt" >> "$JOBS"
  i=$((i+1))
done
echo "new hold-s0 1000 4" >> "$JOBS"
echo "new fresh-s0 2000 4" >> "$JOBS"
echo "jobs: $(wc -l < $JOBS)"
xargs -P 8 -n 4 bash -c 'runone "$@"' _ < "$JOBS"
echo "BATT-RANK-DONE"
