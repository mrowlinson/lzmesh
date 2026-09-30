#!/bin/bash
# p17-close rig C2 run: bed==base IDENT + P0-stability agree, 9 cells.
cd /tmp/p17close || exit 1
OUT=${1:-bedC2.txt}
rm -f "$OUT"
ident=0; total=0
for corp in text-256k mixed-128k zeros-64k; do
  for lv in e01 e05 e09; do
    f="port/bench/corpus/$corp.bin"
    ./port/port_cli enc $lv < "$f" > /tmp/p17close/base.out 2>/dev/null
    P17C2_FILE=/tmp/p17close/P17C2.tmp ./port-bed2/port_cli enc $lv < "$f" > /tmp/p17close/bed.out 2>/dev/null
    total=$((total+1))
    if cmp -s /tmp/p17close/base.out /tmp/p17close/bed.out; then
      ident=$((ident+1)); st=IDENT
    else
      st=DIFF
    fi
    echo "$corp $lv $st $(cat /tmp/p17close/P17C2.tmp 2>/dev/null)" >> "$OUT"
    rm -f /tmp/p17close/P17C2.tmp
  done
done
echo "IDENT $ident/$total -> $OUT"
