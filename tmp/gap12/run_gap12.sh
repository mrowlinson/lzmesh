#!/bin/bash
# run_gap12.sh — wave runner. Each harness invocation = fresh process (ASLR fresh).
# Codec crashes contained by inner fork; harness exit!=0 = HARNESS fault (flag).
# Usage: ./run_gap12.sh [WAVE...]  waves: W0 W1 W2 W3 W4 W5 W6 A2A A2B A2C A2D A2E
# No args = all waves in order.
cd "$(dirname "$0")" || exit 1
mkdir -p logs
MASTER="logs/TRANSCRIPT.log"
touch "$MASTER"
run_cell() { # $1=cell $2=N
  local cell="$1" n="$2" i ec
  local log="logs/${cell}.log"
  : > "$log"
  echo "=== WAVE cell=$cell N=$n start=$(date -u +%FT%TZ) ===" | tee -a "$MASTER"
  for ((i=1;i<=n;i++)); do
    ./gap12_probe "$cell" >>"$log" 2>&1
    ec=$?
    if [ $ec -ne 0 ]; then
      echo "$cell iter$i HARNESS_EXIT=$ec (UNEXPECTED harness fault)" | tee -a "$log" >>"$MASTER"
    fi
  done
  echo "=== WAVE cell=$cell N=$n end=$(date -u +%FT%TZ) harness_faults=$(grep -c HARNESS_EXIT "$log") ===" | tee -a "$MASTER"
  cat "$log" >> "$MASTER"
}
WAVES="${*:-W0 W1 W2 W3 W4 W5 W6 A2A A2B A2C A2D A2E}"
for w in $WAVES; do
  echo "##### WAVE $w start $(date -u +%FT%TZ) #####" | tee -a "$MASTER"
  case $w in
    W0) for c in A1-01 A1-02 A1-03 A1-04; do run_cell $c 5; done ;;
    W1) for c in A1-10 A1-11 A1-12 A1-13 A1-14 A1-15 A1-16 A1-17; do run_cell $c 100; done ;;
    W2) for c in A1-20 A1-21 A1-22 A1-23 A1-24 A1-25 A1-26 A1-27 A1-28 A1-29 A1-30 A1-31 A1-32 A1-33 A1-34 A1-35; do run_cell $c 20; done ;;
    W3) for c in A1-40 A1-41 A1-42 A1-43 A1-44 A1-45; do run_cell $c 5; done ;;
    W4) for c in A1-50 A1-51 A1-52 A1-53; do run_cell $c 5; done ;;
    W5) for c in A1-60 A1-61 A1-62 A1-63 A1-64 A1-65; do run_cell $c 20; done ;;
    W6) for c in A1-70 A1-71 A1-72 A1-73; do run_cell $c 5; done ;;
    A2A) for c in A2-01 A2-02 A2-03 A2-04 A2-05 A2-06; do run_cell $c 3; done ;;
    A2B) for c in A2-10 A2-11 A2-12 A2-13 A2-14 A2-15 A2-16 A2-17 A2-18 A2-19; do run_cell $c 3; done ;;
    A2C) for c in A2-20 A2-21 A2-22 A2-23 A2-24 A2-25 A2-26 A2-27; do run_cell $c 3; done ;;
    A2D) for c in A2-30 A2-31 A2-32 A2-33 A2-34 A2-35 A2-36 A2-37 A2-38 A2-39 A2-40 A2-41; do run_cell $c 3; done ;;
    A2E) for c in A2-50 A2-51 A2-52 A2-53 A2-54 A2-55 A2-56 A2-57; do run_cell $c 1; done ;;
  esac
  echo "##### WAVE $w end $(date -u +%FT%TZ) #####" | tee -a "$MASTER"
done
echo "ALL WAVES DONE $(date -u +%FT%TZ)" | tee -a "$MASTER"
