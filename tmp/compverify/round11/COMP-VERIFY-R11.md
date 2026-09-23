# COMP-VERIFY-R11.md — COMP-byte verification round11 (2026-09-17, M27)

Harness: R10 `harness.py`/`m12proof.py`/`shaper.py`/`shapesuf.py`/`e2a.py`/
`sliver8.py`/`e00za.py`/`shaper12.py`/`shaper12b.py` with 1-line PORT pin
each (diff-verified logic-verbatim, 9/9) → `results.jsonl`, `SUMMARY.txt`,
`exp.jsonl`, `m12proof.json`, `shaper.jsonl`, `SHAPER.txt`,
`shapesuf.jsonl`, `SHAPESUF.txt`, `e2a.jsonl`, `E2A.txt`,
`sliver8.jsonl`, `SLIVER8.txt`, `e00za.jsonl`, `E00ZA.txt`,
`shaper12.jsonl`, `SHAPER12.txt`, `shaper12b.jsonl`, `SHAPER12B.txt`;
new `tokrepeat.py` → `tokrepeat.jsonl`, `TOKREPEAT.txt`; new `e2c.py` →
`e2c.jsonl`, `E2C.txt`; new `bandext.py` → `e2c-bandext.jsonl`,
`E2C-BANDEXT.txt`. Flushes FLUSH1-3. Binaries: port_cli 1712c060…
(75768 B, built 09:40, M27) + oracle_probe 5bd4fef5… (R3–R10-identical
black-box stdio). Frozen copies in `bin-freeze/` (sha256 re-verified,
cmp-identical). ALL probes run vs frozen binary. E2c probes use R10
frozen binary as PRE for direct pre/post flip proof. No source read
(build+run only). No commits. No `make clean`.

Corpus: R10's 179 cells byte-verbatim (delta-exact) + same EXP sweep +
M12 proof + SHAPE-R 124 rerun + SHAPE-P-SUF 175 rerun + E2a 36 rerun +
sliver-8 rerun + e00/ZA 283 rerun + SHAPE-R12 40 rerun + SHAPE-R12B 45
rerun + NEW TOKREPEAT 40 cells + NEW E2c 21 witnesses + 2132 sweep +
116 bandext.

## 1. Merge confirm (M27 live)

Brief: M27 merging u24 TOKREPEAT + u26 E2c-veto; build now, no waiting.
FLUSH1 polls DECISIONS.md tail: M27 already landed (Round-15 merge,
enc-u24 U21-TOKREPEAT + enc-u26 E2c veto). No wait needed.
- T1: u24 VERDICT Final (12/12 flips + 9/9 freeze lane-side, C11 clean,
  no commits) + u26 VERDICT Final (witness flips + 8630/0 lane checks,
  C11 clean, no commits); u25 reads-only → nothing to merge; dec
  u6t/u6u Final zero-code → no dec merge.
- T2: racer timeline — lane moved mid-merge (M26+u24 09:20 → +u26 E2c
  09:31 unflushed), wholesale cp swept E2c early, caught by unit
  (m22-shaper 42/0 → 38/4), both E2c hunks surgically reverted,
  re-greened, then re-applied verbatim post-u26-Final. Final enc
  cmp-identical to lane (3407 lines); dec untouched. Zero merge edits.
- T3: `make clean` + `make all` exit 0, zero warnings.
- T4: `make unit` direct 760 PASS / 4 FAIL, all 4 = m22-shaper E2c pins
  (4x8 x3 → RAW38, 6x6 → RAW42) flipped BY DESIGN by the E2c fix itself;
  pin flip test-lane-owned. Test lane re-pinned mid-round (m25-shaper12
  15/0 + veto 18/0 green post-u24/u23 pins — independent corroboration).
  selftest OK, smoke PASS (e05).
- T5a TOKREPEAT (transient, rm after): merge-7 × 3 = 21/21 SELF +
  ORACLE-ACCEPTS + p_dec_o + IDENT (was 9/21); flips 12/12 EXACT
  (lead1 26→25, solo modes-only 24, len 27→26, esc 31→30); frozen 9/9;
  e00 7/7; modes 0x48/0x08; siblings frozen.
- T5b E2c (same probes): 6 witnesses × 3 = 18/18 lane pins, legs 18/18,
  ident 15/18 — F5 ×3 NONIDENT (port RAW45 vs oracle COMP32) =
  lane-predicted E2b→E1 class move (count-neutral, still ENC_DIFF).
- T6: U21-TOKREPEAT CLOSED at merge; E2c veto LIVE at merge.

R11 rebuild: `make all` = nothing to do (binaries current); freeze OK.
`make unit`: exit 2, aborts at m22-shaper (set -e) with exactly the 4
predicted E2c FAILs. Direct per-binary runs past abort: 760 PASS / 4
FAIL over 25 binaries (XPASS 6, XFAIL 14, gate-neutral) = merge T4
EXACT. Logs `unit.log` (make) + `unit-direct.log` (all 25 past abort).

## 2. TOKREPEAT proof POSITIVE (21/21 ident; E-long generalizes)

New `tokrepeat.py`, 40 cells (u24 merge-7 × 3 with corrected pins
25/27/26/24/26/30/32 + modes pins + e00/vetoes/extras).

Merge-7 × e01/e05/e09 (21 cells): port COMP 21/21, SIZE PINS 21/21
(lane-predicted EXACT, zero misses — incl corrected singleton3 32),
MODES PINS 12/12 (lead1/solo 0x48 at off 14/13, len/esc 0x08 at off
15/19), SELF 21/21, ORACLE-ACCEPTS 21/21, p_dec_o 21/21, nondet 0,
crash 0, ident 21/21 (was 9/21 at R10), plast=ff 21/21 (END-exact).
- FLIPS (lead1/lead1solo/lead1len/lead1esc × 3 = 12): ident 12/12,
  sizedelta [0], fdiffs [-1]. R9/R10 style deltas (tok-RAW 2B vs
  oracle tok-REPEAT 1B, modes 0x40 vs 0x48) eliminated: port now emits
  the R9-pinned oracle recoding byte-exact.
- FROZEN (lead2/litsingle/singleton3 × 3 = 9): ident 9/9, pinok 9/9,
  rows byte-identical to R10 (differ-tok → RAW kept per S5.5).
- No HEX/TAGDELTA lines: zero non-ident COMP cells anywhere.

Merge-7 × e00 (7): port RAW 7/7, legs 7/7 (lead1esc-e00 carried: oracle
COMP 87B, port decodes PASS — L0-general gap, same class as R9/R10).
Lane vetoes × e05 (6): port RAW 6/6, legs 6/6 (V-lithuf carried: oracle
COMP, port decodes PASS — Huffman-lane gap, fail-safe RAW).
Extras × e05 (6): ident 6/6 — E-long (X1+A100+B100, R10 non-ident fdiff
5) FLIPPED ident 25B = unprompted generalization of the tok-REPEAT fix
beyond the 7 merge layouts.

## 3. E2c proof POSITIVE (veto live, boundary-exact, moves mapped)

New `e2c.py` (PRE=R10-frozen vs POST=R11-frozen vs live oracle) +
`bandext.py` (n33–39 extension).

Witnesses 7 × e01/e05/e09 (21 cells): pins 21/21 (F1 n29 RAW35, F2 4x8
n32 RAW38, F3 n24 RAW30, F4 n33 RAW39, F6 n33 KEPT COMP27, F5 n39 RAW45,
6x6 n36 RAW42), flips 18/21 (F6 ×3 kept by design — proves last-run
gating, not min-run), SELF 21/21, ORACLE-ACCEPTS 21/21, p_dec_o 21/21,
nondet 0, ident 18/21 with identmatch 21/21: the 3 non-ident are F5 ×3
(port RAW45 vs oracle COMP32) = lane-predicted E2b→E1 class move
(count-neutral, still ENC_DIFF, legs exact both directions).
Sweep 2132 (k=2 3..20, k=3 3..10, k=4 3..8, e05): preCOMP 316 →
postCOMP 143, flips 173 = lane sweep EXACT (316/143/173); flip→RAW
173/173, flip-ident 173/173, flip-legs 173/173; band n24..32 (subset of
R5 E2c n24..37), rlastmax 9, inband 173/173, oracle-RAW 173/173; kept
min-rlast 10, badkept 0, kept-ident 143/143; VETOEXACT 173/173
(pre-COMP + rlast<10 + inband ⇒ flips, zero exceptions).
Bandext 116 (k=2 a21..28 × b3..12 + k=3 long, n24..39): preCOMP 106,
flips 82, kept 24 (min-rlast 10, badkept 0, ident 24/24). Flips split:
39 ident (oracle RAW — E2c closure through n37) + 43 F5-class E2b→E1
moves (port RAW vs oracle COMP on long-first-run shapes: k=2 a≥24,
k=3 a≥18 — where Apple keeps a different COMP packing, S5.7/S5.8
arbitration territory per lane); legs 82/82 ALL PASS both directions.
The move is the lane-predicted fail-safe-RAW outcome (S5.9.a both-valid,
count-neutral vs E2b), not a defect. Knife-edge rlast 9/10 holds on all
2248 sweep cells, 0 violations.

## 4. Full corpus: drift confined to TOKREPEAT rows

179 cells: `results.jsonl` ROW-IDENTICAL (COMP=130 RAW=45 END=4 fail=0;
self 130/130; o_dec_p=175 p_dec_o=175; ident=166; nondet=0 crash=0).
`SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows, incl
giant-ds), `m12proof.json` identical (legs 1-4 + gen + L0 + U15 pins).
M27 moves no run/period/long cell: the 179-corpus holds no u21-lead1 or
rlast<10 u19 shape.

## 5. Cross-checks (16/18 files row-identical to R10)

- SHAPE-R12 40 rerun: MOVES BY DESIGN — exactly the 12 LEAD1 cells flip
  non-ident→ident at lane sizes (26→25 / modes-only 24 / 27→26 / 31→30)
  + E-long extra flips ident + summary lines (MERGE7 ident 9→21, LEAD1
  0/12→12/12 sizedelta [0] fdiff [-1], EXTRA ident 5→6) + all 24 R10 HEX
  lines deleted (zero non-ident COMP/COMP cells remain). pinok 9/21 on
  the rerun is the stale-R10-pin artifact (new pins 21/21 in §2).
  lead2/litsingle/singleton3/e00/veto rows byte-identical.
- SHAPE-R 124 rerun: `shaper.jsonl` ROW-IDENTICAL + `SHAPER.txt`
  identical — E2c veto moves ZERO cells here (corpus holds no rlast<10
  u19-COMP shape; u19-kept + u9/u12/u15/u18 siblings frozen).
- SHAPE-R12B 45 rerun: ROW-IDENTICAL (LIT3 12/15 + carried g2b ×3
  TAGDELTA, LEAD11 6/6, vetoes/extras/freeze identical) = u23 disjoint
  from u19/u21 fixes; g2b reverse delta untouched as predicted (u23
  rem<9 analog sibling-owned, gate is u19-only).
- SHAPE-P-SUF 175 rerun: `shapesuf.jsonl` ROW-IDENTICAL +
  `SHAPESUF.txt` identical (143/144 ident + carried p31/e01 delta).
- E2a 36 rerun: ROW-IDENTICAL (COMP 34/34 self+accepts, p_dec_o 36/36,
  ident 34 = ceiling, 2 U10-CNT carried). Sliver-8: 8/8 ident, legs
  8/8, END-exact, TAIL12 hex pin unchanged.
- e00/ZA 283 rerun: 37/37 valid ident, 246/246 mutant agree (no dec
  merge this round; decode frozen).
- SPECFINAL-v2 triage reference unused (no spec triage needed — every
  number matches a frozen oracle, an R10 pin, a GAPLOG-u24/u26 golden,
  or a merge-T5 pin; F5/bandext moves are lane-predicted +
  merge-T6-classified S5.9.a both-valid).

## 6. Residual gaps (lane-owned)

- Enc: E2b oracle packing on long-first-run shapes (43 bandext + F5
  moves need Apple-parse cells, S5.7/S5.8 arbitration); g2b reverse
  style delta (carried); U23-TOKREPEAT (u23 tok-RAW pattern, unobserved:
  zero COMP/COMP non-ident cells in R12B corpus); u21/u23 rem<9 analogs
  (sibling-owned; u23 n29 golden needs re-proof if gated); U23-R12C
  (interior G≥3); U23-R12D (lead L≥3, first-token esc); trailing shorts
  (rep-chain-unrepresentable); n>65535 U10-CNT RAW (2 E2a cells, frozen);
  k>10 + e00 Huffman + e00-E1 (Huffman lane); seq/text general COMP;
  U15-G4LONG 1B delta; p31/e01 L1 take-point; U18-PMAX p33+; G8
  split-schedule identity; R-002 F5. R5/R7/R8 battery-rerun closure
  (E2c-120 ident count + E1 growth decided there — mechanism proven here
  on 2248 sweep cells).
- Dec: none — no dec merge this round; e00/ZA + wrap splits re-frozen.
- Tests: 4 red = m22-shaper E2c pins asserting pre-fix COMP bytes; flip
  to RAW-pins is test-lane-owned (this lane proves oracle emits
  byte-identical RAW on those cells: 4x8 RAW38 ×3 sels + 6x6 RAW42).

## Round10 -> Round11 delta

| metric | R10 (179+40+45+124+175+36+8+283) | R11 (+40+21+2132+116) |
| TOKREPEAT merge-7x3 (new pins) | 9/21 ident (12 style deltas) | 21/21 ident, pins 21/21, modes 12/12, legs 21/21 |
| TOKREPEAT generalization (new) | E-long non-ident fdiff 5 | E-long flips ident; extras 6/6 ident |
| E2c witnesses 7x3 (new) | n/a (port COMP, oracle RAW) | pins 21/21, legs 21/21, identmatch 21/21 (F5 x3 move) |
| E2c sweep 2132 (new) | n/a | 316→143, flips 173/173 ident+legs, kept 143/143 ident |
| E2c bandext 116 (new) | n/a | flips 82 (39 ident + 43 mapped moves), kept 24/24 |
| port COMP emitted (179) | 130 | 130 (row-identical file) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 166 | 166 (zero drift) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| SHAPE-R12 rerun (40) | 21/21 flips, ident 9/21 | 12 LEAD1 + E-long → ident 21/21 (+stale-pin artifact) |
| SHAPE-R12B rerun (45) | 21/21 flips, ident 18/21 | row-identical files |
| SHAPE-R rerun (124) | 42/42 COMP ident | row-identical files (E2c moves 0 cells) |
| SHAPE-P-SUF rerun (175) | 143/144 ident + carried delta | row-identical files |
| E2a (36) / sliver-8 | 34 ceiling / 8/8 ident | row-identical files |
| e00 valid / mutants | 37/37 / 246/246 | row-identical files |
| EXP / M12 / pins | hold | identical files |
| unit gate | 761 PASS / 3 by-design FAIL | 760 PASS / 4 by-design FAIL (E2c pins; m25 repinned green) |
| crashes/nondet | 0 | 0 |

Row-level drift on 179+45+124+175+36+8+283+EXP+M12: ZERO rows. All
movement is the intended TOKREPEAT ident closure (12+1 cells) plus the
additive 40+21+2132+116-cell TOKREPEAT/E2c proof corpora.

VERDICT: M27 CONFIRMED — enc-u24 U21-TOKREPEAT is live and proven on
frozen bytes (21/21 RAW→oracle-ident COMP at lane-predicted sizes +
modes EXACT with SELF + oracle-accepts + p_dec_o exact, vetoes
fail-safe, E-long generalizing unprompted, no crash/nondet), enc-u26
E2c veto is LIVE and boundary-exact (witnesses 21/21 pins + 173/173
sweep flips ident with legs exact, rlast 9/10 knife-edge on 2248 cells
with 0 violations, kept-COMP min-rlast 10), the 46 E2b→E1 moves are
mapped + legs-exact + lane-predicted (S5.9.a both-valid, count-neutral),
the 4 red unit pins proven oracle-REFUTED (byte-identical RAW on those
cells), and the entire valid-shape corpus frozen to the row (16/18
rerun files identical; the 2 movers are exactly the TOKREPEAT rows).
Remaining work is follow-ups (E2b packing, U23-TOKREPEAT, rem<9 analogs,
U23-R12C/D, trailing shorts, U10-CNT, Huffman shapes, veto-pin flip,
battery-rerun closure), not blockers.
