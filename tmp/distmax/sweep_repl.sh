#!/bin/bash
# Replicates: seeds x D at level 5, plus level-9 discriminator.
set -u
P=./distmax_probe
OUT=results_repl.tsv
: > "$OUT"
echo -e "sel\tD\tL\tseed\tdup_enc\tbase_enc\tgain\tnraw\tncomp" | tee -a "$OUT"
one() { # sel D L seed
  "$P" gendup r_dup.bin "$2" "$3" 0 "$4" >/dev/null || return 1
  "$P" gendup r_base.bin "$2" "$3" 1 "$4" >/dev/null || return 1
  "$P" encsel r_dup.bin r_dup.lz "$1" >/dev/null || return 1
  "$P" encsel r_base.bin r_base.lz "$1" >/dev/null || return 1
  DE=$(stat -f%z r_dup.lz); BE=$(stat -f%z r_base.lz)
  GAIN=$((BE - DE))
  W=$("$P" walk r_dup.lz | tail -1)
  echo -e "$1\t$2\t$3\t$4\t${DE}\t${BE}\t${GAIN}\t${W}" | tee -a "$OUT"
}
L=4096
for seed in 777 4242 99991; do
  for D in 16777215 16777216 16777217; do one 0xE05 "$D" "$L" "$seed"; done
done
for D in 8388608 12582912 20132659 25165824; do one 0xE05 "$D" "$L" 12345; done
# level-9 discriminator: bigger search; if L9 finds what L5 missed => encoder-search limit
for D in 16777215 16777217 33554432; do one 0xE09 "$D" "$L" 12345; done
echo done
