target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/SCR-U2gap0-far40.bin out/LLDB.lz out/LLDB.dec 0xE05 1
br set -a 0x19630ef70
br modify -c "$x28 == 1000" 2
continue
thread step-inst
thread step-inst
thread step-inst
thread step-inst
thread step-inst
register read x13 x14
thread step-inst
thread step-inst
thread step-inst
thread step-inst
register read x12 x11 x10
quit
