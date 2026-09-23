target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n compression_decode_buffer
run enc inputs/HUFF1.bin out/LLDB.lz out/LLDB.dec 0xE05 1
register read x0 x1 x2 x3 x4 x5
watchpoint set expression -w write -s 8 -- (char *)$x0
watchpoint set expression -w read -s 8 -- (char *)$x2
continue
bt 3
register read pc
continue
bt 3
register read pc
continue
bt 3
register read pc
quit
