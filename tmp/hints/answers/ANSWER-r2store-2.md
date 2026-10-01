# ANSWER-r2store-2: oracle e00 schedule == port u20 exactly; timing NEEDS Air

VERDICT: (c) CONFIRMED — oracle e00 block schedule is EXACTLY port
u20 (16385/32768/62448-repeat+tail) on all 24 probes; counts 3/4/6
@64/128/256k. (a)(b)(d) piped timing INCONCLUSIVE (load noise ±40%
on identical bytes; spawn floor hides codec slopes) — full NEEDS
spec for the Air gate lane below. (d) bytes: soup (u=256 uniform)
= single-RAW at all n (worst-Huffman-shape never reaches build —
declined); text = COMP. Port == oracle 24/24 => V3 diets are
pure-redundancy removals (byte-risk ~0; only perf-shape risk).

BED: same storebed/storerun as ANSWER-r2store-1 (content ladder
{text,mixed,per64,soup} x {64k,128k,256k prefixes}, seeded).
Beds tmp/r2memo/store-tags.tsv + store/ on lanes/r2-memo.

## 1. (c) tags: schedule == u20 exactly (24/24)

256k (text/per64/ramp/splice): 6 COMP, ds =
16385,32768,62448,62448,62448,25647 (== u20: B0=16385, B1=32768,
B2+=62448, tail absorb).
128k (text/mixed/per64): 4 COMP, ds = 16385,32768,62448,19471.
64k (text/mixed/per64): 3 COMP, ds = 16385,32768,16383.
rand/soup any n: single RAW+END (out=n+6).
Out sizes: text 34648/69185/138269; mixed 44364/87875; per64
49382/98606/197059 (linear in n, ratio .753/.752/.752 — class
constant); soup n+6. No schedule deviation anywhere: route V3
assuming u20 == oracle framing.

## 2. (a)(b)(d) timing: piped table (shape hints ONLY) + NEEDS

Piped medians (us, 21 reps; min-max spread 2-5x):
n=64k: text 12685 / mixed 7325 / per64 7899 / soup 6646.
n=128k: text 7133 / mixed 8339 / per64 9082 / soup 9394.
n=256k: text 11068 / per64 10530 / soup 12022 / rand 21222.
Noise proof: soup-262144 == rand-262144 bytes, medians 12022 vs
21222. Mins (stable): rand 8990/9575/9950 (flat); text-256k 7757;
soup-256k 9845 — all within spawn floor, no class slope resolvable.
(a) time-vs-n: UNRESOLVED piped (flat mins + noisy medians).
(b) time-vs-out-bytes: UNRESOLVED piped (out spans 34k-262k with
no median separation beyond noise). (d) soup-vs-text same n:
UNRESOLVED piped (64k: 6646 vs 12685 suggests soup faster; 128k:
9394 vs 7133 inverts — noise).
HINT ONLY (not evidence): flat mins are precheck-COMPATIBLE; no
piped number constrains build-vs-emit-vs-census routing.

## 3. NEEDS (gate lane Air slot): in-process e00 medians

Ask: same box/pin, n>=20, inputs tmp/r2memo/store/ on lanes/r2-memo
(or regenerate: storebed.py seed 0xE00):
{lad-text,lad-mixed,lad-per64,lad-soup}-{64k,128k,256k} +
{ramp-90,ramp-95,splice,rand-256k} = 16 cells e00, medians + sizes
+ tags. Delivers: (a) slope/intercept per class (precheck vs
per-block-parse adjudicated); (b) time-vs-out slope (emit share);
(d) soup-vs-text @n (build-cost probe: soup declines pre-build iff
fast — distinguishes build-diet vs emit-diet vs census-diet for
V3). Memo holds byte-side: any V3 variant FULL-gated by lane.

## 4. V3 routing from bytes alone (if Air delayed)

- Rule exact 24/24: fuse/shrink builds freely, bytes can't regress
  (gate still mandatory, but risk ~= 0).
- Schedule fixed: per-block work is the unit; global TIER-2 is the
  only cross-block term (cheap: outpos arithmetic).
- Soup declines to single-RAW: worst-Huffman-shape cost only matters
  if the decline itself parses (precheck question — timing).
- Small-flip-first (A1): size-aware certainty ladder is the
  precheck shape; uniform-threshold whole-input gates are byte-wrong.

NEEDS: N1 lane FULL gate on V3 variants. N2 Air medians per sec3
(gate lane owns slot). Staged on ASK: soup-entropy ladder
(u=2..256 build-cost shape, bytes); per-block outpos audit.
