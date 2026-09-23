target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n compression_encode_buffer
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
register read x0 x1 x2 x3 x4 x5
p/x $x5
image list libcompression
dis -n compression_encode_buffer
continue
bt 3
quit
