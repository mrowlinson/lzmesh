#!/bin/bash
# maxsize2 grid runner. Sequential, one giant buffer at a time. Logs everything.
D=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/maxsize2
cd "$D" || exit 1
LOG="$D/GRID.log"
mem(){ echo "--- mem $(date +%H:%M:%S) free_pages=$(vm_stat | awk '/Pages free/{gsub(/\./,"");print $3}') spec=$(vm_stat | awk '/speculative/{gsub(/\./,"");print $3}') comp_occ=$(vm_stat | awk '/occupied by compressor/{gsub(/\./,"");print $5}')"; }
run(){ echo "\$ $*" | tee -a "$LOG"; "$@" 2>&1 | tee -a "$LOG"; echo "exit=${PIPESTATUS[0]}" | tee -a "$LOG"; }
echo "=== GRID start $(date) ===" | tee "$LOG"
sw_vers | tee -a "$LOG"; sysctl hw.memsize | tee -a "$LOG"
run ./m2probe info
mem | tee -a "$LOG"
echo "=== (d) cliffs E05 control ===" | tee -a "$LOG"
for pat in zeros text rand; do
  run ./m2probe cliff 0xE05 $pat 4096 4095
  run ./m2probe cliff 0xE05 $pat 4096 4096
done
echo "=== (d) cliffs E01 ===" | tee -a "$LOG"
for pat in zeros text rand; do
  run ./m2probe cliff 0xE01 $pat 4096 4095
  run ./m2probe cliff 0xE01 $pat 4096 4096
done
echo "=== (d) cliffs E09 ===" | tee -a "$LOG"
for pat in zeros text rand; do
  run ./m2probe cliff 0xE09 $pat 4096 4095
  run ./m2probe cliff 0xE09 $pat 4096 4096
done
echo "=== (e) census ===" | tee -a "$LOG"
run ./m2probe census zeros 100000
run ./m2probe census text 100000
run ./m2probe census rand 100000
echo "=== (a) ramp ===" | tee -a "$LOG"
mem | tee -a "$LOG"
run ./m2probe enc 0xE05 zeros 268435456 1048576 enc_E05_256M.bin
mem | tee -a "$LOG"
run ./m2probe enc 0xE05 zeros 536870912 1048576 enc_E05_512M.bin
mem | tee -a "$LOG"
run ./m2probe enc 0xE05 zeros 1073741824 1048576 enc_E05_1G.bin
mem | tee -a "$LOG"
echo "=== (b) MAX edges ===" | tee -a "$LOG"
run ./m2probe enc 0xE05 zeros 2147483646 1048576 enc_E05_MAXm1.bin
mem | tee -a "$LOG"
run ./m2probe enc 0xE05 zeros 2147483647 1048576 enc_E05_MAX.bin
mem | tee -a "$LOG"
run ./m2probe enc 0xE05 zeros 2147483648 1048576 enc_E05_MAXp1.bin
mem | tee -a "$LOG"
echo "=== (c) decode ramp outputs ===" | tee -a "$LOG"
run ./m2probe dec 0xE05 enc_E05_256M.bin 268435456 zeros 268435456
mem | tee -a "$LOG"
run ./m2probe dec 0xE05 enc_E05_512M.bin 536870912 zeros 536870912
mem | tee -a "$LOG"
run ./m2probe dec 0xE05 enc_E05_1G.bin 1073741824 zeros 1073741824
mem | tee -a "$LOG"
for f in MAXm1 MAX MAXp1; do
  case $f in MAXm1) L=2147483646;; MAX) L=2147483647;; MAXp1) L=2147483648;; esac
  if [ -f enc_E05_$f.bin ]; then run ./m2probe dec 0xE05 enc_E05_$f.bin $L zeros $L; mem | tee -a "$LOG"; fi
done
echo "=== GRID end $(date) ===" | tee -a "$LOG"
