#!/bin/bash
# litrun5 reproduce all cells, log to stdout
set -u
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/litrun5
echo "== build =="
xcrun clang -O2 -o harness harness.c -ldl
shasum -a 256 harness harness.c forge.py forge1.py
run() { echo "== $* =="; "$@"; echo "rc=$?"; }
run python3 forge.py --R 62815 --out r62815t02.bin
run ./harness r62815t02.bin r62815t02.out
run python3 forge.py --R 62816 --out r62816t02.bin
run ./harness r62816t02.bin r62816t02.out
run python3 forge.py --R 62815 --t0 1000 --out r62815t1000.bin
run ./harness r62815t1000.bin r62815t1000.out
run python3 forge.py --R 62815 --t0 5000 --out r62815t5000.bin
run ./harness r62815t5000.bin r62815t5000.out
run python3 forge.py --R 62816 --t0 0 --out r62816t00.bin
run python3 forge.py --R 62816 --t0 1 --out r62816t01.bin
run python3 forge.py --R 62816 --t0 2 --t1l 2 --out r62816t02l02.bin
run python3 forge.py --R 62816 --t0 5000 --out r62816t5000.bin
run ./harness r62816t5000.bin r62816t5000.out
run python3 forge.py --R 62816 --t1l 32 --t1d 1 --out r62816l32d01.bin
run ./harness r62816l32d01.bin r62816l32d01.out
run python3 forge.py --R 62816 --t1l 64 --t1d 256 --out r62816l64d256.bin
run ./harness r62816l64d256.bin r62816l64d256.out
run python3 forge.py --R 60000 --t1l 64 --t1d 256 --out r60000l64d256.bin
run ./harness r60000l64d256.bin r60000l64d256.out
run python3 forge1.py --R 62816 --L 17 --d 8 --out r62816_1tok17.bin
run ./harness r62816_1tok17.bin r62816_1tok17.out
run python3 forge.py --R 62815 --t1l 32 --t1d 1 --out r62815l32d01.bin
run ./harness r62815l32d01.bin r62815l32d01.out
run python3 forge.py --R 62815 --t1l 64 --t1d 256 --out r62815l64d256.bin
run ./harness r62815l64d256.bin r62815l64d256.out
echo "== shas bins =="
shasum -a 256 r*.bin
echo "== shas outs =="
shasum -a 256 r*.out
echo "== done =="
