target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n compression_decode_buffer
run enc inputs/HUFF1.bin out/LLDB.lz out/LLDB.dec 0xE05 1
watchpoint set expression -w write -s 8 -- (char *)$x0
continue
bt 2
continue
bt 2
continue
bt 2
continue
bt 2
continue
bt 2
quit
