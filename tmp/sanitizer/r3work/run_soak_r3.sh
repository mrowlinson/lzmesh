#!/bin/sh
# R3 soak: 5 fresh seeds x 120 s under ASan+UBSan
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/sanitizer/r3work
export ASAN_OPTIONS=abort_on_error=1:detect_leaks=0
export UBSAN_OPTIONS=print_stacktrace=1:halt_on_error=1
i=0
for s in 0xA5A5A501 0x5EED1234 0xDEADBEEF 0x12345678 0xABCDEF01; do
  i=$((i+1))
  ./fuzzdec-r3 $s 120 > soak-r3-$i.log 2>&1
  echo "leg $i seed $s exit=$?"
done
echo ALLDONE
