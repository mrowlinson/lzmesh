#!/bin/bash
# P14-F2SITES Air bed run. Layout under S=/tmp/p14f2sites:
#   base.tgz (git-archive of base), f2bed.py, oraclegate.py (shipped from local)
#   base/ (extracted repo) port/ (base build) port-bed/ (bed build)
# Sequential + light (dev-class load; never run during an active timing slot).
S=/tmp/p14f2sites
fail=0
echo "== setup =="
mkdir -p "$S"
rm -rf "$S/base" "$S/port" "$S/port-bed"
mkdir -p "$S/base"
tar xzf "$S/base.tgz" -C "$S/base" || { echo "UNTAR-FAIL"; exit 1; }
cp -r "$S/base/port" "$S/port"
cp -r "$S/base/port" "$S/port-bed"
echo "== build base =="
(cd "$S/port" && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_dec.o src/lzmesh_dec.c \
  && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_enc.o src/lzmesh_enc.c \
  && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/port_cli.o src/port_cli.c \
  && cc -O2 -std=c11 -Wall -Wextra -Iinclude -o port_cli src/lzmesh_dec.o src/lzmesh_enc.o src/port_cli.o) >"$S/build-base.log" 2>&1 || { echo "BASE-BUILD-FAIL"; tail -5 "$S/build-base.log"; fail=1; }
echo "== stock asm =="
(cd "$S/port" && cc -O2 -std=c11 -Wall -Wextra -Iinclude -S -o "$S/enc-stock.s" src/lzmesh_enc.c) >"$S/build-asm.log" 2>&1 || { echo "ASM-FAIL"; fail=1; }
echo "== patch+build bed =="
python3 "$S/f2bed.py" "$S/port-bed" >"$S/patch-bed.log" 2>&1 || { echo "PATCH-FAIL"; cat "$S/patch-bed.log"; fail=1; }
cat "$S/patch-bed.log"
(cd "$S/port-bed" && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_dec.o src/lzmesh_dec.c \
  && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_enc.o src/lzmesh_enc.c \
  && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/port_cli.o src/port_cli.c \
  && cc -O2 -std=c11 -Wall -Wextra -Iinclude -o port_cli src/lzmesh_dec.o src/lzmesh_enc.o src/port_cli.o) >"$S/build-bed.log" 2>&1 || { echo "BED-BUILD-FAIL"; tail -5 "$S/build-bed.log"; fail=1; }
echo "== oracle gate =="
clang -O2 -o "$S/oracle_probe" "$S/base/port/tests/battery/oracle_probe.c" >"$S/build-oracle.log" 2>&1 || { echo "ORACLE-BUILD-FAIL"; fail=1; }
python3 "$S/oraclegate.py" "$S/oracle_probe" "$S/port/bench/corpus" "$S/oracle-f2sites.pinned" >"$S/oracle-gate.log" 2>&1
cat "$S/oracle-gate.log"
if [ -f /tmp/p14-s3huff/oracle-air.pinned ]; then
  if cmp -s "$S/oracle-f2sites.pinned" /tmp/p14-s3huff/oracle-air.pinned; then echo "ORACLE-VENUE IDENT-vs-s3huff-pin"; else echo "ORACLE-VENUE DIFF-vs-s3huff-pin"; fi
else
  echo "ORACLE-VENUE no-s3huff-pin-yet"
fi
echo "== bed cells =="
run() {
  lv=$1; in=$2; tag=$3
  "$S/port/port_cli" enc "$lv" < "$in" > /tmp/p14f2-bed-base.out 2>/dev/null
  LZMESH_F2BED=1 "$S/port-bed/port_cli" enc "$lv" < "$in" > /tmp/p14f2-bed-new.out 2>/tmp/p14f2-bed.err
  bed=$(cat /tmp/p14f2-bed.err)
  if cmp -s /tmp/p14f2-bed-base.out /tmp/p14f2-bed-new.out; then id=IDENT; else id=DIFF; fail=1; fi
  echo "$tag $lv $id $bed"
}
run e09 "$S/port/bench/corpus/text-256k.bin" text256
run e09 "$S/port/bench/corpus/mixed-128k.bin" mixed128
run e09 "$S/port/bench/corpus/zeros-64k.bin" zeros64
run e05 "$S/port/bench/corpus/text-256k.bin" text256
run e05 "$S/port/bench/corpus/mixed-128k.bin" mixed128
head -c 65536 "$S/port/bench/corpus/text-256k.bin" > /tmp/p14f2-bed-t64.bin
run e09 /tmp/p14f2-bed-t64.bin text64
echo "BED-DONE fail=$fail"
