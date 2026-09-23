#!/bin/bash
# run.sh — enc+walk+dec each corpus file, log all. terse.
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc4
LOG=results.log
: > $LOG
for f in a_rand_60k.bin a_rand_62k.bin a_rand_64k.bin a_rand_70k.bin a_rand_100k.bin b_zeros_100k.bin b_per8_100k.bin c_adv_N62816_L16.bin c_adv_N62817_L16.bin c_adv_N62880_L16.bin c_adv_N62881_L16.bin c_adv_N64000_L16.bin c_adv_N70000_L16.bin c_adv_N62816_L9.bin c_adv_N62816_L100.bin c_adv_N70000_L100.bin; do
  base=${f%.bin}
  echo "===== $base =====" | tee -a $LOG
  ./probe enc $f $base.lz 2>&1 | tee -a $LOG
  ./probe walk $base.lz 2>&1 | tee -a $LOG
  # decode with exact cap = input size, verify roundtrip
  sz=$(stat -f%z $f)
  ./probe dec $base.lz $base.out $sz 2>&1 | tee -a $LOG
  if cmp -s $f $base.out; then echo "ROUNDTRIP $base OK sz=$sz" | tee -a $LOG; else echo "ROUNDTRIP $base MISMATCH" | tee -a $LOG; fi
  # also decode with oversize cap to catch silent truncation behavior
  ./probe dec $base.lz /dev/null $((sz+16)) 2>&1 | tee -a $LOG
  echo "" | tee -a $LOG
done
echo ALLDONE | tee -a $LOG
