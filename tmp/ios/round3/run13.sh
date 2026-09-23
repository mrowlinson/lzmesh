#!/bin/bash
# resmoke11 runner — M29 sim smoke (sim-arm64 CLI on booted iPhone sim).
# Usage: run10.sh (from portrepo root). Exit 0 iff all cases pass.
ROOT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo
UDID=7AF381E4-27D1-4E84-9F12-4B57C438E66C
SIM=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ios/round3/sim_cli
HOST=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ios/round3/host_cli
R=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ios/round3
W=$R/work
V=$ROOT/tests/unit/vectors
rm -rf "$W"; mkdir -p "$W"
python3 "$R/gen11.py" vec "$W"
PASS=0; FAIL=0
ok()   { PASS=$((PASS+1)); echo "PASS: $1"; }
bad()  { FAIL=$((FAIL+1)); echo "FAIL: $1"; }

# sim_roundtrip <name> <input> <level> [expected_enc_size] [notraw_n]
sim_roundtrip() {
  local n="$1" in="$2" lv="$3" exp="$4" nr="$5"
  local e="$W/$n.enc" b="$W/$n.back" se="$W/$n.se" sd="$W/$n.sd"
  xcrun simctl spawn "$UDID" "$SIM" enc "$lv" < "$in" > "$e" 2>"$se"; local ee=$?
  [ $ee -eq 0 ] || { bad "$n sim-enc exit=$ee"; return; }
  [ -s "$se" ] && { bad "$n sim-enc stderr noisy"; return; }
  local sz; sz=$(stat -f%z "$e")
  if [ -n "$exp" ] && [ "$sz" != "$exp" ]; then bad "$n enc size $sz != $exp"; return; fi
  if [ -n "$nr" ] && [ "$sz" -ge $((nr + 6)) ]; then bad "$n not-COMP size $sz (n=$nr)"; return; fi
  xcrun simctl spawn "$UDID" "$SIM" dec "$lv" < "$e" > "$b" 2>"$sd"; local de=$?
  [ $de -eq 0 ] || { bad "$n sim-dec exit=$de"; return; }
  [ -s "$sd" ] && { bad "$n sim-dec stderr noisy"; return; }
  cmp -s "$in" "$b" || { bad "$n roundtrip bytes differ"; return; }
  ok "$n sim roundtrip ($sz B enc)"
}

# sim_host_enc <name> <input> <level> — sim enc bytes == host enc bytes
sim_host_enc() {
  local n="$1" in="$2" lv="$3"
  local e="$W/$n.enc" h="$W/$n.henc"
  "$HOST" enc "$lv" < "$in" > "$h" 2>"$W/$n.hse"; local he=$?
  [ $he -eq 0 ] || { bad "$n host-enc exit=$he"; return; }
  cmp -s "$e" "$h" || { bad "$n sim!=host enc bytes"; return; }
  ok "$n sim==host enc bytes"
}

# sim_reject <name> <input> <level> — enc exit 10 + zero stdout
sim_reject() {
  local n="$1" in="$2" lv="$3"
  local e="$W/$n.rej" se="$W/$n.rse"
  xcrun simctl spawn "$UDID" "$SIM" enc "$lv" < "$in" > "$e" 2>"$se"; local ee=$?
  [ $ee -eq 10 ] || { bad "$n reject exit=$ee (want 10)"; return; }
  [ -s "$e" ] && { bad "$n reject stdout nonempty"; return; }
  ok "$n reject exit-10 zero-stdout"
}

# sim_dec_agree <name> <mutfile> <level> [envcap] — sim dec == host dec
sim_dec_agree() {
  local n="$1" mf="$2" lv="$3" cap="$4"
  local s="$W/$n.sdec" h="$W/$n.hdec"
  if [ -n "$cap" ]; then
    SIMCTL_CHILD_DECODE_SIZE="$cap" xcrun simctl spawn "$UDID" "$SIM" dec "$lv" < "$mf" > "$s" 2>"$W/$n.sse"; local se_=$?
    DECODE_SIZE="$cap" "$HOST" dec "$lv" < "$mf" > "$h" 2>"$W/$n.hse"; local he=$?
  else
    xcrun simctl spawn "$UDID" "$SIM" dec "$lv" < "$mf" > "$s" 2>"$W/$n.sse"; local se_=$?
    "$HOST" dec "$lv" < "$mf" > "$h" 2>"$W/$n.hse"; local he=$?
  fi
  case "$se_" in 0|10) ;; *) bad "$n sim-dec rc=$se_ (crash?)"; return;; esac
  [ "$se_" = "$he" ] || { bad "$n rc sim=$se_ host=$he"; return; }
  if [ "$se_" = "0" ]; then cmp -s "$s" "$h" || { bad "$n dec bytes sim!=host"; return; }; fi
  ok "$n agree rc=$se_$([ -n "$cap" ] && echo " cap=$cap")"
}

# sim_dec_exact <name> <mutfile> <level> <wantfile> — sim dec byte-exact + agree
sim_dec_exact() {
  local n="$1" mf="$2" lv="$3" want="$4"
  local s="$W/$n.sdec" h="$W/$n.hdec"
  xcrun simctl spawn "$UDID" "$SIM" dec "$lv" < "$mf" > "$s" 2>"$W/$n.sse"; local se_=$?
  [ $se_ -eq 0 ] || { bad "$n sim-dec rc=$se_ (want 0)"; return; }
  [ -s "$W/$n.sse" ] && { bad "$n sim-dec stderr noisy"; return; }
  cmp -s "$s" "$want" || { bad "$n sim-dec bytes != want"; return; }
  ok "$n sim-dec exact"
  "$HOST" dec "$lv" < "$mf" > "$h" 2>"$W/$n.hse"; local he=$?
  [ $he -eq 0 ] || { bad "$n host-dec rc=$he"; return; }
  cmp -s "$s" "$h" || { bad "$n sim!=host dec bytes"; return; }
  ok "$n agree exact"
}

# sim_dec_refuse <name> <mutfile> <level> — sim+host dec rc=10 zero stdout
sim_dec_refuse() {
  local n="$1" mf="$2" lv="$3"
  local s="$W/$n.sdec" h="$W/$n.hdec"
  xcrun simctl spawn "$UDID" "$SIM" dec "$lv" < "$mf" > "$s" 2>"$W/$n.sse"; local se_=$?
  "$HOST" dec "$lv" < "$mf" > "$h" 2>"$W/$n.hse"; local he=$?
  [ $se_ -eq 10 ] || { bad "$n sim-dec rc=$se_ (want 10)"; return; }
  [ -s "$s" ] && { bad "$n sim-dec stdout nonempty"; return; }
  ok "$n sim-dec refuse rc=10"
  [ "$he" = "10" ] || { bad "$n host-dec rc=$he (want 10)"; return; }
  [ -s "$h" ] && { bad "$n host-dec stdout nonempty"; return; }
  ok "$n agree refuse"
}

# hexpin <name> <encfile> <substr> — enc hex contains expected layout bytes
hexpin() {
  local n="$1" e="$2" sub="$3"
  xxd -p "$e" | tr -d '\n' > "$W/$n.hex"
  grep -q "$sub" "$W/$n.hex" && ok "$n hexpin $sub" || bad "$n hexpin $sub missing"
}

echo "== prior 4/4 (nvec e05 sizes pinned 33/33/59) =="
sim_roundtrip ascii60e00 "$W/vec/ascii60.bin" e00 66
sim_host_enc  ascii60e00 "$W/vec/ascii60.bin" e00
sim_roundtrip n001000 "$V/n001000.bin" e05 33
sim_host_enc  n001000 "$V/n001000.bin" e05
sim_roundtrip n004096 "$V/n004096.bin" e05 33
sim_host_enc  n004096 "$V/n004096.bin" e05
sim_roundtrip n032768 "$V/n032768.bin" e05 59
sim_host_enc  n032768 "$V/n032768.bin" e05

echo "== boundary spot (M14) + M21 ascii60-COMP =="
sim_roundtrip ascii60e01 "$W/vec/ascii60.bin" e01 39
sim_host_enc  ascii60e01 "$W/vec/ascii60.bin" e01
sim_roundtrip ascii60e05 "$W/vec/ascii60.bin" e05 39
sim_host_enc  ascii60e05 "$W/vec/ascii60.bin" e05
sim_roundtrip ascii60e09 "$W/vec/ascii60.bin" e09 39
sim_host_enc  ascii60e09 "$W/vec/ascii60.bin" e09
sim_reject bare5 "$W/vec/ascii60.bin" 5
sim_reject e02 "$W/vec/ascii60.bin" e02
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/empty.bin" > "$W/empty.enc" 2>"$W/empty.se"; ee=$?
esz=$(stat -f%z "$W/empty.enc")
[ $ee -eq 0 ] && [ "$esz" = "1" ] && ok "empty e05 enc 0 + 1B" || bad "empty e05 exit=$ee size=$esz"

echo "== M16 periodic pins =="
sim_roundtrip p2n35 "$W/vec/p2n35.bin" e05 25
sim_host_enc  p2n35 "$W/vec/p2n35.bin" e05
sim_roundtrip p7n100 "$W/vec/p7n100.bin" e05 31
sim_host_enc  p7n100 "$W/vec/p7n100.bin" e05
sim_roundtrip zeros100e05 "$W/vec/zeros100.bin" e05 23
sim_host_enc  zeros100e05 "$W/vec/zeros100.bin" e05

echo "== M24 E2a u22 slivers (M22 27/53 pins SUPERSEDED -> 41/42/43/44 + 67/68/69/70) =="
sim_roundtrip z16393 "$W/vec/zeros16393.bin" e00 27
sim_host_enc  z16393 "$W/vec/zeros16393.bin" e00
sim_roundtrip z16394 "$W/vec/zeros16394.bin" e00 41
sim_host_enc  z16394 "$W/vec/zeros16394.bin" e00
sim_roundtrip z16395 "$W/vec/zeros16395.bin" e00 42
sim_host_enc  z16395 "$W/vec/zeros16395.bin" e00
sim_roundtrip z16396 "$W/vec/zeros16396.bin" e00 43
sim_host_enc  z16396 "$W/vec/zeros16396.bin" e00
sim_roundtrip z16397 "$W/vec/zeros16397.bin" e00 44
sim_host_enc  z16397 "$W/vec/zeros16397.bin" e00
sim_roundtrip z16398 "$W/vec/zeros16398.bin" e00 49
sim_host_enc  z16398 "$W/vec/zeros16398.bin" e00
sim_roundtrip z16399 "$W/vec/zeros16399.bin" e00 49
sim_host_enc  z16399 "$W/vec/zeros16399.bin" e00
sim_roundtrip z22027 "$W/vec/zeros22027.bin" e00 53
sim_host_enc  z22027 "$W/vec/zeros22027.bin" e00
sim_roundtrip z32768 "$W/vec/zeros32768.bin" e00 53
sim_host_enc  z32768 "$W/vec/zeros32768.bin" e00
sim_roundtrip z49153 "$W/vec/zeros49153.bin" e00 53
sim_host_enc  z49153 "$W/vec/zeros49153.bin" e00
sim_roundtrip z49154 "$W/vec/zeros49154.bin" e00 53
sim_host_enc  z49154 "$W/vec/zeros49154.bin" e00
sim_roundtrip z49162 "$W/vec/zeros49162.bin" e00 67
sim_host_enc  z49162 "$W/vec/zeros49162.bin" e00
sim_roundtrip z49163 "$W/vec/zeros49163.bin" e00 68
sim_host_enc  z49163 "$W/vec/zeros49163.bin" e00
sim_roundtrip z49164 "$W/vec/zeros49164.bin" e00 69
sim_host_enc  z49164 "$W/vec/zeros49164.bin" e00
sim_roundtrip z49165 "$W/vec/zeros49165.bin" e00 70
sim_host_enc  z49165 "$W/vec/zeros49165.bin" e00
sim_roundtrip z49166 "$W/vec/zeros49166.bin" e00 75
sim_host_enc  z49166 "$W/vec/zeros49166.bin" e00
sim_roundtrip z49167 "$W/vec/zeros49167.bin" e00 75
sim_host_enc  z49167 "$W/vec/zeros49167.bin" e00
sim_roundtrip z62880 "$W/vec/zeros62880.bin" e00 79
sim_host_enc  z62880 "$W/vec/zeros62880.bin" e00
sim_roundtrip z62881 "$W/vec/zeros62881.bin" e00 79
sim_host_enc  z62881 "$W/vec/zeros62881.bin" e00
sim_roundtrip z62882 "$W/vec/zeros62882.bin" e00 79
sim_host_enc  z62882 "$W/vec/zeros62882.bin" e00
sim_roundtrip z65535 "$W/vec/zeros65535.bin" e00 79
sim_host_enc  z65535 "$W/vec/zeros65535.bin" e00
hexpin z22027blk1 "$W/z22027.enc" fffd3f
hexpin z62881blk1 "$W/z62881.enc" fffd3f
hexpin z62881blk2 "$W/z62881.enc" fffd7f

echo "== M24 U10-CNT frozen (n>65535 RAW n+6) =="
sim_roundtrip z65536 "$W/vec/zeros65536.bin" e00 65542
sim_host_enc  z65536 "$W/vec/zeros65536.bin" e00
sim_roundtrip z70000 "$W/vec/zeros70000.bin" e00 70006
sim_host_enc  z70000 "$W/vec/zeros70000.bin" e00

echo "== run22 e05 base (ZA-unused source, 23B pin) =="
sim_roundtrip run22e05 "$W/vec/zeros22.bin" e05 23
sim_host_enc  run22e05 "$W/vec/zeros22.bin" e05

echo "== M22 SHAPE-R k-run rep-chain (M27 E2c: r4x8 rlast8 -> RAW38) =="
sim_roundtrip r24e00 "$W/vec/r12p12n24.bin" e00 30
sim_host_enc  r24e00 "$W/vec/r12p12n24.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r24${lv}" "$W/vec/r12p12n24.bin" "$lv" 25
  sim_host_enc  "r24${lv}" "$W/vec/r12p12n24.bin" "$lv"
done
hexpin r24layout "$W/r24e05.enc" 0e000e00414207470240
sim_roundtrip r30e05 "$W/vec/r3x10n30.bin" e05 27
sim_host_enc  r30e05 "$W/vec/r3x10n30.bin" e05
sim_roundtrip r30e00 "$W/vec/r3x10n30.bin" e00 36
sim_host_enc  r30e00 "$W/vec/r3x10n30.bin" e00
sim_roundtrip r1220e05 "$W/vec/r12p20n32.bin" e05 26
sim_host_enc  r1220e05 "$W/vec/r12p20n32.bin" e05
sim_roundtrip r1220e00 "$W/vec/r12p20n32.bin" e00 38
sim_host_enc  r1220e00 "$W/vec/r12p20n32.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r4x8${lv}" "$W/vec/r4x8n32.bin" "$lv" 38
  sim_host_enc  "r4x8${lv}" "$W/vec/r4x8n32.bin" "$lv"
done
sim_roundtrip r4x8e00 "$W/vec/r4x8n32.bin" e00 38
sim_host_enc  r4x8e00 "$W/vec/r4x8n32.bin" e00
echo "== M27 E2c witness r6x6 (rlast6 -> RAW42 all sels) =="
for lv in e01 e05 e09; do
  sim_roundtrip "r6x6${lv}" "$W/vec/r6x6n36.bin" "$lv" 42
  sim_host_enc  "r6x6${lv}" "$W/vec/r6x6n36.bin" "$lv"
done
sim_roundtrip r6x6e00 "$W/vec/r6x6n36.bin" e00 42
sim_host_enc  r6x6e00 "$W/vec/r6x6n36.bin" e00
echo "== M29 E2b-TERM (u28 rework ACCEPTED: 9B-blocked trailing takes -> oracle-32B COMP) =="
for lv in e01 e05 e09; do
  sim_roundtrip "term39${lv}" "$W/vec/termn39.bin" "$lv" 32
  sim_host_enc  "term39${lv}" "$W/vec/termn39.bin" "$lv"
done
sim_roundtrip term39e00 "$W/vec/termn39.bin" e00 45
sim_host_enc  term39e00 "$W/vec/termn39.bin" e00
hexpin term39bofo "$W/term39e05.enc" 012700000015001500
hexpin term39termlen "$W/term39e05.enc" 07c01604
sim_roundtrip term19e05 "$W/vec/termn19.bin" e05 25
sim_host_enc  term19e05 "$W/vec/termn19.bin" e05
sim_roundtrip term27e05 "$W/vec/termn27.bin" e05 33
sim_host_enc  term27e05 "$W/vec/termn27.bin" e05
for lv in e01 e05 e09; do
  sim_roundtrip "term107${lv}" "$W/vec/termn107.bin" "$lv" 32
  sim_host_enc  "term107${lv}" "$W/vec/termn107.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "term307${lv}" "$W/vec/termn307.bin" "$lv" 36
  sim_host_enc  "term307${lv}" "$W/vec/termn307.bin" "$lv"
done
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/termn39.bin" > "$W/termdet.enc" 2>"$W/termdet.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/termdet.enc" "$W/term39e05.enc" && ok "term39 determinism sim 2x identical" || bad "term39 determinism"
sim_dec_exact term_o32 "$W/za/term_o32.bin" e05 "$W/vec/termn39.bin"
echo "== M29 E2b-TERM ABC family (T5 B: 32x41+3x42+4x43 -> 32B COMP) =="
for lv in e01 e05 e09; do
  sim_roundtrip "termABC39${lv}" "$W/vec/termABCn39.bin" "$lv" 32
  sim_host_enc  "termABC39${lv}" "$W/vec/termABCn39.bin" "$lv"
done
sim_roundtrip termABC39e00 "$W/vec/termABCn39.bin" e00 45
sim_host_enc  termABC39e00 "$W/vec/termABCn39.bin" e00
hexpin termABClayout "$W/termABC39e05.enc" 414242424343434307c01604
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/termABCn39.bin" > "$W/termABCdet.enc" 2>"$W/termABCdet.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/termABCdet.enc" "$W/termABC39e05.enc" && ok "termABC39 determinism sim 2x identical" || bad "termABC39 determinism"

echo "== M30 SHAPE-R12CD COMP-exact (u27; full-hex == oracle bytes per M30 T5) =="
for lv in e01 e05 e09; do
  sim_roundtrip "cdA1${lv}" "$W/vec/cdA1n33.bin" "$lv" 27
  sim_host_enc  "cdA1${lv}" "$W/vec/cdA1n33.bin" "$lv"
done
sim_roundtrip cdA1e00 "$W/vec/cdA1n33.bin" e00 39
sim_host_enc  cdA1e00 "$W/vec/cdA1n33.bin" e00
hexpin cdA1exact "$W/cdA1e05.enc" 01210000001000100058595a41c7001408000100020004000000ff
for lv in e01 e05 e09; do
  sim_roundtrip "cdB${lv}" "$W/vec/cdBn35.bin" "$lv" 30
  sim_host_enc  "cdB${lv}" "$W/vec/cdBn35.bin" "$lv"
done
sim_roundtrip cdBe00 "$W/vec/cdBn35.bin" e00 41
sim_host_enc  cdBe00 "$W/vec/cdBn35.bin" e00
hexpin cdBexact "$W/cdBe05.enc" 0123000000130013004158595a4207c70a010200000200030005000000ff
for lv in e01 e05 e09; do
  sim_roundtrip "cdC${lv}" "$W/vec/cdCn36.bin" "$lv" 31
  sim_host_enc  "cdC${lv}" "$W/vec/cdCn36.bin" "$lv"
done
sim_roundtrip cdCe00 "$W/vec/cdCn36.bin" e00 42
sim_host_enc  cdCe00 "$W/vec/cdCn36.bin" e00
hexpin cdCexact "$W/cdCe05.enc" 0124000000140014005841595a574247c70a010200000200030006000000ff
for lv in e01 e05 e09; do
  sim_roundtrip "cdLR${lv}" "$W/vec/cdLRn33.bin" "$lv" 30
  sim_host_enc  "cdLR${lv}" "$W/vec/cdLRn33.bin" "$lv"
done
sim_roundtrip cdLRe00 "$W/vec/cdLRn33.bin" e00 39
sim_host_enc  cdLRe00 "$W/vec/cdLRn33.bin" e00
hexpin cdLRexact "$W/cdLRe05.enc" 01210000001300130058595a414243c747470040000300040006000000ff
for lv in e01 e05 e09; do
  sim_roundtrip "cdE${lv}" "$W/vec/cdEn315.bin" "$lv" 34
  sim_host_enc  "cdE${lv}" "$W/vec/cdEn315.bin" "$lv"
done
sim_roundtrip cdEe00 "$W/vec/cdEn315.bin" e00 321
sim_host_enc  cdEe00 "$W/vec/cdEn315.bin" e00
hexpin cdEexact "$W/cdEe05.enc" 013b010000170017004158595a4207c7ff22010000010200000200070005000000ff
for lv in e01 e05 e09; do
  sim_roundtrip "cdG3${lv}" "$W/vec/cdG3n31.bin" "$lv" 30
  sim_host_enc  "cdG3${lv}" "$W/vec/cdG3n31.bin" "$lv"
done
sim_roundtrip cdG3e00 "$W/vec/cdG3n31.bin" e00 37
sim_host_enc  cdG3e00 "$W/vec/cdG3n31.bin" e00
hexpin cdG3exact "$W/cdG3e05.enc" 011f00000013001300415859594207c704010400000200030005000000ff
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/cdA1n33.bin" > "$W/cdA1det.enc" 2>"$W/cdA1det.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/cdA1det.enc" "$W/cdA1e05.enc" && ok "cdA1 determinism sim 2x identical" || bad "cdA1 determinism"
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/cdEn315.bin" > "$W/cdEdet.enc" 2>"$W/cdEdet.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/cdEdet.enc" "$W/cdEe05.enc" && ok "cdE determinism sim 2x identical" || bad "cdE determinism"
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/cdG3n31.bin" > "$W/cdG3det.enc" 2>"$W/cdG3det.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/cdG3det.enc" "$W/cdG3e05.enc" && ok "cdG3 determinism sim 2x identical" || bad "cdG3 determinism"

echo "== M30 SHAPE-R12CD vetoes + m26-veto-hold guards (RAW n+6 x e01/e05/e09) =="
for lv in e01 e05 e09; do
  sim_roundtrip "cdvTIER${lv}" "$W/vec/cdvTIERn15.bin" "$lv" 21
  sim_host_enc  "cdvTIER${lv}" "$W/vec/cdvTIERn15.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvHUF${lv}" "$W/vec/cdvHUFn42.bin" "$lv" 48
  sim_host_enc  "cdvHUF${lv}" "$W/vec/cdvHUFn42.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvREM8${lv}" "$W/vec/cdvREM8n31.bin" "$lv" 37
  sim_host_enc  "cdvREM8${lv}" "$W/vec/cdvREM8n31.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvREM9${lv}" "$W/vec/cdvREM9n32.bin" "$lv" 38
  sim_host_enc  "cdvREM9${lv}" "$W/vec/cdvREM9n32.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvTR${lv}" "$W/vec/cdvTRn15.bin" "$lv" 21
  sim_host_enc  "cdvTR${lv}" "$W/vec/cdvTRn15.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvTR2${lv}" "$W/vec/cdvTR2n35.bin" "$lv" 41
  sim_host_enc  "cdvTR2${lv}" "$W/vec/cdvTR2n35.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvG3111${lv}" "$W/vec/cdvG3111n27.bin" "$lv" 33
  sim_host_enc  "cdvG3111${lv}" "$W/vec/cdvG3111n27.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvL3111${lv}" "$W/vec/cdvL3111n27.bin" "$lv" 33
  sim_host_enc  "cdvL3111${lv}" "$W/vec/cdvL3111n27.bin" "$lv"
done
for lv in e01 e05 e09; do
  sim_roundtrip "cdvL312${lv}" "$W/vec/cdvL312n27.bin" "$lv" 33
  sim_host_enc  "cdvL312${lv}" "$W/vec/cdvL312n27.bin" "$lv"
done
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/cdvREM9n32.bin" > "$W/cdvREM9det.enc" 2>"$W/cdvREM9det.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/cdvREM9det.enc" "$W/cdvREM9e05.enc" && ok "cdvREM9 determinism sim 2x identical" || bad "cdvREM9 determinism"

echo "== M25 SHAPE-R12 (M27 u24 TOKREPEAT: lead1-family 26/28/27/29 -> 25/26/26/26) =="
for lv in e01 e05 e09; do
  sim_roundtrip "r12a${lv}" "$W/vec/r12lead1a.bin" "$lv" 25
  sim_host_enc  "r12a${lv}" "$W/vec/r12lead1a.bin" "$lv"
done
sim_roundtrip r12ae00 "$W/vec/r12lead1a.bin" e00 31
sim_host_enc  r12ae00 "$W/vec/r12lead1a.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12b${lv}" "$W/vec/r12lead1b.bin" "$lv" 26
  sim_host_enc  "r12b${lv}" "$W/vec/r12lead1b.bin" "$lv"
done
sim_roundtrip r12be00 "$W/vec/r12lead1b.bin" e00 37
sim_host_enc  r12be00 "$W/vec/r12lead1b.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12c${lv}" "$W/vec/r12lead1c.bin" "$lv" 26
  sim_host_enc  "r12c${lv}" "$W/vec/r12lead1c.bin" "$lv"
done
sim_roundtrip r12ce00 "$W/vec/r12lead1c.bin" e00 39
sim_host_enc  r12ce00 "$W/vec/r12lead1c.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12d${lv}" "$W/vec/r12lead1d.bin" "$lv" 26
  sim_host_enc  "r12d${lv}" "$W/vec/r12lead1d.bin" "$lv"
done
sim_roundtrip r12de00 "$W/vec/r12lead1d.bin" e00 39
sim_host_enc  r12de00 "$W/vec/r12lead1d.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12e${lv}" "$W/vec/r12lead2.bin" "$lv" 27
  sim_host_enc  "r12e${lv}" "$W/vec/r12lead2.bin" "$lv"
done
sim_roundtrip r12ee00 "$W/vec/r12lead2.bin" e00 32
sim_host_enc  r12ee00 "$W/vec/r12lead2.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12f${lv}" "$W/vec/r12litsingle.bin" "$lv" 26
  sim_host_enc  "r12f${lv}" "$W/vec/r12litsingle.bin" "$lv"
done
sim_roundtrip r12fe00 "$W/vec/r12litsingle.bin" e00 31
sim_host_enc  r12fe00 "$W/vec/r12litsingle.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12g${lv}" "$W/vec/r12single3.bin" "$lv" 31
  sim_host_enc  "r12g${lv}" "$W/vec/r12single3.bin" "$lv"
done
sim_roundtrip r12ge00 "$W/vec/r12single3.bin" e00 45
sim_host_enc  r12ge00 "$W/vec/r12single3.bin" e00
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/r12litsingle.bin" > "$W/r12det.enc" 2>"$W/r12det.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/r12det.enc" "$W/r12fe05.enc" && ok "r12 lit2 determinism sim 2x identical" || bad "r12 lit2 determinism"
hexpin r12amodes "$W/r12ae05.enc" 43470248

echo "== M26 SHAPE-R12B interior-G2 / adjacent-lead-shorts (u23; e00 stays RAW n+6) =="
for lv in e01 e05 e09; do
  sim_roundtrip "r12Ba${lv}" "$W/vec/r12ba.bin" "$lv" 27
  sim_host_enc  "r12Ba${lv}" "$W/vec/r12ba.bin" "$lv"
done
sim_roundtrip r12Bae00 "$W/vec/r12ba.bin" e00 32
sim_host_enc  r12Bae00 "$W/vec/r12ba.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12Bb${lv}" "$W/vec/r12bb.bin" "$lv" 29
  sim_host_enc  "r12Bb${lv}" "$W/vec/r12bb.bin" "$lv"
done
sim_roundtrip r12Bbe00 "$W/vec/r12bb.bin" e00 35
sim_host_enc  r12Bbe00 "$W/vec/r12bb.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12Bc${lv}" "$W/vec/r12bd.bin" "$lv" 29
  sim_host_enc  "r12Bc${lv}" "$W/vec/r12bd.bin" "$lv"
done
sim_roundtrip r12Bce00 "$W/vec/r12bd.bin" e00 40
sim_host_enc  r12Bce00 "$W/vec/r12bd.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12Bd${lv}" "$W/vec/r12bf.bin" "$lv" 29
  sim_host_enc  "r12Bd${lv}" "$W/vec/r12bf.bin" "$lv"
done
sim_roundtrip r12Bde00 "$W/vec/r12bf.bin" e00 38
sim_host_enc  r12Bde00 "$W/vec/r12bf.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12Be${lv}" "$W/vec/r12bh.bin" "$lv" 31
  sim_host_enc  "r12Be${lv}" "$W/vec/r12bh.bin" "$lv"
done
sim_roundtrip r12Bee00 "$W/vec/r12bh.bin" e00 40
sim_host_enc  r12Bee00 "$W/vec/r12bh.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12Bf${lv}" "$W/vec/r12bo.bin" "$lv" 35
  sim_host_enc  "r12Bf${lv}" "$W/vec/r12bo.bin" "$lv"
done
sim_roundtrip r12Bfe00 "$W/vec/r12bo.bin" e00 46
sim_host_enc  r12Bfe00 "$W/vec/r12bo.bin" e00
for lv in e01 e05 e09; do
  sim_roundtrip "r12Bg${lv}" "$W/vec/r12bq.bin" "$lv" 28
  sim_host_enc  "r12Bg${lv}" "$W/vec/r12bq.bin" "$lv"
done
sim_roundtrip r12Bge00 "$W/vec/r12bq.bin" e00 35
sim_host_enc  r12Bge00 "$W/vec/r12bq.bin" e00
xcrun simctl spawn "$UDID" "$SIM" enc e05 < "$W/vec/r12bb.bin" > "$W/r12Bdet.enc" 2>"$W/r12Bdet.se"; dee=$?
[ $dee -eq 0 ] && cmp -s "$W/r12Bdet.enc" "$W/r12Bbe05.enc" && ok "r12b lit3 determinism sim 2x identical" || bad "r12b lit3 determinism"

echo "== M21 SHAPE-P-SUF e05 sweep p9..32 n100 (exact p+29 pins) =="
for p in 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32; do
  exp=$((10#$p + 29))
  sim_roundtrip "sufp${p}n100e05" "$W/vec/sufp${p}n100.bin" e05 "$exp"
  sim_host_enc  "sufp${p}n100e05" "$W/vec/sufp${p}n100.bin" e05
done

echo "== M21 SUF e01/e09 spot =="
for p in 09 16 24 31 32; do
  if [ "$p" = "31" ]; then exp=60; else exp=""; fi
  sim_roundtrip "sufp${p}n100e01" "$W/vec/sufp${p}n100.bin" e01 "$exp" 100
  sim_host_enc  "sufp${p}n100e01" "$W/vec/sufp${p}n100.bin" e01
done
for p in 09 16 24 32; do
  sim_roundtrip "sufp${p}n100e09" "$W/vec/sufp${p}n100.bin" e09 "" 100
  sim_host_enc  "sufp${p}n100e09" "$W/vec/sufp${p}n100.bin" e09
done

echo "== M21 SUF boundaries + e00-RAW pins =="
sim_roundtrip sufp09n35e05 "$W/vec/sufp09n35.bin" e05 41
sim_host_enc  sufp09n35e05 "$W/vec/sufp09n35.bin" e05
sim_roundtrip sufp09n36e05 "$W/vec/sufp09n36.bin" e05 37
sim_host_enc  sufp09n36e05 "$W/vec/sufp09n36.bin" e05
sim_roundtrip sufp32n58e05 "$W/vec/sufp32n58.bin" e05 64
sim_host_enc  sufp32n58e05 "$W/vec/sufp32n58.bin" e05
sim_roundtrip sufp32n59e05 "$W/vec/sufp32n59.bin" e05 65
sim_host_enc  sufp32n59e05 "$W/vec/sufp32n59.bin" e05
sim_roundtrip sufp09n100e00 "$W/vec/sufp09n100.bin" e00 106
sim_host_enc  sufp09n100e00 "$W/vec/sufp09n100.bin" e00
sim_roundtrip sufp32n100e00 "$W/vec/sufp32n100.bin" e00 106
sim_host_enc  sufp32n100e00 "$W/vec/sufp32n100.bin" e00

echo "== e00 unit vectors (all 10, sizes pinned) =="
sim_roundtrip v_n000000_e00 "$V/n000000.bin" e00 7
sim_host_enc  v_n000000_e00 "$V/n000000.bin" e00
sim_roundtrip v_n000001_e00 "$V/n000001.bin" e00 13
sim_host_enc  v_n000001_e00 "$V/n000001.bin" e00
sim_roundtrip v_n000008_e00 "$V/n000008.bin" e00 20
sim_host_enc  v_n000008_e00 "$V/n000008.bin" e00
sim_roundtrip v_n000021_e00 "$V/n000021.bin" e00 33
sim_host_enc  v_n000021_e00 "$V/n000021.bin" e00
sim_roundtrip v_n000022_e00 "$V/n000022.bin" e00 29
sim_host_enc  v_n000022_e00 "$V/n000022.bin" e00
sim_roundtrip v_n000032_e00 "$V/n000032.bin" e00 29
sim_host_enc  v_n000032_e00 "$V/n000032.bin" e00
sim_roundtrip v_n000100_e00 "$V/n000100.bin" e00 29
sim_host_enc  v_n000100_e00 "$V/n000100.bin" e00
sim_roundtrip v_n001000_e00 "$V/n001000.bin" e00 33
sim_host_enc  v_n001000_e00 "$V/n001000.bin" e00
sim_roundtrip v_n004096_e00 "$V/n004096.bin" e00 33
sim_host_enc  v_n004096_e00 "$V/n004096.bin" e00
sim_roundtrip v_n032768_e00 "$V/n032768.bin" e00 59
sim_host_enc  v_n032768_e00 "$V/n032768.bin" e00

echo "== e00 L0 zeros sweep (sizes pinned) =="
sim_roundtrip z21e00 "$W/vec/zeros21.bin" e00 27
sim_host_enc  z21e00 "$W/vec/zeros21.bin" e00
sim_roundtrip z22e00 "$W/vec/zeros22.bin" e00 23
sim_host_enc  z22e00 "$W/vec/zeros22.bin" e00
sim_roundtrip z100e00 "$W/vec/zeros100.bin" e00 23
sim_host_enc  z100e00 "$W/vec/zeros100.bin" e00
sim_roundtrip z258e00 "$W/vec/zeros258.bin" e00 23
sim_host_enc  z258e00 "$W/vec/zeros258.bin" e00
sim_roundtrip z259e00 "$W/vec/zeros259.bin" e00 27
sim_host_enc  z259e00 "$W/vec/zeros259.bin" e00
sim_roundtrip z300e00 "$W/vec/zeros300.bin" e00 27
sim_host_enc  z300e00 "$W/vec/zeros300.bin" e00
sim_roundtrip z4096e00 "$W/vec/zeros4096.bin" e00 27
sim_host_enc  z4096e00 "$W/vec/zeros4096.bin" e00
sim_roundtrip z8192e00 "$W/vec/zeros8192.bin" e00 27
sim_host_enc  z8192e00 "$W/vec/zeros8192.bin" e00
sim_roundtrip z16384e00 "$W/vec/zeros16384.bin" e00 27
sim_host_enc  z16384e00 "$W/vec/zeros16384.bin" e00

echo "== M16 ZA vectors (V1/V2 + fo==bo flats + refuses, sim-exact) =="
sim_dec_exact za_v1 "$W/za/v1.bin" e05 "$W/za/want_v1.bin"
sim_dec_exact za_v2 "$W/za/v2.bin" e05 "$W/za/want_v2.bin"
sim_dec_exact za_v1flat "$W/za/v1flat.bin" e05 "$W/za/want_v1.bin"
sim_dec_exact za_v2flat "$W/za/v2flat.bin" e05 "$W/za/want_v2.bin"
sim_dec_refuse za_sb8 "$W/za/v1flat_sb8.bin" e05

echo "== mutant agreement (trunc + flip, no-env; z62881 src still 79B) =="
python3 "$R/gen11.py" mut "$W"
for mf in "$W"/mut/p9n36e05_*.bin; do sim_dec_agree "m_$(basename "$mf" .bin)" "$mf" e05; done
for mf in "$W"/mut/z62881e00_*.bin; do sim_dec_agree "m_$(basename "$mf" .bin)" "$mf" e00; done
for mf in "$W"/mut/p2n35e05_*.bin; do sim_dec_agree "m_$(basename "$mf" .bin)" "$mf" e05; done

echo "== ZA unused-nonempty (run22 base + lanes, 28B) =="
sim_dec_exact za_unused "$W/za/unused.bin" e05 "$W/vec/zeros22.bin"
sim_dec_refuse za_unused_ib0 "$W/za/unused_ib0.bin" e05

echo "== M20 CLI-cap on sim (SIMCTL_CHILD_) =="
sim_dec_agree cap_ascii60_10 "$W/ascii60e00.enc" e00 10
sim_dec_agree cap_p9n36_5 "$W/sufp09n36e05.enc" e05 5
sim_dec_agree cap_mut_tr04_100 "$W/mut/p9n36e05_tr04.bin" e05 100
sim_dec_agree cap_mut_tr00_64 "$W/mut/p9n36e05_tr00.bin" e05 64

echo "== TOTAL $PASS pass / $FAIL fail =="
[ $FAIL -eq 0 ]
