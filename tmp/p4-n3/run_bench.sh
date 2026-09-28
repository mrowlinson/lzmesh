#!/bin/sh
# p3-merge bench: interleaved base/opt, 5 runs x -n 7 = n35/cell.
# usage: run_bench.sh <newbenchdir> <basebenchdir> <outdir> [corpus...]
set -e
NEWBIN="$1/bench"; BASEBIN="$2/bench"; OUT="$3"; shift 3
mkdir -p "$OUT/bbase" "$OUT/bnew"
i=1
while [ $i -le 5 ]; do
  "$BASEBIN" -n 7 "$@" > "$OUT/bbase/run$i.tsv" 2>"$OUT/bbase/run$i.log"
  "$NEWBIN" -n 7 "$@" > "$OUT/bnew/run$i.tsv" 2>"$OUT/bnew/run$i.log"
  echo "run $i done: $(wc -l < "$OUT/bbase/run$i.tsv")/$(wc -l < "$OUT/bnew/run$i.tsv") rows"
  i=$((i+1))
done
