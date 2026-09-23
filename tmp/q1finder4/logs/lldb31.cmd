target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n compression_encode_buffer
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
memory read -s 1 -c 32 -f x 0x196354b18
memory read -s 1 -c 48 -f x 0x19630ed2c
memory read -s 1 -c 24 -f x 0x19630ef70
memory read -s 1 -c 12 -f x 0x19630f320
memory read -s 1 -c 32 -f x 0x196368c24
memory read -s 1 -c 20 -f x 0x19630f37c
memory read -s 1 -c 24 -f x 0x19630f390
memory read -s 1 -c 32 -f x 0x19630f504
memory read -s 1 -c 28 -f x 0x19630f4e8
memory read -s 1 -c 32 -f x 0x196310ba0
memory read -s 1 -c 20 -f x 0x196311388
dis -n MshDecoderFetchStream
dis -n msh_encode_scratch_size
quit
