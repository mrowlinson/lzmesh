# Q9-REQUEST — packer oracle encode legs (pack3)

Owner: enc-pack3. Date: 2026-09-17. No commits.
Context: pack2 8/8 oracles GREEN (enc 6356 untouched); PRECEDENCE
AMBIGUOUS (Reading A alleq-wins vs Reading B small-wins); T5
SOLVER HELD H1/H2/H3. This request files ALL oracle-side legs
needed to unblock: precedence ruling, T5 rollback pads, T1/T5
COUNT-REPLAY goldens.
Budget: 21 encodes + 2 golden provisions. Cap: 60. HEADROOM: 39.

Mode-tag code used throughout: 0=RAW, 1=REPEAT, 2=spec-HUF
(speculative HUFFMAN attempt; rollback iff bits>=8n per S5.5).

## Leg (a) — precedence distinguisher (13 encodes)

Question: n in 1..10 AND all-equal — REPEAT (Reading A,
list-positional, alleq gate first) or RAW (Reading B, n<=10
cost floor dominates)? Spec S5.5 L570-571 lists both rules with
no order clause; n=0 excluded (0->RAW covers fully, alleq
vacuous — NOT an overlap).

Vectors (all single-byte value 0x41 'A' unless noted):

| # | input bytes | n | alleq | pred-A | pred-B |
|---|-------------|---|-------|--------|--------|
| a01 | 41 | 1 | 1 | REPEAT(1) | RAW(0) |
| a02 | 41 41 | 2 | 1 | REPEAT(1) | RAW(0) |
| a03 | 41 x3 | 3 | 1 | REPEAT(1) | RAW(0) |
| a04 | 41 x4 | 4 | 1 | REPEAT(1) | RAW(0) |
| a05 | 41 x5 | 5 | 1 | REPEAT(1) | RAW(0) |
| a06 | 41 x6 | 6 | 1 | REPEAT(1) | RAW(0) |
| a07 | 41 x7 | 7 | 1 | REPEAT(1) | RAW(0) |
| a08 | 41 x8 | 8 | 1 | REPEAT(1) | RAW(0) |
| a09 | 41 x9 | 9 | 1 | REPEAT(1) | RAW(0) |
| a10 | 41 x10 | 10 | 1 | REPEAT(1) | RAW(0) |
| a11 | 00 x5 | 5 | 1 | REPEAT(1) | RAW(0) |
| c11 | 41 x11 | 11 | 1 | REPEAT(1) | REPEAT(1) |
| c05 | 41 42 43 44 45 | 5 | 0 | RAW(0) | RAW(0) |

Notes:
- a01/a05/a10 = n=1/5/10 edges (nominate 5x'A' as canonical
  distinguisher); full sweep a01-a10 checks boundary exactness
  per-n (any split inside 1..10 falsifies BOTH pure readings and
  forces a refined rule — rig asserts unanimity first).
- a11 = symbol-independence control (0x00 vs 0x41 at n=5).
- c11 = control: n=11 alleq -> REPEAT under BOTH readings.
- c05 = control: n=5 mixed ('ABCDE') -> RAW under BOTH.
- Oracle returns per vector: mode tag + full output bytes
  (REPEAT tag vs RAW tag must be byte-visible per S5.2).
- Decision rule: all a01-a11 REPEAT => A; all RAW => B;
  controls MUST match (else oracle/suite fault, not a ruling);
  any mixed split => NEITHER (re-scope, do NOT flip oracle).

Budget leg (a): 13 encodes.

## Leg (b) — T5 pad vectors, n=51 u=44 rollback (4 encodes)

Question: speculative-HUF bit-cost vs rollback gate bits>=408
(8*51), and Q00/R02 pad residue bytes (counts-restored /
bytes-stale, S5.5 L571-576). Unblocks H1 (golden len[44] shape)
+ H2 (stale-window mapping) + COUNT-REPLAY T5 golden.

Vector b1 (canonical T5-shape, n=51, u=44):
- bytes 0..43: 0x01..0x2C (44 distinct values, one each)
- bytes 44..50: 0x01..0x07 (7 repeats; freq profile: seven
  symbols x2, thirty-seven symbols x1)
- hex: 01 02 ... 2C 01 02 03 04 05 06 07 (51 bytes total)

Vector b2 (arrangement variant, same multiset reversed):
- bytes 0..6: 0x07..0x01; bytes 7..50: 0x2C..0x01
- purpose: does residue/pad placement depend on symbol order?

Vectors b3/b4 (freq-shape variants, n=51, u=44):
- b3: one symbol x8 (0x01 x8), 43 symbols x1 (0x02..0x2C),
  laid out distincts-first then repeats.
- b4: same multiset as b3, repeats-first.
- purpose: bit-cost sensitivity (rollback gate margin) + H1
  second golden profile.

Predictions (both readings agree — n=51>10, alleq=0):
- mode oracle: spec-HUF (2) in all four.
- rollback oracle: 1 iff HUF bits>=408 else 0 (margin unknown;
  b3/b4 skew may flip the gate — THAT is the data wanted).
- pads: Q00/R02 pad bytes carry rollback residue (stale HUF
  bytes under restored counts); exact positions = H2 answer.

Oracle returns per vector: mode tag, HUF bit-cost (or
rollback taken/not), FULL output bytes incl Q00/R02 pads,
and (H1 ask) the 44-symbol code-length vector len[44] the
oracle's package-merge produced (maxlen<=10, Kraft==0x10000).

Budget leg (b): 4 encodes + len[44] provisions (b1 canonical,
b3 second profile; b2/b4 lengths optional).

## Leg (c) — T1/T5 pad vectors for COUNT-REPLAY byte-ident (4 encodes + 2 provisions)

Question: COUNT-REPLAY byte-ident goldens (S5.5 L580-581 gate:
"T1/T5 + Q00/R02 pad vectors"). T1 input is NOT defined
in-wall (only the gate mention); Test4 text "11-13 RAW" most
plausibly reads tok-domain (tok-RAW at counts 10-13, S5.5
L572-573), NOT byte-mode (byte oracle: n=11..13 non-alleq ->
spec-HUF). Leg (c) pins this down both ways.

Vectors c1-c4 (Test4-range, our side; mixed content, never
all-equal: bytes 0x41+i mod 0x5B cycling, i.e. distinct
until wrap):
- c1: n=11 mixed. pred byte-mode: spec-HUF(2) both readings.
- c2: n=12 mixed. pred byte-mode: spec-HUF(2) both readings.
- c3: n=13 mixed. pred byte-mode: spec-HUF(2) both readings.
- c4: n=14 mixed. pred byte-mode: spec-HUF(2) both readings.
- Oracle ALSO reports tok-domain mode per vector: if tok
  counts land 10-13 expect tok-RAW(0); at 14+ expect HUF(2).
  (c1-c4 decide whether "Test4 11-13 RAW" is byte- or
  tok-domain: byte-RAW outputs would REFUTE our byte oracle
  and re-scope Test4; tok-RAW with HUF bytes CONFIRMS the
  tok-domain reading.)

Provisions (oracle-side goldens, 0 of our encodes):
- P-T1: T1 canonical input bytes + FULL output bytes incl
  Q00/R02 pads, as the oracle suite defines T1.
- P-T5: T5 canonical input bytes + FULL output bytes incl
  Q00/R02 pads (cross-check vs our b1-shape; if oracle T5
  input differs from b1, P-T5 input becomes the H1 golden
  profile instead).

Oracle returns per vector/provision: mode tags (byte +
tok), rollback flag, FULL output bytes incl pads.

Budget leg (c): 4 encodes + 2 provisions.

## Budget rollup

| leg | encodes | provisions |
|-----|---------|------------|
| (a) precedence | 13 | 0 |
| (b) T5 pads | 4 | len[44] x2 |
| (c) T1/T5 replay | 4 | P-T1, P-T5 |
| TOTAL | 21 | — |
| CAP | 60 | HEADROOM 39 |

Headroom reserved for: re-runs on suite fault, b2/b4 length
vectors if b1/b3 ambiguous, and any B-vs-refined-rule
follow-up if leg (a) splits.

## VERDICT owed on answers

- (a) unanimous => flip-or-keep oracle alleq gate (one-line,
  L6148/L6150 order) + assert overlap in selftest_s55.
- (b) => H1 golden len[44] (solver cross-check) + H2
  stale-window map + T5 COUNT-REPLAY golden.
- (c) => Test4 domain pinned (byte vs tok) + T1/T5
  COUNT-REPLAY goldens => P4 merge-battery byte-ident legs.
