#!/bin/bash
set -e
cases="e05_runA100 e05_runA5k e05_ab5k e05_p64_5k e05_ab30 e00_a2_5k e00_a4_5k e00_a16_5k e00_a64_5k e00_a256skew_5k e00_a256zipf_5k e00_text_5k e05_text_5k e05_a64_5k e05_a2_5k e05_a4_5k e05_a16_5k e05_a64skew_5k e05_a256skew_5k e05_a256zipf_5k e05_a256_5k e00_text_20k"
for c in $cases; do
  enc="${c}.enc"
  ./tspace_dec "$enc" 0xA5 "${c}.pre_a5.bin" "${c}.post_a5.bin" "${c}.dec_a5.out" 2>&1 | sed "s/^/${c} a5: /"
  ./tspace_dec "$enc" 0x5A "${c}.pre_5a.bin" "${c}.post_5a.bin" "${c}.dec_5a.out" 2>&1 | sed "s/^/${c} a5: /" | sed "s/a5: /5a: /"
done
