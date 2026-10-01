#!/bin/sh
# p21 job1: build + smoke + census + micro + disasm + knee (Air, pinned).
# Runs in ~/Projects/LZMESH-jobs (easy-ssh sync root). Bed files in p21parse/.
# Evidence: p21parse/job1.log + *.tsv + *.e09 + counts. Timed arms pinned.
set -u
J=$(pwd)
B=$J/p21parse
PIN="taskpolicy -t 0 -l 0"
CC="cc -O2 -std=c11"
LOG=$B/job1.log
exec >$LOG 2>&1
echo "== job1 start $(date) =="
uptime
echo "== build stock =="
$CC -Iport/include -o $B/port_cli port/src/lzmesh_enc.c port/src/lzmesh_dec.c port/src/port_cli.c && echo BUILD-OK
echo "== smoke: text-256k e09 size + roundtrip =="
$B/port_cli enc e09 < port/bench/corpus/text-256k.bin > $B/smoke.e09
wc -c < $B/smoke.e09
$B/port_cli dec e09 < $B/smoke.e09 > $B/smoke.dec
cmp port/bench/corpus/text-256k.bin $B/smoke.dec && echo ROUNDTRIP-OK
echo "== census build (mkcount) =="
python3 $B/mkcount.py
echo "== census gate: p21count bytes == port_cli bytes =="
for f in text-256k; do
  $B/p21count enc e09 < port/bench/corpus/$f.bin > $B/c-$f.e09
  $B/port_cli enc e09 < port/bench/corpus/$f.bin > $B/s-$f.e09
  cmp $B/c-$f.e09 $B/s-$f.e09 && echo GATE-OK-$f
done
head -c 262144 /dev/zero > $B/zeros-256k.bin
python3 -c "import random;random.seed(12345);open('$B/rand-256k.bin','wb').write(bytes(random.randrange(256) for _ in range(262144)))"
for f in zeros-256k rand-256k; do
  $B/p21count enc e09 < $B/$f.bin > $B/c-$f.e09
  $B/port_cli enc e09 < $B/$f.bin > $B/s-$f.e09
  cmp $B/c-$f.e09 $B/s-$f.e09 && echo GATE-OK-$f
done
echo "== census runs =="
for spec in "text-256k.bin e09" "zeros-256k.bin e09" "rand-256k.bin e09"; do
  set -- $spec
  if [ -f port/bench/corpus/$1 ]; then IN=port/bench/corpus/$1; else IN=$B/$1; fi
  LZMESH_COUNT=$B/count-$1-$2.tsv $B/p21count enc $2 < $IN > /dev/null
  echo "--- count-$1-$2:"; cat $B/count-$1-$2.tsv
done
LZMESH_COUNT=$B/count-text-256k.bin-e05.tsv $B/p21count enc e05 < port/bench/corpus/text-256k.bin > /dev/null
echo "--- count-text-256k.bin-e05:"; cat $B/count-text-256k.bin-e05.tsv
echo "== micro =="
$CC -o $B/micro $B/micro.c && echo MICRO-BUILD-OK
$PIN $B/micro | tee $B/micro.tsv
echo "== disasm E5/S5 static =="
$CC -Iport/include -c -o $B/lzmesh_enc.o port/src/lzmesh_enc.c
otool -tv $B/lzmesh_enc.o > $B/enc_dis.txt
F=$B/enc_dis.txt
echo "mul-xN(64-bit): $(grep -cE '	mul	x' $F)"
echo "madd-xN: $(grep -cE '	madd	x' $F)"
echo "crc32: $(grep -c crc32 $F)"
echo "umulh/smulh: $(grep -cE 'umulh|smulh' $F)"
grep -E '	mul	x' "$F" | head -n 5
echo "== cool-down 60s =="
uptime; sleep 60; uptime
echo "== knee =="
$CC -Iport/include -o $B/knee $B/knee.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c && echo KNEE-BUILD-OK
cd $B && $PIN ./knee ../port/bench/corpus/text-256k.bin | tee knee.tsv; cd $J
echo "== job1 end $(date) =="
uptime
