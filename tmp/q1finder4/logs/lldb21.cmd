target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
br set -a 0x196310bbc
continue
register read x8 x9 x19
memory read -s 4 -c 4 -f x $x19+0x40
br set -a 0x196311394
continue
register read x8 x9 x19
quit
