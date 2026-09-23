# COMP-VERIFY-R8.md — COMP-byte verification round8 (2026-09-17, M24)

Harness: R7 `harness.py`/`m12proof.py`/`shaper.py`/`shapesuf.py`/`e2a.py`
with 1-line PORT pin each (diff-verified logic-verbatim) → `results.jsonl`,
`exp.jsonl`, `SUMMARY.txt`, `m12proof.json`, `shaper.jsonl`, `SHAPER.txt`,
`shapesuf.jsonl`, `SHAPESUF.txt`, `e2a.jsonl`, `E2A.txt`; new `sliver8.py`
→ `sliver8.jsonl`, `SLIVER8.txt`; new `e00za.py` → `e00za.jsonl`,
`E00ZA.txt`. Flushes FLUSH1-4.
Binaries: port_cli beef761f… (75464 B, built 08:45, M24) + oracle_probe
5bd4fef5… (R3–R7-identical black-box stdio). Frozen copies in `bin-freeze/`
(sha256 re-verified). ALL probes run vs frozen binary. No source read.
No commits. No `make clean`.

Corpus: R7's 179 cells byte-verbatim (delta-exact) + same EXP sweep +
M12 proof + SHAPE-R 124 rerun + SHAPE-P-SUF 175 rerun + E2a 36 rerun +
NEW sliver-8 forensics + NEW e00/ZA spots (37 valid + 246 mutants).

## 1. Merge confirm (M24 live)

Brief: mergeround12 merging u22 E2a-tail + u6q → M24; WAIT then build.
FLUSH1 holds at 08:43 (DECISIONS.md tail = M23, no M24). M24 lands 08:45:
dec-u6q P1-mech (e00 5B-overlong u<=254 → C16-FAIL + ZA [9,bo)-slack
tolerance, 2 surgical hunks) + enc-u22 E2a-remainder (TEST2-only absorb +
RAW tiny-tail, port-vs-lane diff EMPTY). `make all` exit 0 zero warnings.

`make unit`: 649 PASS / 5 FAIL — matches M24 T5 exactly. Only red =
m22-e2a sliver pins (16394-16397 → 41/42/43/44B, 49165 → 70B — all
R7-oracle sizes, the u22 fix itself BY DESIGN). Everything else green
incl new m23-match-wrap 12/0, m19-m12 9/0 (M23-stale fixed lane-side),
m21-wrap 8/0, roundtrip 127/0. Full logs `unit.log` + `unit-rest.log`
(set -e abort pattern as R7).

## 2. E2a proof POSITIVE (29→34 ident; sliver-8 8/8 byte-identical)

36 cells: port COMP 34/34 self, ORACLE-ACCEPTS 34/34, p_dec_o 36/36,
ident 29→34, nondet 0, crash 0.
- R7→R8 diff: EXACTLY 5 rows move, ALL slivers → ident=True at R7-oracle
  sizes (16394-16397: 27B→41/42/43/44B; 49165: 53B→70B). Other 31 rows
  byte-identical (o53/B1/onsets/absorbs/guards/singles frozen).
- Sliver-8 forensics (16394-16397 + 49162-49165, incl the 3 windows absent
  from the corpus): 8/8 ident, 8/8 self, 8/8 o_dec_p, 8/8 p_dec_o, 8/8
  END-exact. ds chains match oracle exactly ([16385]+RAW9..12 /
  [16385,32768]+RAW9..12). Tail-12 hex = tag00+u32(12)+12 literals+END —
  exactly R7's oracle shape statement. Full 8-window class closed vs
  Apple bytes.
- u22 lane claims (1787/1787) CONFIRMED on the merged binary: sliver
  sizes, oracle-shape match, byte-freeze elsewhere.

TARGET CORRECTION (brief said 36/36): only non-ident = 2 U10-CNT
RAW-carried cells (65536/100000, port-RAW vs oracle-COMP 79B) — u22
leaves n>65535 RAW by design (GAPLOG-u22 out-of-scope, frozen). They
cannot flip this round, so 34/36 is the true ceiling and it is HIT.
u22's "all 7 in-corpus slivers flip" miscounts (5 slivers + 2 U10-CNT
in the corpus); the code is exactly right, the prediction text is off
by the 2 carried cells. E2a remainder = CLOSED except carried U10-CNT.

## 3. e00/ZA spots POSITIVE (u6q half cross-checked, 283 cells)

- Part A valid e00 sweep (37 cells, runs n=0..30 + 00/FF textures at
  22/258/259): ident 37/37, self 36 + 1 exit-10 (n=0 END, as R7 ZERO
  rows), o_dec_p 36, p_dec_o 36. u6q decode change = valid-shape no-op.
- Part B mutant differential (246 cells: truncation at EVERY k +
  header-byte flips + bo/fo 0/max + trailing slack × 4 oracle base
  frames e00-run22/run258, e05-p2n35/run100): port-vs-oracle agree
  246/246, disagree 0 — accept/refuse + output bytes match Apple on
  every forged byte tried, spanning the u6q fetch/slack paths.
- Complements (not redone): merge-T6 forged 5/5 (P1 overlong refuse /
  P2 minimal accept / P3 slack accept / P4 exact accept / P5 underlong
  refuse) + unit m21-wrap-split 8/0 + m23-match-wrap 12/0 + m16-mtf-za
  7/0 — all green.

## 4. Full corpus: ZERO drift (row-identical to R7)

179 cells: `results.jsonl` ROW-IDENTICAL (COMP=130 RAW=45 END=4 fail=0;
self 130/130; o_dec_p=175 p_dec_o=175; ident=166; nondet=0 crash=0).
`SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows, incl
giant-ds), `m12proof.json` identical (legs 1-4 + gen + L0 + U15 pins).
M24 moves no valid-shape cell outside the E2a corpus (whose 5 flips are
the intended fix; the 179-corpus contains no sliver-window sizes).

## 5. Cross-checks

- SHAPE-R 124 rerun: `shaper.jsonl` ROW-IDENTICAL + `SHAPER.txt`
  identical (R7 §2 verdict holds: 42/42 COMP ident, vetoes agree-RAW).
- SHAPE-P-SUF 175 rerun: `shapesuf.jsonl` ROW-IDENTICAL + `SHAPESUF.txt`
  identical (143/144 ident + carried p31/e01 take-point delta).
- SPECFINAL-v2 triage reference unused (no spec triage needed — every
  number matches a frozen oracle or R7 pin).

## 6. Residual gaps (lane-owned)

- Enc: n>65535 U10-CNT RAW (2 E2a cells, frozen); k>10 + e00-Huffman
  (Huffman lane); seq/text general COMP; U15-G4LONG 1B delta; p31/e01
  L1 take-point; U18-PMAX p33+; G8 split-schedule identity; R-002 F5.
- Dec: none new — u6q P1-mech verified both targeted (merge-T6) and
  differential (R8 Part B) + valid-shape no-op (R8 Part A).
- Tests: m22-e2a 5 sliver pins need updating to split shapes (41/42/43/
  44B + 70B); they assert oracle-REFUTED U20-TAIL13 absorbs.

## Round7 -> Round8 delta

| metric | R7 (179+175+124+36) | R8 (+8+283) |
| E2a ident (36) | 29 | 34 (+5 slivers, all True) |
| sliver-8 class (new) | 5/8 in-corpus ident | 8/8 ident, legs 8/8 |
| port COMP emitted (179) | 130 | 130 (row-identical file) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 166 | 166 (zero drift) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| SHAPE-R rerun (124) | 42/42 COMP ident | row-identical file |
| SHAPE-P-SUF rerun (175) | 144/144 COMP, 143/144 ident | row-identical file |
| EXP / M12 / pins | legs hold | identical files |
| e00 valid sweep (new, 37) | n/a | 37/37 ident |
| mutant differential (new, 246) | n/a | 246/246 agree |
| unit gate | 638 PASS / 4 stale-FAIL | 649 PASS / 5 by-design-FAIL |
| crashes/nondet | 0 | 0 |

Row-level drift on 179+124+175+EXP+M12: ZERO rows. All movement is the
5 intended E2a sliver flips plus additive new corpora.

VERDICT: M24 CONFIRMED both halves — enc-u22 closes the E2a remainder
(5/5 in-corpus slivers + 3/3 out-of-corpus windows byte-identical with
Apple, everything else frozen; 34/36 = ceiling with U10-CNT carried),
and dec-u6q is a valid-shape no-op (37/37 e00 ident) whose fetch/slack
behavior matches the oracle on 246/246 differential mutants. Valid-shape
corpus frozen to the row; remaining work is follow-ups (m22-e2a pin
update, U10-CNT, Huffman shapes), not blockers.
