# FLUSH3 — SHAPE-R12 corpus verdict (2026-09-17 ~09:15)

New shaper12.py (40 cells) vs frozen M25 binary. ALL legs green everywhere.

MERGE7 x e01/e05/e09 (21 cells): port_COMP 21/21, SELF 21/21,
ORACLE-ACCEPTS 21/21, p_dec_o 21/21, nondet 0, crash 0, ident 9/21.
- Size pins (merge-T5: 26/27/26/24/27/31/30): 18/21. The 3 misses are
  all singleton3 (pin 30, actual 32 on BOTH port and oracle, ident).
  = my layout reconstruction guess (merge probe was transient, GAPLOG
  only says "3-singleton n51"), NOT a port issue: port==oracle
  byte-identical at 32B, all legs PASS. All other 6 layouts pin-exact.
- U21-LIT2 (litsingle + singleton3 x 3 sels = 6): SELF 6/6,
  ORACLE-ACCEPTS 6/6, p_dec_o 6/6, IDENT 6/6. Merge-T6 CONFIRMED
  independently: non-first lit2 is oracle-verified, byte-identical.
- LEAD2 (3): ident 3/3. LEAD1-family (12): ident 0/12, all legs
  exact both directions; deltas = U21-TOKREPEAT as merge-T5 said
  (oracle tok-REPEAT vs port tok-RAW), refined: lead1/lead1len/
  lead1esc 1B shorter (fdiff=5, bo/fo differ by 1); lead1solo SAME
  size 24=24, single modes-byte delta (0x40 vs 0x48, fdiff=13).
  G8-class style, both directions exact.
- plast=ff on all 21 COMP (END-exact).

E00 x merge-7 (7): port_RAW 7/7, all legs 7/7 (L0 excluded holds;
lead1esc-e00 oracle COMP 87B, port decodes it PASS — L0-general gap).
VETOES x e05 (6): port_RAW 6/6, all legs 6/6 (trail/intr2/adj/tier1/
tier2/lithuf all hold; oracle agrees RAW except V-lithuf COMP 36B,
both-direction legs PASS = Huffman-lane gap, fail-safe RAW).
EXTRAS x e05 (6): 3 COMP (E-long/E-lead2big/E-midlit2) + 3 tiny-RAW,
all legs 6/6, ident 5/6 (only E-long = lead1 style delta again).

SHAPE-R12 VERDICT: PROVEN. Short-bearing k-run COMP live at 1/5/9,
U21-LIT2 oracle-verified (accepts + identical), vetoes hold, no
crash/nondet. Only deltas vs Apple = U21-TOKREPEAT style (G8-class).

Next: full battery reruns + R8 diffs (FLUSH4), then COMP-VERIFY-R9.md.
