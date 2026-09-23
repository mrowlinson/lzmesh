#!/bin/bash
# run_wp.sh — own runner: breakpoints + 4 read WPs (3 dead + CTRL), walk-clean manifest
# usage: run_wp.sh <manifest> <tag>
set -u
MAN="$1"; TAG="$2"
LOG="${TAG}.log"; HIST="${TAG}_hist.txt"
xcrun lldb -b \
  -o 'target create ./idx2_probe' \
  -o 'command script import ./idx2_count.py' \
  -o 'br set -n printf' \
  -o "run batch $MAN" \
  -o 'script print(idx2_count.setup_all())' \
  -o 'script print(idx2_count.setup_watch())' \
  -o 'watchpoint command add -s python -F idx2_count.wpcb_D3a 1' \
  -o 'watchpoint command add -s python -F idx2_count.wpcb_D3b 2' \
  -o 'watchpoint command add -s python -F idx2_count.wpcb_D3c 3' \
  -o 'watchpoint command add -s python -F idx2_count.wpcb_CTRL_T1 4' \
  -o 'br del 1' \
  -o 'continue' \
  -o 'watchpoint list -v' \
  -o "script print(idx2_count.dump(\"$HIST\"))" \
  -o quit > "$LOG" 2>&1
echo "=== $TAG (WP) ==="
grep -E 'batch done' "$LOG" | tail -1
cat "$HIST"
grep -E 'hitCount|hit count|Watchpoint' "$LOG" | tail -8
