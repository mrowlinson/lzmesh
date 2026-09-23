#!/bin/bash
# Phase 2a: import/framework audit across 3 targets. Raw logs to $HW/logs/.
HW=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel
mkdir -p "$HW/logs"
for T in libcomp-265-sim libcomp-270-sim libcomp-2651-device; do
  F="$HW/$T.dylib"
  echo "=== $T ==="
  echo "--- otool -L ---"
  otool -L "$F"
  echo "--- undefined (nm -a | awk U) ---"
  nm -a "$F" | awk '$2=="U" {print $3}' | sort | uniq -c | sort -rn | head -60
  echo "--- LC_LOAD_DYLIB ids ---"
  otool -l "$F" | grep -A2 'LC_LOAD_DYLIB\|LC_LOAD_WEAK_DYLIB\|LC_REEXPORT' | grep 'name ' | sort -u
  echo "--- dyld_info dependents ---"
  dyld_info -dependents "$F" 2>&1 | head -20
  echo ""
done 2>&1 | tee "$HW/logs/phase2a-imports.txt" | head -150
