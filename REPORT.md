# PERFSPAN — recover alphaE09 span-gate encode cost, byte-identical

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfSPAN/wt/r`, branch
  `lanes/perfSPAN` off `aad1de1a4`. Scratch (all artifacts):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfSPAN/tmp-api-tmp/`
  (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Hard requirement: output bytes identical to `aad1de1a4` encoder on
  every cell (same gate decisions, cheaper evaluation). Verified below.
- Gates: byte-identical vs tip (encdump diff 0 cells family+census2),
  census2 viols unchanged (=0 canonical), `make test` green, ASan spot.

## Result (numbers first)

- Byte identity: family **240 cells diff 0**, census2 **564 cells
  diff 0** (full `encdump` TSV incl. `port_fnv`, tip vs final).
- Perf (in-process `bench`, e09, ABBA palindromic, trim-mean ratio
  vs tip; machine loaded throughout, loadavg 10–16/18, block noise
  ±3–5% — parent quiet re-verify to confirm): aggregated over
  5 ABBA blocks (n=60/side ×3-way + n=30/side final):

  | cell | final/tip (trim avg) | blocks |
  |---|---|---|
  | skew8-1M | **0.983** | .972/.949/.933/1.017/1.044 |
  | iid6-4M | **0.924** | .943/.930/.909/.952/.885 |
  | alpha5-64K | 0.989 | .977/.992/.999/1.002/.975 |
  | text-256K | 0.989 | .978/.993/1.027/.982/.965 |
  | words-1M (neighbor) | 0.983 | 1.011/.970/.974/.976 |
  | mixed-1M (neighbor) | 0.978 | .958/.973/1.015/.968 |

  No neighbor regression beyond noise (>2% rule: avg ≤0.983).
- Recovery vs alphaE09's +27% overhead (≈21% of tip time):
  iid6 ~35% recovered, skew8 ~8% (noise-bound, sign flips across
  blocks), alpha5/text ~5%. Headline-weighted **~30%**.
- `make test BUILDDIR=<scratch>`: **ROOT-TEST-GREEN**.
- ASan+UBSan spot (`-fno-sanitize-recover=all`): clean, X-OK all
  (alpha5-64K, skew8-1M, iid6-64K, skew4-4096, iid3-4096, skew2-4096
  × e01/e05/e09). `detect_leaks` unsupported on macOS (n/a).

## Attribution (scratch variants, not shipped)

Shadow pair (both always store in main8, parse-identical downstream;
difference = pure gate-evaluation cost): stock-evaluate vs no-eval,
ABBA trim: skew8-1M **+33%**, iid6-4M **+31%**, alpha5-64K +41%,
text-256K +52% over no-eval. Evaluation is the whole +27% class.

- h1 gate dominant, h3 secondary (output-changing ablations,
  directional only — parse diverges downstream).
- `i5m` calloc: NULL-i5m variant ratio ≈1.00 (noise) ⇒ calloc ≈0
  cost. Bitset/generation reuse **not pursued** (no measured win).
- Disassembly (tip): compiler inlines both gates into
  `lzmesh_i5_span_main8` (0 calls, 1348 B) — cost is inline
  bounds+memcmp+dependent occupant loads, not call overhead.
  Hence word compares alone recover little: the remaining cost is
  the dependent load chain `big[s1] → src[occ]` per span position.

## Fix (`port/src/lzmesh_enc.c` only, +178/−14)

Same decisions, cheaper evaluation at the two hot span sites
(`lzmesh_i5_span_main8` lanes+tail, non-h1 main). Tails
(e7/e5/e3), `qbr_run` arm, trace arm keep stock `lzmesh_a9_*` calls.

- Hoisted per span (were per position): legB conjunction
  (`tdist<=19 && tlen<=3 && i5m!=NULL`), end-1 runlen verdict.
  `h3gated==0` ⇒ every h3 store unconditional, `small[s]` occupant
  load skipped entirely (wholesale skip, brief's precondition path).
- `lzmesh_a9_end1skip`: runlen4 in O(1) — rl≥4 iff `end+2<size`
  and first 4 bytes at end-1 equal (loop-guard equivalence,
  short-circuit bounds-safe). No unbounded run scan.
- `lzmesh_a9_eq3w`/`lzmesh_a9_eq7w`: head compares by masked
  `ld64` reusing the already-loaded `w8` (i-side bound discharged
  by main8's `i+8<=size` proof); occupant corner `occ+7==size`
  falls back to `memcmp` (ld64 would read past `src`); `occ==j`
  shortcut covers `s1==s2` (h2 just stored j ⇒ eqn true).
  Guard order preserved: no load before its bound (`cur<size`
  before `i5m[cur]`, `cur+3<=size` before eq3w load).
- Versioned-loop experiment (literal-flag plain loop + peeled
  end-1 for long spans, 3532 B main8): won on text/words, lost on
  short-span family cells in ABBA blocks ⇒ **rejected**; shipped
  single runtime-flag loop (main8 1484 B class, as v1).

Rejected: mirror head-key table for `big[]` (would remove the
`src[occ]` load). 83 `big[...]=` writer sites + journal restore
(`p23_jrn_big`) + conditional g6 stores make sync error-prone;
16 MB table at hb=21 + memset-init cost. Residual floor stands.

## Gates run

- Family (80 files, `gen_family_alpha.py` seeds, e01/e05/e09):
  tip vs final `encdump` TSV **diff 0 lines / 240 cells**, viols 0,
  X-OK all (both).
- Census2 (141 manifest rows × e00/e01/e05/e09 = 564 cells):
  **diff 0 lines**. Viols: encdump-harness tip==final==16
  (gen-inc ≥8MiB cells, +15/+20/+35 — stock compat-scratch
  artifact, alphaE09 report); canonical `batch_driver` tip
  viols=0 (parent `finalcensus2/summary.json`) ⇒ final 0 by
  byte identity. (Parent lane deleted the census2 inputs dir
  after gate capture; TSVs preserved in scratch.)
- `make test`: ROOT-TEST-GREEN. ASan+UBSan spot: clean (above).

## Residual (honest floor)

~70% of the evaluation cost remains: per span position the h1
diff-key guard must load the occupant (`big[s1]`, random in an
8 MB table at hb=21) and its head bytes (dependent load). No
cheaper exact evaluation exists without an auxiliary key table
(rejected above for sync risk) or changing decisions. Quiet-machine
ABBA (parent) should confirm the iid6 −8..−12% and settle skew8.

PERFSPANDONE e09_recovery=30 identical=yes verdict=ship
