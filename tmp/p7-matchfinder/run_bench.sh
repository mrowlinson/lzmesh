#!/bin/sh
# p7-matchfinder bench: interleaved base/opt, 5 runs x -n 7 = n35/cell.
# opt runs with LZMESH_MF_FAST=1 (prototype gate, default OFF).
# usage: run_bench.sh <newbenchbin> <basebenchbin> <outdir> [corpus...]
set -e
NEWBIN="$1"; BASEBIN="$2"; OUT="$3"; shift 3
mkdir -p "$OUT/bbase" "$OUT/bnew"
i=1
while [ $i -le 5 ]; do
  "$BASEBIN" -n 7 "$@" > "$OUT/bbase/run$i.tsv" 2>"$OUT/bbase/run$i.log"
  LZMESH_MF_FAST=1 "$NEWBIN" -n 7 "$@" > "$OUT/bnew/run$i.tsv" 2>"$OUT/bnew/run$i.log"
  echo "run $i done: $(wc -l < "$OUT/bbase/run$i.tsv")/$(wc -l < "$OUT/bnew/run$i.tsv") rows load=$(uptime | sed 's/.*averages: //')"
  i=$((i+1))
done
