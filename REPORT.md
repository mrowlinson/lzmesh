# RAME09BITS — e09 byte arrays (i5v/i5m/ysp) to bitsets (ramHWM R2)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramE09Bits/wt/r`, branch
  `lanes/ramE09Bits` off `5a8dc4169`. Scratch (harnesses, inputs, raw results,
  variant patches): `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramE09Bits/tmp-api-tmp/`
  (`hwm/hwm.c`, `hwm/tbench.c`, `hwm/abba2.py`, `hwm/bytediff.py`, `results/`).
- One file changed: `port/src/lzmesh_enc.c` (+212/−157).

## Headline

| cell (ST, e09) | peak before | peak after | Δ |
|---|---|---|---|
| words 16MiB | 97,412,304 B (5.8062 B/B) | 55,469,328 B (3.3062 B/B) | −41,942,976 (−43.06%) |
| words 4MiB | 30,902,624 B (7.3678) | 20,416,928 B (4.8678) | −10,485,696 (−33.93%) |
| dense4 16MiB | 97,412,304 B (5.8062) | 55,620,723 B (3.3153) | −41,791,581 (−42.90%) |
| dense4 4MiB | 30,902,624 B (7.3678) | 20,563,338 B (4.9027) | −10,339,286 (−33.46%) |
| mixed 16MiB | 108,457,371 B (6.4646) | 66,514,395 B (3.9646) | −41,942,976 (−38.67%) |
| mixed 4MiB | 33,805,853 B (8.0599) | 23,320,157 B (5.5600) | −10,485,696 (−31.02%) |
| sparse 16MiB | 97,413,200 B (5.8063) | 55,470,224 B (3.3063) | −41,942,976 (−43.06%) |
| sparse 4MiB | 30,903,520 B (7.3680) | 20,417,824 B (4.8680) | −10,485,696 (−33.93%) |
| inc 16MiB | 97,492,579 B (5.8110) | 63,974,147 B (3.8132) | −33,518,432 (−34.38%) |

Arrays converted: **3** (i5v, i5m, ysp/ycon) in the stock parse; i5v+ysp in
the masked `_w` parse clone (i5m stays NULL there, as before).
Storage: 3×1 B/B → i5v 0.25 B/B + i5m 0.125 + ysp 0.125 = 0.50 B/B
(saving exactly 2.5 B/B where all three are live at peak; inc's peak
sits in retry-churn phases, hence the smaller measured Δ).
e05 control (words 16MiB): peak/plen/hash identical (50,590,176 B,
3.0154 B/B) — untouched path.

Note vs the ramHWM R2 estimate (−45–48%): i5v is ternary {0,1,2}, not
boolean, so it packs to 2 bits/pos (0.25 B/B), not 1 bit. Measured
−43.1% @16MiB words is the true figure for this encoding.

## Design

Helpers inserted before `lzmesh_u37_slot_best` in `lzmesh_enc.c`:

- Bool bitmaps (`lzmesh_bit_test`/`lzmesh_bit_set`, `lzmesh_bits8`):
  i5m (take-start) and ysp (`md->ycon`, take-consumed), 1 bit/pos.
- i5v ternary: interleaved word pairs per 64 positions —
  `word[2w]` = visited (val≠0), `word[2w+1]` = suppressed (val==2).
  `is0` = !visited, `is1` = visited && !suppressed, `is2` = suppressed.
  `set1`: visited|=bit, suppressed&=~bit (== byte store of 1);
  `set2`: both |=bit (== byte store of 2).
- Hot loops word-parallel where they already were:
  - `lzmesh_i5_span_main8_loop`: suppressed-lane mask per 8-block now
    `lzmesh_i5v_bits8` (unaligned 8-lane extraction) instead of the
    byte SWAR `ld64` + `==2` fold; lane test `(z2m>>k)&1`.
  - `lzmesh_i5_flood` SWAR main: store mask =
    `(v8|y8) & ~s8` from three `bits8` extractions (== stock
    `!(v==2) && (v!=0 || ycon)` per lane, ctz iteration unchanged).
  - `lzmesh_r17_yf_mark`: byte-range fill → bit-range fill
    (head/tail masks, whole-word stores between), signature
    `(uint64_t *d, size_t lo, size_t n)`.
- Allocations: `bw = (size>>6)+2` words (incl. 1 guard word so
  `bits8` tail reads `w+1` stay in bounds for `pos+8<=size`);
  i5v `calloc(2*bw, 8)`, i5m/ysp `calloc(bw, 8)`. Generation stamps
  evaluated and rejected: calloc cost drops 8×/4× with the shrink,
  stamping would add a word-compare per test for no gain.
- Types: `unsigned char *` → `uint64_t *` for i5v/i5m/ysp/ycon/ywin/
  i5ts params, locals, `lzmesh_i5_mode.ycon/.ywin`, and the `_w`
  clones. NULL semantics unchanged (L5/L1 pass NULL i5v; stock
  i5m NULL-on-OOM tolerance preserved: failure check still does not
  include i5m, and every i5m read is NULL-guarded as before).
- Scratch-size bound (`lzmesh_encode_scratch_size_ex`): untouched.
  Requests only shrink, so the bound still covers; exact-scratch
  fallback behaviour is unchanged.

## Gates

- **Byte-identical vs tip: 673 cells, 0 diffs** (SHA-256 of
  `port_cli enc` output, base binary built from pristine tip vs new):
  - default MT routing, all levels e00/e01/e05/e09: 552 cells
    (113 census inputs ≤16MiB + 25 unit vectors, ×4 levels) + 4 cells
    (2×64MiB inputs at e05/e09) + 4 cells (64MiB at e00/e01, shasum) —
    i.e. all 560 census2 cells (140 inputs × 4 levels);
  - ST (`LZMESH_MT_DISABLE=1`) e09: 113 cells.
  Census2 viols=0 is inherited: plen identical on every census2 cell
  to the tip build whose census2 viols=0 (parent-verified summary in
  `evidence/lane-reports/run_census2.py` outputs). The prebuilt
  `batch_driver_final` binary has no source in scratch, so the
  oracle-side viol count was not re-run directly.
- **make test: ROOT-TEST-GREEN** (root unit suite + CLI smoke,
  BUILDDIR in scratch).
- **ASan spot: clean** — 8 e09 cells (100B…4MiB: words/dense4/sparse/
  inc/mixed), hashes match base.
- **HWM harness validated**: base peaks reproduce ramHWM §1 exactly
  (words e09 5.8062 / 7.3678 B/B @16MiB/4MiB). Method: lib TUs with
  `-Dmalloc/-Dcalloc/-Drealloc/-Dfree` remapped to trackers (header-
  prefixed sizes), armed only around `lzmesh_encode_ex`, NULL
  scratch, `LZMESH_MT_DISABLE=1`, one process per cell.

## Timing (ST e09, ABBA, 16MiB)

Protocol: alternating base/new processes (12 invocations/side,
ABBA-paired), per-invocation min-of-reps; table = final run.
Machine load was 7–10 throughout (other lanes active), so ±2–5%
run-to-run swings were observed on repeated words/mixed runs; the
parent gated re-check is the arbiter. Hashes identical in every run.

| shape | base med-of-mins | new med-of-mins | Δ (min-stat) | Δ (med-stat) |
|---|---|---|---|---|
| words | 84.22 ms | 86.01 ms | +2.13% | +2.02% |
| dense4 | 253.91 ms | 249.06 ms | −1.91% | −5.21% |
| mixed | 202.47 ms | 213.34 ms | +5.37% | +2.50% |
| sparse | 35.86 ms | 35.90 ms | +0.11% | −3.86% |
| inc | 139.80 ms | 132.04 ms | −5.56% | −5.18% |

Repeated runs: words +1.8…+3.3% (consistent small cost), sparse
−0.4…+2.4%, mixed swung −2.4…+5.4% between runs (paired signs flip;
inc −5.6% in its only run argues the mixed swing is load/layout
noise, not a stable regression). No shape showed a reproducible
regression beyond the brief's 3% gate except words at the margin
(+2.1% final); see variants below.

### Variants tried (all rejected, patches in scratch `results/`)

- **V2 word-paths** (aligned 64-pos word loops in span_main8 +
  flood): words +4.24% min-stat vs base — worse than V1 (+2–3%);
  code bloat in the hot loop. Rejected.
- **V3 set1 branch-clear** (skip suppressed-word store when bit
  already clear): sparse +10.1% paired (6/6 pairs positive) —
  rejected; reverted to unconditional clear.
- **V4 2-bit packed i5v** (single-RMW field stores, SWAR lane
  gather): head-to-head vs V1 words +5.30% min-stat (6/6 pairs
  positive), dense4 −4.76%, mixed +1.59%, sparse +1.22% — loses on
  the primary bed. Rejected; V1's dual-bitmap tests are cheaper.

Shipped: V1 (dual-bitmap i5v pairs + bool i5m/ysp, bits8 lane masks).

## Risks / notes for parent re-check

- Perf: re-run gated ABBA (load-gated protocol) on
  words/dense4/mixed/sparse/inc; lane-side numbers above are
  load-noise-limited (±2–5%).
- `scratch_ex` bound now over-covers e09 by ~2.5 B/B (bound model
  unchanged, R11 recalibration candidate); no correctness impact.
- `_w` masked parse is unreachable at level 9 (prev_masked is
  level-1-only), but was converted identically for consistency.
