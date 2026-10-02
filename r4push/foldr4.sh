#!/bin/bash
# foldr4.sh: r4-push README fold. Build lane-4 tip (R4 dual ship:
# decres replay-fast-loop + enc5 C3-7B-peek-fuse) + gated port-vs-Apple
# comparison (same corpus/levels as P30 numbers: 3 corpus x 0/1/5/9,
# n=70 single-mode back-to-back) + PGO --ab + 12-cell byte check.
# Runs in ~/Projects/LZMESH-jobs on MacBookAir (easy-ssh submit).
# Evidence: r2push-ev/ (job log, byte tables, gated TSVs, cmp txts).
set -u
J=$(pwd)
ST=$J/r4push
EV=$J/r4push-ev
P=$J/port
LOG=$EV/job-foldr2.log
mkdir -p "$EV"
exec >"$LOG" 2>&1
echo "== foldr4 start $(date -u +%Y-%m-%dT%H:%M:%SZ) =="
uptime
sysctl -n hw.ncpu 2>/dev/null
sw_vers -productVersion 2>/dev/null
cc --version 2>/dev/null | head -n 1
echo "EXPECT_SHA=r4-land-union"
echo "EXPECT_ENC_MD5=f4cc2699542c45548918d829d67b01c3"
echo "EXPECT_DEC_MD5=5fa2dea518009c8d8fd075109ccf2aaf"
md5 "$P/src/lzmesh_enc.c" "$P/src/lzmesh_dec.c"
[ "$(md5 -q "$P/src/lzmesh_enc.c")" = "f4cc2699542c45548918d829d67b01c3" ] || { echo TREE-PIN-FAIL-HALT-enc; exit 1; }
[ "$(md5 -q "$P/src/lzmesh_dec.c")" = "5fa2dea518009c8d8fd075109ccf2aaf" ] || { echo TREE-PIN-FAIL-HALT-dec; exit 1; }
echo TREE-PIN-OK

echo "== corpus pins =="
(cd "$P" && python3 bench/mkcorpus.py --check bench/corpus) && echo CORPUS-PIN-OK

echo "== build bench + port_cli (warnings fatal) =="
(cd "$P" && make bench port_cli > "$EV/build-port.log" 2>&1; echo "build-port rc=$?")
grep -ci "warning" "$EV/build-port.log" | xargs -I{} echo "port-warnings={}"
echo "== build oracle_probe =="
cc -O2 -o "$EV/oracle_probe" "$P/tests/battery/oracle_probe.c" && echo BUILD-ORACLE-OK

echo "== oracle-gate 24/24 (in-tree pinned) =="
python3 "$P/bench/air/oraclegate.py" "$EV/oracle_probe" "$P/bench/corpus" "$EV/oracle-now.bin"
if cmp -s "$EV/oracle-now.bin" "$P/bench/air/oracle-air.pinned"; then echo ORACLE-GATE-24/24-PASS; else echo ORACLE-GATE-FAIL-HALT; exit 1; fi

echo "== 12-cell byte check port-vs-Apple (+ cross-decode both ways) =="
: > "$EV/bytes12.txt"
for corp in text-256k mixed-128k zeros-64k; do
  case $corp in text-256k) f="$P/bench/corpus/text-256k.bin"; n=262144;; mixed-128k) f="$P/bench/corpus/mixed-128k.bin"; n=131072;; *) f="$P/bench/corpus/zeros-64k.bin"; n=65536;; esac
  for lv in e00 e01 e05 e09; do
    "$P/port_cli" enc $lv < "$f" > "$EV/p.bin" 2>"$EV/p.err"; prc=$?
    "$EV/oracle_probe" enc $lv < "$f" > "$EV/a.bin" 2>"$EV/a.err"; arc=$?
    ps=$(wc -c < "$EV/p.bin"); as=$(wc -c < "$EV/a.bin")
    if [ $prc -ne 0 ] || [ $arc -ne 0 ]; then st="ENC-FAIL p=$prc a=$arc";
    elif cmp -s "$EV/p.bin" "$EV/a.bin"; then st="IDENT";
    else st="DIV@$(cmp "$EV/p.bin" "$EV/a.bin" 2>&1 | head -n 1)"; fi
    DECODE_SIZE=$n "$P/port_cli" dec $lv < "$EV/a.bin" > "$EV/pa.bin" 2>/dev/null; x1=$?
    DECODE_SIZE=$n "$EV/oracle_probe" dec $lv < "$EV/p.bin" > "$EV/ap.bin" 2>/dev/null; x2=$?
    xok="X-FAIL($x1/$x2)"; [ $x1 -eq 0 ] && [ $x2 -eq 0 ] && cmp -s "$EV/pa.bin" "$f" && cmp -s "$EV/ap.bin" "$f" && xok="X-OK"
    printf "%s %s p=%s a=%s %s %s\n" "$corp" "$lv" "$ps" "$as" "$st" "$xok" | tee -a "$EV/bytes12.txt"
  done
done
echo "IDENT-cells: $(grep -c IDENT "$EV/bytes12.txt")/12  X-OK: $(grep -c X-OK "$EV/bytes12.txt")/12"

echo "== quiet-wait (load1 < 4, 5 tries x 120s) + cool-down 60s =="
tries=0
while [ $tries -lt 5 ]; do
  l1=$(uptime | sed -e 's/.*load averages*:[[:space:]]*//' -e 's/,//g' | awk '{print $1}')
  echo "try $tries load1=$l1 $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  if awk -v l="$l1" 'BEGIN{exit !(l < 4.0)}'; then break; fi
  tries=$((tries+1)); sleep 120
done
uptime; sleep 60; uptime
CORPUS="$P/bench/corpus/text-256k.bin $P/bench/corpus/mixed-128k.bin $P/bench/corpus/zeros-64k.bin"

echo "== fold port (single n=70) =="
uptime
cd "$P"
BENCH_RUNS=10 BENCH_REPS=7 sh bench/run_gated.sh "$EV/gated-port" ./bench/bench $CORPUS
echo "fold-port rc=$?"
echo "== fold apple back-to-back (single n=70, stdio-pipe floor) =="
uptime
ORACLE_PROBE="$EV/oracle_probe" BENCH_RUNS=10 BENCH_REPS=7 sh bench/run_gated.sh "$EV/gated-apple" ./bench/oracle-bench.py $CORPUS
echo "fold-apple rc=$?"
uptime
python3 bench/cmp.py "$EV/gated-port" "$EV/gated-apple" | tee "$EV/cmp-port-vs-apple.txt"

echo "== PGO build + 12-cell byte check =="
(cd "$P" && make pgo > "$EV/build-pgo.log" 2>&1; echo "build-pgo rc=$?")
grep -ci "warning" "$EV/build-pgo.log" | xargs -I{} echo "pgo-warnings={}"
: > "$EV/pgobytes12.txt"
for corp in text-256k mixed-128k zeros-64k; do
  case $corp in text-256k) f="$P/bench/corpus/text-256k.bin";; mixed-128k) f="$P/bench/corpus/mixed-128k.bin";; *) f="$P/bench/corpus/zeros-64k.bin";; esac
  for lv in e00 e01 e05 e09; do
    "$P/port_cli" enc $lv < "$f" > "$EV/n.bin" 2>/dev/null
    "$P/build-pgo/port_cli" enc $lv < "$f" > "$EV/g.bin" 2>/dev/null
    cmp -s "$EV/n.bin" "$EV/g.bin" && echo "$corp $lv IDENT" >> "$EV/pgobytes12.txt" || echo "$corp $lv DIV" >> "$EV/pgobytes12.txt"
  done
done
echo "PGO-IDENT: $(grep -c IDENT "$EV/pgobytes12.txt")/12"

echo "== PGO --ab interleaved n=70 =="
uptime
BENCH_RUNS=10 BENCH_REPS=7 sh bench/run_gated.sh --ab "$EV/gated-pgoab" ./bench/bench ./build-pgo/bench $CORPUS
echo "pgoab rc=$?"
python3 bench/cmp.py "$EV/gated-pgoab/bbase" "$EV/gated-pgoab/bnew" | tee "$EV/cmp-pgo.txt"

echo "== foldr4 end $(date -u +%Y-%m-%dT%H:%M:%SZ) =="
uptime
ls -la "$EV" | head -n 30
