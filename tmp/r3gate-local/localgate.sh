#!/bin/bash
# localgate.sh: R3 local byte-gate — FULL NEW=0 + units default/scalar per variant.
# Run from worktree root. Serial builds/units, parallel FULL batteries.
# Usage: sh tmp/r3gate-local/localgate.sh [build|bat|newfixed|all]
set -u
W=$(pwd)
P=$W/port
RG=$P/bench/air/r3gate
EV=$W/tmp/r3gate-local
PHASE=${1:-all}

build_all() {
mkdir -p "$EV/bins" "$EV/bat" "$EV/basesrc"
echo "== build oracle_probe =="
cc -O2 -o "$EV/oracle_probe" "$P/tests/battery/oracle_probe.c" 2>"$EV/build-oracle.log" || { echo BUILD-ORACLE-FAIL; exit 1; }
echo BUILD-ORACLE-OK
cp "$P/src/lzmesh_enc.c" "$EV/basesrc/enc.base"
cp "$P/src/lzmesh_dec.c" "$EV/basesrc/dec.base"
: > "$EV/UNITS.txt"
: > "$EV/BUILT.txt"
build_tree() {
  lbl=$1; ef=$2; df=$3
  echo "== build $lbl (enc=${ef:-base} dec=${df:-base}) =="
  [ -n "$ef" ] && cp "$RG/$ef" "$P/src/lzmesh_enc.c"
  [ -n "$df" ] && cp "$RG/$df" "$P/src/lzmesh_dec.c"
  (cd "$P" && make clean > /dev/null 2>&1 && make port_cli > "$EV/build-$lbl.log" 2>&1; echo "build-$lbl rc=$?")
  w=$(grep -ci "warning" "$EV/build-$lbl.log" || true)
  echo "$lbl-warnings=$w"
  if [ "$w" -ne 0 ]; then
    echo "VARIANT-BUILD-FAIL $lbl (warnings=$w) — killed"
    cp "$EV/basesrc/enc.base" "$P/src/lzmesh_enc.c"
    cp "$EV/basesrc/dec.base" "$P/src/lzmesh_dec.c"
    return 1
  fi
  cp "$P/port_cli" "$EV/bins/port_cli.$lbl"
  chmod +x "$EV/bins/port_cli.$lbl"
  (cd "$P" && make unit > "$EV/units-$lbl-default.log" 2>&1; echo "$lbl-default units rc=$?")
  (cd "$P" && make clean > /dev/null 2>&1 && make LZMESH_SCALAR=1 port_cli unit > "$EV/units-$lbl-scalar.log" 2>&1; echo "$lbl-scalar units rc=$?")
  for mode in default scalar; do
    lg="$EV/units-$lbl-$mode.log"
    p=$(grep -c "^PASS" "$lg" || true); f=$(grep -c "^FAIL" "$lg" || true)
    xf=$(grep -c "^XFAIL" "$lg" || true); xp=$(grep -c "^XPASS" "$lg" || true)
    echo "UNITS $lbl/$mode PASS=$p FAIL=$f XFAIL=$xf XPASS=$xp" | tee -a "$EV/UNITS.txt"
  done
  cp "$EV/basesrc/enc.base" "$P/src/lzmesh_enc.c"
  cp "$EV/basesrc/dec.base" "$P/src/lzmesh_dec.c"
  echo "$lbl" >> "$EV/BUILT.txt"
  echo "BUILD-OK $lbl"
}
build_tree base "" ""
build_tree textdec "" var-textdec-dec.c
build_tree mixdec "" var-mixdec-dec.c
build_tree uniondec "" var-uniondec-dec.c
build_tree enc9 var-enc9-enc.c ""
build_tree allunion var-enc9-enc.c var-uniondec-dec.c
echo "BUILT=[$(tr '\n' ' ' < "$EV/BUILT.txt")]"
(cd "$P" && make clean > /dev/null 2>&1 && make port_cli > /dev/null 2>&1)
echo "restored: $(md5 -q "$P/src/lzmesh_enc.c") $(md5 -q "$P/src/lzmesh_dec.c")"
}

bat_all() {
run_bat() {
  lbl=$1
  out="$EV/bat/$lbl-full"
  python3 "$P/tests/battery/battery.py" --oracle "$EV/oracle_probe" \
    --port "$EV/bins/port_cli.$lbl" --tier full --selectors e00,e01,e05,e09 \
    --seeds 17 --seed-offset 0 --out "$out" > "$out.log" 2>&1
  echo "$lbl-full rc=$? $(grep -o '\"verdict\": \"[A-Z]*\"' "$out.log" | head -1) $(grep -o '\"cells\": [0-9]*' "$out.log" | head -1)"
}
for lbl in $(cat "$EV/BUILT.txt"); do run_bat "$lbl" > "$EV/bat-$lbl-driver.log" 2>&1 & done
wait
echo "== battery driver logs =="
cat "$EV"/bat-*-driver.log
echo "== summaries =="
for d in "$EV"/bat/*-full; do echo "--- $d"; cat "$d/summary.json"; echo; done
}

newfixed_all() {
: > "$EV/newfixed.txt"
for lbl in $(cat "$EV/BUILT.txt"); do
  [ "$lbl" = "base" ] && continue
  python3 "$RG/../r2gate/newfixed.py" "$EV/bat/base-full/findings.jsonl" \
    "$EV/bat/$lbl-full/findings.jsonl" "$lbl/full" | tee -a "$EV/newfixed.txt"
done
}

case "$PHASE" in
  build) build_all ;;
  bat) bat_all ;;
  newfixed) newfixed_all ;;
  all) build_all && bat_all && newfixed_all ;;
esac
