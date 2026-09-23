# STATUS-R4 — PERFMUST-R4 flush log (perf lane, black-box CLI only)

## FLUSH-1 (Task 1 done)
- DUT: `tmp/portrepo` at MERGE-M33 close (enc M32 u29 SHAPE-R-TRAIL 4649 lines;
  dec u6w B1-narrow 1751 lines; unit 933/0, smoke PASS per DECISIONS).
  u30 VERDICT Final but HELD (not in DUT); c19 held. So enc-2x covers
  u27/u29 (+u19-u28) vs R3 (M21: enc-u18, dec-u6p). u30 growth NOT measurable.
- Build: `make all` -> "Nothing to be done" (binaries fresh 11:26). No edits.
- Frozen: round4/bin/port_cli md5 64bdc1393a820c9f3a504d4e3fc3f396
  sha256 6f40761ebd0b1204c02ad5fd589564cce0ddf2178536cda57d4541c64148b820
  round4/bin/liblzmesh.a md5 dd0ec4179694da7c63fbabb277add194
  sha256 aeae95f41c4d66fab5a235cc91498c18b2384e320411d43b0037110bf85933bd
- CLI contract (probed black-box, no source reads):
  enc: `port_cli enc {e00,e01,e05,e09,0xE05} < in > out` rc 0/10
  dec: `port_cli dec <level-ignored> < in > out` rc 0/10, DECODE_SIZE optional
  32xA e05 -> 23B COMP, roundtrip byte-exact.
- MUSTs source: SPECFINAL-v2 App B (PM-D1..PM-D13 decoder-side; enc perf
  context ENCPERF2/DECPERF). AMENDLOG has no PERF section (spec brief note
  recorded; requirements taken from App B + R3 MUST table).
- Method note: wall mandates CLI-built binaries only, so R4 timing is
  process-level (subprocess wall), NOT R3 in-process. Absolute R3 numbers
  not directly comparable; growth measured A/B vs frozen R3 CLI if present,
  else within-DUT shape differentials + overhead-subtracted rates.

## FLUSH-2 (Task 2 done: enc-2x may-grow check)
- Baseline: round3/bin/port_cli.r9 md5 90d3199173e72e4967b0d22d0608a2a0
  MATCHES PERFMUST-R3.md. Same 23B on 32xA control. R3 DUT=M21, R4 DUT=M33.
- Overhead floor (n=0/1 enc): min ~4-6ms, med 11-20ms, heavy tails (shared
  rig). Sequential-batch A/B INVALID (fam-order-correlated drift); redid as
  INTERLEAVED paired A/B (bench_pair.py, r9/r4 back-to-back, order flipped
  per rep, 15 reps, per-pair ratio r4/r9).
- Paired enc: 184 rows (256K s0 / 1M s0,38,76 / 4M s0,38,76 / 16M s0 x4 fams).
  Outputs byte-identical r9/r4 184/184 (FNV match) — pure time growth.
- Growth (median per-pair ratio, seed-pooled): e00 ALL FLAT (0.85-1.12);
  zeros e01+ FLAT (0.94-1.05 at 1M/4M/16M — R3 zeros-2x did NOT compound);
  runs e01/e05/e09 x1.42-1.65 (1M/4M/16M, tight ranges — REAL ~1.5-1.6x);
  text/random/mixed/edge e01+ x1.09-1.27 (mild ~1.15-1.25x). 256K noisy.
- NO 2x blowup anywhere. Worst systematic = runs-family reject-path analysis
  (rep-chain u19/u21/u23/u27/u29 + trail scans full input, still emits RAW).
  Lane-owned follow-up; bytes unchanged.
- Data: logs/enc_ab.tsv (superseded sequential, kept), logs/enc_pair.tsv.

## FLUSH-3 (Task 3 done: dec throughput)
- Paired dec A/B (own bytes each side; enc outputs identical so same bytes):
  287 rows (64K/256K/1M/4M x 6fam x 3seed x 4lvl). Ratios ALL ~1.0
  (pooled medians 0.9-1.1, extremes noise). NO dec growth R3->R4:
  u6w/u6q/u6r/u6k/u6l add zero measurable decode cost.
- Correctness: 96-cell roundtrip+determinism (enc twice) 0 bad.
- A2 levelblind: same blob under 4 level args, skew 1.16-1.32 (3 sets),
  PASS noise-banded (mins overhead-floored ~4-7ms).
- L0 multiblock (53B/79B 2-3blk): roundtrip OK; absolute rates floored.
  Cleanest fill rate = W1 min2 (Task 4): 247MB/s bytewise, G3-class.
- GAP: Huffman-bearing dec unmeasured (wall bars oracle bytes; port emits
  no Huffman pre-E-B2; forge needs lane bit-packer). Follow-up proposed.
- Data: logs/dec_pair.tsv.

## FLUSH-4 (Task 4 done: worst-case hunt)
- F1 min2 27B->16M: DECODES, sha pin e6c907c2 HIT (L=0x41). min-of-15:
  r4 67.95ms = 247MB/s bytewise d=1 fill; prat 1.10. Worst absolute dec
  cell; linear, no cliff.
- F2 T62912 ACCEPT (tok 0x00; 0x40 refuses) 5.96ms vs F3 T62913 REFUSE
  4.58ms both sides (r9 has D-B7 too). Ceiling holds; refuse fast
  (pre-replay gate); no inverted cliff.
- F4 4000xRAW250: prat 0.96, ~2.4us/blk above floor. No setup blowup.
- W5 enc-16M: runs-e09 prat 1.43 (43MB/s, worst enc cell), edge/mixed
  1.20-1.30. Consistent with Task 2; no new cliff. All emit RAW n+6.
- A1 census: 40 cells (matrix+periodic to 64K), E09>E05 inversions 0/40
  (port level-identical bytes). MUST-NOT holds trivially; census kept.
- Data: forge.py, worst.py (+ outputs in logs below).

## FLUSH-5 (Task 5 done: report + verdict)
- PERFMUST-R4.md written. Verdicts: 7 PASS (determinism, roundtrip, A1, A2,
  enc-2x, dec-no-growth, ceiling-no-cliff), 2 UNVERIFIED-wall (a)(b),
  1 GAP (Huffman dec), A5 carried INFO.
- Headlines: enc worst runs e01+ ~1.6x (reject-path analysis), zeros flat
  (R3-2x not compounded), e00 flat; dec flat everywhere; min2 sha pin HIT
  (247MB/s fill); T-ceiling holds with fast refuse; 4000-block flat.
- DUT currency: M33-closed; u30 NOT in DUT (re-run owed). No commits.
- Wall: read_file-only outside round4 (SPECFINAL-v2, AMENDLOG, R3 reports,
  DECISIONS, DIVERGENCE-R6 + round3 bin execution as A/B baseline); no
  port-source reads; CLI black-box only; writes only round4/.
