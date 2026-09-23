#!/bin/sh
# run_cell.sh — own 3-leg verdict-cell runner. usage: run_cell.sh <cell> <input> <algo> [scratchmode]
# Produces logs/<cell>.log + work/<cell>.* artifacts. Caller ensures input exists.
set -u
X=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/xbld3
CELL=$1; ALGO=$3; SM=${4:-null}
case $2 in /*) IN=$2;; *) IN=$X/$2;; esac
D27=$(cat "$X/work/dev27.txt"); D265=$(cat "$X/work/dev265.txt")
LOG="$X/logs/$CELL.log"
{
echo "CELL=$CELL IN=$IN ALGO=$ALGO SM=$SM"
ORIG=$(stat -f%z "$IN" 2>/dev/null || stat -c%s "$IN")
echo "orig_len=$ORIG"
echo "--- encode L0"; $X/enc_probe_host host enc "$IN" "$X/work/$CELL.L0.enc" "$ALGO" "$SM"
echo "--- encode L1"; xcrun simctl spawn "$D27" "$X/enc_probe_sim27" host enc "$IN" "$X/work/$CELL.L1.enc" "$ALGO" "$SM"
echo "--- encode L2"; xcrun simctl spawn "$D265" "$X/enc_probe_sim265" host enc "$IN" "$X/work/$CELL.L2.enc" "$ALGO" "$SM"
echo "--- sha"; shasum -a 256 "$X/work/$CELL".L?.enc
echo "--- cmp L0/L1"; cmp "$X/work/$CELL.L0.enc" "$X/work/$CELL.L1.enc" && echo SAME_L0_L1 || echo DIFF_L0_L1
echo "--- cmp L0/L2"; cmp "$X/work/$CELL.L0.enc" "$X/work/$CELL.L2.enc" && echo SAME_L0_L2 || echo DIFF_L0_L2
echo "--- walk L0"; python3 "$X/walk.py" "$X/work/$CELL.L0.enc" "$ORIG"
echo "--- walk L1"; python3 "$X/walk.py" "$X/work/$CELL.L1.enc" "$ORIG"
echo "--- walk L2"; python3 "$X/walk.py" "$X/work/$CELL.L2.enc" "$ORIG"
PAIRS="L0,L0 L1,L1 L2,L2 L0,L1 L0,L2 L1,L0 L2,L0"
if [ "${FULL:-0}" = "1" ]; then PAIRS="L0,L0 L0,L1 L0,L2 L1,L0 L1,L1 L1,L2 L2,L0 L2,L1 L2,L2"; fi
for P in $PAIRS; do E=${P%,*}; D=${P#*,};
  case $D in
    L0) $X/enc_probe_host host dec "$X/work/$CELL.$E.enc" "$X/work/$CELL.$E.$D.dec" "$ALGO" "$SM" "$ORIG" >/dev/null 2>&1;;
    L1) xcrun simctl spawn "$D27" "$X/enc_probe_sim27" host dec "$X/work/$CELL.$E.enc" "$X/work/$CELL.$E.$D.dec" "$ALGO" "$SM" "$ORIG" >/dev/null 2>&1;;
    L2) xcrun simctl spawn "$D265" "$X/enc_probe_sim265" host dec "$X/work/$CELL.$E.enc" "$X/work/$CELL.$E.$D.dec" "$ALGO" "$SM" "$ORIG" >/dev/null 2>&1;;
  esac
  if cmp -s "$IN" "$X/work/$CELL.$E.$D.dec"; then echo "MOK enc$E-dec$D=1"; else echo "MOK enc$E-dec$D=0"; fi
done
} 2>&1 | tee "$LOG"
