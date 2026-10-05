#!/bin/sh
# bytes-gate.sh: bytes-gate one enc vehicle vs base (IDENT + units + smoke, local-oracle).
# usage: bytes-gate.sh <arm> <enc.c>   (run from worktree root; outputs scratch-flex6/gate-<arm>/)
# IDENT: cli enc outputs md5-identical base-vs-arm on corpus x selectors.
# units: test_roundtrip + test_api_contract built against arm. smoke: smoke_cli.sh on arm cli.
set -u
WT=/Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-flex6
ARM=${1:?usage}; ENC=$2
case $ENC in /*) ;; *) ENC=$WT/$ENC;; esac
G=$WT/scratch-flex6/gate-$ARM
C="cc -O2 -std=c11 -Wall -Wextra -I$WT/port/include"
rm -rf "$G"; mkdir -p "$G/work"
fail=0
$C -c -o $G/enc-base.o $WT/port/src/lzmesh_enc.c 2>$G/warn-base.log || { echo "FAIL base build"; exit 1; }
$C -c -o $G/enc-arm.o "$ENC" 2>$G/warn-arm.log || { echo "FAIL arm build"; exit 1; }
$C -c -o $G/dec.o $WT/port/src/lzmesh_dec.c 2>>$G/warn-base.log || exit 1
$C -o $G/cli-base $G/enc-base.o $G/dec.o $WT/port/src/port_cli.c 2>>$G/warn-base.log || exit 1
$C -o $G/cli-arm $G/enc-arm.o $G/dec.o $WT/port/src/port_cli.c 2>>$G/warn-arm.log || exit 1
echo "warn-base=$(grep -c warning $G/warn-base.log) warn-arm=$(grep -c warning $G/warn-arm.log)"
for cb in mixed-128k.bin text-256k.bin zeros-64k.bin; do
  for s in e00 e01 e05 e09; do
    $G/cli-base enc $s < $WT/port/bench/corpus/$cb > $G/work/base-$s-$cb.out 2>$G/work/err.log || { echo "FAIL base enc $s $cb"; fail=1; continue; }
    $G/cli-arm enc $s < $WT/port/bench/corpus/$cb > $G/work/arm-$s-$cb.out 2>>$G/work/err.log || { echo "FAIL arm enc $s $cb"; fail=1; continue; }
    if cmp -s $G/work/base-$s-$cb.out $G/work/arm-$s-$cb.out; then
      echo "IDENT $s $cb $(md5 -q $G/work/arm-$s-$cb.out)"
    else
      echo "DIFF $s $cb"; fail=1
    fi
  done
done
# roundtrip arm outputs through arm dec (all must decode to corpus EXACT)
for cb in mixed-128k.bin text-256k.bin zeros-64k.bin; do
  for s in e00 e01 e05 e09 e05; do :; done
  DECODE_SIZE=300000 $G/cli-arm dec e05 < $G/work/arm-e05-$cb.out > $G/work/rt-$cb 2>/dev/null
  if cmp -s $G/work/rt-$cb $WT/port/bench/corpus/$cb; then echo "RT-OK e05 $cb"; else echo "RT-FAIL e05 $cb"; fail=1; fi
done
# units vs arm objects
$C -o $G/test_roundtrip $G/enc-arm.o $G/dec.o $WT/tests/test_roundtrip.c 2>>$G/warn-arm.log && $G/test_roundtrip > $G/units-roundtrip.log 2>&1 && echo "UNITS roundtrip rc0" || { echo "UNITS roundtrip FAIL"; fail=1; }
$C -o $G/test_api $G/enc-arm.o $G/dec.o $WT/tests/test_api_contract.c 2>>$G/warn-arm.log && $G/test_api > $G/units-api.log 2>&1 && echo "UNITS api rc0" || { echo "UNITS api FAIL"; fail=1; }
# smoke on arm cli
sh $WT/tests/smoke_cli.sh $G/cli-arm $G/work/smoke > $G/smoke.log 2>&1 && echo "SMOKE rc0 ($(grep -c PASS $G/smoke.log) PASS)" || { echo "SMOKE FAIL"; fail=1; }
echo "GATE-$ARM fail=$fail"
exit $fail
