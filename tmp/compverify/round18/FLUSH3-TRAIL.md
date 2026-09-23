# R18 FLUSH3 — Task 3 TRAIL/R12CD durability GREEN (port-side)

TRAIL (trail_r12cd.py -> TRAIL-R12CD.txt; grid_breakdown.py):
- T-goldens 7/7 x3 sizes EXACT (25/28/28/27/29/28/34): T1 [A30,Y1],
  T2 [A20,B20,Y1,Z1] (2-long, solved), T3 [A30,Y1,Z1,W1], T4 [A20,B20,Y1]
  (2-long, solved), T5 [A300,Y1], T0 [A9,B9,C9,Y1] (lenC0 CONFIRMED),
  T9 [A30+9trail]. All: framing + dc0 + bo==fo + SELF + determ + PINSEL
  7/7 + e00 RAW+SELF. R17 TRAIL-PROVEN emission intact on M34.
- 192-grid (RUN22/N24/A30/B35RUN x R1..12 x3 + e00): 54 COMP / 90 RAW /
  48 e00-RAW. Fire matrix @e05: A30/B35RUN R1-9 COMP ladder 25..34,
  R10-12 RAW (HUF veto, r10+_comp=0); RUN22/N24 all-RAW (TIER size-gate,
  matches R17 n24/run22 observation). Grid PINSEL 18/18, zero mixed-tag.
  Every COMP: framing-clean + SELF-exact. Every RAW: n+6 + SELF-exact.
- 0 flips vs R17 behavior: R1/R2 fire where firable, vetoes hold, no
  COMP->RAW regression, REFUTES 0.

R12CD (lane-exact BLOCKED, family HOLDS):
- Lane golden INPUT bytes not in-wall (GAPLOG-u27 out of wall). Two solve
  rounds (~2500 encs) vs (n,size,modes) pins: A1-size-class 27 shape-hits
  @n33 (modes 0x40 not 0x08); B/C/LR/E/VETO zero (size or size+modes) hits
  in 3-run interior/lead + 2-run lead + 4-run + big-gap spaces. Lane shapes
  structurally richer (4+ runs w/ shorts or other). STOPPED per budget.
- Family proxy on M34: 6 recon wide-gap x3 COMP + framing + SELF (sizes
  recorded vs pins as INFO input-gap); wgrid 51 COMP + 9 TIER-RAW(n23/n25)
  all legs-clean; lead-gap 6 COMP; REM9 rlast8/9 6 VETO-RAW + SELF.
- Stability argument (structural, FIRST-HAND DECISIONS text): M34 enc diff
  = u30-only additive-LAST (want u29->u30 LAST, seam else-route); R12CD
  exact-end shapes carry no trailing short -> u30 R-gate 0; M34-T4 933/0
  per-binary frozen + T5 freeze spots + MY freeze battery (below) all hold.
- Freeze battery (all EXACT + SELF): run22 23 / altAB23 24 / u19n24 25 /
  u28n39 32 / AABA100 28 / o53 53B / o79 79B / sliver16394 41B / enc0 ff /
  enc1 7B / rejects bare+e02+e0f rc10. p9n100 38B COMP + SELF (recorded).

Task3 totals: refutes 0, pinmiss 0.

Next: task 4 L1-ticket verdict + primes + task 5 ledger/report.
