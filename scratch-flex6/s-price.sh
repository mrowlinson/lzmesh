#!/bin/sh
# s-price.sh: T0+PGO -S per arm (memo run_batch.sh recipe verbatim, T0 legs only) + census.
# usage: s-price.sh <arm> <enc.c> ; outputs scratch-flex6/S-<arm>/ + <arm>.enc.s
set -u
WT=/Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-flex6
export TMPDIR=$WT
ARM=$1; ENC=$2
case $ENC in /*) ;; *) ENC=$WT/$ENC;; esac
B=$WT/scratch-flex6/S-$ARM
PROFDATA=$(xcrun --find llvm-profdata 2>/dev/null || command -v llvm-profdata)
C="cc -O2 -std=c11 -Wall -Wextra -I$WT/port/include"
rm -rf $B; mkdir -p $B/gen $B/prof
$C -fprofile-instr-generate -c -o $B/gen/enc.o "$ENC" 2>$B/warn-gen.log || exit 11
$C -fprofile-instr-generate -c -o $B/gen/dec.o $WT/port/src/lzmesh_dec.c 2>>$B/warn-gen.log || exit 12
$C -fprofile-instr-generate -o $B/bench-gen $B/gen/enc.o $B/gen/dec.o $WT/port/bench/bench.c 2>>$B/warn-gen.log || exit 13
CORPUS="$WT/port/bench/corpus/mixed-128k.bin $WT/port/bench/corpus/text-256k.bin $WT/port/bench/corpus/zeros-64k.bin"
LLVM_PROFILE_FILE="$B/prof/full-%p.profraw" $B/bench-gen -n 3 $CORPUS > /dev/null 2>$B/train.log || exit 14
LLVM_PROFILE_FILE="$B/prof/l0-%p.profraw" $B/bench-gen -n 200 -l 0 $CORPUS > /dev/null 2>>$B/train.log || exit 15
"$PROFDATA" merge -o $B/pgo.profdata $B/prof/*.profraw || exit 16
md5 $B/pgo.profdata | tee $B/profdata.md5
$C -fprofile-instr-use=$B/pgo.profdata -S -o $WT/scratch-flex6/$ARM.enc.s "$ENC" 2>$B/warn-S.log || exit 17
echo "warn-gen=$(grep -c warning $B/warn-gen.log) warn-S=$(grep -c warning $B/warn-S.log)"
echo "S $ARM DONE"
