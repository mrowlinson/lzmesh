#!/bin/bash
# Window-ceiling sweep: duplicate at distance D vs independent baseline.
# Usage: ./sweep_window.sh
# Writes results to results_window.tsv. All paths local to this dir.
set -u
P=./distmax_probe
OUT=results_window.tsv
: > "$OUT"
echo -e "D\tL\tseed\tdup_in\tdup_enc\tbase_in\tbase_enc\tgain" | tee -a "$OUT"
# L=4096 gives large detectable gain if match found; D sweep per task.
for D in 1048576 4194304 16777215 16777216 16777217 33554432; do
  L=4096
  SEED=12345
  echo "=== D=$D ===" >&2
  "$P" gendup dup.bin "$D" "$L" 0 "$SEED" >&2 || { echo "gendup dup fail D=$D" >&2; continue; }
  "$P" gendup base.bin "$D" "$L" 1 "$SEED" >&2 || { echo "gendup base fail D=$D" >&2; continue; }
  "$P" encode dup.bin dup.lz >&2 || { echo "encode dup fail D=$D" >&2; continue; }
  "$P" encode base.bin base.lz >&2 || { echo "encode base fail D=$D" >&2; continue; }
  DI=$(stat -f%z dup.bin); DE=$(stat -f%z dup.lz)
  BI=$(stat -f%z base.bin); BE=$(stat -f%z base.lz)
  GAIN=$((BE - DE))
  echo -e "${D}\t${L}\t${SEED}\t${DI}\t${DE}\t${BI}\t${BE}\t${GAIN}" | tee -a "$OUT"
  "$P" walk dup.lz 2>&1 | tail -1 >&2
done
echo done
