# COMP-VERIFY-R9.md — COMP-byte verification round9 (2026-09-17, M25)

Harness: R8 `harness.py`/`m12proof.py`/`shaper.py`/`shapesuf.py`/`e2a.py`/
`sliver8.py`/`e00za.py` with 1-line PORT pin each (diff-verified
logic-verbatim) → `results.jsonl`, `SUMMARY.txt`, `exp.jsonl`,
`m12proof.json`, `shaper.jsonl`, `SHAPER.txt`, `shapesuf.jsonl`,
`SHAPESUF.txt`, `e2a.jsonl`, `E2A.txt`, `sliver8.jsonl`, `SLIVER8.txt`,
`e00za.jsonl`, `E00ZA.txt`; new `shaper12.py` → `shaper12.jsonl`,
`SHAPER12.txt`. Flushes FLUSH1-4.
Binaries: port_cli 64325ad9… (75608 B, built 08:54, M25) + oracle_probe
5bd4fef5… (R3–R8-identical black-box stdio). Frozen copies in `bin-freeze/`
(sha256 re-verified, cmp-identical). ALL probes run vs frozen binary.
No source read (build+run only). No commits. No `make clean`.

Corpus: R8's 179 cells byte-verbatim (delta-exact) + same EXP sweep +
M12 proof + SHAPE-R 124 rerun + SHAPE-P-SUF 175 rerun + E2a 36 rerun +
sliver-8 rerun + e00/ZA 283 rerun + NEW SHAPE-R12 40 cells.

## 1. Merge confirm (M25 live)

Brief: mergeround13 merging u21 SHAPE-R12 → M25; WAIT then build.
FLUSH1 polls DECISIONS.md tail at 08:59: M25 already landed (Round-13
merge, enc-u21 SHAPE-R12, T1–T6). No wait needed.
- T1: u21 VERDICT Final (83/83 lane probe, C11 clean, no commits),
  SHAPE-R12 disjoint from u19, U21-LIT2 labeled oracle-decides; no dec
  merge (u6s planning-only, u6q already M24); enc diff = u21 hunks ONLY.
- T2: wholesale cp lane→port, cmp identical (3007 lines); delta exactly
  8 u21 hunks; zero merge edits.
- T3: `make clean` + `make all` exit 0, zero warnings.
- T4: `make unit` 691/0, selftest OK, smoke PASS (1232 cells e05).
- T5: transient probe (rm after) 7 cells × e01/e05/e09 = 21/21 flips at
  lane sizes, SELF + ORACLE-ACCEPTS + p_dec_o 21/21, e00 RAW 7/7,
  u19/run22 frozen; ident 9/21, 12 lead1-family style deltas (G8-class,
  U21-TOKREPEAT follow-up).
- T6: U21-LIT2 CONFIRMED merge-side (6/6 accepts + identical).

R9 rebuild: `make all` = nothing to do (binaries current); freeze OK.
`make unit`: 691 PASS / 0 FAIL, exit 0 — matches T4 exactly, first
all-green gate (m22-e2a 27/0 fixed, m24-e2a-tail 18/0, m24-u6q-dec 19/0,
roundtrip 127/0). Full log `unit.log` (single file, no abort split).

## 2. SHAPE-R12 proof POSITIVE (21/21 flips; U21-LIT2 6/6 accepts + ident)

New `shaper12.py`, 40 cells (merge-7 layouts reconstructed from GAPLOG-u21
Task 4 + merge-T5 pins: X=0x58/Y=0x59/Z=0x5A singleton bytes).

Merge-7 × e01/e05/e09 (21 cells): port COMP 21/21, SELF 21/21,
ORACLE-ACCEPTS 21/21, p_dec_o 21/21, nondet 0, crash 0, ident 9/21,
plast=ff 21/21 (END-exact).
- Size pins (T5: 26/27/26/24/27/31/30B): 18/21. All 6 two-short layouts
  pin-exact on all 3 selectors. The 3 misses are singleton3 × 3 (pin 30,
  actual 32 on BOTH port and oracle, byte-identical): my symmetric
  A12(X1)B12(Y1)C12(Z1)D12 reconstruction guess vs the merge's deleted
  transient probe (GAPLOG only says "3-singleton n51 COMP"). Not a port
  issue — port==oracle identical at 32B with all legs PASS proves the
  3-singleton LIT2 shape regardless of which n51 layout the merge used.
- U21-LIT2 (litsingle + singleton3 × 3 sels = 6): SELF 6/6,
  ORACLE-ACCEPTS 6/6, p_dec_o 6/6, IDENT 6/6. Merge-T6 CONFIRMED by
  independent re-proof on the frozen binary: non-first lit2 is
  oracle-verified, byte-identical to Apple. No U21-LIT2-REFUTED record.
- LEAD2 (3): ident 3/3, all legs PASS.
- LEAD1-family (12): ident 0/12, every leg exact both directions;
  deltas = U21-TOKREPEAT (oracle tok-REPEAT vs port tok-RAW on all-equal
  tok pairs), refined vs T5 text: lead1/lead1len/lead1esc are 1B shorter
  (fdiff=5, bo/fo differ by 1); lead1solo is SAME size 24=24 with a
  single modes-byte delta (0x40 vs 0x48, fdiff=13). Full hex pairs in
  SHAPER12.txt. G8-class style, both directions exact, lane follow-up.

Merge-7 × e00 (7): port RAW 7/7, all legs 7/7 (L0 excluded holds;
lead1esc-e00: oracle COMP 87B, port decodes it PASS — L0-general gap).
Lane vetoes × e05 (6): port RAW 6/6, all legs 6/6 (trailing short,
interior r2, adjacent shorts, TIER-1 n13, TIER-2 n24, lit-HUF n131 all
hold; oracle agrees RAW except V-lithuf COMP 36B, both-direction legs
PASS = Huffman-lane gap, fail-safe RAW on port).
Extras × e05 (6): 3 COMP (E-long/E-lead2big/E-midlit2) + 3 tiny-RAW
(gates veto), all legs 6/6, ident 5/6 (only E-long = lead1 style delta).

## 3. Full corpus: ZERO drift (row-identical to R8)

179 cells: `results.jsonl` ROW-IDENTICAL (COMP=130 RAW=45 END=4 fail=0;
self 130/130; o_dec_p=175 p_dec_o=175; ident=166; nondet=0 crash=0).
`SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows, incl
giant-ds), `m12proof.json` identical (legs 1-4 + gen + L0 + U15 pins).
M25 moves no valid-shape cell outside the SHAPE-R12 corpus (the
179-corpus contains no short-bearing k-run inputs).

## 4. Cross-checks (all row-identical to R8)

- SHAPE-R 124 rerun: `shaper.jsonl` ROW-IDENTICAL + `SHAPER.txt`
  identical (R8 §5 verdict holds: 42/42 COMP ident, vetoes agree-RAW).
  = u19/u21 disjointness proof on merged bytes (u19 frozen).
- SHAPE-P-SUF 175 rerun: `shapesuf.jsonl` ROW-IDENTICAL + `SHAPESUF.txt`
  identical (143/144 ident + carried p31/e01 take-point delta).
- E2a 36 rerun: ROW-IDENTICAL (COMP 34/34 self+accepts, p_dec_o 36/36,
  ident 34 = ceiling, 2 U10-CNT carried). Sliver-8: 8/8 ident, legs 8/8,
  END-exact, TAIL12 hex pin unchanged.
- e00/ZA 283 rerun: 37/37 valid ident, 246/246 mutant agree.
- SPECFINAL-v2 triage reference unused (no spec triage needed — every
  number matches a frozen oracle, an R8 pin, or a merge-T5 pin).

## 5. Residual gaps (lane-owned)

- Enc: U21-TOKREPEAT (tok-RAW vs oracle tok-REPEAT on all-equal pairs,
  1B or modes-only style delta, G8-class); U21-R12B (interior r2,
  adjacent/trailing shorts); n>65535 U10-CNT RAW (2 E2a cells, frozen);
  k>10 + e00-Huffman (Huffman lane); seq/text general COMP; U15-G4LONG
  1B delta; p31/e01 L1 take-point; U18-PMAX p33+; G8 split-schedule
  identity; R-002 F5.
- Dec: none — no dec merge this round; e00/ZA + wrap splits re-frozen.
- Tests: none red (691/0 all-green).

## Round8 -> Round9 delta

| metric | R8 (179+175+124+36+8+283) | R9 (+40) |
| SHAPE-R12 merge-7x3 (new) | n/a (RAW n+6 pre-merge) | 21/21 COMP, legs 21/21, ident 9/21 |
| U21-LIT2 oracle-accepts (new) | n/a (labeled risk) | 6/6 accepts + 6/6 ident CONFIRMED |
| SHAPE-R12 size pins (new) | n/a | 18/21 (3 = singleton3 layout guess, both sides 32B ident) |
| SHAPE-R12 vetoes/extras (new) | n/a | vetoes 6/6 RAW, extras legs 6/6 |
| port COMP emitted (179) | 130 | 130 (row-identical file) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 166 | 166 (zero drift) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| SHAPE-R rerun (124) | 42/42 COMP ident | row-identical file |
| SHAPE-P-SUF rerun (175) | 143/144 ident + carried delta | row-identical file |
| E2a (36) / sliver-8 | 34 ceiling / 8/8 ident | row-identical files |
| e00 valid / mutants | 37/37 / 246/246 | row-identical files |
| EXP / M12 / pins | hold | identical files |
| unit gate | 649 PASS / 5 by-design-FAIL | 691 PASS / 0 FAIL |
| crashes/nondet | 0 | 0 |

Row-level drift on 179+124+175+36+8+283+EXP+M12: ZERO rows. All movement
is the additive 40-cell SHAPE-R12 corpus proving the intended fix.

VERDICT: M25 CONFIRMED — enc-u21 SHAPE-R12 is live and proven on frozen
bytes (21/21 RAW→COMP flips with SELF + oracle-accepts + p_dec_o exact,
vetoes fail-safe, no crash/nondet), U21-LIT2 independently CONFIRMED
(6/6 oracle-accepts, 6/6 byte-identical — the 1-step extrapolation is
Apple-verified), and the entire valid-shape corpus is frozen to the row
(14/14 rerun files identical). Remaining work is follow-ups
(U21-TOKREPEAT style, U21-R12B, U10-CNT, Huffman shapes), not blockers.
