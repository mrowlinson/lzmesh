# CHECKPOINT3 — lldb done. all probes complete. scoring next.
L1' 31528 loop: 8621 hits L5, 0 L9, 0 L1. falls: (9419,9414) T1, (31520,31518) T2.
L2' 31529 loop: 8622 hits L5, 0/0 sibs. falls: T1 + T2 identical + B2-end (31523,93965) pure-tail.
L3' 31528 shared: 2 hits N (B0mid) then T (B1 absorb). H2 cpsr 0x20001000.
L4' 31529 shared: 3 hits N,N,T. H2 cpsr 0x60001000 (Z set, equal). H2 regs identical to L3'-H2 exc w3.
one-byte x3 flip flips b.hi TAKEN->NOT with identical pos/cut. core claim reproduced live.
next: T2GATE.md verdict + final report.
