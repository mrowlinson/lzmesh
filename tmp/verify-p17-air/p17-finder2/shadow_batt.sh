#!/bin/bash
# P17-finder2 B-FLOODSHADOW over FULL+hold+fresh. Usage: bash shadow_batt.sh <jobsfile>.
# Jobs lines: <label> <tag> <off> <cnt> (label free, e.g. shadow).
ORACLE=/tmp/p17finder/oracle_probe
EV=${EV:-/tmp/p17finder/ev-shadow}
PDIR=/tmp/p17finder/port-shadow
mkdir -p "$EV"
runone() {
  side=$1; tag=$2; off=$3; cnt=$4
  out=$EV/batt-$side-$tag
  export SHLOG=$out.shadow.log
  rm -f "$SHLOG"
  (cd $PDIR && python3 tests/battery/battery.py --oracle $ORACLE --port ./shadow_wrap.sh --out $out --seeds $cnt --seed-offset $off --selectors e00,e01,e05,e09 --tier full > $out.stdout.log 2>&1)
  rc=$?
  sum=$(python3 -c "import json;s=json.load(open('$out/summary.json'));print('cells=%d fail=%d %s %ss'%(s['cells'],s['fail_cells'],s['buckets'],s['seconds']))" 2>/dev/null || echo NOSUMMARY)
  div=$(grep -h -o 'div=[0-9]*' $SHLOG 2>/dev/null | awk -F= '{s+=$2} END {print s+0}')
  nsh=$(grep -c P17SHADOW $SHLOG 2>/dev/null || echo 0)
  echo "DONE $side-$tag rc=$rc $sum shadow_runs=$nsh div_total=$div"
}
export -f runone
export ORACLE EV PDIR
xargs -P 8 -n 4 bash -c 'runone "$@"' _ < "$1"
echo "CHUNK-DONE $1"
