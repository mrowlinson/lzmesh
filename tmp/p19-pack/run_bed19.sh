#!/bin/bash
# p19-pack Air bed run: build bed port, 12 bench cells + synthetic sweep,
# BED-P19 lines + bed==base bytes on every cell.
cd /tmp/p19pack || exit 1
rm -rf port-bed && cp -r port port-bed
python3 bed_p19_pack.py port-bed/src/lzmesh_enc.c || exit 1
touch port-bed/src/lzmesh_enc.c && sleep 1
(cd port-bed && make clean >/dev/null 2>&1; make > /tmp/p19pack/build-bed.log 2>&1) || { echo BED-BUILD-FAIL; tail -20 /tmp/p19pack/build-bed.log; exit 1; }
strings -a port-bed/port_cli | grep -q "BED-P19" || { echo BED-STALE-BINARY; exit 1; }
echo BED-BUILD-OK warn=$(grep -ci warning /tmp/p19pack/build-bed.log)
: > bed19.txt
onecell() { # $1=tag $2=input $3=level
  tag=$1; f=$2; lv=$3
  ./port/port_cli enc $lv < $f > bed-base.bin 2>/dev/null; brc=$?
  ./port-bed/port_cli enc $lv < $f > bed-new.bin 2>bed-stderr.txt; nrc=$?
  if [ $brc -ne $nrc ]; then echo "$tag RC-DIFF base=$brc bed=$nrc" | tee -a bed19.txt; return; fi
  if [ $brc -eq 0 ] && ! cmp -s bed-base.bin bed-new.bin; then echo "$tag BYTES-DIFF" | tee -a bed19.txt; return; fi
  echo -n "$tag rc=$nrc " | tee -a bed19.txt; tr '\n' ' ' < bed-stderr.txt | tee -a bed19.txt; echo | tee -a bed19.txt
}
for f in port/bench/corpus/text-256k.bin port/bench/corpus/mixed-128k.bin port/bench/corpus/zeros-64k.bin; do
  for lv in e00 e01 e05 e09; do
    onecell "$(basename $f .bin)-$lv" "$f" "$lv"
  done
done
# synthetic sweep: shapes x sizes x selectors
python3 - "$PWD" <<'EOF'
import random, sys, os
root = sys.argv[1]
os.makedirs(root + "/bedcorp", exist_ok=True)
alpha = b"etaoin shrdluETAOIN0123456789.,"
def gen(shape, n, seed):
    r = random.Random(seed)
    if shape == "sparse":
        b = bytearray(n)
        for i in r.sample(range(n), min(5, n)):
            b[i] = r.randrange(1, 256)
        return bytes(b)
    if shape == "alphabet":
        return bytes((i * 37 + seed) % 251 + 1 for i in range(n))
    if shape == "zeros":
        return bytes(n)
    return bytes(r.choice(alpha) for _ in range(n))
for shape in ("textlike", "alphabet", "sparse", "zeros"):
    for n in (64, 1024, 16384, 65536, 262144):
        for seed in (1, 2):
            p = f"{root}/bedcorp/{shape}-{n}-s{seed}.bin"
            if not os.path.exists(p):
                open(p, "wb").write(gen(shape, n, seed * 7919 + n))
print("BEDCORP-OK")
EOF
for f in bedcorp/*.bin; do
  for lv in e01 e05 e09; do
    onecell "sw-$(basename $f .bin)-$lv" "$f" "$lv"
  done
done
echo BED-DONE fails=$(grep -c "DIFF" bed19.txt || true)
