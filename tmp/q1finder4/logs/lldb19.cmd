target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/SCR-U2gap0-far40.bin out/LLDB.lz out/LLDB.dec 0xE05 1
br set -a 0x19630ef70
br modify -c "$x28 == 1000" 2
continue
register read x8 x9 x28 x25
quit
