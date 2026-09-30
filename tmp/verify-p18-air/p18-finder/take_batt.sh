#!/bin/bash
# p18-finder B-TAKESHADOW over FULL+hold+fresh. Usage: bash take_batt.sh <jobsfile>.
# Jobs lines: <label> <tag> <off> <cnt> (label free, e.g. take).
ORACLE=/tmp/p18finder/oracle_probe
EV=${EV:-/tmp/p18finder/ev-take}
PDIR=/tmp/p18finder/port-take
mkdir -p "$EV"
runone() {
  side=$1; tag=$2; off=$3; cnt=$4
  out=$EV/batt-$side-$tag
  export SHLOG=$out.takeshadow.log
  rm -f "$SHLOG"
  (cd $PDIR && python3 tests/battery/battery.py --oracle $ORACLE --port ./takes_wrap.sh --out $out --seeds $cnt --seed-offset $off --selectors e00,e01,e05,e09 --tier full > $out.stdout.log 2>&1)
  rc=$?
  sum=$(python3 -c "import json;s=json.load(open('$out/summary.json'));print('cells=%d fail=%d %s %ss'%(s['cells'],s['fail_cells'],s['buckets'],s['seconds']))" 2>/dev/null || echo NOSUMMARY)
  div=$(grep -h -o 'div=[0-9]*' $SHLOG 2>/dev/null | awk -F= '{s+=$2} END {print s+0}')
  nsh=$(grep -c P18TAKE $SHLOG 2>/dev/null || echo 0)
  nts=$(grep -c TSROW $SHLOG 2>/dev/null || echo 0)
  echo "DONE $side-$tag rc=$rc $sum takeshadow_runs=$nsh div_total=$div tsrows=$nts"
}
export -f runone
export ORACLE EV PDIR
xargs -P 8 -n 4 bash -c 'runone "$@"' _ < "$1"
echo "CHUNK-DONE $1"
