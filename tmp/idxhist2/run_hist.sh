#!/bin/bash
# run_hist.sh — own runner: lldb hist (all 12 sites) for manifest, save raw log + hist
# usage: run_hist.sh <manifest> <tag>   -> <tag>.log + <tag>_hist.txt
set -u
MAN="$1"; TAG="$2"
LOG="${TAG}.log"; HIST="${TAG}_hist.txt"
xcrun lldb -b \
  -o 'target create ./idx2_probe' \
  -o 'command script import ./idx2_count.py' \
  -o 'image list' \
  -o 'br set -n printf' \
  -o "run batch $MAN" \
  -o 'image list libcompression.dylib' \
  -o 'script print(idx2_count.setup_all())' \
  -o 'br del 1' \
  -o 'continue' \
  -o "script print(idx2_count.dump(\"$HIST\"))" \
  -o quit > "$LOG" 2>&1
echo "=== $TAG ==="
grep -E 'batch done|idx2 ready' "$LOG" | tail -3
cat "$HIST"
