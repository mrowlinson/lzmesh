#!/bin/bash
# run_beds.sh — r4-memo consolidated census beds (repro).
# Usage: ./run_beds.sh <census-cli> <outdir>
# Env: CORP (default port/bench/corpus of main checkout).
CLI=${1:?census cli}; OUT=${2:?outdir}
CORP=${CORP:-/Users/mrowlinson/Projects/LZMESH-cleanroom/port/bench/corpus}
ORACLE=${ORACLE:-/tmp/oracle_probe}
mkdir -p "$OUT"
{
echo "# enc5/enc0 beds $(date -u +%FT%TZ) cli=$CLI"
for spec in "text-256k E01" "text-256k E05" "text-256k E00" "mixed-128k E01" "mixed-128k E05" "mixed-128k E00" "text-256k E09" "mixed-128k E09"; do
  set -- $spec
  echo "== enc $1 $2 =="
  LZMESH_R4MEMO_CENSUS=1 "$CLI" enc "$2" < "$CORP/$1.bin" > "$OUT/enc.$1.$2" 2> "$OUT/enc.$1.$2.err"
  echo "rc=$? len=$(wc -c < "$OUT/enc.$1.$2")"
  cat "$OUT/enc.$1.$2.err"
done
} > "$OUT/enc.beds.log" 2>&1
{
echo "# dec beds $(date -u +%FT%TZ)"
for spec in "text-256k E01" "text-256k E05" "text-256k E09" "mixed-128k E01" "mixed-128k E05" "mixed-128k E09"; do
  set -- $spec
  echo "== dec port $1 $2 =="
  LZMESH_R4MEMO_DCENSUS=1 "$CLI" dec "$2" < "$OUT/enc.$1.$2" > /dev/null 2> "$OUT/dec.$1.$2.err"
  echo "rc=$?"
  cat "$OUT/dec.$1.$2.err"
done
if [ -x "$ORACLE" ]; then
for spec in "mixed-128k E01" "mixed-128k E05" "mixed-128k E09" "mixed-128k E00" "text-256k E05" "text-256k E09" "text-256k E00"; do
  set -- $spec
  echo "== oracle-bytes $1 $2 =="
  "$ORACLE" enc "$2" < "$CORP/$1.bin" > "$OUT/orc.$1.$2" 2>/dev/null
  echo "orc_len=$(wc -c < "$OUT/orc.$1.$2")"
  LZMESH_R4MEMO_DCENSUS=1 "$CLI" dec "$2" < "$OUT/orc.$1.$2" > /dev/null 2> "$OUT/orcdec.$1.$2.err"
  echo "rc=$?"
  cat "$OUT/orcdec.$1.$2.err"
done
fi
} > "$OUT/dec.beds.log" 2>&1
echo "beds done -> $OUT"
