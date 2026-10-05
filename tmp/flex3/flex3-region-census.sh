#!/bin/sh
# flex3-region-census.sh: REGION-level L0-flavor coverage census @R28 base fdd6327ba.
# Adapted from banked dual-l0-census.sh (lanes/r27-r27-memo:tmp/r27memo/scripts/, via
# git show, never checkout) + coverage steps per duall01 (coverage build, -n 1 -l 0
# mixed-128k + text-256k, llvm-cov export). Base arm ONLY (P2 arms CLOSED-EVER).
# Counts only (no timing). Run from port/. Outputs under bench/flex3-r28/.
set -eu
F28=bench/flex3-r28
CC=${CC:-cc}
CFLAGS="-O2 -std=c11 -Wall -Wextra -Iinclude"
PROFDATA=$(xcrun --find llvm-profdata)
COV=$(xcrun --find llvm-cov)
echo "cc=$($CC --version | head -1)"
echo "base=$(git rev-parse --short HEAD) enc=$(md5 -q src/lzmesh_enc.c)"
mkdir -p $F28/gen $F28/prof
: > $F28/warn.log
$CC $CFLAGS -fprofile-instr-generate -fcoverage-mapping -c -o $F28/gen/enc.o src/lzmesh_enc.c 2>>$F28/warn.log
$CC $CFLAGS -fprofile-instr-generate -fcoverage-mapping -c -o $F28/gen/dec.o src/lzmesh_dec.c 2>>$F28/warn.log
$CC $CFLAGS -fprofile-instr-generate -fcoverage-mapping -o $F28/bench-cov $F28/gen/enc.o $F28/gen/dec.o bench/bench.c 2>>$F28/warn.log
echo "warn=$(wc -l < $F28/warn.log | tr -d ' ')"
for flavor in mixed text; do
  case $flavor in
    mixed) CB=bench/corpus/mixed-128k.bin;;
    text) CB=bench/corpus/text-256k.bin;;
  esac
  rm -f $F28/prof/$flavor-*.profraw
  LLVM_PROFILE_FILE="$PWD/$F28/prof/$flavor-%p.profraw" $F28/bench-cov -n 1 -l 0 $CB > $F28/$flavor-run.log
  echo "run-$flavor=rc$? out=$(wc -c < $F28/$flavor-run.log | tr -d ' ')B"
  "$PROFDATA" merge -o $F28/$flavor.profdata $F28/prof/$flavor-*.profraw
  "$COV" export $F28/bench-cov -instr-profile $F28/$flavor.profdata > $F28/$flavor-cov.json
  echo "cov-$flavor=$(wc -c < $F28/$flavor-cov.json | tr -d ' ')B"
done
