#!/bin/sh
# swapped order: opt FIRST, base second (ordering-bias control).
set -e
NEWBIN="$1"; BASEBIN="$2"; OUT="$3"; shift 3
mkdir -p "$OUT/bbase" "$OUT/bnew"
i=1
while [ $i -le 5 ]; do
  LZMESH_MF_FAST=1 "$NEWBIN" -n 7 "$@" > "$OUT/bnew/run$i.tsv" 2>"$OUT/bnew/run$i.log"
  "$BASEBIN" -n 7 "$@" > "$OUT/bbase/run$i.tsv" 2>"$OUT/bbase/run$i.log"
  echo "run $i done load=$(uptime | sed 's/.*averages: //')"
  i=$((i+1))
done
