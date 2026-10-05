#!/bin/sh
# dual-l0-census.sh: T0+PGO -S census per arm {base,p2b,p2c} + L0-flavor coverage.
# Static only (no timing). All outputs under port/bench/memo-r27/. Run from port/.
set -eu
M27=bench/memo-r27
CC=${CC:-cc}
CFLAGS="-O2 -std=c11 -Wall -Wextra -Iinclude"
PROFDATA=$(xcrun --find llvm-profdata)
COV=$(xcrun --find llvm-cov)
CORPUS="bench/corpus/mixed-128k.bin bench/corpus/text-256k.bin bench/corpus/zeros-64k.bin"

echo "cc=$($CC --version | head -1)"
echo "profdata=$PROFDATA"

for arm in base p2b p2c; do
  d=$M27/v-$arm
  mkdir -p $d/gen $d/prof
  case $arm in
    base) cp src/lzmesh_enc.c $d/enc.c;;
    p2b) python3 $M27/mk_p2.py src/lzmesh_enc.c 2 $d/enc.c;;
    p2c) python3 $M27/mk_p2.py src/lzmesh_enc.c 4 $d/enc.c;;
  esac
  cp src/lzmesh_dec.c $d/dec.c
  : > $d/warn.log
  $CC $CFLAGS -fprofile-instr-generate -c -o $d/gen/enc.o $d/enc.c 2>>$d/warn.log
  $CC $CFLAGS -fprofile-instr-generate -c -o $d/gen/dec.o $d/dec.c 2>>$d/warn.log
  $CC $CFLAGS -fprofile-instr-generate -o $d/bench-gen $d/gen/enc.o $d/gen/dec.o bench/bench.c 2>>$d/warn.log
  echo "warn-$arm=$(wc -l < $d/warn.log | tr -d ' ')"
  rm -f $d/prof/*.profraw
  LLVM_PROFILE_FILE="$PWD/$d/prof/full-%p.profraw" $d/bench-gen -n 3 $CORPUS > /dev/null
  LLVM_PROFILE_FILE="$PWD/$d/prof/l0-%p.profraw" $d/bench-gen -n 200 -l 0 $CORPUS > /dev/null
  "$PROFDATA" merge -o $d/pgo.profdata $d/prof/*.profraw
  echo "profdata-$arm=$(md5 -q $d/pgo.profdata)"
  $CC $CFLAGS -fprofile-instr-use=$PWD/$d/pgo.profdata -S -o $d/enc.s $d/enc.c 2>>$d/warn.log
  echo "warn2-$arm=$(wc -l < $d/warn.log | tr -d ' ')"
  python3 $M27/r27-census.py $d/enc.s lzmesh_r2_emit_write | sed "s/^/$arm\t/"
done
