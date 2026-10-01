#!/bin/sh
# p29-mf Air gate: oracle-gate + build/units/FULL/HOLD/FRESH x4 + gated n=70 x3.
# Protocol v2 (bench/run_gated.sh), load-gated, 120s cool-down between A/B pairs.
# Exit 0 = all gates ran (verdicts in output); exit 10 = oracle-gate failed.
set -u
cd "$(dirname "$0")"
echo "=== ENV $(date -u +%FT%TZ) ==="
hostname; uptime; sysctl -n hw.ncpu; sw_vers -productVersion 2>/dev/null
cc --version 2>&1 | head -1; python3 --version
echo "=== ORACLE-GATE (12 pinned cells) ==="
i=0; pass=0
for f in base/bench/corpus/mixed-128k.bin base/bench/corpus/text-256k.bin base/bench/corpus/zeros-64k.bin; do
  for sel in 0xE00 0xE01 0xE05 0xE09; do
    i=$((i+1))
    got=$(./oracle_probe enc $sel < $f 2>/dev/null | shasum -a 256 | cut -d' ' -f1)
    want=$(sed -n "${i}p" oracle-pins.txt)
    if [ "$got" = "$want" ]; then pass=$((pass+1)); else echo "ORACLE-DIV cell$i $f $sel got=$got want=$want"; fi
  done
done
echo "ORACLE-GATE $pass/12"
[ "$pass" = "12" ] || exit 10
for v in base a1 a12 a123; do
  echo "=== BUILD $v ==="
  (cd $v && make liblzmesh.a port_cli bench/bench > build.log 2>&1; echo "build-rc=$? warn=$(grep -ci warn build.log)")
  echo "=== UNIT $v default ==="
  (cd $v && make unit > unit.log 2>&1; echo "unit-rc=$? pass=$(grep -cE '^PASS' unit.log)")
  echo "=== UNIT $v scalar ==="
  (cd $v && touch src/lzmesh_enc.c && LZMESH_SCALAR=1 make unit > unit-scalar.log 2>&1; echo "unit-rc=$? pass=$(grep -cE '^PASS' unit-scalar.log)"; touch src/lzmesh_enc.c && make liblzmesh.a port_cli bench/bench > /dev/null 2>&1)
done
for v in base a1 a12 a123; do
  echo "=== FULL $v ==="
  (cd $v && python3 tests/battery/battery.py --oracle ../oracle_probe --port ./port_cli --out results-full --tier full --seeds 17 --seed-offset 0 --selectors e00,e01,e05,e09 > full.log 2>&1; python3 -c "import json;s=json.load(open('results-full/summary.json'));print('FULL-$v',s.get('cells'),s.get('fail_cells'),s.get('seconds'))")
  echo "=== HOLD $v ==="
  (cd $v && python3 tests/battery/battery.py --oracle ../oracle_probe --port ./port_cli --out results-hold --tier full --seeds 4 --seed-offset 17 --selectors e00,e01,e05,e09 > hold.log 2>&1; python3 -c "import json;s=json.load(open('results-hold/summary.json'));print('HOLD-$v',s.get('cells'),s.get('fail_cells'),s.get('seconds'))")
  echo "=== FRESH $v ==="
  (cd $v && python3 tests/battery/battery.py --oracle ../oracle_probe --port ./port_cli --out results-fresh --tier full --seeds 4 --seed-offset 21 --selectors e00,e01,e05,e09 > fresh.log 2>&1; python3 -c "import json;s=json.load(open('results-fresh/summary.json'));print('FRESH-$v',s.get('cells'),s.get('fail_cells'),s.get('seconds'))")
done
echo "=== NEWDIFF FULL ==="; python3 newdiff.py base/results-full/findings.jsonl a1/results-full/findings.jsonl a12/results-full/findings.jsonl a123/results-full/findings.jsonl
echo "=== NEWDIFF HOLD ==="; python3 newdiff.py base/results-hold/findings.jsonl a1/results-hold/findings.jsonl a12/results-hold/findings.jsonl a123/results-hold/findings.jsonl
echo "=== NEWDIFF FRESH ==="; python3 newdiff.py base/results-fresh/findings.jsonl a1/results-fresh/findings.jsonl a12/results-fresh/findings.jsonl a123/results-fresh/findings.jsonl
for pair in a1 a12 a123; do
  echo "=== COOLDOWN 120s before ab-base-$pair ==="; sleep 120
  echo "=== AB base-vs-$pair n=70 ==="
  BENCH_RUNS=10 BENCH_REPS=7 sh base/bench/run_gated.sh --ab ab-base-$pair base/bench/bench $pair/bench/bench base/bench/corpus/mixed-128k.bin base/bench/corpus/text-256k.bin base/bench/corpus/zeros-64k.bin 2>&1 | tail -3
  python3 base/bench/cmp.py ab-base-$pair/bbase ab-base-$pair/bnew > cmp-base-$pair.txt 2>&1; echo "cmp-rc=$?"
  cat cmp-base-$pair.txt
done
echo "=== ALLDONE $(date -u +%FT%TZ) ==="
