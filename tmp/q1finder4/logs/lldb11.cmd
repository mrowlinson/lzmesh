target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
br set -a 0x19630ef70
br modify -c "$x28 == 1040" 2
continue
thread step-inst
thread step-inst
thread step-inst
thread step-inst
thread step-inst
register read x13 x14
p/x $x13
p/x $x14
thread step-inst
thread step-inst
thread step-inst
register read x12 x11 x10
p/x $x12
p/x $x11
p/x $x10
quit
