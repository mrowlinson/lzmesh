# R19 FLUSH2 — Task 2 TC2 census PROVEN port-side (M35, frozen binary)

Goldens D1-D5 + FLIP n31 x e01/e05/e09 (TC2-CENSUS.txt, 915/915):
- Sizes EXACT: D1 31 / D2 32 / D3 36 / D4 37 / D5 33 / FLIP 31.
  D1 modes 0x00 ✓, D4 litc 10 ✓, tokc 3 ✓ all, distc 0 ✓,
  ds==n ✓, bo==fo ✓, term tok 0x40/0x80/0xC0 by R ✓ (modes-00
  full lane-split check), R>=3 lentail R-3 ✓.
- D1 lanes x3 identical: lit 4158584259 tok 07c740 len 140002
  (lenc 3 litc 5 bo 20 — measured; esc3 contributes 2 lit
  bytes here, lane-internal accounting, INFO only).
- SELF-exact 18/18 + PINSEL-ident 6/6 + determ 6/6 + e00 RAW
  n+6 + SELF 6/6.
- Vetoes 7x3: V-multi/V-adj/V-R10/V-blocked/V-tier2 RAW n+6 +
  SELF 15/15; V-exact COMP 29B + SELF (u23-owned fires, no
  pin); V-u30shape COMP 29B + SELF (u30 path intact).
- Sweep 4 live x R1..9 x 2 patt x 3 sel = 216: 126 flips /
  90 vetoes — EXACTLY GAPLOG-u32's 126/126 + 90 veto count.
  Flip matrix (both patterns identical): L1/L2 R1-6 COMP /
  R7-9 RAW; L3 R1-5 / R6-9; L4 R1-4 / R5-9 (litc<=10
  trivial-HUF veto boundary, live_lits 4/4/5/6). EVERY flip:
  framing + SELF-exact. Every veto: RAW n+6 + SELF.
  PINSEL mixed-tag 0.
- REFUTES: 0. No TC2 emission lane-decoder rejects.

M35-T5 oracle legs (15/15 ident etc.) second-hand here; R19
adds first-hand port-side size/framing/SELF proof over
141 COMP emissions (18 pin incl FLIP + 126 sweep... note 18 =
15 D + 3 FLIP; sweep 126; veto-COMP 6).

Next: Task 3 B2 census + P0 (b2_census.py).
