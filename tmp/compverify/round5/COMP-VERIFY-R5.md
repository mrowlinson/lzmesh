# COMP-VERIFY-R5.md — COMP-byte verification round5 (2026-09-17, M19)

Harness: `round5/harness.py` (R4-verbatim: 179 cells + EXP sweep) ->
`results.jsonl`, `exp.jsonl`, `SUMMARY.txt`; `m12proof.py` (R4-verbatim)
-> `m12proof.json` (M12 legs + L0 sizes + U15 pins).
Binaries: port_cli sha256 5d1ca811… (74984 B, built 07:03:30, M19) +
oracle_probe 5bd4fef5… (R3/R4-identical black-box stdio, DECODE_SIZE
for dec). Frozen copies in `bin-freeze/` (sha256 re-verified).
No source read (DECISIONS.md tail + stat metadata only). No commits.
No `make clean` (preserves results/r8probe/ merge evidence).

Corpus: R4's 179 cells byte-verbatim (delta-exact, zero cell drift) +
same EXP sweep (3 shapes x port-/oracle-sourced COMP x caps
511/512/513/1536/full/slack + giant-ds mutant x caps 512/1536).

## 1. Merge confirm (M19 closed, built immediately)

DECISIONS MERGE-M19 T1–T5 flushed, no u18, lanes stable (enc 07:01:11,
dec 06:28:41 = u6k FINAL, GAPLOG-u17 07:02:03). M19 = enc-u17 M12
later-block fix only (5 edits inside u16 section, fires only L0
n>62880 multi-block); dec untouched byte-identical (u6m NO-OP).
`make all` nothing-to-do; `make unit` exit 0: 377 PASS / 0 FAIL
(64/84/4/18/18/3/7/47/5/127 — merge-gate totals reproduced exactly;
comp-roundtrip 84 incl L0cap 62881+62882 XFAIL->PASS).

## 2. M12 3-leg proof POSITIVE (independent confirmation of merge claim)

L0 62881 e00 (port 53B head 01d17a… unchanged, oracle 79B unchanged):
- leg1 port-dec-port53: rc=0 62881B byte-exact (R4: rc=10) FIXED
- leg2 oracle-dec-port53: rc=0 62881B byte-exact (R4: rc=10) FIXED
- leg3 port-dec-oracle79: rc=0 byte-exact (stays PASS)
- leg4 control 62880 27B: self + oracle-dec PASS (frozen)
L0 65535: self + o_dec_p exit-10 -> PASS (FIXED); 32768/65536/100000
all legs PASS (65536/100k port-RAW-by-design, legal). General 62881
e01/e05/e09 27B self+oracle PASS (unchanged). U15 pins hold (aaba100
28v29, g4neg 32v33, all PASS).
M12 CLOSED as roundtrip. Byte-identity vs oracle 79B still open
(2-blk vs 3-blk split schedule, G8).

## 3. COMP rate (port enc): 130, unchanged

179 cells: COMP=130 RAW=45 END=4 fail=0. Oracle: COMP=135 RAW=40 END=4.
Per-selector port COMP: e00=20 e01=30 e05=50 e09=30 (self-pass
20/30/50/30 — e00 now perfect). u17 changed ZERO emission decisions:
all 179 ptag/otag/plen/olen identical to R4.

## 4. Self-roundtrip port dec(port enc): 128/130 -> 130/130

175/179 PASS overall; COMP 130/130 + RAW 45/45. ZERO COMP misses —
first round with no COMP-FAIL rows. Only misses in corpus are the 4x
n=0 exit-10 symmetric with oracle (same empty-framing artifact as
R1–R4). Determinism: re-encode byte-identical (0 nondet). Zero
crashes/timeouts.

## 5. Oracle cross-check

- enc byte-ident 162/179, unchanged (R3-subset 159 + 3 gen62881).
  All 13 non-ident n>0 explained as in R4 (seq/text E-B2 open, 8x U15
  1–2B style deltas oracle-accepted, run62880/32768 block-split style,
  run62881/65535 now-roundtripping 2-blk-vs-3-blk style, 65536/100000
  port-RAW-by-design vs oracle-COMP, both legs PASS).
- oracle dec(port enc): 173 -> 175 (misses = 4x n=0 ONLY — M12 pair now
  Apple-accepted; decoder refuses NOTHING above n=0 on either side).
- port dec(oracle enc): 175/179 (misses = 4x n=0 ONLY, unchanged).
  Port decodes every oracle byte incl all 135 oracle-COMP.
- N35 pin HOLDS: p2-n35 e01/e05/e09 tok@11..12 = 7f00, 25B
  byte-identical (untouched by u17). MTF V1/V2 merge-forges untouched
  by this corpus; rep-bearing oracle shapes all decode PASS.

## 6. Expansion capped (re-verified byte-identical)

exp.jsonl BYTE-IDENTICAL to R4: 32/32 legit cap cells port==oracle
with correct prefix (no over-emit anywhere, max emitted = min(cap,
ds)); giant-ds edge unchanged (ds-only mutant cap512: port rc=10 0B
vs oracle 512B prefix — port stricter, fail-closed; cap1536 both
rc=10 agree). u17 (encode-only, L0 n>62880 arm) cannot move decode
caps; confirmed empirically zero drift.

## 7. Residual gaps (lane-owned, all fail-closed or legal-RAW)

- Enc E-B2 remainder: seq/text still port-RAW vs oracle-COMP (needs
  Huffman lane/bit packer + scheduler; unchanged since R1).
- Enc U15-G4LONG 1B style delta (28v29/32v33 + 28v26/30v28):
  legal non-parity per S5.9.a, oracle-accepts, byte-identity open (G8).
- Enc G8 split-schedule identity (2-blk 53B vs oracle 3-blk 79B):
  roundtrip-closed, byte-identity open.
- Dec: ZERO refuses on n>0 on either side now. Giant-ds ds-only
  cap512 strictness (S5) + u6j T/R proof + ZA fuzz-rerun closure
  count + REV-16 count still open (carried from M18).

## Round4 -> Round5 delta

| metric | R4 (179) | R5 (179) |
| port COMP emitted | 130 | 130 (zero emission drift) |
| COMP self-roundtrip | 128/130 | 130/130 (+2 M12 pair) |
| oracle dec(port) | 173 | 175 (+2 M12; rest = 4 zero-artifact) |
| port dec(oracle) | 175 | 175 (rest = 4 zero-artifact) |
| enc byte-ident | 162 | 162 |
| EXP capped | 32/32 legit ident; 1 mutant edge | byte-identical file |
| crashes/nondet | 0 | 0 |

Row-level diff: exactly 2 cells x 2 fields (run62881-e00, run65535-e00:
self + o_dec_p exit-10 -> PASS). The most surgical possible close.

VERDICT: M12 62881 CONFIRMED CLOSED as roundtrip on M19 — merge-proof
3/3 reproduced independently (legs 1+2 flipped fail-closed->byte-exact,
leg3 stays PASS), full corpus 130/130 COMP self-roundtrip with zero
drift anywhere else, N35 pins hold, expansion CAPPED byte-identical to
R4. Remaining enc gaps (E-B2 seq/text, U15 1B delta, G8 split-schedule
identity) are known lane-owned items; decode now refuses nothing above
n=0 on either side.
