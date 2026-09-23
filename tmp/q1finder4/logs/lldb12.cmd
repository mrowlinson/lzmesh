target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
br set -a 0x19630f28c
br modify -c "$x28 == 1040" 2
br set -a 0x19630f2d4
br modify -c "$x28 == 1040" 3
br set -a 0x19630f018
br modify -c "$x28 == 1040" 4
br set -a 0x19630f504
br modify -c "$x28 == 1040" 5
continue
register read pc x8 x28
continue
register read pc x8 x28
quit
