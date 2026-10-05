#!/bin/sh
# batch-job.sh: r28matrix tiers batch job (ONE capped submit, non-timing, [batch] remote).
# Bar: units 1083-anywhere/1076-linestart/0F/0S BOTH modes TRUE-scalar + smoke 1232/0 x2 +
# gate arm 0 NEW (HOLD/FRESH/FULL/d77 tip-vs-tip) + forensics arm (oracle-vs-tip, R26-identical sets expected).
# Method: R25/R26 verbatim (seed shards: FULL 0-16 as 5/4/4/4, d77 0-76 as 13x5+12, HOLD off 1000 n=4, FRESH off 2000 n=4).
# Pull tiers-ev/ after; merge shards LOCALLY (merge_shards.py); file port/results/r28matrix-* (summaries+findings, no vectors).
# Units: r27ab-units.sh adapted to tip (dec from src/, OUT under tiers-ev); 51 scalar flag-lines (3 lib + 47 tests + 1 link).
set -u
J=$(pwd); P=$J/port; EV=$J/tiers-ev; U=$EV/units
rm -rf "$EV"; mkdir -p "$EV" "$U/bin-default" "$U/bin-scalar"
exec >"$EV/job-tiers.log" 2>&1
echo "== tiers start $(date -u +%Y-%m-%dT%H:%M:%SZ) =="
echo "== pins =="
md5 "$P/src/lzmesh_enc.c" "$P/src/lzmesh_dec.c"
[ "$(md5 -q "$P/src/lzmesh_enc.c")" = "3fec8aa3274f901b1372be85936a77a2" ] || { echo ENC-PIN-FAIL-HALT; exit 1; }
[ "$(md5 -q "$P/src/lzmesh_dec.c")" = "5a147a81d4df9269f52e652981dd5776" ] || { echo DEC-PIN-FAIL-HALT; exit 1; }
echo PINS-OK
echo "== build oracle_probe + port_cli default =="
cc -O2 -o "$EV/oracle_probe" "$P/tests/battery/oracle_probe.c" 2>"$EV/build-oracle.log" || { echo ORACLE-BUILD-FAIL-HALT; exit 1; }
(cd "$P" && make port_cli >"$EV/build-cli.log" 2>&1) || { echo CLI-BUILD-FAIL-HALT; exit 1; }
cp "$P/port_cli" "$EV/port_cli_default"
echo BUILD-OK
CF="cc -O2 -std=c11 -Wall -Wextra -I$P/include"
echo "== units default (port_cli present) =="
$CF -c -o "$U/dec-def.o" "$P/src/lzmesh_dec.c" 2>"$U/build-def.log" || { echo DEF-BUILD-FAIL-HALT; exit 1; }
$CF -c -o "$U/enc-def.o" "$P/src/lzmesh_enc.c" 2>>"$U/build-def.log" || { echo DEF-BUILD-FAIL-HALT; exit 1; }
ar rcs "$U/lib-def.a" "$U/dec-def.o" "$U/enc-def.o" || { echo DEF-AR-FAIL-HALT; exit 1; }
$CF -c -o "$U/cli-def.o" "$P/src/port_cli.c" 2>>"$U/build-def.log" || { echo DEF-BUILD-FAIL-HALT; exit 1; }
$CF -o "$P/port_cli" "$U/dec-def.o" "$U/enc-def.o" "$U/cli-def.o" 2>>"$U/build-def.log" || { echo DEF-LINK-FAIL-HALT; exit 1; }
echo "def-warnings=$(grep -ci warning "$U/build-def.log" || true)"
UFAIL=0
: > "$U/units-default.log"
NT=0
for t in "$P"/tests/unit/test_*.c; do
  NT=$((NT+1))
  b="$U/bin-default/$(basename "$t" .c)"
  $CF -o "$b" "$t" "$U/lib-def.a" 2>>"$U/units-default.log" || { echo "UNIT-BUILD-FAIL $t"; UFAIL=1; }
  (cd "$P" && "$b" >> "$U/units-default.log" 2>&1) || { echo "UNIT-FAIL-default $(basename "$t")"; UFAIL=1; }
done
echo "test-files=$NT"
echo "default anywhere=$(grep -c PASS "$U/units-default.log") linestart=$(grep -c '^PASS' "$U/units-default.log") FAIL=$(grep -c '^FAIL' "$U/units-default.log") SKIPLS=$(grep -c '^SKIP' "$U/units-default.log")"
echo "== units scalar (TRUE-scalar rebuild; port_cli relinked scalar) =="
: > "$U/build-sca.log"
echo "$CF -DLZMESH_SCALAR -c lzmesh_dec.c" | tee -a "$U/build-sca.log"
$CF -DLZMESH_SCALAR -c -o "$U/dec-sca.o" "$P/src/lzmesh_dec.c" 2>>"$U/build-sca.log" || { echo SCA-BUILD-FAIL-HALT; exit 1; }
echo "$CF -DLZMESH_SCALAR -c lzmesh_enc.c" | tee -a "$U/build-sca.log"
$CF -DLZMESH_SCALAR -c -o "$U/enc-sca.o" "$P/src/lzmesh_enc.c" 2>>"$U/build-sca.log" || { echo SCA-BUILD-FAIL-HALT; exit 1; }
ar rcs "$U/lib-sca.a" "$U/dec-sca.o" "$U/enc-sca.o" || { echo SCA-AR-FAIL-HALT; exit 1; }
echo "$CF -DLZMESH_SCALAR -c port_cli.c" | tee -a "$U/build-sca.log"
$CF -DLZMESH_SCALAR -c -o "$U/cli-sca.o" "$P/src/port_cli.c" 2>>"$U/build-sca.log" || { echo SCA-BUILD-FAIL-HALT; exit 1; }
echo "$CF -DLZMESH_SCALAR -o port_cli(scalar)" | tee -a "$U/build-sca.log"
$CF -DLZMESH_SCALAR -o "$P/port_cli" "$U/dec-sca.o" "$U/enc-sca.o" "$U/cli-sca.o" 2>>"$U/build-sca.log" || { echo SCA-LINK-FAIL-HALT; exit 1; }
cp "$P/port_cli" "$EV/port_cli_scalar"
echo "sca-warnings=$(grep -ci warning "$U/build-sca.log" || true)"
: > "$U/units-scalar.log"
for t in "$P"/tests/unit/test_*.c; do
  b="$U/bin-scalar/$(basename "$t" .c)"
  echo "$CF -DLZMESH_SCALAR -o $b $t" >> "$U/build-sca.log"
  $CF -DLZMESH_SCALAR -o "$b" "$t" "$U/lib-sca.a" 2>>"$U/units-scalar.log" || { echo "UNIT-BUILD-FAIL-sca $t"; UFAIL=1; }
  (cd "$P" && "$b" >> "$U/units-scalar.log" 2>&1) || { echo "UNIT-FAIL-scalar $(basename "$t")"; UFAIL=1; }
done
echo "scalar anywhere=$(grep -c PASS "$U/units-scalar.log") linestart=$(grep -c '^PASS' "$U/units-scalar.log") FAIL=$(grep -c '^FAIL' "$U/units-scalar.log") SKIPLS=$(grep -c '^SKIP' "$U/units-scalar.log")"
echo "sca-cc-lines-with-flag=$(grep -c DLZMESH_SCALAR "$U/build-sca.log") (want 51 = 3 lib + 47 tests + 1 link)"
for m in default scalar; do
  a=$(grep -c PASS "$U/units-$m.log"); l=$(grep -c '^PASS' "$U/units-$m.log"); f=$(grep -c '^FAIL' "$U/units-$m.log"); s=$(grep -c '^SKIP' "$U/units-$m.log")
  echo "$m: anywhere=$a linestart=$l FAIL=$f SKIP=$s"
  [ "$a" = "1083" ] || { echo "$m-ANYWHERE-$a-NE-1083"; UFAIL=1; }
  [ "$l" = "1076" ] || { echo "$m-LINESTART-$l-NE-1076"; UFAIL=1; }
  [ "$f" = "0" ] || UFAIL=1
  [ "$s" = "0" ] || UFAIL=1
done
[ "$(grep -c DLZMESH_SCALAR "$U/build-sca.log")" = "51" ] || { echo "SCA-FLAGLINES-NE-51"; UFAIL=1; }
md5 "$EV/port_cli_default" "$EV/port_cli_scalar"
[ "$(md5 -q "$EV/port_cli_default")" != "$(md5 -q "$EV/port_cli_scalar")" ] || { echo BINS-NOT-DIFFER-HALT; UFAIL=1; }
echo BINS-DIFFER-OK
: > "$EV/streams.txt"
for corp in text-256k mixed-128k zeros-64k; do
  case $corp in text-256k) f=$P/bench/corpus/text-256k.bin;; mixed-128k) f=$P/bench/corpus/mixed-128k.bin;; *) f=$P/bench/corpus/zeros-64k.bin;; esac
  for lv in e00 e01 e05 e09; do
    "$EV/port_cli_default" enc $lv < "$f" > "$EV/d.bin" 2>/dev/null
    "$EV/port_cli_scalar" enc $lv < "$f" > "$EV/s.bin" 2>/dev/null
    if cmp -s "$EV/d.bin" "$EV/s.bin"; then echo "$corp $lv STREAM-IDENT $(md5 -q "$EV/d.bin")" >> "$EV/streams.txt"; else echo "$corp $lv STREAM-DIV"; UFAIL=1; fi
  done
done
echo "STREAMS-IDENT: $(grep -c STREAM-IDENT "$EV/streams.txt")/12"
[ "$UFAIL" = "0" ] || { echo UNITS-FAIL-HALT; exit 1; }
echo UNITS-DONE-1083-1076-BOTH
BAT="$P/tests/battery/battery.py"; OR="$EV/oracle_probe"; CLI="$EV/port_cli_default"
echo "== smoke default =="
python3 "$BAT" --oracle "$OR" --port "$CLI" --out "$EV/smoke" --tier smoke || { echo SMOKE-FAIL-HALT; exit 1; }
echo "== smoke scalar =="
python3 "$BAT" --oracle "$OR" --port "$EV/port_cli_scalar" --out "$EV/smoke-scalar" --tier smoke || { echo SMOKE-SCA-FAIL-HALT; exit 1; }
for s in smoke smoke-scalar; do
  python3 -c "import json,sys;d=json.load(open('$EV/$s/summary.json'));print('$s',d['cells'],d['fail_cells'],d['verdict']);sys.exit(0 if (d['cells']==1232 and d['fail_cells']==0) else 1)" || { echo "$s-NE-1232-0-HALT"; exit 1; }
done
echo SMOKE-DONE-1232-0-X2
echo "== gate arm (tip-vs-tip) =="
python3 "$BAT" --oracle "$CLI" --port "$CLI" --out "$EV/g-hold" --tier full --selectors e00,e01,e05,e09 --seeds 4 --seed-offset 1000 || { echo GATE-HOLD-RUN-FAIL; exit 1; }
python3 "$BAT" --oracle "$CLI" --port "$CLI" --out "$EV/g-fresh" --tier full --selectors e00,e01,e05,e09 --seeds 4 --seed-offset 2000 || { echo GATE-FRESH-RUN-FAIL; exit 1; }
i=0; for spec in "0 5" "5 4" "9 4" "13 4"; do set -- $spec; python3 "$BAT" --oracle "$CLI" --port "$CLI" --out "$EV/g-full-$i" --tier full --selectors e00,e01,e05,e09 --seeds $2 --seed-offset $1 || { echo GATE-FULL-$i-RUN-FAIL; exit 1; }; i=$((i+1)); done
i=0; for spec in "0 13" "13 13" "26 13" "39 13" "52 13" "65 12"; do set -- $spec; python3 "$BAT" --oracle "$CLI" --port "$CLI" --out "$EV/g-d77-$i" --tier full --selectors e00,e01,e05,e09 --seeds $2 --seed-offset $1 || { echo GATE-D77-$i-RUN-FAIL; exit 1; }; i=$((i+1)); done
for g in g-hold g-fresh g-full-0 g-full-1 g-full-2 g-full-3 g-d77-0 g-d77-1 g-d77-2 g-d77-3 g-d77-4 g-d77-5; do
  python3 -c "import json,sys;d=json.load(open('$EV/$g/summary.json'));print('$g',d['cells'],d['fail_cells'],d['verdict']);sys.exit(0 if d['fail_cells']==0 else 1)" || { echo "$g-GATE-NEW-HALT"; exit 1; }
done
echo GATE-ARM-0-NEW
echo "== forensics arm (oracle-vs-tip; record only) =="
python3 "$BAT" --oracle "$OR" --port "$CLI" --out "$EV/f-hold" --tier full --selectors e00,e01,e05,e09 --seeds 4 --seed-offset 1000
python3 "$BAT" --oracle "$OR" --port "$CLI" --out "$EV/f-fresh" --tier full --selectors e00,e01,e05,e09 --seeds 4 --seed-offset 2000
i=0; for spec in "0 5" "5 4" "9 4" "13 4"; do set -- $spec; python3 "$BAT" --oracle "$OR" --port "$CLI" --out "$EV/f-full-$i" --tier full --selectors e00,e01,e05,e09 --seeds $2 --seed-offset $1; i=$((i+1)); done
i=0; for spec in "0 13" "13 13" "26 13" "39 13" "52 13" "65 12"; do set -- $spec; python3 "$BAT" --oracle "$OR" --port "$CLI" --out "$EV/f-d77-$i" --tier full --selectors e00,e01,e05,e09 --seeds $2 --seed-offset $1; i=$((i+1)); done
for f in f-hold f-fresh f-full-0 f-full-1 f-full-2 f-full-3 f-d77-0 f-d77-1 f-d77-2 f-d77-3 f-d77-4 f-d77-5; do
  python3 -c "import json;d=json.load(open('$EV/$f/summary.json'));print('$f',d['cells'],d['fail_cells'],d.get('buckets',{}))" || echo "$f-FORENSICS-RUN-FAIL"
done
echo "== tiers end $(date -u +%Y-%m-%dT%H:%M:%SZ) =="
uptime
ls "$EV"
