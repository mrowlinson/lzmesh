# HINT-P12-PACK1 (p12-memo, theory + own-source — huffman-fits round 1)

BUILDS ON: HINT-P11-STORES (D5 store model) + LANE-P11-WINS picks (W8
pack1 MED-HARD follow-up; C1 clz shipped). New: package-merge theory
pins the legal speedup shape; own-source @e89f3a11 gives 3 zero-risk
sort swaps + the W8 binding probe. Wall: own source + literature. No
Air compute, no port/ delta.

## T0. BINDING NUMBERS (why this lane exists)

P11-wins re-profile (Air M1, ship binary, self% enc):
pack1_solve 15.9/14.1/5.4 mixed-e01/e05/e09 vs 3.1/2.5/1.2 text.
h3_split 11.0/8.1/3.9 text, 4.1/5.6/0.8 mixed. h3_probe 10.3/7.4/3.5
text, 4.6/4.7/1.8 mixed. rank_assign 2.1/1.4/0.5 mixed (<=0.4 text).
dist_split C1-shipped (audit twin left). L0-enc + all dec OVERLAP
(no lane there). Gap to beat (README @e89f3a11, Apple leads, pipe
floor understates): enc text +86/+135/+327%, mixed +24/+53/+165%.

## T1. THEORY (what the optimal algorithm allows)

Port solves OPTIMAL length-limited Huffman (limit 10/5) via
package-merge: Larmore-Hirschberg 1990 (JACM 37(3):464-473; Wikipedia
"Package-merge algorithm", fetched 2026-09-29): per level, package
adjacent sorted pairs, MERGE with base list "again in order of
numismatic value", overall O(nL). Paper: MERGE step linear in sum of
list lengths. Port instead FULL-SORTS per level (:7017-7042: msort
nnxt<=512, limit-1<=9 rounds) = O(L·n log n). The linear merge is the
same permutation (pm_cmp total order, unique output — P2-bitio
argument already in-tree :6894-6897). Theory verdict: per-level sort
-> merge is output-identical by construction; the ONLY legal PM
speedups are (a) fewer compares per solve, (b) fewer solves per
encode. Output-optimality bets (zlib trees.c overflow-rebalance,
non-optimal clamp; Moffat-Katajainen linear canonical, no limit) are
byte-ident-FORBIDDEN — cited to CLOSE them, not to propose.

## T2. THREE SORT SWAPS (zero behavior change, battery-gated)

- H1 final-level selection: after last round only the TAKE SET
  (2n-2 smallest, :7044-7071) matters — pairing ends. Final msort ->
  quickselect+partition on (w,idx). Saves 1 of ~9 sorts. Small.
- H2 linear merge (THE item): packages generated in nondecreasing w
  (adjacent-pair sums of sorted cur) with ascending idx = sorted run;
  base leaves sorted once (:7016) — keep a copy (cur is reused as
  scratch :7037-7041; +512B). Per level: msort O(n log n) -> 2-way
  merge with pm_cmp O(n). ~9x fewer compares in solve loop
  (9×512×9=41K -> 9×512=4.6K at n=256). Stability: merge must
  reproduce msort exactly (take package-run on pm_cmp<=0? PROVE:
  msort stable on [packages..., leaves...] input order; merge with
  same tie-break = same permutation; FULL battery decides).
- H3 insertion -> msort x2: pm_sort base :7016 (O(n^2), n<=256 =
  32K cmp worst) and rank_assign :8255-8266 (O(n^2) by (freq desc,
  sym desc), distinct syms = total order = same unique-permutation
  argument). msort already in file — reuse pattern. Ceilings: solve
  1-16%, rank <=2.1%.

## T3. W8 BINDING PROBE (bed-only first, takes-IDENT each)

Solve sites: u35_tryq :8477 (lit-HUF), g1_build :13863 (GEN), speculative
lit_huff_bits :7779/:7793 (u33 scan). Per-encode census on 6 bench cells:
calls/site, n-dist (used syms), limit/qq (w23 + rebuild rate :8473-8488),
n==2 rate (analytic short-circuit candidate: {1,1} forced — PROVE then
bed), qfreq-tie mass (qq-floor lifts counts -> repeated weights; Wiki
notes PM speedups exist for repeated pi — cite [3] there). Mixed>>text
(14-16% vs 1-3%) says calls scale with blocks/streams, not bytes — bed
tells which site. Stack note: solve frame ~50KB (pool 33.8K + cnt 11K +
sub 5.6K :6977-6982) per call — cache-pollution floor survives H1-H3;
count calls before chiseling compares.

## T4. H3SPLIT/PROBE MICROS (bounded, branch/traffic only)

- S1 malloc-by-hand growth :15680-15689 (malloc+copy+free, doubling)
  -> realloc. Trivial, behavior-null.
- S2 probe per-literal bounds check :16212-16216 inside u-loop ->
  run-length precheck once (run known :16206; bs/cap fixed). Branch-only.
- S3 probe dist_split_nc per NEW take :16228 — C1 twin audit left;
  no new shape.
- Ceilings: split 0.8-11%, probe 1.8-10.3%. Bed S2 skip-rate first
  (bounds fire ~never on valid takes => hoist wins).

## ORDER

1. T3 census (1 bed, decides H2 vs call-count lane).
2. H3 swaps (2 small diffs, FULL 0 NEW each, Air-gated alone).
3. H2 merge (1 diff, FULL 0 NEW + Air; stability proof in LANE).
4. H1 only if solve still tops profile after H2 (likely skip).
5. T4 S1+S2 (micros, batch as one Air A/B).
Expectation: H2 30-60% of pack1_solve self (compares dominate);
solve-self 1-16% => 0.5-8% enc on mixed, less text. H3 ~0-2%.
