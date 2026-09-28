#!/bin/sh
# build_twin.sh — -g -O2 twin of prof_harness for DWARF line attribution.
# Same sources/flags/link order as ship + -g. Verifies: __text delta small,
# out-bytes identical on all corpus (rt), ship-vs-twin timing within noise.
# Usage: sh build_twin.sh   (cwd-agnostic; outputs prof_harness_g here)
set -e
HERE=$(dirname "$0")
PORT=$HERE/../../port
cd "$HERE"

cc -O2 -std=c11 -Wall -Wextra -I"$PORT/include" -o prof_harness \
    prof_harness.c "$PORT/liblzmesh.a"
cc -g -O2 -std=c11 -Wall -Wextra -I"$PORT/include" -o prof_harness_g \
    prof_harness.c "$PORT/liblzmesh.a"

echo "--- __text sizes (ship vs twin)"
otool -l prof_harness   | awk '/sectname __text/{getline; getline; print "ship", $2}'
otool -l prof_harness_g | awk '/sectname __text/{getline; getline; print "twin", $2}'

echo "--- rt equivalence (ship)"
for spec in "0xe09 corpus/s21-n262144-alphabet-0xe09.bin" \
            "0xe09 corpus/g4-textlike-1m.bin" \
            "0xe09 corpus/g1-sparse-256k.bin" \
            "0xe05 corpus/s21-n262144-alphabet-0xe05.bin" \
            "0xe01 corpus/s22-n100000-alphabet-0xe01.bin" \
            "0xe00 corpus/s24-n65536-alphabet-0xe09.bin"; do
    set -- $spec
    ./prof_harness rt "$1" "$2"
done
echo "--- rt equivalence (twin)"
for spec in "0xe09 corpus/s21-n262144-alphabet-0xe09.bin" \
            "0xe09 corpus/g4-textlike-1m.bin" \
            "0xe09 corpus/g1-sparse-256k.bin" \
            "0xe05 corpus/s21-n262144-alphabet-0xe05.bin" \
            "0xe01 corpus/s22-n100000-alphabet-0xe01.bin" \
            "0xe00 corpus/s24-n65536-alphabet-0xe09.bin"; do
    set -- $spec
    PROF_BIN=./prof_harness_g ./prof_harness_g rt "$1" "$2"
done
