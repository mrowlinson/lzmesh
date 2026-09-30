#!/bin/bash
# P14-S3HUFF Air batteries: FULL (seeds 0-76, 8 shards) + holdout (1000-1003) + fresh (2000-2003) x base/new.
ORACLE=/tmp/p14-s3huff/oracle_probe
EV=/tmp/p14-s3huff/ev
mkdir -p "$EV"
JOBS=/tmp/p14-s3huff/jobs.txt
: > "$JOBS"
for side in base new; do
  i=0
  for off in 0 10 20 30 40 50 60 70; do
    cnt=10; [ "$off" -eq 70 ] && cnt=7
    echo "$side full-s$i $off $cnt" >> "$JOBS"
    i=$((i+1))
  done
  echo "$side hold-s0 1000 4" >> "$JOBS"
  echo "$side fresh-s0 2000 4" >> "$JOBS"
done
echo "jobs: $(wc -l < $JOBS)"
runone() {
  side=$1; tag=$2; off=$3; cnt=$4
  out=$EV/batt-$side-$tag
  pdir=/tmp/p14-s3huff/port
  [ "$side" = "new" ] && pdir=/tmp/p14-s3huff/new/port
  (cd $pdir && python3 tests/battery/battery.py --oracle $ORACLE --port ./port_cli --out $out --seeds $cnt --seed-offset $off --selectors e00,e01,e05,e09 --tier full > $out.stdout.log 2>&1)
  rc=$?
  sum=$(python3 -c "import json;s=json.load(open('$out/summary.json'));print('cells=%d fail=%d %s %ss'%(s['cells'],s['fail_cells'],s['buckets'],s['seconds']))" 2>/dev/null || echo NOSUMMARY)
  echo "DONE $side-$tag rc=$rc $sum"
}
export -f runone
export ORACLE EV
xargs -P 8 -n 4 bash -c 'runone "$@"' _ < "$JOBS"
echo "BATT-AIR-DONE"
