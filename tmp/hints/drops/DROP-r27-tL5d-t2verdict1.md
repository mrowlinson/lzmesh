# DROP-r27-tL5d-t2verdict1 (T2 NO-VEHICLE: SFX-mask priced neutral-to-slower, ALU floor; no mass-bearing leg left)

lane: r27-tL5d | T2 hunt CLOSED, no burns. proof: memo -S price, not argument.

## kill chain (first-hand + memo beds)

- Q1 FORMAL: WINMISS dead (0/15), MC/ESC/WBLK micro (<=1%/<=0.5%/0), NEW 99%,
  sb0 0.3-2% (no skip), SFX sole HUNT with micro-ceiling 3-5% IF op-cut exists.
- staged SFX-MASK (dec-t2sfx.c e3781a97, table 32/32 verified, syntax-clean):
  memo T0 -S prices +11 lines / +2 ld / rest-0 vs d1pgo (5503/ld786 -> 5514/ld788);
  table = load-dependent (adrp+add+ldr+and, L1 latency) vs chain = 3x1c ALU;
  no 1-insn variable-mask form (ubfx imm-only) => ALU-FLOOR. DO NOT BURN.
- remaining legs: NONE mass-bearing per decleg1. rotation/unroll excluded (D3).
- T2 = SFX fewer-ops hunt or no-vehicle (FORMAL) => NO-VEHICLE. feeds land S44 seed.

## T1 unaffected (L0-ship gate running pid 80057, prescreen GO banked)

## consumes

- ANSWER-r27-tL5d-1-FORMAL + DROP-r27-memo-decleg1 + DROP-r27-memo-sfxprice1 + T2-ANALYSIS (MC/LIT negative).
