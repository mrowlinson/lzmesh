#!/bin/bash
set -u
D=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/overshoot
cd "$D"
LOG="$D/run2.log"
echo "=== OVERSHOOT WAVE2 $(date -u +%Y-%m-%dT%H:%M:%SZ) ===" | tee "$LOG"
stat -f "%Sm %N" -t "%Y-%m-%dT%H:%M:%S" PREDICTIONS2.md | tee -a "$LOG"
run_cell(){
  id="$1"; n="$2"; alph="$3"; seed="$4"; alg="$5"; lvl="$6"
  bin="$D/${id}.bin"; lz="$D/${id}.lz"
  echo "" | tee -a "$LOG"
  echo "### $id n=$n alph=$alph seed=$seed lvl=$lvl alg=$alg" | tee -a "$LOG"
  python3 "$D/gen.py" "$bin" "$n" "$alph" "$seed" 2>&1 | tee -a "$LOG"
  "$D/probe" "$bin" "$lz" "$alg" 2>&1 | tee -a "$LOG"
  python3 "$D/walk.py" "$lz" 2>&1 | tee -a "$LOG"
}
run_cell E01 16393 4 9999 e00 L0
run_cell E02 16394 4 9999 e00 L0
run_cell E03 49161 4 9999 e00 L0
run_cell E04 49162 4 9999 e00 L0
run_cell E05 111609 4 9999 e00 L0
run_cell E06 111610 4 9999 e00 L0
run_cell E07 174057 4 9999 e00 L0
run_cell E08 174058 4 9999 e00 L0
run_cell E09 236505 4 9999 e00 L0
run_cell E10 236506 4 9999 e00 L0
run_cell E11 16393 4 9999 e01 L1
run_cell E12 16393 4 9999 e05 L5
run_cell E13 16394 4 9999 e01 L1
run_cell E14 16394 4 9999 e05 L5
run_cell E15 49161 4 9999 e01 L1
run_cell E16 49161 4 9999 e05 L5
run_cell E17 49162 4 9999 e01 L1
run_cell E18 49162 4 9999 e05 L5
run_cell E19 111609 4 9999 e01 L1
run_cell E20 111609 4 9999 e05 L5
run_cell E21 111610 4 9999 e01 L1
run_cell E22 111610 4 9999 e05 L5
run_cell E23 174057 4 9999 e01 L1
run_cell E24 174057 4 9999 e05 L5
run_cell E25 174058 4 9999 e01 L1
run_cell E26 174058 4 9999 e05 L5
run_cell E27 236505 4 9999 e01 L1
run_cell E28 236505 4 9999 e05 L5
run_cell E29 236506 4 9999 e01 L1
run_cell E30 236506 4 9999 e05 L5
echo "=== DONE2 $(date -u +%Y-%m-%dT%H:%M:%SZ) ===" | tee -a "$LOG"
