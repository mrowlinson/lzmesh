#!/bin/bash
# P13-SPANFUSE Air batteries. Usage: batt.sh <jobsfile>; see jobs-*.txt.
# Env: EV (default /tmp/p14struct/ev), PNEW (default /tmp/p14struct/port-new).
ORACLE=/tmp/p14struct/oracle_probe
EV=${EV:-/tmp/p14struct/ev}
PNEW=${PNEW:-/tmp/p14struct/port-new}
mkdir -p "$EV"
runone() {
  side=$1; tag=$2; off=$3; cnt=$4
  out=$EV/batt-$side-$tag
  pdir=/tmp/p14struct/port
  [ "$side" = "new" ] && pdir=$PNEW
  (cd $pdir && python3 tests/battery/battery.py --oracle $ORACLE --port ./port_cli --out $out --seeds $cnt --seed-offset $off --selectors e00,e01,e05,e09 --tier full > $out.stdout.log 2>&1)
  rc=$?
  sum=$(python3 -c "import json;s=json.load(open('$out/summary.json'));print('cells=%d fail=%d %s %ss'%(s['cells'],s['fail_cells'],s['buckets'],s['seconds']))" 2>/dev/null || echo NOSUMMARY)
  echo "DONE $side-$tag rc=$rc $sum"
}
export -f runone
export ORACLE EV PNEW
xargs -P 8 -n 4 bash -c 'runone "$@"' _ < "$1"
echo "CHUNK-DONE $1"
