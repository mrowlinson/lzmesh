# COMP-VERIFY-R14.md — COMP-byte verification round14 (2026-09-17, M30 / DUT=M30)

DUT: M30 tree (u27 SHAPE-R12CD merged, wide-gap k-run rep-chain COMP).
Harness: R13's 15 scripts with 1-line PORT/POST pin each
(diff-verified logic-verbatim, 15/15, PRE pins untouched) →
`results.jsonl`, `SUMMARY.txt`, `exp.jsonl`, `m12proof.json`,
`shaper.jsonl`, `SHAPER.txt`, `shapesuf.jsonl`, `SHAPESUF.txt`,
`e2a.jsonl`, `E2A.txt`, `sliver8.jsonl`, `SLIVER8.txt`,
`e00za.jsonl`, `E00ZA.txt`, `shaper12.jsonl`, `SHAPER12.txt`,
`shaper12b.jsonl`, `SHAPER12B.txt`, `tokrepeat.jsonl`,
`TOKREPEAT.txt`, `e2c.jsonl`, `E2C.txt`, `e2c-bandext.jsonl`,
`E2C-BANDEXT.txt`, `e2b_r13.jsonl`, `E2B-R13.txt`, `rsw2.jsonl`,
`RSW2.txt`, `KEPTLEGS.txt`; new `r12cd_r14.py` → `r12cd_r14.jsonl`,
`R12CD-R14.txt`; new `prebytes_r14.py` (frozen-bytes proof, appends
`PREBYTES` line). Flushes FLUSH1-3. Binaries: port_cli 58081187…
(92616 B, built 10:37, M30) DIFFERS from R13 frozen binary (92456 B)
— merge landed; oracle_probe 5bd4fef5… (R3–R13-identical black-box
stdio). Frozen copies in `bin-freeze/` (sha256 re-verified,
cmp-identical to live). ALL probes run vs frozen binary. R12CD probes
use R13 frozen binary as PRE for direct pre/post merge proof. No
source read (build+run only). No commits. No `make clean`.

Corpus: R13's full set byte-verbatim (delta-exact): 179 cells + EXP
sweep + M12 proof + SHAPE-R 124 + SHAPE-P-SUF 175 + E2a 36 + sliver-8
+ e00/ZA 283 + SHAPE-R12 40 + SHAPE-R12B 45 + TOKREPEAT 40 + E2c 21
witnesses + 2132 sweep + 116 bandext + E2b-R13 36 cells + R2 7 cells
+ kept-legs 64 + NEW R12CD-R14 1210 cells (15 pins + 18 vetoes + 5 e00
+ 1172 sweep).

## 1. Merge confirm (M30 = u27 ACCEPTED, R12CD behavior flipped)

`make all` = nothing to do (M30 binaries current); freeze OK with
POST differing from R13 frozen binary (expected — u27 merged).
`make unit`: 827 PASS / 3 FAIL over 28 binaries (XFAIL 14, XPASS 6,
gate-neutral, unchanged) — full per-binary run with set -e bypassed
(make-run log stops at first fail; all post-fail binaries run clean).
Per-binary delta vs R13: 27/28 binaries IDENTICAL-or-green; new
m29-e2b-term 20/0 (test-lane landed E2b pins per R13 ask);
m27-e2c-veto 18/3 → 21/0 (F5 repinned 32/COMP per R13 ask — green);
only m26-shaper12b-veto 24/0 → 21/3. All 3 FAILs = interior-G3-12 n31
(e01/e05/e09): outlen=30 tag=01, test wants M26-true 37/RAW.
30/COMP is the u27 R12C interior-G3 flip target — stale veto pin, not
breakage (task-2 sweep proves oracle agreement on interior-G3 shapes:
129/185 flips byte-identical, rest both-valid with exact legs).
Log `unit.log`. Test-lane ask: repin interior-G3-12 veto to 30/COMP
(+ the GAPLOG-u27 Task-3 pin shapes, now answerable by behavior).

## 2. R12CD verdict: PROVEN (independent 5-pin + sweep confirmation)

New `r12cd_r14.py` (PRE=R13-frozen M29 vs POST=R14-frozen M30 vs live
oracle) + `prebytes_r14.py` frozen-bytes proof.

PINS 15 (5 GAPLOG-u27 goldens × e01/e05/e09): flips 15/15 (all PRE
RAW n+6 → POST COMP), pinok 15/15 (27/30/31/30/34 EXACT),
frameok 15/15 (tag/ds/bo>=9/bo<=fo/fo<ds/modes/single-block/END;
modes A1 0x08 tok-REPEAT-incl-tc1 / B 0x00 / LR 0x40 len-REPEAT as
claimed; C/E recorded 0x00/0x00), self/o_dec_p/p_dec_o 15/15,
ident 15/15 (every pin oracle-byte-identical, full-hex PHEX lines),
nondet 0. PINSEL 5/5: port bytes identical across e01/e05/e09 per
shape (selector-independent layout as claimed).

VETOES 18 (6 GAPLOG veto shapes × 3 sels): flips 0, rawok 18/18
(POST RAW n+6), legs 18/18. Oracle agrees RAW on TIER/REM9a/REM9b/
TRAIL1 (12 cells ident — oracle independently confirms the 9/10
knife-edge: RAW at rlast 8/9, COMP at rlast 10). Oracle COMP on
LITHUF ×3 (27B litc-13 Huffman gap, legs exact) and TRAIL2 ×3
(trailing-r2 = u28 lane, legs exact, fail-safe direction).

E00 5: POST RAW n+6 5/5, legs 5/5. E-e00 oracle COMP87 (Huffman-lane
gap, pre-existing direction, legs exact).

SWEEP e05 1172 (2-long 672 + 3-long 500, u27-spec grid): flips
EXACTLY 185 (u27's claimed 185 — independent count match), ALL
RAW→COMP, wide&&rlast>=10 on 185/185, BADFLIP 0 (U27-REM9 native
holds; zero rlast<10 takes). Flip legs self/o_dec_p/p_dec_o
185/185 — oracle-accepts 100% (real Apple decoder takes every u27
emission). flip_ident 129/185; 56 non-ident = both-valid style
deltas with exact legs (19 oracle-RAW vs port-COMP = port tighter;
37 oracle-COMP split 11 port-tighter / 6 same-size / 20
oracle-tighter). NONFLIP 987: nonident 121, all pre-existing style
deltas; PREBYTES byte-proof 987/987 (zero drift off-flip).
FAILSAFE postRAW_oraCOMP 48/987, legs 48/48 (known-gate TIER/lit-HUF
vetoes at big-L/G; PRE also RAW there). all_self/o_dec_p/p_dec_o/
o_self 1172/1172, nondet 0, crash 0.

R12CD status: PROVEN on M30. Wide-gap E1 cells flip RAW→COMP with
oracle byte-identity on all 5 goldens and oracle-acceptance on all
185 sweep flips; the merge battery decides remaining ident counts.

## 3. Full corpus: 29/29 row-identical, ZERO regressions

179 cells: `results.jsonl` ROW-IDENTICAL (COMP=130 RAW=45 END=4 fail=0;
self 130/130; o_dec_p=175 p_dec_o=175; ident=166; nondet=0 crash=0).
`SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows, incl
giant-ds), `m12proof.json` identical. No R12CD-shape overlap in the
179 corpus — M30 changes nothing there.

E2c witnesses + sweep: `e2c.jsonl` ROW-IDENTICAL (F5-e2bmove COMP32
pins hold, sweep 2132 untouched: FLIPBAND 173/173 inband + rlast<10,
KEPT min-rlast 10 badkept 0 keptident 143/143, VETOEXACT 173/173).
Bandext 116 ROW-IDENTICAL (flips 42, kept ident 64/64). `keptlegs.py`
closure: 64/64 kept-COMP ident + 4 legs. E2c veto fully live,
E2b-closure intact.

E2b-R13 36 rerun: ROW-IDENTICAL — E2b-TERM stays CLOSED on M30 (n39
32B pins, sweep 5/5, rsweeps, R2 7/7 all hold; u27 disjoint from
term shapes as designed: trailing shorts → u27 feat 0).

## 4. Cross-checks (all other files row-identical to R13)

- TOKREPEAT 40 rerun: ROW-IDENTICAL (merge-7 21/21 ident + pins +
  modes, e00 7/7, vetoes 6/6, extras 6/6 with E-long ident).
- SHAPE-R 124, SHAPE-R12 40, SHAPE-R12B 45 (incl carried g2b ×3
  TAGDELTA), SHAPE-P-SUF 175 (incl carried p31/e01 delta), E2a 36
  (34 ceiling + 2 U10-CNT), sliver-8 (8/8 ident, TAIL12 pin), e00/ZA
  283 (37/37 valid, 246/246 mutant): ALL ROW-IDENTICAL files.
- SPECFINAL-v2 triage reference unused (no spec triage needed — zero
  corpus drift; task-2 deltas are port==oracle byte-exact or a
  documented fail-safe with exact legs).

## 5. Residual gaps (lane-owned)

- Enc: R12CD PROVEN (this round; U23-R12C + U23-R12D closed).
  E2b-TERM CLOSED (holds). OPEN: trailing shorts (u28 terminator);
  U25-HUF litc>10 (LITHUF veto ×3 + E-e00 + bandext ODDFLIP ×3 +
  RSWEEP-R9, all fail-safe RAW with exact legs); j==0 blocked-first
  (TIER/exact-end fallback); g2b reverse style delta (carried);
  U23-TOKREPEAT (unobserved); u21/u23 rem<9 analogs; n>65535 U10-CNT
  RAW (2 E2a cells, frozen); k>10 + e00 Huffman + e00-E1 (Huffman
  lane); seq/text general COMP; U15-G4LONG 1B delta; p31/e01 L1
  take-point; U18-PMAX p33+; G8 split-schedule identity; R-002 F5.
  R5/R7/R8 battery-rerun closure (E1 growth decided there — note
  R12CD ident counts are new this round, battery baseline must
  re-freeze).
- Dec: none — no dec merge this round; e00/ZA + wrap splits re-frozen.
- Tests: m26-shaper12b-veto interior-G3-12 pins STALE (want 37/RAW,
  behavior is 30/COMP oracle-agreed) — test-lane repin needed to
  restore green gate; GAPLOG-u27 Task-3 pin shapes now pin-able
  against 30/31/27/34B behaviors. m27-e2c-veto F5 repin LANDED
  (green); m29-e2b-term pins LANDED (20/0).

## Round13 -> Round14 delta

| metric | R13 (M29 DUT, u28 merged) | R14 (M30 DUT, u27 merged) |
| R12CD (U23-R12C/D) | OPEN (E1 wide-gap RAW) | PROVEN — 5/5 pins oracle-ident, 185/185 flips oracle-accepted |
| R12CD pins (15) | n/a (PRE RAW n+6) | 15/15 flip, pinok 15/15, frameok 15/15, legs 15/15, ident 15/15 |
| R12CD sweep (1172) | n/a | 185 flips RAW→COMP, BADFLIP 0, legs 185/185, ident 995/1172 |
| frozen bytes off-flip | n/a | PREBYTES 987/987 byte-equal |
| port COMP emitted (179) | 130 | 130 (row-identical file) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 166 | 166 (zero drift) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| E2c witnesses / sweep 2132 | pins hold / VETOEXACT 173/173 | row-identical (veto live) |
| Bandext 116 / keptlegs | 42 flips / 64/64 | row-identical / 64/64 |
| E2b-TERM | CLOSED | CLOSED (rerun row-identical) |
| SHAPE-R/R12/R12B/SUF/E2a/sliver/e00-ZA/TOKREPEAT | frozen per R13 §5 | row-identical files (29/29 total) |
| EXP / M12 / pins | hold | identical files |
| unit gate | 807 PASS / 3 stale-FAIL (27 bin) | 827 PASS / 3 stale-FAIL (28 bin; F5 green, G3 stale) |
| crashes/nondet | 0 | 0 |

Row-level drift on 179+40+45+124+175+36+8+283+40+21+2132+116+36+7+64+EXP+M12:
0 rows. New this round: 1210-cell R12CD proof (15 pins + 18 vetoes +
5 e00 + 1172 sweep) + 987-cell frozen-bytes proof + this report.
POST binary differs from R13 (merge landed); oracle unchanged.

VERDICT: M30 R12CD-CONFIRMED — the u27 wide-gap rep-chain emits
oracle-byte-identical COMP on all 5 goldens across e01/e05/e09
(15/15 flips at exact pinned sizes with full framing/modes pins and
selector-independent bytes), all 185 sweep flips are oracle-accepted
through both real decoders with zero rlast<10 violations and zero
bad flips, all 987 non-flips are byte-frozen PRE→POST, the 6 veto
shapes hold RAW with oracle agreement on the 9/10 knife-edge, the
full carried corpus reproduces R13 with zero drift (29/29 files
row-identical, E2b stays CLOSED, E2c veto live), and the unit gate
shows only 3 stale interior-G3 veto pins (behavior is the oracle-
agreed 30B COMP the test predates). Remaining work is follow-ups
(trailing shorts, U25-HUF litc>10 terms, test-lane G3 repin + u27
pin landing, U23-TOKREPEAT, rem<9 analogs, U10-CNT, Huffman shapes,
battery-rerun re-baseline), not blockers. DUT=M30 frozen for the
next round.
