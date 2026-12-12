# ALPHAE09 — close census3 open class A (alpha5-64K e09 +14)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/alphaE09/wt/r`, branch
  `lanes/alphaE09` off `525938edf`. Scratch (all artifacts):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/alphaE09/tmp-api-tmp/`
  (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Gates: size <= Apple per file + dual-decode (encdump cross-decode both
  ways vs live Apple libcompression) + census2/census3 subsets 0-growth
  in viols + `make test` green + determinism spot.

## Result (numbers first)

- Family bed: 80 files / **240 cells, viols 16 -> 0**, dualfail 0.
  Census3 cell reproduced pre-fix exactly (alpha5-65536 e09 port 23155
  vs Apple 23141 = **+14**; ds schedules 13909/33265/18362 vs
  14018/33483/18035; blk2 lit 950 vs 899).
- Fix class **1** (option (a) parse-rule correction, below).
  Route (b) rejected by bed; keep-best (c) unnecessary.
- Census2 (564 cells, encdump harness): stock 8 viols -> post 8 viols
  (identical gen-inc-8MiB cells, all levels incl. e00 — encdump-vs-
  batch_driver harness artifact present in stock too, below). **No new
  viols**; same-harness grew 3 cells (+2/+2/+1 B, all still pass),
  shrank 8 (dense e09).
- Census3 alpha sweep: alpha5-65536 e09 now **-182** vs Apple; extra
  alphas {16,64,255,256}@64K 0 viols pre and post.
- `make test BUILDDIR=<scratch>`: **ROOT-TEST-GREEN**.
- Determinism: encode_ex workers 0/1/2/4/8 byte-identical
  (alpha5-64K e09 len 22959 fnv fda17fbc00c269b1; pool-16MiB e09
  len 1875888 fnv ca4b3fd67206d6bb).
- ASan+UBSan spot (alpha5-64K, skew8-1M, iid6-64K, skew4-4096 x
  e01/e05/e09 via encdump_asan): clean, X-OK all.

## Family bed (task 1): full viol extent

Generator `gen_family.py` (scratch): iid uniform alphabets
{2,3,4,5,6,8} + geometric-skewed variants x sizes
{4096,16384,65536,262144,1048576,4194304} + extra-seed alpha5 cells;
e01/e05 controls vs live Apple (`encdump`, sizes + cross-decode).

Pre-fix: **16 viols, all e09** (e01/e05 worst delta 0). Worst:
skew8-65536 +179, skew6-65536 +155, iid6s1-65536 +83, skew5-16384 +50,
skew8-16384 +40, skew4-4096 +31, iid5-16384 +23, skew3-16384 +22,
iid6-65536 +18, alpha5-65536 +14, skew8-4096 +14, iid4-16384 +13,
skew5-4096 +12, skew3-4096 +8, iid3-4096 +7, iid3-16384 +5.
Pattern: small n (4K..64K), all alphabets 3..8, iid and skewed.
At >=256K: 0 viols (slack grows faster than divergence).

Option (b) route assessment (bed-proven REJECT): port-e05-parse >
Apple-e09 on **39/80** family inputs, max **+56057** (iid6-4MiB;
Apple e09 beats Apple e05 by up to 81516 there). Census3 warning
(alpha5 Apple e09 23141 < e05 23472) generalizes: e05-parse routing
creates large-size viols. Option (c) keep-best {e05,e09}: still
14 viols (both parses lose); {e01,e09}: 0 viols on this bed but
doubles encode cost on the class and leaves the parse defect.
Option (a) shipped instead (below); (c) remains fallback evidence.

## Diagnosis (task 2): token/block dumps

Instrumented scratch decoder copy dumps tokens (pos/lit/len/dist/sel)
for port and Apple streams; stock `walk.py` framing for schedules.

- Port e01 tokens == Apple e01 tokens exactly (9687/9687, alpha5-64K);
  port e05 == Apple e05 exactly (11073/11073). Only e09 diverges.
- Port-vs-Apple e09: 211 divergence blocks. First diff token 183
  @pos757 (same pos, lit 0): port len3@1 (cand 756) vs Apple len4@17
  (cand 740, brute-force best). 756 is end-1 of the previous take
  (rep len3 @754-756) with runlen 4; port span stored it into the h3
  slot, evicting Apple occupant 740. Store-log (scratch encoder)
  confirms `lzmesh_i5_span_main8` + flood write h3=756.
- Second mechanism @1298: Apple len5@945 (cand 353, sole 5B match);
  port len3@66 (cand 1232 via h3). Occupant dump at query: h2 slot
  holds 1296 — h1(1296) collides with h2(1298) in the shared big
  table (hash-verified); port span h1 store at 1296 evicted h2
  occupant 353. Apple retains 353.
- Root: P23-MIRROR deleted the rule-5 span-store gating (and the i5m
  take-start bitmap), leaving unconditional span stores. On
  text/mixed/dense beds the gates rarely fire; on small-alphabet iid
  (dense short matches, constant span stores) they fire everywhere.
  Pre-mirror rule recovered from this repo's git history
  (`ee4c38fff` J5 + Q1/L4/O3 refinements, deleted in `a37260aa1`).
  Note: even full historical rule-5 would not fix @1298/@811 sites
  (take-dist/len outside joint) — the h1 diff-key guard is the
  additional evidence-backed piece (below).

## Fix (task 3, option (a)): restored span gating subset

`port/src/lzmesh_enc.c` only (+79/-25). No decoder/API/MT changes.

- i5m take-start bitmap restored in `lzmesh_u37_parse` only (calloc +
  mark at take sites via the existing ycon-mark block); twins
  (`parse_L5`, `parse_w`) keep NULL.
- `lzmesh_i5_span` gains `rule5` param (catchup passes `level==9`);
  hot arm (default `I5_RUN=0`) gates stores via `lzmesh_a9_*` helpers:
  - h3 store skipped at end-1 run-heads (runlen>=4, Q1);
  - h3 store skipped mid-span under legB: occupant head-eq3,
    take-start-marked (`i5m[cur]`), take-dist<=19, take-len<=3,
    occupant != span-start (stock gate defaults: ho_t4h3=1/f1cap=3,
    ho_o3=1, lega/f2/f3 off);
  - h1 store skipped on diff-key occupant (shared-table eviction
    guard; empty/same-key stores unchanged).
- h2 rule-5 skip NOT restored (no alpha-family evidence; h2 stores
  stay unconditional). Trace/qbr_run arms untouched. L5 paths pass
  rule5=0: alpha5 e05 tokens still identical to Apple post-fix.

Post-fix alpha5 tokens vs Apple: divergence blocks **211 -> 50**,
first diff 183 -> 82 (residual = sites where gated port stores a
candidate Apple also misses, plus flood/direct legs left stock;
all sizes pass). End-1-only variant (V1) moved first diff 183->196;
legB alone (V2) was inert on this family (208 blocks); h1 guard is
the load-bearing piece (V3 = shipped).

## Gates run

- Family bed post: 240 cells **viols 0**, X-OK all. vs stock sizes:
  9 cells grew (max +239 @iid6-1MiB, still -2770 vs Apple; tightest
  margin iid8-4096 -1 vs Apple).
- Census2 manifest (141 files / 564 cells, encdump): stock-encdump
  8 viols (gen-inc-8388608/9 x e00/e01/e05/e09, +15/+20) = post-fix
  same 8; grew 3 (dense4-16383 e09 +2 -> -17 vs Apple; mixed-8MiB-1
  e09 +2 -> -2635; dense4-16385 e09 +1 -> -11), shrank 8 (dense2-4MiB
  e09 -30887, dense4 e09 -27..-2735). The inc cells pass under
  parent `batch_driver` (plen==alen in finalcensus2 results.tsv);
  encdump compat-scratch path differs at exactly 8MiB MT threshold
  for stock and V3 alike (harness artifact, not a regression).
- Census3 alpha extras {16,64,255,256}@64K: 0 viols post (alpha16
  e09 +3 B vs stock, -271 vs Apple).
- `make test BUILDDIR=<scratch>/build_root`: ROOT-TEST-GREEN.
- Determinism encode_ex workers 0/1/2/4/8 identical (above).
- ASan+UBSan encdump spot: clean (above).

## Perf (ABBA, e09, process-level incl. startup)

Interleaved medians, stock vs fixed (same harness):
alpha5-64K +3..8% (6.8->7.3ms class, startup-dominated);
skew8-1M **16.8 -> 21.3ms (+27%)**; iid6-4M **63.7 -> 81.1ms (+27%)**;
text-256k +16%. Cost = per-span-store gate checks (h3skip/h1skip)
in span loops + one i5m calloc. No perf gate in brief; cost is
confined to e09 span stores (e01/e05 paths byte-unchanged).
Follow-up perf lane could hoist the eq checks (prefix loads);
// micro-variants measured within noise here.

## Files changed

- `port/src/lzmesh_enc.c` only: `lzmesh_a9_*` helpers,
  `lzmesh_i5_span_main8`/`lzmesh_i5_span` rule5 params + gated
  stores (main8 lanes + hot tails), catchup call sites pass
  `level==9`, i5m alloc/mark restored in `lzmesh_u37_parse`.
  Scratch harness/scripts/results under
  `.../alphaE09/tmp-api-tmp/` (`gen_family.py`, `run_bed.py`,
  `firstdiff.py`, `sites.py`, `eval_variant.py`, `results/`).

ALPHAE09DONE family_cells=240 viols=16->0 fix=parse
