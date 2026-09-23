
#### CR-927 — lldb confirms, disasm 1:1 (host Msh + Pal xref)
- Host (msh_encode_buffer file VMA 0x191752B40+off): L1 +6652. Rep +6664. Hash +6864 ldr/mul/lsr/ldr. Fill +6880..+6920. Verify +6924 ldr/eor/str/tst/b.eq. Skip +6944. Extend +6968 (mov#6 +6976). Backext +7044..+7132. Take +6752. Loopback +7660 (pos+9 guard, b.ls +6652).
- C bytes @0x1917544D8. Tst bytes f240bd5f. Mov#6 bytes 528000d5.
- Pal (26.5 sim pal_encode_buffer 0x1BB68): L1 0x1BE94. Rep 0x1BEA0/4. Hash 0x1BEFC/mul/0x1BF10. Tst 0x1BF58 b.eq 0x1BF5C. Mov#6 0x1BF80. Backext 0x1BFF4/8. Take 0x1C000. Loopback 0x1C26C. Byte-identical shape (reg-alloc only).
- r2 xref agrees all. ES-L1=1372044, ES-L5=1388428, DS=65536 (own harness). Slide 0x4BB6000.
- No decomp paste here (03 R3.45). Agreement = offsets+bytes+behavior 1:1.
