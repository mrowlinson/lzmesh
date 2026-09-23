# CKPT1 t1src
- wall: KICKOFF + 03 full + 02 1-1001 + 10 §10.2 one-window + T1TRIG.md read. no search on LZMESH docs. no 2nd window on 10. no reads of t1trig .c/logs.
- targets: sim26.5 Pal arm64 961088B 621sym (ONLY sim; no iOS27 runtime); host27 arm64e DSC (Msh via lldb mem only).
- sim addrs: pal_encode_buffer 0x1bb68, PalEncoderAppendStream 0x1e2cc, PalEncoderFlush 0x1da44, pal_encode_scratch_size 0x1bb30, maxDistance 0x7b4c0.
- next: disasm pal encoder fns, hunt 0x4000/0xf3f0/0xf40 + tail cmp.
