# COMP-VERIFY-R12.md — COMP-byte verification round12 (2026-09-17, M28-refused / DUT=M27)

DUT: M27 tree (M28 REFUSED u25 merge; enc reverted to M27 state).
Harness: R11's 12 scripts with 1-line PORT/POST pin each
(diff-verified logic-verbatim, 12/12) → `results.jsonl`, `SUMMARY.txt`,
`exp.jsonl`, `m12proof.json`, `shaper.jsonl`, `SHAPER.txt`,
`shapesuf.jsonl`, `SHAPESUF.txt`, `e2a.jsonl`, `E2A.txt`,
`sliver8.jsonl`, `SLIVER8.txt`, `e00za.jsonl`, `E00ZA.txt`,
`shaper12.jsonl`, `SHAPER12.txt`, `shaper12b.jsonl`, `SHAPER12B.txt`,
`tokrepeat.jsonl`, `TOKREPEAT.txt`, `e2c.jsonl`, `E2C.txt`,
`e2c-bandext.jsonl`, `E2C-BANDEXT.txt`; new `e2b_r12.py` →
`e2b_r12.jsonl`, `E2B-R12.txt`. Flushes FLUSH1-4. Binaries: port_cli
1712c060… (75768 B, built 10:05, M28-reverted) cmp-IDENTICAL to the
R11 frozen binary + oracle_probe 5bd4fef5… (R3–R11-identical
black-box stdio). Frozen copies in `bin-freeze/` (sha256 re-verified,
cmp-identical). ALL probes run vs frozen binary. E2b probes use R11
frozen binary as PRE for direct pre/post revert proof. No source read
(build+run only). No commits. No `make clean`.

Corpus: R11's full set byte-verbatim (delta-exact): 179 cells + EXP
sweep + M12 proof + SHAPE-R 124 + SHAPE-P-SUF 175 + E2a 36 + sliver-8
+ e00/ZA 283 + SHAPE-R12 40 + SHAPE-R12B 45 + TOKREPEAT 40 + E2c 21
witnesses + 2132 sweep + 116 bandext + NEW E2b-R12 27 cells (21
revert + 1 oracle-pin + 5 sweep spots).

## 1. Merge confirm (M28 = REFUSAL, tree == M27)

Brief said "WAIT for M28 then build" (u25 E2b-TERM → M28). M28 landed
~10:10 as a REFUSAL, not a merge (DECISIONS.md:846-928, M17
precedent), tree reverted to M27-green:
- T1: u25 VERDICT Final read (GAPLOG-u25 09:55, 4 hunks, u26 broad veto
  REMOVED); pre-merge port-vs-lane diff EXACTLY the 4 u25 hunks.
- T2: merged wholesale (3834 lines, zero merge edits) → compverify
  REFUTED (T5) → REVERTED by exact 4-hunk reverse + u26 veto restore
  (final 3407 lines / 127544 bytes = M27 size; byte-identity to
  pre-merge unprovable without VCS, size + lines + behavior match).
- T5 REFUTATION (transient probe, 111 pass / 9 fail): merged n39 x3
  emits COMP35 lane-layout-EXACT but SELF-refused x3 + ORACLE-REFUSED
  x3 + NONIDENT x3 (oracle emits 32B COMP, not u25's quoted R5 "35B
  pin"). Sweep n=19/27 both-RAW agree; n=39/107/307 terminator-COMP
  refused both sides, oracle uniformly 3B tighter (32/32/36B). E2c
  legs + freeze HELD under merged code (veto-removal safe; only
  terminator BYTES malformed). U25-OVH + U25-LENORD REFUTED at merge
  (S5.9.a). Port decodes oracle's 32B exact → defect enc-side.
- T5b ORACLE-32B PIN (n39 e05): tag 01 ds39 bo21 fo21, lit R=8 ZERO
  overhang, tok 07 C0, len ONE extra 0x04, modes 0 tokc2 lenc2 litc8
  distc0 + END, full hex pinned.
- T6 REVERT re-gate: unit exit 0 (810/0, 27 binaries, test lane landed
  m27-e2c-veto 21/0 mid-round), selftest OK, smoke PASS (1232 cells),
  revert-check 21/21. Merging would have baked self-refusing bytes +
  flipped E2b-459 ENC_DIFF → ROUNDTRIP/CROSS_FAIL at battery rerun.
- T4 honesty note: merged-code gates were green-but-blind (789/0, no
  pin covers 9B-blocked SHAPE-R shapes) — test-lane coverage gap.

R12 rebuild: `make all` = nothing to do (M28 binaries current);
freeze OK with POST cmp-identical to R11 frozen binary (revert is
byte-exact at binary level, stronger than M28's size+lines+behavior
claim). `make unit`: exit 0, 810 PASS / 0 FAIL over 27 binaries
(XFAIL 14, XPASS 6, gate-neutral) = M28 T6 EXACT. Per-binary delta vs
R11: m22-shaper 38/4→42/0 (test lane repinned to RAW pins), +m27-e2c-veto
21/0 +m27-tokrepeat 25/0, other 23 binaries identical counts.
Log `unit.log`. Coordinator redirect (M28 refused, no M28 will land):
R12 runs on M27 current tree as baseline, DUT=M27 noted here,
E2b-TERM recorded open-pending-u28-rework.

## 2. E2b verdict: NO FLIP (refusal corroborated, open-pending-u28)

New `e2b_r12.py` (PRE=R11-frozen vs POST=R12-frozen vs live oracle).
Merged 35B bytes untestable (reverted, zero files kept); the
SELF-refused/ORACLE-refused legs rest on the merge-T5 record,
corroborated here via oracle pin + revert behavior.

REVERT 21 cells (7 R11 witnesses × e01/e05/e09): flips 0, prebytes
21/21, pins 21/21 (F1 RAW35, F2 RAW38, F3 RAW30, F4 RAW39, F6 COMP27
kept, F5 n39 RAW45, 6x6 RAW42), SELF 21/21, ORACLE-ACCEPTS 21/21,
p_dec_o 21/21, o_self 21/21, nondet 0, ident 18 with identmatch 21/21
(F5 ×3 = oracle-COMP32 move, carried). M28-T6 revert-check 21/21
independently reproduced (this lane adds prebytes + o_self legs).

OPIN O32-n39-e05: oracle COMP32, pinok TRUE — all 11 M28-T5b checks
(tag/ds39/bo21/fo21/lit/tok07C0/len1604/footer/END/len32/full-hex).
Lit note: merge probe used run bytes 0x23/AA/BB, this lane R11 A/B/C
— lit CONTENT remapped (41 42³ 43⁴), STRUCTURE (R=8, ZERO overhang)
exact, full hex byte-match on remapped input → oracle 32B layout
GENERALIZES across run bytes. Legs: self + o_dec_p + p_dec_o + o_self
ALL PASS. u25's "35B oracle pin" REFUTED on live oracle (32B at every
structural field except tok; corroborates M27-T5b COMP32).
SWEEP (r0,3,4) e05 n=19/27/39/107/307: post RAW all 5 (veto live),
oracle RAW25/RAW33/COMP32/COMP32/COMP36 = M28-T5 oracle sizes EXACT;
flips 0, all four legs 5/5. n=19/27 both-RAW ident; n≥39 E2b→E1
carried moves (port fail-safe RAW, oracle tighter COMP).

E2b-TERM status: OPEN-PENDING-U28-REWORK. Next step per M28 is enc-lane
rework (match oracle 32B layout: lit=R zero-overhang + len=[live…,0x04]
per T5b hypothesis, decode-verify with REAL decoders both sides before
reflushing), not merge; M18-style override needs coordinator order.

## 3. Full corpus: ZERO drift (24/24 files row-identical to R11)

179 cells: `results.jsonl` ROW-IDENTICAL (COMP=130 RAW=45 END=4 fail=0;
self 130/130; o_dec_p=175 p_dec_o=175; ident=166; nondet=0 crash=0).
`SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows, incl
giant-ds), `m12proof.json` identical. DUT=M27 == R11 DUT at the binary
level, so exact reproduction is the PASS criterion — met on every row.

## 4. Cross-checks (24/24 files row-identical to R11)

- TOKREPEAT 40 rerun: ROW-IDENTICAL (merge-7 21/21 ident + pins + modes,
  e00 7/7, vetoes 6/6, extras 6/6 with E-long ident).
- E2c 21 + 2132 + 116 rerun: ROW-IDENTICAL (witnesses pins 21/21 +
  identmatch 21/21; sweep 316→143 flips 173/173 ident+legs VETOEXACT
  173/173 kept min-rlast 10; bandext 82 flips = 39 ident + 43 mapped
  moves, kept 24/24). E2c veto live and boundary-exact on DUT=M27.
- SHAPE-R 124, SHAPE-R12 40, SHAPE-R12B 45 (incl carried g2b ×3
  TAGDELTA), SHAPE-P-SUF 175 (incl carried p31/e01 delta), E2a 36
  (34 ceiling + 2 U10-CNT), sliver-8 (8/8 ident, TAIL12 pin), e00/ZA
  283 (37/37 valid, 246/246 mutant): ALL ROW-IDENTICAL files.
- SPECFINAL-v2 triage reference unused (no spec triage needed — every
  number matches a frozen oracle, an R11 pin, a GAPLOG-u25 claim
  disposition, or a merge-T5/T5b pin; F5/bandext moves remain
  lane-predicted S5.9.a both-valid, count-neutral).

## 5. Residual gaps (lane-owned)

- Enc: E2b-459 OPEN-PENDING-U28-REWORK (oracle 32B layout pinned at
  M28-T5b; u25 35B approach refuted on legs + live-oracle size);
  g2b reverse style delta (carried); U23-TOKREPEAT (unobserved);
  u21/u23 rem<9 analogs; U23-R12C (interior G≥3); U23-R12D (lead L≥3);
  trailing shorts; n>65535 U10-CNT RAW (2 E2a cells, frozen); k>10 +
  e00 Huffman + e00-E1 (Huffman lane); seq/text general COMP;
  U15-G4LONG 1B delta; p31/e01 L1 take-point; U18-PMAX p33+; G8
  split-schedule identity; R-002 F5. R5/R7/R8 battery-rerun closure
  (E2c-120 ident count + E1 growth decided there).
- Dec: none — no dec merge this round; e00/ZA + wrap splits re-frozen.
- Tests: unit gate FULLY GREEN (810/0) after test-lane repins (m22 RAW
  pins + m27-e2c-veto 21/0 + m27-tokrepeat 25/0); remaining test-lane
  ask is M28-T4 n39-shape pins (unit + battery corpus) so the u28
  re-merge gates on something.

## Round11 -> Round12 delta

| metric | R11 (M27 DUT) | R12 (M27 DUT, M28-refused) |
| E2b-TERM flip | n/a (u25 reads-only) | NO FLIP — u25 COMP35 refuted (merge-T5 legs), tree reverted |
| E2b revert proof (new) | n/a | 21 cells: 0 flips, prebytes 21/21, pins+legs 21/21 |
| Oracle-32B pin (new) | F5 COMP32 noted (3 cells) | 11/11 M28-T5b checks + hex + 4 legs; generalizes run bytes |
| M28 sweep spots (new) | n/a | post RAW 5/5, oracle 25/33/32/32/36 = merge record exact |
| port COMP emitted (179) | 130 | 130 (row-identical file) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 166 | 166 (zero drift) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| TOKREPEAT / E2c / bandext | 21/21 ident; 173/173; 82 flips | row-identical files (veto live, moves mapped) |
| SHAPE-R/R12/R12B/SUF/E2a/sliver/e00-ZA | frozen per R11 §5 | row-identical files (24/24 total) |
| EXP / M12 / pins | hold | identical files |
| unit gate | 760 PASS / 4 by-design FAIL (25 bin) | 810 PASS / 0 FAIL (27 bin: +m27-e2c-veto +m27-tokrepeat, m22 repinned) |
| crashes/nondet | 0 | 0 |

Row-level drift on 179+40+45+124+175+36+8+283+40+21+2132+116+EXP+M12:
ZERO rows. The only new bytes in round12 are the 27-cell E2b-R12 proof
corpus and this report. POST binary cmp-identical to R11 binary.

VERDICT: M28-REFUSAL CONFIRMED — the reverted tree is M27 to the byte
(frozen POST cmp-identical to R11 frozen binary), M27 behavior
reproduced on all ~3400 cells with zero drift (24/24 files
row-identical), the M28-T6 revert-check 21/21 independently
reproduced with prebytes + o_self legs, the M28-T5b oracle-32B pin
corroborated 11/11 with full-hex match generalizing across run bytes
(refuting u25's 35B pin on the live oracle), and the unit gate is
fully green (810/0, M28-T6 exact). E2b-TERM is OPEN-PENDING-U28-REWORK
with a pinned oracle target (32B: lit=R zero-overhang, len=[live,0x04]);
E2b-459 stays ENC_DIFF (fail-safe RAW vs tighter COMP, legs exact both
directions). Remaining work is follow-ups (u28 rework with real-decoder
verification, n39-shape pins, U23-TOKREPEAT, rem<9 analogs, U23-R12C/D,
trailing shorts, U10-CNT, Huffman shapes, battery-rerun closure), not
blockers. DUT=M27 baseline frozen for the u28 re-proof.
