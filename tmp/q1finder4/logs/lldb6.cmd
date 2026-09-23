target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4/qh4
br set -n compression_encode_buffer
run enc inputs/SCR-U3-P1040.bin out/LLDB.lz out/LLDB.dec 0xE05 1
image lookup -rn msh_encode_buffer
image lookup -rn MshEncoderAppendStream
image lookup -rn MshCopyFirst16
image lookup -rn MshFilterMatch
image lookup -rn MshDecoderFetchStream
image lookup -rn msh_decode_buffer
quit
