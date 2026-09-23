# COMP-VERIFY-R7.md — COMP-byte verification round7 (2026-09-17, M22)

Harness: `harness.py` + `m12proof.py` R6-verbatim except 1-line PORT pin
to frozen binary -> `results.jsonl`, `exp.jsonl`, `SUMMARY.txt`,
`m12proof.json`; new `shaper.py` -> `shaper.jsonl` (124 cells),
`SHAPER.txt`; new `e2a.py` -> `e2a.jsonl` (36 cells), `E2A.txt`;
`shapesuf.py` rerun -> row-identical `shapesuf.jsonl`. Flushes FLUSH1-4.
Binaries: port_cli dc32d2bb… (75448 B, built 08:13:18, M22) + oracle_probe
5bd4fef5… (R3–R6-identical black-box stdio). Frozen copies in `bin-freeze/`
(sha256 re-verified). ALL probes run vs frozen binary (see mid-run note).
No source read. No commits. No `make clean`.

Corpus: R6's 179 cells byte-verbatim (delta-exact) + same EXP sweep +
M12 proof + shapesuf 175-cell rerun + NEW 124-cell SHAPE-R corpus +
NEW 36-cell E2a corpus + 179-cell HEAD-vs-freeze sweep.

## 1. Merge confirm (M22 live, pinned mid-run)

Brief: enc-u19 SHAPE-R + enc-u20 E2a-split merged, proofs green, build
now. `make all` nothing-to-do (08:13:18 binaries). Behavior confirms
both lanes live: k-run COMP flips (task 2) + budget-split multis (task 3)
+ new unit suites m22-e2a 27/0 + m22-shaper 42/0 green.

MID-RUN EVENT (08:19): sibling lane rewrote src/lzmesh_dec.c + rebuilt
port_cli (hash dc32d2bb -> 34960235, same size; mtime metadata only, no
source read). Encode spot-check old-vs-new identical. R7 pinned to frozen
M22 for every probe (shaper rerun vs freeze: byte-identical files); task-4
HEAD sweep certifies the decode change moves zero valid-shape cells.

`make unit`: 638 PASS / 4 FAIL. Only red = m19-m12 stale expectations
(L0 n=62880/62881/62882/65535 now 79B 3-block, test wants old 27/53) —
exactly the u20-intended flip (lane: old singles were R4-divergent; split
= the fix). Merge/test-expectation owned. Full logs `unit.log` +
`unit-rest.log` (post-abort suites run individually: set -e stops the loop).

## 2. SHAPE-R proof POSITIVE (42/42 byte-identical, both families)

Two families (A = 0x41+i runs; B = LCG-offset runs), legs self-exact +
oracle-accepts + p_dec_o + byte-ident + determinism + header:
- Sweep k2 (10 patterns) + k3/k4/k5/k8/k10 (6 patterns) x e01/e05/e09 x
  2 fams = 96 cells: port COMP 42/96, self 42/42, ORACLE-ACCEPTS 42/42,
  p_dec_o 96/96, ident 96/96, nondet 0. Every COMP byte-identical with
  Apple; every small-pattern RAW agrees RAW at equal length (TIER gates
  align, not just fail-closed).
- COMP shapes (7 patterns): (12,12)/(20,20)/(100,100) 25B, (300,12)/
  (12,300) 30B len-RAW, (12,12,12) 27B, (10x5) 31B; bo==fo, no suffix,
  headers equal both sides.
- Lane pin EXACT: k2-12+12-e05 = 25B `01180000000e000e00 4142 0747 02
  40 000200020002000000 ff` (ds24 bo14 fo14, lit/tok/len/modes/footer as
  claimed) — and oracle emits the SAME 25 bytes. SHAPE-R is Apple's
  actual shape for this class; no style delta observed.
- e00 exclusion: small k-run both-RAW ident; (100,100) port-RAW vs
  oracle-COMP 67B = lane-predicted open Huffman-lit gap (legal RAW).
- Vetoes: TIER-1 n6, TIER-2 n20, D==fo n15, short-run (12,2,12),
  boundary (11,11) x3 sels — ALL agree-RAW ident. k>10 (11x5): port-RAW
  vs oracle-COMP 47B = lane-predicted open (Huffman lane).
- Harmonic: u9/u12/u18 frozen ident; u15 aaba 28v29 = carried style delta.
- Zero crashes, zero nondet, zero misses in 124 cells.

## 3. E2a split proof SPLIT-POSITIVE (schedule confirmed, slivers diverge)

L0 runs at e00 across the u20 budget schedule + edges + pins + guards,
legs self + oracle-accepts + p_dec_o + ident + first-header ds + hex:
- 36 cells: port COMP 34/34 self, ORACLE-ACCEPTS 34/34, p_dec_o 36/36,
  ident 29/36, nondet 0, crash 0.
- o53 PIN EXACT: n=22027 -> 53B byte-identical, ds [16385,5642].
  2-block onset 16398 49B ident; 16400/32768/32780/49153/49154 ident.
- U20-B1 CONFIRMED: 3-block 49166/49170 75B + 62880/62881/65535 79B ALL
  byte-identical (both textures); middle header `01 00800000` = ds 32768,
  Apple's own bytes. o79 count+shape exact.
- U20-TAIL13 FALSIFIED (new, precise): oracle has NO tail minimum beyond
  TEST2 — tail 9..12 splits with a RAW tiny-tail block (16394..16397:
  41/42/43/44B; 49162..49165: 67/68/69/70B; tail-12 hex shows tag `00` +
  12 literals). Port absorbs tail<13. Divergence windows: r1/r2 in 9..12
  (n 16394-16397 + 49162-49165) = 8 L0-run cells. Port frames legal (self
  + oracle-accepts PASS); fix = absorb tail<=8 only + RAW tiny-tail
  (enc-lane owned). Boundaries agree: r1=8 single ident, r2=8/r2=1
  2-block ident.
- L1/5/9 no-split guards 6/6 single-27B ident. Small singles frozen
  (23B/27B ident). n>65535 port-RAW vs oracle-COMP = carried U10-CNT open.
- Caveat: e2a.py's `blocks()` offset parser mis-fires on multi-block
  frames (assumed 26B slots wrong) — verdict rests on byte-identity +
  first-header ds0 + frame hex, all unambiguous.

## 4. Full corpus: +4 ident, confined to E2a cells

179 cells: COMP=130 RAW=45 END=4 fail=0; self 130/130; o_dec_p=175
p_dec_o=175; ident 162 -> 166; nondet=0 crash=0. Row-level R6->R7: EXACTLY
4 rows differ (plen+ident -> True on run32768/run65535/run62880/run62881);
other 175 rows byte-identical. EXP: 6 rows plen-only change (port frame
27->79B), all legs PASS. m12proof: 4 length/head fields move (62881 now
79B `0101400000…`, 3-block ds0=16385), all legs PASS. U15/N35 pins, EXP
capped, ZERO/END rows hold.

## 5. Cross-checks

- shapesuf rerun: `shapesuf.jsonl` BYTE-IDENTICAL to R6 (175 cells — M22
  moves no u18/u12/u15 shape). `SHAPESUF.txt` 2-line count-label diff
  (69 vs 72): committed-filter artifact (`id[1:3]` drops p9); R6's own
  jsonl yields 69 under it, so R6's txt came from another script rev.
  Row level: true sweep 144/144 COMP, 143/144 ident (p31/e01 known
  delta), p9 6/6 COMP ident — R6's claim holds.
- HEAD-vs-freeze: full 179-cell harness vs 08:19 HEAD (34960235, stable)
  -> results/exp/SUMMARY ALL BYTE-IDENTICAL to frozen run. Sibling
  decode change = zero valid-shape effect; R7 verdicts hold under both.
- R6 e00za wrap probes NOT rerun (decode-lane owned; L-site frame layout
  changed under M22 from single-27B to 79B 3-block, offsets need a
  lane-owned update first). R6's match-FAIL recommendation stands as the
  likely content of the 08:19 dec change — closure belongs to a decode
  round, not this one. SPECFINAL-v2 triage reference unused (no spec
  triage needed).

## 6. Residual gaps (lane-owned)

- Enc: sliver windows r1/r2 9..12 (absorb->RAW-split + RAW tiny-tail
  shape); k>10 + e00-Huffman (Huffman lane/bit packer); seq/text general
  COMP; U19-R12 runs<3; U18-PMAX p33+; U10-CNT n>65535 e00; R-002 F5.
- Dec: 08:19 change unverified here (valid-shape no-op certified; wrap
  behavior belongs to a decode round) + carried giant-ds strictness,
  u6j T/R, ZA/REV-16 closure counts.
- Tests: m19-m12 4 stale expectations need updating to 53/79B schedule.

## Round6 -> Round7 delta

| metric | R6 (179+175+13) | R7 (179+175+124+36) |
| port COMP emitted (179) | 130 | 130 (zero drift) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 162 | 166 (+4 E2a flips, all True) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| SHAPE-R (new, 96 sweep) | n/a (RAW) | 42/42 COMP ident, accepts 42/42 |
| E2a split (new, 36) | n/a (27/53B) | 29/36 ident; sched+o53+B1 exact |
| SHAPE-P-SUF rerun (175) | 144/144 COMP, 143/144 ident | row-identical file |
| EXP / M12 / pins | capped / closed / hold | legs hold, E2a lengths move |
| wrap mutants | lit agree / match diverge | not rerun (dec-owned) |
| unit gate | 474/0 | 638 PASS / 4 stale-FAIL (m12) |
| crashes/nondet | 0 | 0 |

Row-level drift on 179: FOUR rows (all E2a -> ident). All other movement
is in the two new additive corpora.

VERDICT: M22 encode half CONFIRMED twice over — SHAPE-R 42/42 COMP
byte-identical with Apple across 2 families / 7 patterns / 3 selectors
(E1 k-run class closed), and E2a budget schedule + o53 + U20-B1 middle
byte-identical (only the 8-cell sliver windows diverge, legally, on the
TAIL13 absorb). Valid-shape corpus frozen except the four E2a flips to
ident; sibling decode relink certified zero-effect here. Remaining work
is follow-ups, not blockers: sliver RAW-split shape, m19-m12 expectation
update, and a decode-owned wrap-probe rerun.
