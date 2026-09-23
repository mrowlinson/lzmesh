# CKPT4 t1src
- MY cells (own xorshift seed C0FFEE alpha64): L5 last16200/split16201 C16192 tail9 T=9; L1 last16402/split16403 C16385 tail18 T=18. L1 blk0 tok1 (zero-match parse!) vs L5 tok40.
- T-hypothesis refined: split iff size-pos_exit>=9; T(n-C)=9+(pos_exit-C). L1 T18 -> pos_exit=C+9 (skip-overshoot); L5 T9 -> pos_exit=C.
- next: lldb host Msh — mem-find f3f0/48B patterns, map sites, bp last/split L1+L5, regs+taken.
