target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n msh_encode_buffer
run enc inputs/SCR-U2gap0-far44.bin out/LLDB.lz out/LLDB.dec 0xE05 1
br set -a 0x19630eef4
br modify -c "$x26 == 1000" 2
continue
register read x26 x27 x21 x6 x28
memory read -s 4 -c 8 -f x $x6
memory read -s 4 -c 8 -f x $sp+0xc0
quit
