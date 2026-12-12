# PERFFIND — finder/parse-core speed (decision-identical), TAG shipped

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfFIND/wt/r`, branch
  `lanes/perfFIND` off `2c3adf917`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfFIND/tmp-api-tmp/`
  (harness in `work/`: `bench.c` = perfST2 ABBA bench, `abba.py` gated
  interleaved port-vs-port driver, `gen_inputs.py` census2-gen regen,
  `make_inst.py` counter patcher, variant patchers `make_tag.py` etc.).
- Machine: Apple M5 Max, 18 cpu; load 4-22 during measurement (sibling
  lanes active). ABBA interleaving + load gate (<22) throughout;
  absolute medians indicative, interleaved ratios authoritative.
  ST = `LZMESH_MT_DISABLE=1`. Shapes: census-gen words/mixed/dense4 at
  1M + 16M, levels e01/e05/e09 (brief cells), vs tip `2c3adf917`.
- Scope: finder/parse-store path only (`port/src/lzmesh_enc.c`).
  No parse-decision changes: shipped change is byte-identical on every
  gated corpus below (proof sketch + gates). No decoder/API changes.

## Baseline (tip, ST medians, bench ABBA internal rounds)

| cell | e01 ms | e05 ms | e09 ms |
|---|---|---|---|
| words 1M | 5.97 | 7.49 | 9.97 |
| words 16M | 83.1 | 101.1 | 100.4 |
| mixed 1M | 6.68 | 9.76 | 11.4 |
| mixed 16M | 109.2 | 763.9 (fixpoint) | 183.4 |
| dense4 1M | 3.72 | 6.68 | 9.89 |
| dense4 16M | 56.7 | 104.3 | 156.9 |

Port/Apple ratios at tip: words ~3.5x, dense4 2.1-4.1x, mixed16 e05
~39x (F1 fixpoint/spendfix territory, out of scope here).

## Counters (instrumented scratch copy, ST, destructor dump)

Per-encode totals on the hot cells (16M unless noted):

- words e05: parse_L5 iterations 1,353,675; skip landings **66**;
  lazy pre-stores 1,308,601; span (ng) stores **15,423,533** of
  16.8M total g6 stores; vset RMWs 33,554,422 of which already-set
  33,552,906 (99.995%; only ~1.5K distinct slots, text-concentrated).
  Slot cascade: h1 valid 1,353,529, head-ok 1,353,361 (99.99%);
  h2 tier reached 232 times; h3 19 times.
- dense4 e05: iterations 2,120,094; span stores 14,657,121; vset
  33,554,422 (99.4% redundant). h1 head-ok 1,966,718/2,116,978 (92.9%);
  h2 reached 150,558 (91% head-ok); h3 15,441.
- mixed e05 (16M, ~10 fixpoint reparses): iterations 10,343,882;
  span stores 92,542,191; vset 205,772,170. h1 head-ok
  8,118,468/9,210,961 (88%); h2 head-ok 1,788/1,098,019; h3 head-ok
  841/2,177,144 — but h2+h3 candidate loads (~3.3M) are noise next to
  103M stores.
- words e01: queries 1,857,012; visible chain links 5,661,720
  (3.05/query); extends 2,092,976; byte-prefilter skips 3,568,743;
  D3 shadow stops **1**; deep-walk queries 165,541 (8.9%).
  dense4 e01: vislinks 2,169,683 ≈ queries (1.0/query), deep 524.

Store path dominates e05 (span ng stores = 92% of stores on words);
query head-loads are cache-hot and near-always verify. This dictated
the technique outcomes below.

## Technique dispositions (brief a-e)

### (a) Candidate prefilter — NO-GO (measured, counters above)

Slot cascade h1 already verifies on 88-99.99% of valid probes; a tag
screen could only save the candidate-word load on head mismatches
(words: 168 loads per encode; dense4: ~165K h2/h3 + 150K h1 loads per
16M encode, <0.2% of parse work) at the cost of wider entries or a
second touched array on every store. perfMATCH already measured the
related hx-fusion at slot sites as +0..7% (worse). L1 chain: visible
non-verify ends the walk at the first link (D3), so a tag saves at
most one load on queries that miss anyway; verifying links still need
the word for extend. No superset-screen variant cleared noise.

### (b) Chain-walk bounds — NO-GO (measured)

Stock deep walk already has (i) perfect-extend score bound (chain
stop) and (ii) one-byte prefilter at `mx_longest` (3.57M links skipped
without extend on words16 e01). Strengthened variant tested: check
byte at `Lmax = floor((bscore + bitlen(dist) + 5)/4)` (max len that
cannot beat best score at this dist; provably `>= mx_longest`, and
mismatch at `Lmax` caps len <= `Lmax` so score <= bscore — identical
winner). ABBA vs TAG build, e01: +0.22/+0.55/−1.35/−0.89/−0.98/−0.08%
— nothing: `Lmax == mx_longest` whenever bitlen(dist) − bitlen(best)
< 4 (common case within a 24-link walk). Per-slot recorded
max-match bounds do not transfer across query positions (match
length is a function of the query suffix, not the slot); no sound
invalidation scheme found that beats the byte check.

### (c) Skip-acceleration audit — NO-GO (no identical-output trick)

Skip step is `1 + (litrun>>8)`; positions between landings are
charged **zero** (no load, hash, or store — verified in parse_L5 /
generic parse skip arms). On parse-bound shapes the walk almost
never skips (words e05: 66 landings vs 1.35M iterations; step stays
1 at observed litruns). Any step change alters the landing set,
hence the store set and all downstream query results — decision
changing by construction. The real per-visited-position charge is
query + store, addressed under (d)/(e).

### (d) Hash-table layout — SHIP (established-tag packing); open addressing NO-GO

Open addressing for L1 heads rejected by construction: candidate
order is newest-first and semantic (D3 shadow stop, nearest-wins
ties); OA probe order cannot reproduce it without an online sorted
structure. L5/L9 tables are already direct-mapped O(1).

**Shipped: pack the visit-established bit into bit31 of `big[]`
entries** (details below). This deletes the TLS bit-packed bitmap
(`lzmesh_g6_vbits`) and both per-store RMW `vset`s from every
g6 store (stock/ng/p23 families + LG9 landing arms), and replaces
`vget` in `store_big` guards with a tag test on the entry the guard
already loads. Query loads mask `0x7FFFFFFFu`.

Sub-variants measured en route (all byte-identical, all superseded):
byte-per-slot marks (plain store, no load): words e05 +5.2..+6.8% in
3 sessions but dense4 e05 −3.3..−6.1% (256KB array vs 32KB bits
streams through L1 on spread slots) — rejected. Bit check-first
(store only on 0→1): words ~0% (the load/store-to-load chain is the
cost on concentrated slots) — rejected. Concentration-adaptive
(prescan distinct h1 slots over 8192 positions, byte vs bit):
dense fixed (+0.5/+1.1) but words halved (+2.6/+3.3; per-vset mode
branch + prescan) — rejected in favor of TAG, which needs no branch,
no extra array, and no prescan.

Equivalence proof (inline at the REGFIX comment, `lzmesh_enc.c`
~15900): guard predicate identical — `established(slot)` was bit
`vbits[slot]`; now tag bit of `big[slot]`. Writers classified
exactly as tip: g6-family + LG9-L5/p23 landing stores set the bit
(tagged writes, vsets deleted); `store_big` fills, direct span /
flood / backfill stores (generic-parse L9 arms, `hot_bf_store`)
never set it (plain writes). Readers masked at every position-use:
slot_best family + t5e5 query loads (`& 0x7FFFFFFFu`), `a9_h1skip` /
`a9_eq7w` entry masks, `hot_bf_store` fast-arm compare (raw EMPTY
test kept, masked `<=` compare), LG9 age arithmetic (masked;
unmasked `==0xFFFFFFFFu` emptiness tests unchanged and still exact:
tagged entries != EMPTY). Soundness bound: `pos <= DS_MAX =
0x7fffffff`, stores require `ins+3<=size` (tail arms) or `ins+8<=size`
(fast arms), so tagged values `<= 0xFFFFFFFE < EMPTY` and masked
EMPTY `0x7FFFFFFF` is never a valid query candidate (`q < pos`
requires q <= pos−1 <= DS_MAX−10 on elig-gated queries). p23 journal:
tagged values journal/restore verbatim inside entries (tip persisted
the separate bitmap across rollbacks; census identity incl. online
shapes below verifies no observable difference).

### (e) Software pipelining — NO-GO (measured three ways)

- **E1 query-slot reuse** (slot3 returns h1/h2/h3 indices; skip/lazy
  stores reuse them, no reload/remultiply): alone +0.3..+2.4% e05
  (compiler already CSEs the hash work query→store when the K2 drain
  is empty, the common case); stacked on TAG: words/mixed +0.5..+2.4%,
  dense4 −1.1/−1.6% — mixed, not shipped (extra parse_L5 churn).
- **E3 span-store x4 unroll** (hoist 4 loads/muls ahead of stores,
  mirroring `h1_l1_nowin`): e05 +0.3..+1.65% (noise), e01 −3..−9.5%
  on all cells (layout) — rejected.
- **E5 L1 nowin span x8**: e01 −2.2..+1.1% vs TAG — rejected.

## Shipped change (all in `port/src/lzmesh_enc.c`, +81/−118)

TAG packing as above: `g6_store`/`g6_store_ng`/`p23_g6_store`/
`p23_g6_store_ng` (plain + journaled arms, fast + tail) write
`pos | 0x80000000u` to `big[h1i]/big[h2i]` with vsets deleted;
`g6_store_big`/`p23_g6_store_big` guards test the tag bit on the
loaded entry (fill writes stay plain); LG9 landing arms in
parse_L5 + p23 twin tag their writes (vsets deleted), generic +
masked-generic LG9 arms keep plain writes with masked age reads;
query/occupant reads masked (`slot_best`, `slot_best_h1only`,
`slot_best_r0`, `slot_best_r1`, `t5e5_slot3`, `t5e5_h1`,
`a9_h1skip`, `a9_eq7w`, `hot_bf_store`); `lzmesh_g6_vbits` +
`vset`/`vget`/`vreset` deleted (4 vreset calls removed; parse-entry
`big[]` memset 0xFF clears tags). SMALL table untouched (no
established predicate exists there). L1 head/prev untouched.

## Perf measured (gated interleaved ABBA, ST, tip → shipped)

Final session (outer=5, ROUNDS=3, load ~4-6), medians:

| cell | e01 | e05 | e09 |
|---|---|---|---|
| words 1M | +0.7% | **+7.0%** | −1.9% |
| words 16M | −1.0% | **+6.7%** | −0.8% |
| mixed 1M | −1.0% | **+6.0%** | −2.1% |
| mixed 16M | −1.1% | **+6.1%** | −2.8% |
| dense4 1M | −1.6% | **+10.2%** | −4.7% |
| dense4 16M | −1.9% | **+8.9%** | −2.8% |

First TAG session (outer=5, ROUNDS=3): e05 dense +9.8/+9.1, words
+8.3/+7.8, mixed +5.6/+5.7; e01 −1.0..+1.8; e09 dense −3.3/−4.8.
Dedicated e09 repeat session: all six cells within ±1.8% (signs
mixed). e01 does not execute the changed code (L1 chain path;
big[] untouched) and e09 executes only the query masks (+2 ANDs on
h1/h2 tiers): both sit in the ±2-5% layout/noise band across
sessions (sign flips between sessions) — parent quiet-machine ABBA
re-verify at merge is the arbiter for those cells. e05 gains are
large, sign-consistent across three independent sessions, and all
six e05 cells clear +5% in every session.

## Gates (shipped WT build)

- **Byte-identical vs tip**: bench corpus (18 cells ST) diff 0;
  census2 regen (deterministic census `gen()` inputs + unit vectors,
  141 rows × e00/e01/e05/e09): **560 unique `.portenc` files,
  diff 0** (4 duplicate-tag rows share filenames/inputs; the
  564-row parent driver counts them separately — identical inputs
  ⇒ identical rows). MT-default bench-corpus dump (workers on):
  diff 0.
- **Viols vs Apple** (same census2 regen dumps, file sizes):
  **0 viols** at tip and at shipped (560 cells; no cross-decode run
  needed beyond byte-identity: outputs equal tip bytes, tip is
  census-validated; `make test` roundtrips below).
- `make test`: **ROOT-TEST-GREEN** (full unit suite + CLI smoke).
- ASan+UBSan (`-fsanitize=address,undefined`, bench corpus ST dump):
  rc=0, output identical to optimized build.

## Files changed

- `port/src/lzmesh_enc.c` only (plus this report). No decoder/API,
  no parse/logic/cap changes.
