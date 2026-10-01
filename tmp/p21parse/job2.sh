#!/bin/sh
# p21 job2: micro2 + zrev + e05one + ablations (Air, pinned). NON-GATE timing
# for V-variants (bytes intentionally diverge except V0); micro/zrev/e05 gated.
set -u
J=$(pwd)
B=$J/p21parse
PIN="taskpolicy -t 0 -l 0"
CC="cc -O2 -std=c11"
LOG=$B/job2.log
exec >$LOG 2>&1
echo "== job2 start $(date) =="
uptime
[ -f $B/smoke.e09 ] || $B/port_cli enc e09 < port/bench/corpus/text-256k.bin > $B/smoke.e09
$CC -Iport/include -o $B/micro2 $B/micro2.c && echo MICRO2-BUILD-OK
$PIN $B/micro2 | tee $B/micro2.tsv
$CC -Iport/include -o $B/zrev $B/zrev.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c && echo ZREV-BUILD-OK
$PIN $B/zrev $B/zeros-256k.bin | tee $B/zrev.tsv
$CC -Iport/include -o $B/e05one $B/e05one.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c && echo E05-BUILD-OK
$PIN $B/e05one port/bench/corpus/text-256k.bin | tee $B/e05one.tsv
echo "== ablations build =="
python3 $B/mkablate.py
echo "== cool-down 30s =="
uptime; sleep 30; uptime
echo "== ablations timing (pinned, text-256k e09) =="
for v in V0 Vnoext Vnorep Vnolazy Vnoh1; do
  $PIN $B/vtime-$v port/bench/corpus/text-256k.bin $B/abl-$v.e09 | tee $B/vtime-$v.tsv
  if cmp -s $B/abl-$v.e09 $B/smoke.e09; then echo "$v IDENT-vs-stock"; else echo "$v DIVERGE-vs-stock"; fi
done
echo "== job2 end $(date) =="
uptime
