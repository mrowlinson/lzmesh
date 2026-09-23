target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/U6s-P2000-K6.bin out/LLDB.lz out/LLDB.dec 0xE05 1
br set -a 0x19630f330
br modify -c "$x28 == 2000" 2
continue
register read x21 x9 x28 x8 pc
quit
