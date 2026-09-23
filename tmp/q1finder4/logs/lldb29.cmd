target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n compression_decode_buffer
run enc inputs/HUFF1.bin out/LLDB.lz out/LLDB.dec 0xE05 1
watchpoint set expression -w read -s 8 -- (char *)$x2+7741
watchpoint set expression -w read -s 8 -- (char *)$x2+7838
continue
bt 2
register read pc
quit
