# PERFMUST-R5 — enc/dec throughput MUSTs on M35 DUT (Stage-6 VERIFY)

Date: 2026-09-17 ~12:24-12:45. Rig: M1 Max macOS 27 (shared, other lanes
active + storm — heavy tails worse than R4; min-of-11/15 used throughout).
DUT: `tmp/portrepo` at MERGE-M35 close — enc-u32 SHAPE-R-TC2 (5735 lines,
206343B) + dec-c19 B2-accept over-long-5B (1767 lines); unit 933/0 (34 bins,
M35 8 stale pins flipped green: m24-u6q-dec 19/0, m26-shaper12b-veto 24/0),
smoke PASS per DECISIONS. `make clean && make all` exit 0 zero warnings.
Zero port edits, zero source reads. Frozen: round5/bin/port_cli.r5 md5
859b22550706c088d2e406e18133f3e9 sha256
d02535f38d8a68c6938c6515a6279ae1034ce944ff936914005b9b9b3ad32fa1 (109720B).
Baseline: PERFMUST-R4.md (M33 DUT: enc-M32 4649 + dec-u6w 1751, 933/0;
R4 abs: 16M runs-e09 389ms/43MB/s, edge/mix 233-276ms/61-72MB/s, W1
67.95ms/247MB/s, T62912 5.96ms / T62913 4.58ms, floor min 4-6ms). No
round4/bin contact (wall); growth via R4 pinned absolutes + internal
overhead pattern. R4-owed u30 + NEW u32 both in DUT; c19 dec leg in DUT.
MUST source: SPECFINAL-v2 App B (PM-D1..PM-D13 + ENCPERF2/DECPERF context).
AMENDLOG carries no PERF section (requirements from App B + R4 MUST table).
Corpus scale context: R6 full battery 59752 cells, E1 16983 (DIVERGENCE-R6).

Method: wall mandates CLI-built binaries only, so R5 is process-level timing
(python perf_counter around port_cli.r5 stdio), same as R4. No paired A/B
(R4 binary out-of-wall); absolute min-of-11/15 + internal e01+/e00 ratios +
R4-absolute comparison where overlap. Corpus gens = best-effort R4-faithful
(randbytes/word-salad/8A8B-runs/mixed/cycle-edge/zeros) + 256K/1M/4M/16M.
CLI contract probed black-box: `port_cli enc <e00|e01|e05|e09>`, `port_cli
dec <e00|e01|e05|e09>` (level ignored, arg required), rc 0/10, walk default.

## 1. MUST verdicts

| MUST | R4 | R5 | numbers |
|---|---|---|---|
| determinism | PASS 96/96 | PASS | 96/96 enc-twice identical, 0 bad |
| self-roundtrip port | PASS 96+288 | PASS | 96/96 + 288 dec rows all ok = 384 |
| (a) port-enc == apple-enc | UNVERIFIED | UNVERIFIED (wall) | no oracle contact; ctx R6 E1 16983 |
| (b) port-dec(apple) == apple-dec | UNVERIFIED | UNVERIFIED (wall) | ctx R6 zero DEC rows (M28 build) |
| A1-ENC-NOINV (MUST-NOT) | PASS 0/40 | PASS | 0/40 inv, 40/40 bytes identical |
| A2-DEC-LEVELBLIND | PASS 1.16-1.32 | PASS | skew 1.23-1.77, outputs identical, noise-banded |
| enc-2x may-grow (u30+u32) | PASS 1.65x | PASS | worst 1.70x; zeros flat; runs 0.76x vs R4 abs |
| dec-no-growth (c19) | PASS ~1.0x | PASS | no cliff; W4 2.6us/blk (R4 2.4); L0mb 4-6ms |
| ceiling-no-cliff | PASS | PASS | L0cap 5ms; W4 flat; over-long refuse 3-4ms |
| Huffman-bearing dec rate | GAP | GAP (carried) | no emitter pre-E-B2; packer out of scope |
| over-long-5B accept rate | n/a | GAP | refuse fast; valid accept needs packer + ds rework |
| A5-RATIO WARN 0.5x | INFO | carried INFO | vacuous pre-parity; not re-gated |

## 2. Enc growth u30+u32 vs R4 (absolute min-of-11 + e01+/e00 overhead)

192 rows (256K s0 + 1M 3seed + 4M 3seed + 16M s0, 6fam x 4lvl).
Bytes: zeros e01+ 27B COMP all lvls; all other fams RAW n+6 all lvls
(level-identical, A1 holds; L0 path untouched).

| size | zeros e01+/e00 | runs e01+/e00 | text/rand/mix/edge e01+/e00 |
|---|---|---|---|
| 256K (noisy) | 0.73-0.81 | 1.15-1.29 | 0.87-1.53 |
| 1M (3 seeds) | 0.85-0.93 | 1.65-1.69 | 1.17-1.26 |
| 4M (3 seeds) | 0.90-1.01 | 1.69-1.70 | 1.06-1.61 |
| 16M (s0) | 0.90-1.00 | 1.62-1.63 | 0.94-1.64 (mix high, edge e00 drift) |

- e00 FLAT baseline (L0 untouched by u30/u32). zeros e01+ FLAT (0.73-1.01x,
  COMP fast path, run-gate short-circuits). NO >=2x blowup: worst systematic
  = runs reject-path 1.69-1.70x (4M) + mixed 1.64x (16M, drift-confounded).
  Typical non-run e01+ ~1.2x. Pattern matches R4 growth (runs 1.57-1.65x,
  text-etc 1.09-1.41x) — u30+u32 add zero new overhead class.
- R4-absolute compare (16M min): runs-e09 R5 295.5ms/57MB/s vs R4
  389ms/43MB/s = 0.76x (FASTER, no generational growth on pinned worst cell);
  edge/mix R5 334-396ms vs R4 233-276ms = 1.2-1.7x (gen + drift confounded,
  still <2x). Without paired A/B this is approximate, but worst case <2x.
- Absolute (min-of-11, 16M): runs-e09 295ms/57MB/s, text-e09 238ms/70MB/s,
  rand-e09 335ms/50MB/s, mixed-e01 396ms/42MB/s (noisiest), edge-e01
  377ms/44MB/s. u30-owed + u32-new both measured (in DUT); runs/periodic
  cells (R4 predicted movers) show zero growth vs R4 abs on runs.

## 3. Dec throughput (paired-own-bytes absolute; c19/u6w-bearing)

288 rows (64K/256K/1M/4M x 6fam x 3seed x 4lvl, dec e05, min-of-11). All
decok=True (roundtrip holds). Avg min over seeds/lvls: 64K 4-6ms (floor);
256K zeros 6.0ms / others 8-10ms; 1M zeros 11.8ms / RAW 24-29ms (input-pipe
delta: 27B vs 1M in, not codec); 4M zeros 33.9ms / RAW 60-80ms. NO dec cliff:
c19 5B-len + u6w Q1/B1 gates add zero measurable cost (same as R4 u6w finding).
Corpus: RAW blobs (memcpy path) + zeros-COMP 27B (bytewise fill) + L0 79B
multi-block (dec 4-6ms, roundtrip OK).

- L0mb: zeros-62880 e00 79B dec 4.2ms ok; 62881 e00 79B 5.8ms ok (both COMP,
  not 53B — split schedule stable); 100K/1M e00 RAW (TIER gates), e05 27B
  COMP 4-9ms ok. No L0 cliff.
- Over-long-5B (c19): base 27B 5B-len (`ff + u32`) accept 3.7ms; u8/u16/u254/
  u0 same-length u32 mutations refuse fast 3-4ms (fail-closed C17/C18/C21,
  no cliff, no crash). Valid over-long ACCEPT (small value in 5B with
  consistent ds/footer) unforgeable black-box (needs lane packer + ds/footer
  recompute; ds sweep 10-1000 all refuse) — GAP, same class as R4 Huffman GAP.
  c19 accept-only holds (zero new refuses on valid shapes; all 288 + L0mb ok).
- W4 4000xRAW250 1MB: dec 15.3ms min, 2.6us/blk above 5ms floor (R4: 2.4us).
  Rerun noisy 27.1ms/5.5us (med 105ms storm) — still no setup blowup (G6 1-3us
  class, noise-banded).

## 4. Worst-case re-hunt (min-of-11/15)

- W1-equiv zeros-16M 27B->16M: DECODES, 54.5ms/308MB/s PASS (R4 W1 67.95ms/
  247MB/s, 0.80x faster; zeros vs 0x41, same fill path). Linear fill, no cliff.
  (Exact S3.13 sha e6c907c2 forge needs R4 w/f1.bin, out-of-wall; equiv used.)
- L0cap 62880/62881 e00 79B: 5.0/5.2ms PASS (fast, no cliff). T62912/62913
  exact (tokc template) needs packer — GAP; L0cap is ceiling proxy.
- W4 4000blk: see §3 (2.6-5.5us/blk, PASS).
- MAXLEN (5B len chain, zeros-16M): enc min 163ms (matrix) vs 551ms noisy
  single-shot; dec 54.5ms. No maxlen cliff (port max len = 16M run, 5B form).
  Huffman maxlen-10 shapes need emitter — GAP carried.
- ALL-L0 (3x79B concat 235B): refuse fast 5.3ms rc=10 (fail-closed walk,
  no crash, no hang). Naive concat is not a valid multi-L0 container
  (sum(ds)/later-block headers); proper multi-L0 forge needs walk-exact
  construction — INFO, no cliff.
- DEEP-NEST rep-chain 44K (100A/10B/100A/10C x200): enc min 7.3ms vs controls
  runs 9.3 / text 8.4 / rand 8.5ms PASS (41ms single-shot was storm noise,
  max 177ms tails). No rep-chain cliff; u30/u32 short-live scan is flat.
- A1 detail: 40/40 level-identical bytes (uniform SHAPE, no level packing yet).

## 5. Noise/method notes

- Overhead floor n=0/1 not re-probed (R4: min 4-6ms, med 11-20ms); observed
  mins 3-5ms (small COMP), meds 10-100ms+ (storm tails worse than R4: W4 med
  105ms, deep max 177ms, MAXLEN single 551ms vs min 163ms). Min-of-11/15 used
  throughout; single-shots reported as INFO only.
- No paired A/B (R4 binary out-of-wall); growth via R4 absolutes (sparse) +
  internal overhead. 256K enc noisy (codec ~7ms vs floor ~5ms); verdicts rest
  on 1M/4M/16M per R4. 16M edge e00 drift-slow 355ms (vs text e00 168ms) —
  sequential-batch drift, same class as R4 invalidated batch; min still <2x.
- Gens best-effort R4-faithful (randbytes/words/8A8B/mixed/cycle); absolute
  R4-number comparison is approximate (different bytes, shared-rig drift) —
  all growth claims are within-method absolute + overhead pattern, worst <2x.
- A2 skew higher than R4 (1.59/1.77 vs 1.16-1.32) due to storm; functional
  levelblind (outputs identical all lvls, 0 FAIL) holds; timing skew is noise.

## 6. Gaps + follow-ups

1. Huffman-bearing dec rate: UNMEASURED (carried R4 GAP). Wall bars oracle
   bytes; port emits no Huffman pre-E-B2; valid forge needs S3.5 lane
   bit-packer (perf-lane out of scope). Propose: time battery-lane Huffman
   corpus post-E-B2, or decoder-lane emit-harness. Blocks PM-D1 (<=1ns/sym)
   verification.
2. Valid over-long-5B ACCEPT rate: UNMEASURED (new GAP). Refuse path fast
   (3-4ms); accept needs packer + ds/footer recompute (ds sweep failed).
   Propose: decoder-lane emit-harness for over-long twins (M35 12/12 shapes).
3. T62912/62913 exact + Huffman-maxlen-10 + all-L0 walk-exact: UNFORGED
   (need packer). L0cap + W1-equiv + W4 are proxies; all PASS, no cliff.
4. Oracle-side MUSTs (a)(b): UNVERIFIED (wall); R6 battery (zero DEC rows,
   E1 16983 shrinking) is context, not a DUT verdict.
5. PM-D1 (<=1ns/sym) / PM-D10 (token loop <=6ns): not resolvable under CLI
   floor; need in-process counters (R-123 class) or quiet rig.
6. u30/u32 periodic-shape byte-identity: not gated here (S5.9.a non-parity;
   A1 shows uniform bytes, no inversion). Byte-compare vs Apple is battery
   lane (R7+ rerun closure).

## Files

- bench_enc.py (192-row matrix driver), bench_dec.py (288-row own-bytes),
  musts.py (determinism/roundtrip/A1/A2), worst.py (W1-equiv/L0cap/W4/MAXLEN/
  ALL-L0/DEEP-NEST) — all in round5/.
- logs/enc_abs.tsv (192), logs/dec_abs.tsv (288), logs/musts.tsv,
  logs/worst.tsv, logs/unit.log (933/0); w/w4.bin (4000blk forge).
- bin/port_cli.r5 + bin/liblzmesh.r5.a (frozen M35 DUTs). STATUS-R5.md.
