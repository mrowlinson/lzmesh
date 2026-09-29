#!/bin/bash
# P13-SPANFUSE F1 bed run (Air, /tmp/p13span). Bed binary must be IDENT to base.
S=/tmp/p13span
fail=0
run() {
  lv=$1; in=$2; tag=$3
  $S/port/port_cli enc "$lv" < "$in" > /tmp/p13span-bed-base.out 2>/dev/null
  LZMESH_SPANBED=1 $S/port-bed/port_cli enc "$lv" < "$in" > /tmp/p13span-bed-new.out 2>/tmp/p13span-bed.err
  bed=$(cat /tmp/p13span-bed.err)
  if cmp -s /tmp/p13span-bed-base.out /tmp/p13span-bed-new.out; then id=IDENT; else id=DIFF; fail=1; fi
  echo "$tag $lv $id $bed"
}
run e09 $S/port/bench/corpus/text-256k.bin text256
run e09 $S/port/bench/corpus/mixed-128k.bin mixed128
run e09 $S/port/bench/corpus/zeros-64k.bin zeros64
run e05 $S/port/bench/corpus/text-256k.bin text256
run e05 $S/port/bench/corpus/mixed-128k.bin mixed128
head -c 65536 $S/port/bench/corpus/text-256k.bin > /tmp/p13span-bed-t64.bin
run e09 /tmp/p13span-bed-t64.bin text64
echo "BED-DONE fail=$fail"
