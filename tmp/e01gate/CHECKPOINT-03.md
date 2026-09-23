# CHECKPOINT-03 — lldb discovery green
- TEXT start varies (ASLR), size 414668 const (host __text). All 5 patterns unique x1 every run.
- Cross-checks L0/L1/T2 computed==found OK. lldb itself annotates msh_encode_buffer/MshEncoderFlush + E01SRC offsets (no lookup cmds used; TEXT-only kept).
- Disasm verifies: DISP cmp w5,#4; T1cmp cmp w12,w10,uxth + b.le; T2cmp cmp w8,w3 + b.ls; T2RAW add w8,w3,#5.
- B05 pilot: DISP w5=0, L0x1, Fpre 0x2156c, T1 (22,12)->COMP, T2 (22,22)->keep. Deck match.
- Next: 55-cell lldb sweep -> lldb_cell_<id>.log each.
