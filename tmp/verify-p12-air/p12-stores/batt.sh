#!/bin/bash
# P12-STORES Air batteries, chunked for w8-slot safety. Usage: batt.sh <jobsfile>
ORACLE=/tmp/p12stores/oracle_probe
EV=/tmp/p12stores/ev
mkdir -p "$EV"
runone() {
  side=$1; tag=$2; off=$3; cnt=$4
  out=$EV/batt-$side-$tag
  pdir=/tmp/p12stores/port
  port=./port_cli
  if [ "$side" = "new" ]; then
    pdir=/tmp/p12stores/port-new
    port=/tmp/p12stores/w9wrap.sh
    export W9LOG=$out.w9.log
    : > "$W9LOG"
  fi
  (cd $pdir && python3 tests/battery/battery.py --oracle $ORACLE --port $port --out $out --seeds $cnt --seed-offset $off --selectors e00,e01,e05,e09 --tier full > $out.stdout.log 2>&1)
  rc=$?
  sum=$(python3 -c "import json;s=json.load(open('$out/summary.json'));print('cells=%d fail=%d %s %ss'%(s['cells'],s['fail_cells'],s['buckets'],s['seconds']))" 2>/dev/null || echo NOSUMMARY)
  echo "DONE $side-$tag rc=$rc $sum"
}
export -f runone
export ORACLE EV
xargs -P 8 -n 4 bash -c 'runone "$@"' _ < "$1"
echo "CHUNK-DONE $1"
