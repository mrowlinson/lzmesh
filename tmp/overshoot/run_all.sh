#!/bin/bash
# run_all.sh — own runner, 60 cells, logs transcript
set -u
D=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/overshoot
cd "$D"
LOG="$D/run.log"
echo "=== OVERSHOOT RUN $(date -u +%Y-%m-%dT%H:%M:%SZ) ===" | tee "$LOG"
echo "PREDICTIONS mtime:" | tee -a "$LOG"
stat -f "%Sm %N" -t "%Y-%m-%dT%H:%M:%S" PREDICTIONS.md | tee -a "$LOG"
echo "probe build:" | tee -a "$LOG"
ls -l probe probe.c gen.py walk.py | tee -a "$LOG"
run_cell(){
  id="$1"; n="$2"; alph="$3"; seed="$4"; alg="$5"; lvl="$6"
  bin="$D/${id}.bin"; lz="$D/${id}.lz"
  echo "" | tee -a "$LOG"
  echo "### $id n=$n alph=$alph seed=$seed lvl=$lvl alg=$alg" | tee -a "$LOG"
  python3 "$D/gen.py" "$bin" "$n" "$alph" "$seed" 2>&1 | tee -a "$LOG"
  "$D/probe" "$bin" "$lz" "$alg" 2>&1 | tee -a "$LOG"
  python3 "$D/walk.py" "$lz" 2>&1 | tee -a "$LOG"
}
# Group A: T bounds alph256 seed7777
run_cell A01 16393 256 7777 e00 L0
run_cell A02 16393 256 7777 e01 L1
run_cell A03 16393 256 7777 e05 L5
run_cell A04 16394 256 7777 e00 L0
run_cell A05 16394 256 7777 e01 L1
run_cell A06 16394 256 7777 e05 L5
run_cell A07 49161 256 7777 e00 L0
run_cell A08 49161 256 7777 e01 L1
run_cell A09 49161 256 7777 e05 L5
run_cell A10 49162 256 7777 e00 L0
run_cell A11 49162 256 7777 e01 L1
run_cell A12 49162 256 7777 e05 L5
run_cell A13 111609 256 7777 e00 L0
run_cell A14 111609 256 7777 e01 L1
run_cell A15 111609 256 7777 e05 L5
run_cell A16 111610 256 7777 e00 L0
run_cell A17 111610 256 7777 e01 L1
run_cell A18 111610 256 7777 e05 L5
run_cell A19 174057 256 7777 e00 L0
run_cell A20 174057 256 7777 e01 L1
run_cell A21 174057 256 7777 e05 L5
run_cell A22 174058 256 7777 e00 L0
run_cell A23 174058 256 7777 e01 L1
run_cell A24 174058 256 7777 e05 L5
run_cell A25 236505 256 7777 e00 L0
run_cell A26 236505 256 7777 e01 L1
run_cell A27 236505 256 7777 e05 L5
run_cell A28 236506 256 7777 e00 L0
run_cell A29 236506 256 7777 e01 L1
run_cell A30 236506 256 7777 e05 L5
# Group B: n100k alph sweep seed4242
run_cell B01 100000 2 4242 e00 L0
run_cell B02 100000 2 4242 e01 L1
run_cell B03 100000 2 4242 e05 L5
run_cell B04 100000 4 4242 e00 L0
run_cell B05 100000 4 4242 e01 L1
run_cell B06 100000 4 4242 e05 L5
run_cell B07 100000 16 4242 e00 L0
run_cell B08 100000 16 4242 e01 L1
run_cell B09 100000 16 4242 e05 L5
run_cell B10 100000 64 4242 e00 L0
run_cell B11 100000 64 4242 e01 L1
run_cell B12 100000 64 4242 e05 L5
run_cell B13 100000 256 4242 e00 L0
run_cell B14 100000 256 4242 e01 L1
run_cell B15 100000 256 4242 e05 L5
# Group C: n174057 seed sweep alph256
run_cell C01 174057 256 111 e00 L0
run_cell C02 174057 256 111 e01 L1
run_cell C03 174057 256 111 e05 L5
run_cell C04 174057 256 222 e00 L0
run_cell C05 174057 256 222 e01 L1
run_cell C06 174057 256 222 e05 L5
run_cell C07 174057 256 333 e00 L0
run_cell C08 174057 256 333 e01 L1
run_cell C09 174057 256 333 e05 L5
# Group D: n20000 alph2/256 seed8888
run_cell D01 20000 2 8888 e00 L0
run_cell D02 20000 2 8888 e01 L1
run_cell D03 20000 2 8888 e05 L5
run_cell D04 20000 256 8888 e00 L0
run_cell D05 20000 256 8888 e01 L1
run_cell D06 20000 256 8888 e05 L5
echo "" | tee -a "$LOG"
echo "=== DONE $(date -u +%Y-%m-%dT%H:%M:%SZ) ===" | tee -a "$LOG"
ls -l "$D"/*.bin "$D"/*.lz 2>&1 | head -70 | tee -a "$LOG"
