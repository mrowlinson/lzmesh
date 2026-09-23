#!/bin/bash
# run_cell.sh CELL INPUT SEL [FULL] [SCRATCH] — xbld4 verdict-cell replay
# encode x3 legs -> sha+cmp -> walk x3 -> foot -> MOK (7 pairs, FULL=1 -> 9)
set -u
X=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/xbld4
CELL=$1; INPUT=$2; SEL=$3; FULL=${4:-0}; SCR=${5:-0}
W=$X/work/$CELL; mkdir -p "$W"
read -r U270 U265 < "$X/work/udids.txt"
INLEN=$(stat -f%z "$INPUT")
cp "$INPUT" "$W/in.bin"
LOG=$X/logs/$CELL.log
{
echo "=== $CELL sel=$SEL inlen=$INLEN full=$FULL scr=$SCR ==="
echo "--- encode L0 ---"
"$X/enc_probe_host" "$W/in.bin" "$W/L0.enc" "$SEL" "$SCR" 2>&1
echo "--- encode L1 ---"
xcrun simctl spawn "$U270" "$X/enc_probe_sim" - - "$SEL" "$SCR" < "$W/in.bin" > "$W/L1.raw" 2>&1
python3 "$X/split.py" "$W/L1.raw" "$W/L1.enc"
echo "--- encode L2 ---"
xcrun simctl spawn "$U265" "$X/enc_probe_sim" - - "$SEL" "$SCR" < "$W/in.bin" > "$W/L2.raw" 2>&1
python3 "$X/split.py" "$W/L2.raw" "$W/L2.enc"
echo "--- sha ---"
shasum -a 256 "$W/L0.enc" "$W/L1.enc" "$W/L2.enc"
S01=DIFF; S02=DIFF
cmp -s "$W/L0.enc" "$W/L1.enc" && S01=SAME
cmp -s "$W/L0.enc" "$W/L2.enc" && S02=SAME
echo "SAME_L0_L1=$S01 SAME_L0_L2=$S02"
echo "--- walk ---"
python3 "$X/walk.py" "$W/L0.enc" "$INLEN"; echo "walkL0=$?"
python3 "$X/walk.py" "$W/L1.enc" "$INLEN" >/dev/null 2>&1; echo "walkL1=$?"
python3 "$X/walk.py" "$W/L2.enc" "$INLEN" >/dev/null 2>&1; echo "walkL2=$?"
echo "--- foot L0 ---"
python3 "$X/foot.py" "$W/L0.enc" | head -25
echo "--- MOK ---"
mok() { # <encleg> <decleg> ; files L<e>.enc decoded on leg <d>
  local e d tag out enc msg raw
  e=$1; d=$2; tag="E${e}D${d}"; out="$W/dec_${tag}.bin"; enc="$W/L${e}.enc"
  if [ "$d" = "0" ]; then
    msg=$("$X/dec_probe_host" "$enc" "$out" "$INLEN" "$SCR" 2>&1)
  elif [ "$d" = "1" ]; then
    raw="$W/dec_${tag}.raw"
    xcrun simctl spawn "$U270" "$X/dec_probe_sim" - - "$INLEN" "$SCR" < "$enc" > "$raw" 2>&1
    msg=$(python3 "$X/split.py" "$raw" "$out")
  else
    raw="$W/dec_${tag}.raw"
    xcrun simctl spawn "$U265" "$X/dec_probe_sim" - - "$INLEN" "$SCR" < "$enc" > "$raw" 2>&1
    msg=$(python3 "$X/split.py" "$raw" "$out")
  fi
  if cmp -s "$out" "$W/in.bin"; then echo "MOK $tag $msg"; else echo "MISMATCH $tag $msg"; fi
}
FAIL=0
for p in "0 0" "0 1" "0 2" "1 0" "1 1" "2 0" "2 2"; do
  set -- $p
  line=$(mok "$1" "$2"); echo "$line"
  case $line in MISMATCH*) FAIL=$((FAIL+1));; esac
done
if [ "$FULL" = "1" ]; then
  for p in "1 2" "2 1"; do
    set -- $p
    line=$(mok "$1" "$2"); echo "$line"
    case $line in MISMATCH*) FAIL=$((FAIL+1));; esac
  done
fi
echo "MOK_FAIL=$FAIL SAME01=$S01 SAME02=$S02"
} 2>&1 | tee "$LOG"
