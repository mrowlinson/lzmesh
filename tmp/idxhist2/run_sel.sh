#!/bin/bash
# run_sel.sh — own runner: single-sel 1M hist, 1 lldb run per sel file
# usage: run_sel.sh <sel_hex> <path> <tag>
set -u
SEL="$1"; PATHF="$2"; TAG="$3"
MAN="${TAG}.man"; echo "$SEL $PATHF" > "$MAN"
LOG="${TAG}.log"; HIST="${TAG}_hist.txt"
xcrun lldb -b \
  -o 'target create ./idx2_probe' \
  -o 'command script import ./idx2_count.py' \
  -o 'br set -n printf' \
  -o "run batch $MAN" \
  -o 'script print(idx2_count.setup_all())' \
  -o 'br del 1' \
  -o 'continue' \
  -o "script print(idx2_count.dump(\"$HIST\"))" \
  -o quit > "$LOG" 2>&1
echo "=== $TAG sel=$SEL ==="
grep -E 'batch done' "$LOG" | tail -1
cat "$HIST"
