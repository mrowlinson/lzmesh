set -x
lldb -b \
 -o "target create ./g10_codec" \
 -o "br set -n compression_encode_buffer" \
 -o "run enc 0xE05 w3_onset.in /dev/null" \
 -o "register read x0 x1 x2 x3 x4 x5" \
 -o "p/x \$x5" \
 -o "bt 3" \
 -o "image lookup -a \$pc" \
 -o "thread step-inst-over" \
 -o "image lookup -a \$pc" \
 -o "continue" \
 -o "p/x \$x0" \
 -o "quit" > w3_lldb.L5.log 2>&1
lldb -b \
 -o "target create ./g10_codec" \
 -o "br set -n compression_encode_buffer" \
 -o "run enc 0xE09 w3_onset.in /dev/null" \
 -o "register read x0 x1 x2 x3 x4 x5" \
 -o "p/x \$x5" \
 -o "bt 3" \
 -o "image lookup -a \$pc" \
 -o "thread step-inst-over" \
 -o "image lookup -a \$pc" \
 -o "continue" \
 -o "p/x \$x0" \
 -o "quit" > w3_lldb.L9.log 2>&1
