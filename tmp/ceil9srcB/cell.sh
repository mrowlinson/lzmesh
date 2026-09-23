#!/bin/bash
# $1=log $2..=prog args ; set addr-brs AFTER entry stop so they bind
LOG=$1; shift
lldb -b \
 -o 'target create ./probe9b' \
 -o 'br set -n compression_encode_buffer' \
 -o "run $*" \
 -o 'br set -a 0x19630ed78' -o 'br command add 2' -o 'register read w28 pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x19630edc4' -o 'br command add 3' -o 'register read w28 pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x19630f518' -o 'br command add 4' -o 'register read w28 pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x19631046c' -o 'br command add 5' -o 'register read w28 pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x19631092c' -o 'br command add 6' -o 'register read w28 w10' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x19631093c' -o 'br command add 7' -o 'register read w9 w3' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x196310944' -o 'br command add 8' -o 'register read pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x1963109b4' -o 'br command add 9' -o 'register read pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x19631097c' -o 'br command add 10' -o 'register read w1' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x1963109bc' -o 'br command add 11' -o 'register read w1' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x1963113c4' -o 'br command add 12' -o 'register read w8' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x1963113f0' -o 'br command add 13' -o 'register read w8' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x196311420' -o 'br command add 14' -o 'register read pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x1963113f8' -o 'br command add 15' -o 'register read pc' -o 'continue' -o 'DONE' \
 -o 'br set -a 0x196310bcc' -o 'br command add 16' -o 'register read w26 w11' -o 'continue' -o 'DONE' \
 -o 'br disable 1' -o 'continue' > "$LOG" 2>&1
echo "$LOG exit=$?"
