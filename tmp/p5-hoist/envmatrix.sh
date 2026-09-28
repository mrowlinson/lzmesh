#!/bin/sh
# p5-hoist env matrix: base vs new bytes+exit+stderr identical under gate env.
set -u
P=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p5-hoist/port
BASE=$P/tmp/p5-hoist/basebuild/port/port_cli
NEW=$P/port_cli
D=$P/tmp/p5-hoist/envmatrix
mkdir -p "$D"
pass=0; fail=0
run() { # name level input env...
  name=$1; level=$2; input=$3; shift 3
  # shellcheck disable=SC2086
  env -i $1 ${2:-} ${3:-} ${4:-} ${5:-} $BASE enc "$level" < "$input" > "$D/$name.b.out" 2> "$D/$name.b.err"; brc=$?
  env -i $1 ${2:-} ${3:-} ${4:-} ${5:-} $NEW enc "$level" < "$input" > "$D/$name.n.out" 2> "$D/$name.n.err"; nrc=$?
  if [ $brc -eq $nrc ] && cmp -s "$D/$name.b.out" "$D/$name.n.out" && cmp -s "$D/$name.b.err" "$D/$name.n.err"; then
    pass=$((pass+1)); echo "PASS $name"
  else
    fail=$((fail+1)); echo "FAIL $name rc=$brc/$nrc out=$(cmp -s "$D/$name.b.out" "$D/$name.n.out" && echo same || echo DIFF) err=$(cmp -s "$D/$name.b.err" "$D/$name.n.err" && echo same || echo DIFF)"
  fi
}
T=$P/tmp/p5-hoist/in-text32k.bin; M=$P/tmp/p5-hoist/in-mixed32k.bin; Z=$P/tmp/p5-hoist/in-zeros4k.bin
E="PATH=/usr/bin:/bin"
run clean-e09-t e09 "$T" "$E"
run clean-e09-m e09 "$M" "$E"
run clean-e09-z e09 "$Z" "$E"
run f2-e09-t e09 "$T" "$E" "LZMESH_F2_KEYED=1"
run f2-e09-m e09 "$M" "$E" "LZMESH_F2_KEYED=1"
run f3-e09-t e09 "$T" "$E" "LZMESH_F3_STOREG=1"
run f3-e09-m e09 "$M" "$E" "LZMESH_F3_STOREG=1"
run tc1-e09-t e09 "$T" "$E" "LZMESH_VEB_TC=1"
run tc2-e09-t e09 "$T" "$E" "LZMESH_VEB_TC=2"
run tc4-e09-t e09 "$T" "$E" "LZMESH_VEB_TC=4"
run tc6-e09-t e09 "$T" "$E" "LZMESH_VEB_TC=6"
run tc7-e09-m e09 "$M" "$E" "LZMESH_VEB_TC=7"
run tcempty-e09-t e09 "$T" "$E" "LZMESH_VEB_TC="
run ns-e09-t e09 "$T" "$E" "LZMESH_VEB_NOSTORE=10,20,300"
run ns-e09-m e09 "$M" "$E" "LZMESH_VEB_NOSTORE=1,2,3"
run nsempty-e09-t e09 "$T" "$E" "LZMESH_VEB_NOSTORE="
run slot5-e09-t e09 "$T" "$E" "LZMESH_I5_SLOT=5"
run slotempty-e09-t e09 "$T" "$E" "LZMESH_I5_SLOT="
run slot0-e09-m e09 "$M" "$E" "LZMESH_I5_SLOT=0"
run tctrace-e09-t e09 "$T" "$E" "LZMESH_VEB_TC=6" "LZMESH_VEB_TCTRACE=1"
run combo-e09-t e09 "$T" "$E" "LZMESH_F2_KEYED=1" "LZMESH_F3_STOREG=1" "LZMESH_VEB_TC=7" "LZMESH_VEB_NOSTORE=1,2,3"
run combo2-e09-m e09 "$M" "$E" "LZMESH_F2_KEYED=1" "LZMESH_I5_SLOT=7" "LZMESH_VEB_TC=4"
run clean-e01-t e01 "$T" "$E"
run f2-e01-m e01 "$M" "$E" "LZMESH_F2_KEYED=1"
run clean-e05-t e05 "$T" "$E"
run tc6-e05-m e05 "$M" "$E" "LZMESH_VEB_TC=6"
run clean-e00-t e00 "$T" "$E"
echo "envmatrix: pass=$pass fail=$fail"
