#!/bin/bash
# run_batch.sh: T0+PGO per arm (stock done separately) + -S + census.
# usage: run_batch.sh <arm> <enc.c> <dec.c>   (paths absolute or memo-r28/ names)
# outputs: build-<arm>/ (profdata, bench-gen), <arm>.enc.s / <arm>.dec.s, census TSV rows.
set -u
WT=/Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-memo
export TMPDIR=$WT
ARM=$1; ENC=$2; DEC=$3
[[ $ENC != /* ]] && ENC=$WT/memo-r28/$ENC
[[ $DEC != /* ]] && DEC=$WT/memo-r28/$DEC
B=$WT/memo-r28/build-$ARM
PROFDATA=$(xcrun --find llvm-profdata 2>/dev/null || command -v llvm-profdata)
C="cc -O2 -std=c11 -Wall -Wextra -I$WT/port/include"
rm -rf $B; mkdir -p $B/gen $B/prof
$C -fprofile-instr-generate -c -o $B/gen/enc.o $ENC 2>$B/warn-gen.log || exit 11
$C -fprofile-instr-generate -c -o $B/gen/dec.o $DEC 2>>$B/warn-gen.log || exit 12
$C -fprofile-instr-generate -o $B/bench-gen $B/gen/enc.o $B/gen/dec.o $WT/port/bench/bench.c 2>>$B/warn-gen.log || exit 13
CORPUS="$WT/port/bench/corpus/mixed-128k.bin $WT/port/bench/corpus/text-256k.bin $WT/port/bench/corpus/zeros-64k.bin"
LLVM_PROFILE_FILE="$B/prof/full-%p.profraw" $B/bench-gen -n 3 $CORPUS > /dev/null 2>$B/train.log || exit 14
LLVM_PROFILE_FILE="$B/prof/l0-%p.profraw" $B/bench-gen -n 200 -l 0 $CORPUS > /dev/null 2>>$B/train.log || exit 15
"$PROFDATA" merge -o $B/pgo.profdata $B/prof/*.profraw || exit 16
md5 $B/pgo.profdata | tee $B/profdata.md5
$C -fprofile-instr-use=$B/pgo.profdata -S -o $WT/memo-r28/$ARM.enc.s $ENC 2>$B/warn-S-enc.log || exit 17
$C -fprofile-instr-use=$B/pgo.profdata -S -o $WT/memo-r28/$ARM.dec.s $DEC 2>$B/warn-S-dec.log || exit 18
echo "warn-gen=$(grep -c warning $B/warn-gen.log) warn-S=$(grep -c warning $B/warn-S-enc.log $B/warn-S-dec.log | tr '\n' ' ')"
python3 $WT/memo-r28/r27-census.py $WT/memo-r28/$ARM.enc.s lzmesh_u37_parse
python3 $WT/memo-r28/r27-census.py $WT/memo-r28/$ARM.dec.s lz_u3_comp_block
echo "ARM $ARM DONE"
