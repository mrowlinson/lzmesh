target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -a 0x196354c08
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
register read x0 x1 x2 x3 x4 x5 pc
dis -s $pc -c 40
memory read -s 4 -c 8 -f x 0x196354b18
quit
