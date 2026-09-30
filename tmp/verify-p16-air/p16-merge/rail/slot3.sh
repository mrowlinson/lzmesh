#!/bin/sh
cd /tmp/p16merge || exit 1
C1=/tmp/p16merge/port/bench/corpus/text-256k.bin
C2=/tmp/p16merge/port/bench/corpus/mixed-128k.bin
C3=/tmp/p16merge/port/bench/corpus/zeros-64k.bin
SH=port/bench/run_gated.sh
run() {
  out=$1; shift
  BENCH_RUNS=10 BENCH_REPS=7 sh $SH --ab /tmp/p16merge/$out "$@" $C1 $C2 $C3 > /tmp/p16merge/slot-$out.log 2>&1
  echo "$out rc=$?"
}
run ab-ff /tmp/p16merge/port-cp/bench/bench /tmp/p16merge/port-ff/bench/bench
run ab-qq /tmp/p16merge/port-cp/bench/bench /tmp/p16merge/port-qq/bench/bench
run ab-cm /tmp/p16merge/port-cp/bench/bench /tmp/p16merge/port-cm/bench/bench
run ab-ca /tmp/p16merge/port-p1/bench/bench /tmp/p16merge/port-cp/bench/bench
run ab-capgo /tmp/p16merge/port-p1/build-pgo/bench /tmp/p16merge/port-cp/build-pgo/bench
