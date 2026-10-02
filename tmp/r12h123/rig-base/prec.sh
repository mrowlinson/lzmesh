#!/bin/sh
# prec.sh <tag> <bin> : guarded PMU record (skips if sibling xctrace active)
tag=$1; bin=$2
if ps aux | grep '[x]ctrace record' | grep -v "pmuE-$tag" | grep -q .; then echo "$tag: SIBLING-ACTIVE skip"; exit 2; fi
rm -rf /tmp/r9t/pmuE-$tag.trace
xctrace record --template 'CPU Counters' --recording-options /tmp/r9t/opts-branch.json --output /tmp/r9t/pmuE-$tag.trace --launch -- ./$bin ../../../port/bench/corpus/text-256k.bin 0xE01 1500 2>&1 | tail -1
if ps aux | grep '[x]ctrace record' | grep -q .; then echo "$tag: RACED?"; else echo "$tag: clean"; fi
