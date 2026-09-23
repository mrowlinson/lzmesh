# CLAIMS-AUDIT-R17 — adversarial audit of FUZZDEC-R10 P0 (STAGE-6 BUILD)

Auditor: cleanroom-re. Wall: read-allow only (R10 FUZZDEC+FLUSH4+added_r10.log;
R9 FUZZDEC+FLUSH4+FLUSH2; Q3-ANSWERS; GAPLOG-u6v/u6w; DECISIONS.md; REFRESH15 —
REFRESH16 absent, fallback per brief). No main LZMESH, no evidence, no .c.
No commits.

Target claim (R10): M33 dec-u6w closes REV-8 8/8 but adds 469 NEW rows
(422 MUT + 47 VALID); 26 e00 valids = Q1 over-fire (Q3 P1-UNSAFE realized);
21 e05/e09/e01 valids = B1 over-fire. P0.

## Task-1 — R9<->R10 comparability: PASS with one blemish

- Pools/seeds: SAME. Both claim R1 pools, 2240 streams, 8x280 shards,
  muts=48, layers=1, DECODE_SIZE=raw+1024, timeout 60/120, 8 workers.
  Empirical anchor: 415/415 carried ZA byte-identical, moved 0 (R10);
  423/423 R8->R9 (R9). Stable-seed reproducibility re-proven each round.
- Harness: SAME by md5. decfuzz 628aef4e identical R2-R9 (R9 doc) and
  R2-R10 (R10 doc). No harness-drift vector for fake new rows: carried
  set byte-frozen + agree-cell books exact (27318+81558+884=109760).
- Oracle: PINNED. 5bd4fef5 bit-identical R2->R10, bit-copy + tree match,
  both rounds. Any delta is port-only. Strong.
- DUT dec: M33-corroborated. Port sha 6f40761e != R9 58081187 (expected);
  dec mtime 11:25:24 = M33 window; behavior corroborates (REV-8 flips,
  M33-T4 L0cap shape fixed). BUT no R10 rebuild-repro statement (R9 had
  post-rebuild==pre-rebuild bytes). Minor gap.
- BLEMISH (low impact): R10 claims "enc = M34 u30" but reports enc mtime
  11:05:37 — predates u30 code (11:18) and M34 close; matches M32-cp time.
  Tree-at-M34-close claim is internally inconsistent on enc side. Impact
  LOW: campaign is dec-only, and R9 null-delta (M25-M30 enc churn, 0 rows
  moved incl agree cells 27787/81550 frozen) empirically proves
  enc-immateriality across a BIGGER enc delta.
- Aggregate crash: aggregate_r10.py TypeError (trailing DIFF section,
  pre-existing, first triggered by valid rows). Verdict sections print
  before it; counts cross-checked via shard sums (884), added_r10.py,
  sanity arithmetic, lineage redrives. Aggregation artifact, not
  campaign artifact. added_r10.py itself is new (no md5 lineage) — noted,
  but triple-corroborated.
- Verdict T1: comparable. Fake-new-rows-by-harness implausible.

## Task-2 — 47-valids attribution: COUNTS solid, LEG SPLIT soft, Q3-match LOOSE

Length audit (from added_r10.log, hand-counted): e00 26 = 51B x13 / 59B x8 /
75B x5 (exact, matches FLUSH4 13/8/5). B1-side 21 = 26/27/32/35/39/54/55B,
none in {51,59,75}; 10 e05/e09 same-stream pairs + 1 e01 (s11-n33 32B has
e01+e05+e09 all refused — same bytes, 3 selectors => byte-keyed gate, B1-
consistent). Arithmetic: 233+93+88+8=422 mut; ops sum 422; 26+21=47. Exact.

Q1-26 challenge:
- Verified: length-match to Q1 shape gate is EXACT (26/26 in 51/59/75).
- Q3-match is LOOSE, not exact. Q3 measured runs100/ab100 51B (bit0/N=2,
  bit1-free) + stated "same caveat hits 59B/75B N=2" as OPEN (non-51B
  multi-context explicitly still-OPEN). R10's 26 span ~15 families
  (s00,s01x3,s03,s04,s05,s06,s07,s08,s09,s10,s11x3,s12,s14,s15) — Q3 never
  probed these instances. "Q3 P1-UNSAFE realized" = prediction-of-CLASS
  (right direction: non-s01 valid 51/59/75 refused), NOT exact-shape
  prediction. Fair cite as class, unfair as instance-match.
- Mechanism gap: no per-row (Huffman?, dc0?, N-form?) evidence. Q1-vs-B1
  split is by SELECTOR, but neither gate keys on selector: Q1 = huf+dc0+
  len-shape; B1 = bo==fo+noHuf+dc0+tok+L-range (comp_block level, fires on
  ANY selector incl e00). Unexcluded path: no-Huffman e00 rows refused by
  B1, counted as Q1. So "26 Q1" is an UPPER bound.
B1-21 challenge:
- Q1-exclusion by length is solid (no 51/59/75 among the 21; Q1 shape-gate
  is length-keyed per u6v FLUSH2). Only-two-deltas premise (Q1/B1; B2/B3
  comments-only per lane text + M33 6+2-hunk diff) leaves B1 as the sole
  candidate by elimination. e05/e09 pairing supports byte-keyed gate.
- But no per-row arm evidence (bo==fo? tok pattern? L vs [ds-4,ALIGN32-4]?)
  and no L-parse confirmation. "B1 reject-leg over-fire" is elimination
  logic, not gate-hit measurement. "21 B1" is a LOWER bound (absorbs any
  e00 B1-fires).
- M33-T5 sharpens this: its B1-safety evidence was ONE shape (zeros-100
  L0, lo-1/hi+1 both-refuse both sides). R10 falsifies generalization of
  that single-shape pin across 51 families. No contradiction with M33 T5
  (different shapes), but T5's safety claim does not survive.
- Verdict T2: 47-new-valid COUNT stands (elimination-complete: only Q1/B1
  are new refuse paths, both M33). Split DOWNGRADED to "<=26 Q1 / >=21 B1,
  shape-consistent, mechanism-unprobed". Q3 attribution LOOSE-but-compatible.

## Task-3 — REV-8 closure 8/8: SOLID (measured, triple-agree)

- Redrive proof adequate: closure redrive 8/8 `was-REV/now-both-refused`
  on byte-identical R9 vectors (closure_r10.log) + pre-campaign preview
  8/8 -> both-refused (preview_r10.log) + campaign (0 REV rows in any of
  8 shards; carried-key transitions show no REV anywhere). Three
  independent measurements agree.
- Both-refused MEASURED, not inferred: lineage section (added_r10.log
  L60: R9R1 now o=ref/p=ref) + R9R1 vector o=ref/p=ref + R10 key list
  (8 exact keys, all e00, incl R9R1 s01-n100-sparse m13 swap2 — matches
  R9's R9R1 ex-facto). Oracle-still-refused confirmed on the wire.
- both-refused agree cell +8 in the bookkeeping (81550->81558) = the 8
  closes; both-ok-equal -469 = the 469 new refuses. Books reconcile.
- Caveat (no downgrade): WHICH Q1 sub-leg fired (A1-N vs A2/A3-L0) is
  unmeasured — closure is behaviorally proven, sub-mechanism is not. And
  the same gate that closes 8 mutants refuses 26 valids: closure real
  but unsafe. That IS the P0 point.
- Verdict T3: REV-8 8/8 closure UPHELD as binary-proven.

## Task-4 — 422-mut sampling: internally coherent; shape-subclaim UNVERIFIED

- Split arithmetic verified: e00 233 / e05 93 / e09 88 / e01 8 = 422;
  ops append 141 + dup 141 + byte1 45 + swap2 43 + bit1 42 + bit3 8 +
  byte4 1 + splice_ins 1 = 422. Exact.
- Cross-check PASS (genuine, unplanned): mut e00 share 233/422 = 55.2%
  vs valid e00 share 26/47 = 55.3%. Same proportion across independent
  MUT/VALID draws => common family-header mechanism, exactly as the
  header-driven theory predicts. Header-preserving ops 282/422 = 67%
  + 47/51 touched families incl their valid base corroborate.
- LIMIT: per-row mut lengths NOT in read-allow (added_r10.txt excluded),
  so "233 e00 muts on 51/59/75-family shapes" is UNVERIFIED here — the
  e00-mut count is script-measured, the SHAPE membership is asserted.
  Header-altering ops (byte1/swap2/bit1 = 130 rows) could in principle
  knock mutants off gate shapes; no evidence either way.
- Same selector-vs-gate caveat as T2 applies (B1 can fire on e00).
- Verdict T4: counts + family-header coherence UPHELD; 233-shape-membership
  UNVERIFIED (not refuted — sampling blocked by read-allow, not by data).

## Task-5 — verdict + refutation experiment

Per-leg verdicts:
- P0 (47 oracle-accepted valids newly refused, first in R2-R10): CONFIRMED.
  Comparability strong (T1), counts exact + books reconcile (T2/T4),
  repros live-measured o=ok/p=refused (R10R1/R10R2/R10R3). Leg-split
  uncertainty cannot move the total: both candidate gates are M33.
- REV-8 8/8 closure: CONFIRMED (binary-proven, triple-agree, T3).
- 469-new / 422-mut counts: CONFIRMED (T4).
- Q1-26 / B1-21 split: DOWNGRADED to <=26 Q1 / >=21 B1, shape-consistent,
  mechanism-unprobed (selector-split vs selector-agnostic gates; no
  per-row arm evidence either side).
- "26 e00 EXACTLY Q3-predicted-unsafe shapes": DOWNGRADED to LOOSE-but-
  compatible (length-match exact; Q3 measured 51B runs100/ab100 + flagged
  59/75 as open-caveat — class-prediction, not instance-match).
- M33-T5 o79-leg vs R10 o79 note: CONSISTENT. R10 explicitly claims NO
  o79 coverage ("UNPROBED here", pools lack multi-block-L0 assertion)
  and defers to M33 T5 20/20. No contradiction. Corollary: M33 T5's B1
  safety pin was single-shape (zeros-100); R10 falsifies its
  generalization — the narrow holds o79, the gate misfires elsewhere.
- u6x bake warning: baking Q1-as-is or B1-as-is bakes 47 valid-refusals.
  Rework must re-close REV-8 AFTER narrowing (else the 8/8 proof is void).

ONE refutation experiment (weakest sub-claim = selector-based Q1/B1 split):
- Pass 0 (no build, parse-audit): for each of the 259 e00 added rows,
  parse stream fields (Huffman? dc0? len in {51,59,75}? bo==fo? tok
  pattern? L vs [ds-4,ALIGN32(ds)-4]?). Prediction if split holds: all
  259 match Q1 arm, all fail B1 arm (Huffman present). A single e00 row
  matching B1 arm (esp. no-Huffman) refutes "all-e00-are-Q1".
- Pass 1 (one build, decisive): B1-SKIP-only port_cli (force B1 gate
  return OK, all else frozen), redrive 259 e00 + 21 B1 valids.
  Prediction if split holds: 21 flip to accept, 259 stay refused. A
  single e00 flip to accept refutes the split and reassigns that row
  (and its family) to B1. Cost: 1 build + 280 redrives x2 sides.

Gaps (owed, not findings): added_r10.txt per-row mut lengths (read-allow);
R10 FLUSH1-3 + campaign.log (freeze/campaign detail); R10 rebuild-repro
statement; enc-mtime 11:05:37 vs M34-u30-claim inconsistency (DUT-identity
blemish, dec-verdict-neutral); per-row gate-hit evidence (the experiment
above); Q3 59B/75B multi-context still OPEN; true-o79 legs live only in
M33 T5 transient probe (zero files kept).
