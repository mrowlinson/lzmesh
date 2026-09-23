# PERFMUST-R4 — enc/dec throughput MUSTs on M33 DUT (Stage-6 VERIFY)

Date: 2026-09-17 ~11:34-12:10. Rig: M1 Max macOS 27 (shared, other lanes
active — heavy tails; method chosen to survive it, see §5).
DUT: `tmp/portrepo` at MERGE-M33 close — enc M32 u29 SHAPE-R-TRAIL (4649
lines), dec u6w B1-narrow (1751 lines); unit 933/0, smoke PASS per DECISIONS.
`make all` = no-op (binaries fresh 11:26). Zero port edits, zero source reads.
Frozen: round4/bin/port_cli md5 64bdc1393a820c9f3a504d4e3fc3f396
sha256 6f40761ebd0b1204c02ad5fd589564cce0ddf2178536cda57d4541c64148b820.
Baseline: round3/bin/port_cli.r9 md5 90d3199173e72e4967b0d22d0608a2a0 VERIFIED
vs PERFMUST-R3.md (M21 DUT). DUT currency NOTE: u30 reached VERDICT Final but
was HELD out of M33 (not in DUT); c19 held. Enc growth covers u19-u29 only;
u30 re-run owed post-merge.
MUST source: SPECFINAL-v2 App B (PM-D1..PM-D13 + ENCPERF2/DECPERF context).
AMENDLOG carries no PERF section (brief note recorded, requirements from App B
+ R3 MUST table). Corpus scale context: R6 full battery 59752 cells, E1 16983
(DIVERGENCE-R6).

Method: wall mandates CLI-built binaries only, so R4 is process-level timing
(python perf_counter around port_cli stdio), NOT R3 in-process. CLI floor
~4-6ms min (med 11-20ms + tails) buries sub-ms codec deltas; growth measured
as INTERLEAVED paired A/B (bench_pair.py: r9/r4 back-to-back per rep, order
flipped, 15 reps, per-pair ratio r4/r9). Sequential-batch A/B was tried first
and INVALIDATED (fam-order-correlated rig drift); data kept as logs/enc_ab.tsv
superseded. Corpus gens = line-faithful port of round3/perfmust.c (same
xorshift/word-salad/runs/mixed/edge) + 1M/4M/16M for amortization.
CLI contract probed black-box: `port_cli enc <e00|e01|e05|e09>`,
`port_cli dec <level-ignored>`, rc 0/10, DECODE_SIZE optional (walk default).

## 1. MUST verdicts

| MUST | R3 | R4 | numbers |
|---|---|---|---|
| determinism | PASS 0 NONDET | PASS | 96/96 enc-twice identical, 0 bad |
| self-roundtrip port | PASS 288/288 | PASS | 96/96 + 288 dec rows rc=0 + forges |
| (a) port-enc == apple-enc | FAIL 90/288 | UNVERIFIED (wall) | no oracle contact; ctx R6 E1 16983 |
| (b) port-dec(apple) == apple-dec | PASS 288/288 | UNVERIFIED (wall) | ctx R6 zero DEC rows (M28 build) |
| A1-ENC-NOINV (MUST-NOT) | PASS | PASS | 40-cell census, E09>E05 0/40 |
| A2-DEC-LEVELBLIND | PASS 0 skewed | PASS | skew 1.16-1.32, 3 blob sets, noise-banded |
| enc-2x may-grow (R3 zeros-2x) | n/a (established) | PASS | worst systematic 1.65x; zeros flat |
| dec-no-growth | n/a | PASS | all ~1.0x (0.85-1.17 pooled) |
| ceiling-no-cliff (T-cap/setup) | n/a | PASS | T62913 fast-refuse; 4000blk flat |
| Huffman-bearing dec rate | n/a | GAP | unmeasured (no emitter pre-E-B2) |
| A5-RATIO WARN 0.5x band | WARN 62/576 | carried INFO | vacuous pre-parity; not re-gated |

## 2. Enc growth r9->r4 (per-pair ratio r4/r9, seed-pooled median)

184 rows; outputs byte-identical r9/r4 184/184 (FNV) — pure time growth.

| size | e00 | zeros e01+ | runs e01+ | text/rand/mix/edge e01+ |
|---|---|---|---|---|
| 256K (s0, noisy) | 0.9-1.3 | 1.0-1.3 | 1.0-1.3 | 0.8-1.3 |
| 1M (3 seeds) | 0.85-1.0 | 0.94-0.99 | 1.32-1.50 | 1.03-1.23 |
| 4M (3 seeds) | 0.96-1.12 | 1.00-1.02 | 1.56-1.61 | 1.13-1.41 |
| 16M (s0) | 0.94-1.01 | 0.94-1.05 | 1.57-1.65 | 1.09-1.30 |

- e00 FLAT everywhere (L0 path untouched by shape work). zeros e01+ FLAT at
  1M/4M/16M — R3's zeros-2x did NOT compound (run-gate short-circuits before
  expensive analysis). NO >=2x blowup anywhere: worst systematic = runs-family
  reject-path ~1.5-1.65x (rep-chain u19/u21/u23/u27 + trail u29 scan full input
  then emit RAW n+6). Typical non-run e01+ ~1.15-1.25x. Lane-owned follow-up;
  bytes unchanged. u30 growth unmeasured (held out of DUT).
- Absolute (min-of-15, 16M): runs-e09 389ms/43MB/s (worst enc cell),
  edge/mixed 233-276ms/61-72MB/s.

## 3. Dec throughput (paired, own bytes each side; same bytes)

288 rows (64K/256K/1M/4M x 6fam x 3seed x 4lvl). Pooled medians 0.9-1.1 at
every size/fam/level; extremes 0.75-1.32 = jitter. NO dec growth: u6w Q1/B1
gates + u6q/u6r/u6k/u6l add zero measurable decode cost. Corpus: RAW blobs
(memcpy path) + run-COMP 27B (bytewise fill) + L0 53B/79B multi-block (2-3
blocks, roundtrip OK). Absolute small-op rates are floor-dominated (~4-6ms);
cleanest fill cell = W1 min2 16M: r4 67.95ms = 247MB/s bytewise d=1 (G3-class,
no memset; PM-D9 allows either; matches R3 ~315MB/s class).

## 4. Worst-case hunt (min-of-15 paired; forges RAW/REPEAT-only)

- W1 min2 27B->16M (S3.13): DECODES, sha pin e6c907c2 HIT (lit 0x41).
  r4 67.95ms/247MB/s, prat 1.10. Worst absolute dec cell; linear fill, no cliff.
- W2 T62912 ACCEPT (tok 0x00; 0x40 refuses C18) 5.96ms vs W3 T62913 REFUSE
  4.58ms, both sides (r9 already has D-B7). S4.2 ceiling holds; refuse is fast
  (pre-replay gate); no inverted cliff.
- W4 4000xRAW250 (1MB, 4000 blocks): prat 0.96, ~2.4us/block above floor.
  No block-setup blowup (G6 1-3us class).
- W5 enc-16M: runs-e09 prat 1.43; edge/mixed 1.20-1.30 (all RAW n+6).
  Consistent with §2; no new cliff.
- A1 census detail: port emits level-identical bytes on all 40 cells
  (uniform SHAPE handling, no level-specific packing yet).

## 5. Noise/method notes

- Overhead floor n=0/1: min 4-6ms, med 11-20ms, max 40-90ms (shared rig).
  Median-of-reps unusable; min-of-11/15 + paired ratios used throughout.
- Sequential-batch A/B invalidated by drift (fam-order-correlated sign flips,
  e.g. 1M edge x2.3 vs zeros x0.5 in same batch pair); interleaved pairing
  fixed it (tight seed ranges at 1M/4M/16M, e.g. runs-e09 1.47-1.63).
- 256K enc still noisy (single seed, codec ~5ms vs floor ~5ms); verdicts rest
  on 1M/4M/16M. Quiet-rig rerun would tighten 256K + A2.
- Gens are best-effort R3-faithful (same algorithms); absolute R3-number
  comparison not attempted — all growth claims are within-method A/B.

## 6. Gaps + follow-ups

1. Huffman-bearing dec rate: UNMEASURED. Wall bars oracle bytes; port emits no
   Huffman pre-E-B2; a valid forge needs the S3.5 lane bit-packer (perf-lane
   out of scope). Propose: time battery-lane Huffman corpus (skew/fib shapes)
   on port_cli post-E-B2, or a decoder-lane emit-harness.
2. u30 SHAPE-R-TC1 enc growth: unmeasured (held out of M33 DUT). Re-run §2 on
   post-u30 merge; runs/periodic cells most likely to move.
3. Oracle-side MUSTs (a)(b): R4 cannot re-verify without oracle contact;
   R6 battery (zero DEC rows, E1 shrinking) is context, not a DUT verdict.
4. PM-D1 (<=1ns/sym table-index) / PM-D10 (token loop <=6ns): not resolvable
   under CLI floor; need in-process counters (R-123 class) or quiet rig.

## Files

- bench_ab.py (matrix driver; sequential mode), bench_pair.py (paired A/B),
  spot.py (correctness/levelblind/L0mb), forge.py (F1-F4 forges), worst.py
  (W1-W5 min-of-15) — all in round4/.
- logs/enc_pair.tsv (184), logs/dec_pair.tsv (288), logs/enc_ab.tsv
  (superseded sequential); w/f1.bin + w/f1pin.bin (sha-pinned min2 forge,
  L=0x41) + w/f1L00.out (first-64B sample).
- bin/port_cli + bin/liblzmesh.a (frozen M33 DUTs). STATUS-R4.md (flush log).
