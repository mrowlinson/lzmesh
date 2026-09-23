## checkpoint 4 dynamic-verify FIRST DATA (host, slide 0x4bbc000)
- live table @0x196368c24 = [0,0,0,4096,65536,1048576,2147483648] CONFIRMED in-process
- 4/4 branch opcodes match file bytes (J12 54000e82, J34 54001c82, H5 540007c3, H6 54000202)
- FIRSTHIT J12 rt 0x19630f334: len w8=4, d w21=3, lim w9=65536, cpsr 0x80001000 (C=0 -> b.hs NOT taken -> take path)
  - limit==table[min(4,6)]==table[4]==65536 EXACT; d<lim consistent with not-taken
- BT: #0 msh_encode_buffer <- #1 compression_encode_buffer <- run_one <- main (names resolved live!) => in-path PROVEN
- anomaly: J34/H5/H6 never hit during bin512k/E05 (seen=[0] at exit) -> reachability OPEN (level-gated? path-gated?)
