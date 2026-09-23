#!/bin/bash
# gen_lldb.sh — emit per-corpus lldb scratch-pre/post scripts (own derivation of 03 S7.6).
# Fix: persist scratch pointer in $sc at decode entry (x4 clobbered by first-output time).
# Usage: ./gen_lldb.sh <corpus>
D=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/scratchlen
C=$1
cat > "$D/s_${C}.lldb" <<EOF
settings set auto-confirm true
target create $D/len_probe
settings set target.run-args $C
breakpoint set -n compression_decode_buffer
run
register read x0 x1 x2 x3 x4 x5
expr char *\$sc = (char *)\$x4
p \$sc
p &g_scratch
memory read -b -o $D/pre_${C}.bin -c 65536 \$sc
watchpoint set expression -w write -s 8 -- (char *)\$x0
continue
register read pc
bt 3
p \$sc
memory read -b -o $D/post_${C}.bin -c 65536 \$sc
kill
quit
EOF
echo "wrote $D/s_${C}.lldb"
