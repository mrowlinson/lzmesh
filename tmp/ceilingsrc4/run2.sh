#!/bin/bash
# run2.sh — phase2 matrix
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc4
LOG=results2.log
: > $LOG
for f in d_alph4_100k.bin d_alph4_200k.bin d_alph16_100k.bin d_alph16_200k.bin d_alph64_100k.bin d_alph64_200k.bin d_noise2_100k.bin d_per64n5_150k.bin e_adv_N50000_L5000.bin e_adv_N55000_L8000.bin e_adv_N60000_L2000.bin e_adv_N60000_L5000.bin e_adv_N62000_L1000.bin e_adv_N62000_L3000.bin e_2seg.bin; do
  base=${f%.bin}
  echo "===== $base =====" | tee -a $LOG
  ./probe enc $f $base.lz 2>&1 | tee -a $LOG
  ./probe walk $base.lz 2>&1 | tee -a $LOG
  sz=$(stat -f%z $f)
  ./probe dec $base.lz $base.out $sz 2>&1 | tee -a $LOG
  if cmp -s $f $base.out; then echo "ROUNDTRIP $base OK sz=$sz" | tee -a $LOG; else echo "ROUNDTRIP $base MISMATCH" | tee -a $LOG; fi
  echo "" | tee -a $LOG
done
echo ALLDONE2 | tee -a $LOG
