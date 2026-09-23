# R18 FLUSH2 — Task 2 TC1 census GREEN (M34 frozen cee3bfa3)

Unit gate: make unit exit 0, 933/0 over 34 binaries, per-binary EXACT
M34 baseline (boundary 64 ... roundtrip 127). comp-roundtrip summary
dup in log (ran 2x); unique total 933. Log: unit-make.log.

port_cli contract (black-box probe): `enc {e00,e01,e05,e09}` stdin->stdout
rc 0/10; `dec <any-sel>` rc 0/10, cap via DECODE_SIZE else walk.
run22 A22 e05 -> 23B (pin holds). Frozen bin-freeze/port_cli-m34
(cmp-identical, sha cee3bfa3...). ALL probes vs frozen binary.

TC1 (tc1_census.py -> TC1-CENSUS.txt):
- 6/6 goldens x3 sels: sizes EXACT (26/29/30/28/30/34), tag 01, ds==n,
  bo==fo, distc 0, modes EXACT (C1/C2/C4 0x40 len-REPEAT; C3/C5/C6 0x00),
  tokc==nLong+1, litc==sum(pend+1)+R (C1 3 / C2 5 / C3 6 / C4 4 / C5 3 /
  C6 10), term tok 0x40/0x80/0xC0 by R. SELF-exact + envcap + determ 18/18.
- Litc lesson: lead-long run0 contributes pend+1 = 1 (no first-byte-free
  cut); initial harness formula off-by-one on LC2-family, fixed, rerun
  green. C2 len region 1B for 2 takes = len-REPEAT (modes 0x40), consistent.
- Vetoes 8x3: V-tier2/V-R10/V-interior2/V-adj/V-blocked RAW n+6 + SELF;
  V-exact-u21 COMP + SELF; V-u29 COMP + SELF; V-allshort COMP 25B (u12) + SELF.
- Sweep 216 (LC1-4 x R1-9 x 2pat x 3lv): 132 flips / 84 RAW
  (42 HUF-veto litc>10 exact-boundary + 42 TIER-veto = LC4-R1..7 small-n).
  Every flip: framing + counts + SELF-exact. Every veto: RAW n+6 + SELF.
  PINSEL 44/44 cells unanimous COMP x3 + 6/6 golden PINSEL. Zero mixed-tag.
- e00: 6/6 goldens RAW n+6 + SELF (L0 out holds).
- REFUTES 0. PINMISS 0. Oracle/lane cross-legs: WALL-BLOCKED (no oracle_probe
  rig); M34-T5 279/279 oracle-ident (merge record, second-hand) stands as the
  oracle-accepts evidence; R18 adds first-hand port-side size/leg/framing proof.

Next: task 3 trail_r12cd.py (T-goldens + 192-grid + R12CD pins/grid + freeze).
