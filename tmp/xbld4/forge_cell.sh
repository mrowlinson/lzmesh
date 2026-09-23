#!/bin/bash
# forge_cell.sh FNAME ENCFILE CAP EXPECT — decode census on 3 legs (EXPECT: number or ANY)
set -u
X=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/xbld4
F=$1; E=$2; C=$3; EX=$4
read -r U270 U265 < "$X/work/udids.txt"
W=$X/work/$F; mkdir -p "$W"; cp "$E" "$W/forge.enc"
{
echo "=== forge $F cap=$C expect=$EX enclen=$(stat -f%z "$E") ==="
echo "--- L0 ---"
"$X/dec_probe_host" "$W/forge.enc" "$W/L0.dec" "$C" 2>&1
echo "--- L1 ---"
xcrun simctl spawn "$U270" "$X/dec_probe_sim" - - "$C" < "$W/forge.enc" > "$W/L1.raw" 2>&1
python3 "$X/split.py" "$W/L1.raw" "$W/L1.dec"
echo "--- L2 ---"
xcrun simctl spawn "$U265" "$X/dec_probe_sim" - - "$C" < "$W/forge.enc" > "$W/L2.raw" 2>&1
python3 "$X/split.py" "$W/L2.raw" "$W/L2.dec"
R0=$(stat -f%z "$W/L0.dec"); R1=$(stat -f%z "$W/L1.dec"); R2=$(stat -f%z "$W/L2.dec")
echo "declen L0=$R0 L1=$R1 L2=$R2"
if [ "$R0" = "$R1" ] && [ "$R0" = "$R2" ]; then echo "CROSSLEG=SAME"; else echo "CROSSLEG=DIFF"; fi
if [ "$EX" != "ANY" ]; then
  if [ "$R0" = "$EX" ] && [ "$R1" = "$EX" ] && [ "$R2" = "$EX" ]; then echo "EXPECT=PASS"; else echo "EXPECT=FAIL"; fi
fi
} 2>&1 | tee "$X/logs/$F.log"
