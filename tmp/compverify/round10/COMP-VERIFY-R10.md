# COMP-VERIFY-R10.md — COMP-byte verification round10 (2026-09-17, M26)

Harness: R9 `harness.py`/`m12proof.py`/`shaper.py`/`shapesuf.py`/`e2a.py`/
`sliver8.py`/`e00za.py`/`shaper12.py` with 1-line PORT pin each
(diff-verified logic-verbatim) → `results.jsonl`, `SUMMARY.txt`,
`exp.jsonl`, `m12proof.json`, `shaper.jsonl`, `SHAPER.txt`,
`shapesuf.jsonl`, `SHAPESUF.txt`, `e2a.jsonl`, `E2A.txt`,
`sliver8.jsonl`, `SLIVER8.txt`, `e00za.jsonl`, `E00ZA.txt`,
`shaper12.jsonl`, `SHAPER12.txt`; new `shaper12b.py` →
`shaper12b.jsonl`, `SHAPER12B.txt`. Flushes FLUSH1-3.
Binaries: port_cli 5187e592… (75768 B, built 09:24, M26) + oracle_probe
5bd4fef5… (R3–R9-identical black-box stdio). Frozen copies in
`bin-freeze/` (sha256 re-verified, cmp-identical). ALL probes run vs
frozen binary. No source read (build+run only). No commits. No `make clean`.

Corpus: R9's 179 cells byte-verbatim (delta-exact) + same EXP sweep +
M12 proof + SHAPE-R 124 rerun + SHAPE-P-SUF 175 rerun + E2a 36 rerun +
sliver-8 rerun + e00/ZA 283 rerun + SHAPE-R12 40 rerun + NEW SHAPE-R12B
45 cells.

## 1. Merge confirm (M26 live)

Brief: M26 merging u23 SHAPE-R12B; build now, no waiting.
FLUSH1 polls DECISIONS.md tail: M26 already landed (Round-14 merge,
enc-u23 SHAPE-R12B). No wait needed.
- T1: u23 VERDICT Final (88/88 flip + 52/52 freeze, C11 clean, no
  commits), disjoint from u19/u21 by construction + proven. u24 NOT
  final (implement-only, no compile/probe/verdict) → code EXCLUDED;
  u6t/u6u FINAL zero-code → no dec merge.
- T2: NO wholesale cp (lane holds u24-nonfinal): 8 surgical edits onto
  port file; post-merge port-vs-lane diff == EXACTLY the 6 u24 Task-2
  edits and nothing else; u23 bytes verbatim. Port enc 3007 → 3369
  lines. Dec untouched.
- T3: `make clean` + `make all` exit 0, zero warnings.
- T4: `make unit` 721 PASS / 3 FAIL (merge count excludes new m26
  tests), all 3 = m25-shaper12-veto adjacent-shorts pins ([X1,Y1,A12,
  B12] n26 → now COMP 27B tag 01) flipped BY DESIGN by the u23 fix;
  pins assert oracle-REFUTED u21-veto bytes (merge proves oracle emits
  byte-identical COMP on that exact cell, see T5); pin flip is
  test-lane-owned, outside merge write-allow. selftest OK, smoke PASS
  (1232 cells e05).
- T5: transient probe (rm after) 7 cells (6 lane goldens + veto
  adjacent) × e01/e05/e09 = 21/21 RAW(n+6)→COMP at lane-predicted
  sizes 29/27/29/29/30/33/27B EXACT, SELF 21/21, ORACLE-ACCEPTS 21/21,
  p_dec_o 21/21, e00 RAW 7/7, freeze pins hold. Ident 18/21: all IDENT
  except g2b [A9,X2,B9,C9] ×3 (oracle RAW 35B vs port COMP 29B —
  reverse style delta, both directions exact). Non-first lit3 leg
  (u23 risk point) oracle-verified merge-side.
- T6: g2b-shape rows flip both-RAW-agree → ENC_DIFF (both-valid,
  S5.9.a); style-delta reading, not defect reading.

R10 rebuild: `make all` = nothing to do (binaries current); freeze OK.
`make unit`: exit 2, aborts at m25-shaper12-veto (set -e) with exactly
the 3 predicted adjacent-shorts FAILs (outlen=27 tag=01, want 32/00).
Direct per-binary runs past abort: 761 PASS / 3 FAIL over 25 binaries
(merge 721 + new m26-shaper12b 16/0 + m26-shaper12b-veto 24/0 = 761;
only red = the 3 by-design pins). Logs `unit.log` (make) +
`unit-direct.log` (all 25 binaries past abort).

## 2. SHAPE-R12B proof POSITIVE (21/21 flips; lit3 oracle-verified)

New `shaper12b.py`, 45 cells (6 GAPLOG-u23 goldens + veto-adjacent
cell, X=0x58/Y=0x59/Z=0x5A singleton bytes, merge-T5 pins).

Merge-7 × e01/e05/e09 (21 cells): port COMP 21/21, SIZE PINS 21/21
(lane-predicted 29/27/29/29/30/33/27 EXACT, zero misses — no
reconstruction guess this round, GAPLOG-u23 layouts explicit), SELF
21/21, ORACLE-ACCEPTS 21/21, p_dec_o 21/21, nondet 0, crash 0,
ident 18/21, plast=ff 21/21 (END-exact). Pre-merge RAW n+6 (merge-T5
M25-baseline reconstruction) → post-merge COMP = 21/21 flips.
- LIT3 (g2a/g2b/g11/leadg2/g2esc × 3 = 15, the u23 risk point):
  SELF 15/15, ORACLE-ACCEPTS 15/15, p_dec_o 15/15, IDENT 12/15.
  Non-first lit3+extra0 is oracle-verified: every lit3 cell the oracle
  also frames COMP is byte-identical (incl 5B-len-esc g2esc ×3 and
  TIER-2-equality g11 ×3); the 3 non-ident are the g2b reverse delta
  (oracle accepts port's lit3 COMP byte-exact). No HEX pairs: zero
  COMP/COMP non-ident cells (only TAGDELTA rows, g2b ×3).
- LEAD11 (lead11/vetoadj × 3 = 6, proven alphabet): legs 6/6,
  IDENT 6/6. The 3 red unit pins assert oracle-REFUTED bytes:
  oracle emits byte-identical COMP 27B on [X1,Y1,A12,B12] × 3 sels.
- g2b ×3: port COMP 29B (bo18 fo18) vs oracle RAW 35B (tag 00), all
  legs PASS both directions = merge-T5/T6 reverse style delta
  CONFIRMED (S5.9.a both-valid).

Merge-7 × e00 (7): port RAW 7/7, all legs 7/7 (L0 excluded holds;
g2esc-e00: oracle COMP 87B, port decodes it PASS — L0-general gap,
same class as R9 lead1esc-e00).
Lane vetoes × e05 (7): port RAW 7/7, all legs 7/7 (trail, G==3 via
[1,2] and [1,1,1], lead L==3, n20 TIER-2, n8 C6/TIER-1 all hold with
oracle agreeing RAW+ident; V-lithuf litc25: oracle COMP 42B, port
decodes PASS — Huffman-lane gap, fail-safe RAW, same class as R9).
Extras × e05 (6): 4 COMP (E-g2lead2/E-g2multi/E-mix/E-g2long, ALL
byte-identical to oracle incl multi-gap and 202B long) + 2 both-RAW
agree (E-trailg2 trailing-short veto; E-g11lead lead[1,1]+interior
[1,1] combo RAW on BOTH sides = shared gate behavior, fail-safe, not
a gap). Legs 6/6, ident 6/6.
Freeze run22 × e00/e01/e05/e09 (4): COMP 23B pins 4/4, ident 4/4
(u9 frozen).

## 3. Full corpus: ZERO drift (row-identical to R9)

179 cells: `results.jsonl` ROW-IDENTICAL (COMP=130 RAW=45 END=4 fail=0;
self 130/130; o_dec_p=175 p_dec_o=175; ident=166; nondet=0 crash=0).
`SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows, incl
giant-ds), `m12proof.json` identical (legs 1-4 + gen + L0 + U15 pins).
M26 moves no valid-shape cell outside the SHAPE-R12B corpus (the
179-corpus contains no G==2-gap k-run inputs).

## 4. Cross-checks (all row-identical to R9)

- SHAPE-R 124 rerun: `shaper.jsonl` ROW-IDENTICAL + `SHAPER.txt`
  identical (42/42 COMP ident, vetoes agree-RAW). = u19/u21/u23
  disjointness proof on merged bytes (u19/u21 frozen).
- SHAPE-R12 40 rerun: ROW-IDENTICAL (21/21 flips, U21-LIT2 6/6
  accepts+ident, pinok 18/21 with the same singleton3 layout-guess
  miss, LEAD1 TOKREPEAT fdiffs [5,13], vetoes 6/6 RAW, extras 3 COMP
  ident 5/6). Correction to R10 FLUSH1 prediction: R9 V-intr2/V-adj
  (INTERIOR [r2]/[1,1] at n26) do NOT flip — both-RAW ident, oracle
  agrees (TIER-2 gate: n26 fails where n28 g11 passes by 28<=28
  equality). The flipped veto pin is the LEAD-[1,1] cell (vetoadj in
  the R12B corpus), a different cell.
- SHAPE-P-SUF 175 rerun: `shapesuf.jsonl` ROW-IDENTICAL +
  `SHAPESUF.txt` identical (143/144 ident + carried p31/e01 delta).
- E2a 36 rerun: ROW-IDENTICAL (COMP 34/34 self+accepts, p_dec_o 36/36,
  ident 34 = ceiling, 2 U10-CNT carried). Sliver-8: 8/8 ident, legs
  8/8, END-exact, TAIL12 hex pin unchanged.
- e00/ZA 283 rerun: 37/37 valid ident, 246/246 mutant agree (no dec
  merge this round; decode frozen).
- SPECFINAL-v2 triage reference unused (no spec triage needed — every
  number matches a frozen oracle, an R9 pin, a GAPLOG-u23 golden, or a
  merge-T5 pin; the g2b reverse delta is merge-T6-classified S5.9.a).

## 5. Residual gaps (lane-owned)

- Enc: g2b reverse style delta (port COMP / oracle RAW on 3-gap-adjacent
  shape, both valid — scheduler/take-point question for enc lane);
  U23-R12C (interior G>=3); U23-R12D (lead L>=3, first-token esc);
  trailing shorts (rep-chain-unrepresentable); U23-TOKREPEAT (u23 same
  tok-RAW pattern as U21-TOKREPEAT — unobserved in R12B corpus: zero
  COMP/COMP non-ident cells); U21-TOKREPEAT (12 lead1-family cells,
  G8-class); n>65535 U10-CNT RAW (2 E2a cells, frozen); k>10 + e00
  Huffman + e00-E1 (Huffman lane); seq/text general COMP; U15-G4LONG
  1B delta; p31/e01 L1 take-point; U18-PMAX p33+; G8 split-schedule
  identity; R-002 F5.
- Dec: none — no dec merge this round; e00/ZA + wrap splits re-frozen.
- Tests: 3 red = m25-shaper12-veto adjacent-shorts pins asserting
  oracle-REFUTED RAW bytes; flip to COMP-pins is test-lane-owned
  (this lane proves oracle emits byte-identical COMP on that cell).

## Round9 -> Round10 delta

| metric | R9 (179+40+124+175+36+8+283) | R10 (+45) |
| SHAPE-R12B merge-7x3 (new) | n/a (RAW n+6 pre-merge) | 21/21 COMP, pins 21/21, legs 21/21, ident 18/21 |
| non-first lit3 oracle-verify (new) | n/a (labeled risk) | 15/15 accepts, 12/15 ident (3 = g2b rev-delta) |
| LEAD-[1,1] oracle-verify (new) | n/a (u21 veto) | 6/6 accepts + 6/6 ident (unit red pins refuted) |
| SHAPE-R12B vetoes/extras/freeze (new) | n/a | vetoes 7/7 RAW, extras legs 6/6, freeze 4/4 pins |
| port COMP emitted (179) | 130 | 130 (row-identical file) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 166 | 166 (zero drift) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| SHAPE-R12 rerun (40) | 21/21 flips, vetoes 6/6 RAW | row-identical files |
| SHAPE-R rerun (124) | 42/42 COMP ident | row-identical file |
| SHAPE-P-SUF rerun (175) | 143/144 ident + carried delta | row-identical file |
| E2a (36) / sliver-8 | 34 ceiling / 8/8 ident | row-identical files |
| e00 valid / mutants | 37/37 / 246/246 | row-identical files |
| EXP / M12 / pins | hold | identical files |
| unit gate | 691 PASS / 0 FAIL | 761 PASS / 3 by-design FAIL (veto pins) |
| crashes/nondet | 0 | 0 |

Row-level drift on 179+40+124+175+36+8+283+EXP+M12: ZERO rows. All
movement is the additive 45-cell SHAPE-R12B corpus proving the
intended fix.

VERDICT: M26 CONFIRMED — enc-u23 SHAPE-R12B is live and proven on
frozen bytes (21/21 RAW→COMP flips at lane-predicted sizes EXACT with
SELF + oracle-accepts + p_dec_o exact, vetoes fail-safe, no
crash/nondet), non-first lit3 independently oracle-VERIFIED (15/15
accepts, identical wherever oracle frames COMP — the extrapolation
risk is closed), the 3 red unit pins proven oracle-REFUTED
(byte-identical COMP on the veto cell), and the entire valid-shape
corpus frozen to the row (16/16 rerun files identical). Remaining work
is follow-ups (U23-R12C/D, trailing shorts, TOKREPEAT watch, U10-CNT,
Huffman shapes, veto-pin flip), not blockers.
