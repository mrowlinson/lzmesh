#!/bin/bash
# p14-struct smoke: base-vs-new byte-compare + new roundtrip (Air).
cd /tmp/p14struct || exit 1
fail=0
for f in port/bench/corpus/text-256k.bin port/bench/corpus/mixed-128k.bin port/bench/corpus/zeros-64k.bin; do
  for lv in e00 e01 e05 e09; do
    ./port/port_cli enc $lv < $f > /tmp/p14struct/smoke-b.bin 2>/dev/null; brc=$?
    ./port-new/port_cli enc $lv < $f > /tmp/p14struct/smoke-n.bin 2>/dev/null; nrc=$?
    if [ $brc -ne $nrc ]; then echo "RC-DIFF $f $lv base=$brc new=$nrc"; fail=1; continue; fi
    if [ $brc -eq 0 ] && ! cmp -s /tmp/p14struct/smoke-b.bin /tmp/p14struct/smoke-n.bin; then echo "BYTES-DIFF $f $lv"; fail=1; continue; fi
    if [ $nrc -eq 0 ]; then
      ./port-new/port_cli dec x < /tmp/p14struct/smoke-n.bin > /tmp/p14struct/smoke-rt.bin 2>/dev/null
      if ! cmp -s $f /tmp/p14struct/smoke-rt.bin; then echo "RT-FAIL $f $lv"; fail=1; continue; fi
    fi
    echo "OK $f $lv rc=$nrc"
  done
done
# small inputs (d1/slow paths): sizes 0,1,2,4,10,41,62,63,80,1000 + shapes
python3 -c "
import random
r = random.Random(42)
alpha = b'etaoin shrdluETAOIN0123456789.,'
open('/tmp/p14struct/sm-t.bin','wb').write(bytes(r.choice(alpha) for _ in range(1000)))
open('/tmp/p14struct/sm-a.bin','wb').write(bytes((i*37)%251+1 for i in range(1000)))
z = bytearray(1000)
for i in r.sample(range(1000), 5): z[i] = r.randrange(1,256)
open('/tmp/p14struct/sm-s.bin','wb').write(bytes(z))
"
for f in /tmp/p14struct/sm-t.bin /tmp/p14struct/sm-a.bin /tmp/p14struct/sm-s.bin; do
  for n in 0 1 2 4 10 41 62 63 80 200 1000; do
    head -c $n $f > /tmp/p14struct/sm-in.bin 2>/dev/null
    for lv in e01 e05 e09; do
      ./port/port_cli enc $lv < /tmp/p14struct/sm-in.bin > /tmp/p14struct/smoke-b.bin 2>/dev/null; brc=$?
      ./port-new/port_cli enc $lv < /tmp/p14struct/sm-in.bin > /tmp/p14struct/smoke-n.bin 2>/dev/null; nrc=$?
      if [ $brc -ne $nrc ]; then echo "RC-DIFF small $(basename $f):$n $lv base=$brc new=$nrc"; fail=1; continue; fi
      if [ $brc -eq 0 ] && ! cmp -s /tmp/p14struct/smoke-b.bin /tmp/p14struct/smoke-n.bin; then echo "BYTES-DIFF small $(basename $f):$n $lv"; fail=1; fi
    done
  done
done
echo "SMOKE-DONE fail=$fail"
