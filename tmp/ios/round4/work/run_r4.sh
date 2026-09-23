#!/bin/bash
# run_r4.sh — IOS-R4 leg runner. Usage: run_r4.sh <host_m38|host_m35|dut> [start] [end]
# Legs: D001-D161 decode (e05), E01-E18 encode (raw x sel). TSV to stdout.
# Writes legs/<mode>.<leg>.got/.err. DUT via simctl spawn on primary UDID,
# spare iff primary transport fails (recorded per-leg in UDID column).
ROOT=/Users/mrowlinson/Projects/LZMESH-cleanroom
R4=$ROOT/tmp/ios/round4
V=$ROOT/tmp/testlane/vec-iosr1
UDID_PRI=7AF381E4-27D1-4E84-9F12-4B57C438E66C
UDID_SPR=BE1547E8-CBCC-4F5A-AD61-C31B548B50DB
MODE=$1; START=${2:-1}; END=${3:-179}
case $MODE in
  host_m38) RUN=("$R4/work/host_m38") ;;
  host_m35) RUN=("$ROOT/tmp/ios/round3/host_cli") ;;
  dut)      RUN=(xcrun simctl spawn "$UDID_PRI" "$R4/work/sim_m38") ;;
  *) echo "bad mode" >&2; exit 2 ;;
esac
# Build leg list: "legid op sel pinpath"
LEGS=$R4/work/legs.txt
if [ ! -f "$LEGS" ]; then
  : > "$LEGS"
  n=0
  for f in r01-flip-rep r02-u19-rep r03-ol-u02 r04-ol-u03 r05-ol-u04 r06-ol-u18 \
           r07-tw1b-u0 r08-tw1b-u1 r09-tw1b-u5 r10-tw1b-u27 r11-tw1b-u254 \
           r12-ol-u0 r13-ol-u1 r14-ol-u5 r15-ol-u27 r16-ol-u254 r17-lit-ol r18-n44-ol; do
    n=$((n+1)); printf "D%03d\tdec\te05\tol/%s.bin\n" $n $f >> "$LEGS"
  done
  for i in $(seq 0 63); do
    n=$((n+1)); printf "D%03d\tdec\te05\tcc/c%03d.bin\n" $n $i >> "$LEGS"
  done
  for i in 006 007 008 009 010 011 $(seq 18 43); do
    n=$((n+1)); printf "D%03d\tdec\te05\tr19/r%s.bin\n" $n $i >> "$LEGS"
  done
  for f in "$V"/r7r1/*.bin; do
    n=$((n+1)); printf "D%03d\tdec\te05\tr7r1/%s\n" $n "$(basename "$f")" >> "$LEGS"
  done
  for f in "$V"/enc/e-*-e*.bin; do
    n=$((n+1)); printf "D%03d\tdec\te05\tenc/%s\n" $n "$(basename "$f")" >> "$LEGS"
  done
  m=0
  for r in flip u19 n44 run100 zero64 abc100; do
    for s in e01 e05 e09; do
      m=$((m+1)); printf "E%02d\tenc\t%s\tenc/e-%s.raw\n" $m $s $r >> "$LEGS"
    done
  done
  echo "staged $(wc -l < "$LEGS") legs" >&2
fi
i=0
while IFS=$'\t' read -r leg op sel pin; do
  i=$((i+1))
  [ "$i" -lt "$START" ] || [ "$i" -gt "$END" ] && continue
  got=$R4/legs/$MODE.$leg.got; err=$R4/legs/$MODE.$leg.err
  udid="-"
  [ "$MODE" = dut ] && udid="$UDID_PRI"
  "${RUN[@]}" "$op" "$sel" < "$V/$pin" > "$got" 2>"$err"
  rc=$?
  if [ "$MODE" = dut ] && { [ "$rc" != 0 ] && [ "$rc" != 10 ]; }; then
    if grep -qiE "unable|invalid|error|not found|no device" "$err"; then
      xcrun simctl spawn "$UDID_SPR" "$R4/work/sim_m38" "$op" "$sel" < "$V/$pin" > "$got" 2>"$err"
      rc=$?; udid="$UDID_SPR(trans)"
    fi
  fi
  len=$(wc -c < "$got" | tr -d ' '); elen=$(wc -c < "$err" | tr -d ' ')
  sha=$(shasum -a 256 "$got" | cut -c1-16)
  printf "%s\t%s\t%s\t%s\t%d\t%s\t%s\t%s\t%s\n" "$leg" "$op" "$sel" "$pin" "$rc" "$len" "$sha" "$elen" "$udid"
done < "$LEGS"
