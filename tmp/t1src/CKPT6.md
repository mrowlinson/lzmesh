# CKPT6 t1src
- rem39 BOTH sides dynamic (12 seeds L5): PASS rem>39 -> C=lit+rem (7x: rem 15999/7339/16384x3/137/532); FAIL rem<=39 -> C=lit, gate=0 (5x: rem 31/19/29/34/10). C==lit verified 5/5.
- UNIVERSAL T: T(n-C)=9+(pos_exit-C) holds 16/16 cells (seeds+4 adjacents). e.g. seed3: pos15829 C15798 T40; seed1: pos16389 C16377 T21; seed8: T9 overshoot0.
- caps-gate fail side (max>=0x4000): never hit (tok/len tiny) — static-only.
- todo: decompile 1:1 + T1SRC.md verdict.
