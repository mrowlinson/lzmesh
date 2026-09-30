#!/bin/bash
# p14-struct fresh profile: 6 cells enc L1/L5/L9 x text256/mixed128 on Air.
cd /tmp/p15close || exit 1
mkdir -p prof
prof_one() {
  tag=$1; lv=$2; file=$3; iters=$4; dur=$5
  ./prof_harness enc "$lv" "$file" "$iters" > "prof/$tag.log" 2>&1 &
  pid=$!
  sample $pid $dur -file "prof/$tag.sample" > "prof/$tag.sample-stdout.log" 2>&1
  wait $pid
  echo "DONE $tag: $(tail -n 1 prof/$tag.log)"
}
prof_one enc-e01-text256 0xe01 port/bench/corpus/text-256k.bin 3800 18
prof_one enc-e01-mixed128 0xe01 port/bench/corpus/mixed-128k.bin 11600 18
prof_one enc-e05-text256 0xe05 port/bench/corpus/text-256k.bin 3400 18
prof_one enc-e05-mixed128 0xe05 port/bench/corpus/mixed-128k.bin 8800 18
prof_one enc-e09-text256 0xe09 port/bench/corpus/text-256k.bin 1580 18
prof_one enc-e09-mixed128 0xe09 port/bench/corpus/mixed-128k.bin 3700 18
echo ALL-DONE
