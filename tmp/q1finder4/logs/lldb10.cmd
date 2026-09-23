target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
register read x0 x1 x2 x3 x4 x5
br set -a 0x19630ef70
br modify -c "$x28 == 1040" 2
continue
register read x8 x9 x28 x25 x7 x30 x1
register read x13 x14
p/x $x8
p/x $x13
p/x $x14
quit
