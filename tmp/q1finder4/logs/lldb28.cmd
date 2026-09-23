target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n compression_decode_buffer
run enc inputs/HUFF1.bin out/LLDB.lz out/LLDB.dec 0xE05 1
p/x $x2+100
p/x $x2+7857
watchpoint set expression -w read -s 8 -- (char *)$x2+100
watchpoint set expression -w read -s 8 -- (char *)$x2+7857
continue
bt 2
register read pc
quit
