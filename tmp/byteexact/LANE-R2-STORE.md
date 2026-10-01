# LANE-R2-STORE (L0 ENC / STORE PATH: fused TRY + rollback-early + unroll)

lane: r2-store | branch: lanes/r2-store | base: lanes/lane-4 @401b06b2 (tip verified, drift 0)
box: LOCAL only (counts/bytes/ABBA-shape; NO Air timing — gate lane owns the slot)
status: SHIP-CANDIDATE FILED (1 variant, FULL-green locally; Air byte+timing gate pending)
territory: L0 ENC worst gaps (mixed -91.0%, text -86.1% port-vs-apple, LANE-MATRIX-GATE)

## 0. HEADLINE

L0 multi-block rebuilt every block's Huffman tables 4x (want + emit-validate +
write-probe + emit-inner) and scanned is_run ~6x. This lane fuses to 1 build/block
(speculative streaming TRY, O(1) mem), returns decline blocks before the O(n) bitc
loop (rollback-early, exact reorder), and unrolls the two lane-scatter loops x8.
Local ABBA (order-balanced, n=90 pairs, load-robust): text-256k e00 3.18x,
mixed-128k e00 3.38x, ramp-95 3.64x, rand-256k 2.08x vs HEAD, bytes IDENT everywhere:
FULL 59,752/59,752 NEW=0, memo-spot 32/32, cap-sweep 371/371, huge-n 8/8, units
1076 PASS / 0 FAIL, smoke 10/10, 0 warnings.

## 1. What the port paid (first-hand counts bed, HEAD)

text-256k e00 = 6 COMP blocks (u20 schedule), mixed-128k = 4 COMP, zeros-64k =
3 run-COMP. Own probes on a scratch copy (port/ untouched):
text-256k: u35_lengths=24 (4x/block, 1MB census), tryq=24, layout=48,
u36m_block=18 (3x), emit_inner=6, is_run=21/1.57MB. Per block: want(1) +
emit-validate(1) + write-probe(1) + emit-inner-lengths(1) = 4 Huffman builds;
decline blocks (rand) paid 3 builds ALL DISCARDED (T4-parse-then-discard for L0).
Local in-process baselines (med x31): text 2240us/117MiBps, mixed 1765us/74MiBps
(match Air 121/77 shape).

## 2. Variant V1-fused-l0try (one file: port/src/lzmesh_enc.c, +426/-58)

- (a) r2_emit_write: u35_emit_inner's write half factored to take precomputed
  tables (lzmesh_r2_huftabs); emit_inner delegates (pure code motion). The L1
  path exercises the helper on every gate cell, so FULL proves equivalence.
- (b) P11_U36_TRY (single, n<=16393): lengths+layout+keep once, then write
  from tables. 2 builds -> 1. Probe-fail verdicts mirror dispatch (want=0 ->
  single RAW); write-fail mirrors emit (0).
- (c) P11_U36M_TRY stream (multi, normal caps): per block, probe tables into
  ONE reused stack struct + immediate emit; TIER-2 epilogue (fail -> single-RAW
  overwrite, final bytes == want-fail path). 4 builds -> 1, O(1) mem.
  Gate: cap >= size+10k (proven: per-block TIER-1 fo<bs bounds every block
  < bs+10, so need <= size+10k; no size_t wrap). Cap-short stays pristine
  (proven upfront); never-diverge 0-paths match today's post-write 0 class.
  Contract lzmesh.h promises bytes-or-0 only; no test checks dst-after-0.
- (d) Tight-cap path (cap < size+10k): V1 cached-(kind,fo) probe + exact need +
  write (4->2 COMP, 3->1 decline); k>256 falls back to today's want+emit
  VERBATIM (zero regression). Shared RAW/RUN piece writers (byte-identical to
  u36m_emit's pass, cap-substituted checks).
- (e) V2c rollback-early (shared tryq, helps L0+L1+u37-fallbacks): tot is
  exactly 65+meta+data regardless of accumulation order, so data bits from
  freq (O(256)) + re-summed meta bits return tot>=8n BEFORE the O(n) bitc
  loop. Decline blocks skip the loop; keeps pay O(256). Exact reorder.
- (f) V2d x8 lane unrolls: r2_emit_write symloop (fixed lane/slot drops i&7)
  + tryq bitc loop (single lens lookup/byte). Same per-lane order; tails
  handle %8. Scratch ABBA: symloop unroll alone 1.23x on text.
- u36/u36m want+emit + u4_want_comp stay INTACT (u37 L1/L5/L9 fallback + API).

## 3. Killed with proof (negative results)

- V2b certain-RAW floor-entropy bound: sound (Kraft/Gibbs + qm depth>=1 +
  gather u>=unsym, all verified first-hand) but fires 0/60 memo blocks:
  floor(log2) sits ~0.5b/sym below true entropy on near-uniform blocks
  (rand-16k: bound 122838 vs 8n 131080, short 8242b; k=7/8 split halves).
  The decline margin is smaller than the floor's looseness. REVERTED in full
  (no stragglers); V2c rollback-early achieves the optimal decline floor
  (census + build-fixed) instead. FULL-green evidence preserved in git history.
- Whole-input decline precheck: RULED OUT by ANSWER-r2store-1 (ramp-95 is
  mixed R+R+C+C+C+R; splice keeps at 98.3%). Per-block is the only shape.

## 4. Byte gates (all local, first-hand)

- FULL: batterycorpus 14,938 inputs x e00/e01/e05/e09 = 59,752 cells,
  in-process sweep base-vs-V1, sha lists cmp IDENT. NEW=0. (2002 inputs
  n>16393 cover multi-block; random/mixed families cover decline/mixed.)
- MEMO-SPOT 32/32 IDENT: seed-0xE00 inputs regenerated locally with memo
  construction (storebed.py input half); ramp-90/95/100 + splice reproduce
  memo oracle tags+sizes EXACTLY (260795 6C / 262143 RRC CCR / 262150 1R /
  177864 6C); port == oracle on all four (memo 24/24 corroborated).
- CAP-SWEEP 371/371 (returns + bytes): 7 inputs x 53 caps (0/1/tiny/
  n+10k-1/n+10k/n+10k+1 gate boundary/need-12..need+12/full+-1). Exercises
  stream, cached, cap-short-0, exact-need paths. 0 diffs.
- HUGE-N 8/8 IDENT: 20MB text-repeat + 20MB rand (k~337 > KCAP 256) x 4 caps
  (stream-big-k, tight-cap legacy-fallback, cap-short-0). All 4 code paths
  covered: stream / cached / legacy / single.
- UNITS 1076 PASS / 0 FAIL (XFAILs pre-existing, base-identical set);
  SMOKE 10/10; build 0 warnings (-Wall -Wextra).

## 5. Timing (local ABBA only; Air adjudicates)

Interleaved ABBA base-vs-V1 (order-balanced, n=90 pairs each; box loaded,
pair ratios tight => load-robust): text-256k 3.18x (p25/75 3.13/3.23),
mixed-128k 3.38x (3.24/3.63), ramp-95 3.64x (3.55/3.78), rand-256k 2.08x
(2.05/2.11). Sequential medians were load-confused (5.1x vs 2.1x pair-med
on one run) and are NOT quoted. Remaining gap to Apple (Air): text ~2.3x,
mixed ~3.3x — needs emit-structure parity (memo RE track), not more fusion.
Phase split (V1-era instrumented): symloop ~45%, tryq ~30%, census ~17%.

## 6. Mailbox (2 Q filed <=30min; 2 A consumed)

- QUESTION-r2store-1 (L0 decline shape) -> ANSWER-r2store-1: decline is
  PER-BLOCK (mixed proven), small-flip-first; 1-build fusion SHIP-SAFE;
  whole-input precheck must predict per-block. Consumed: killed whole-input
  designs; V2b attempted per-block, killed on fire-rate (sec3).
- QUESTION-r2store-2 (oracle e00 cost model) -> ANSWER-r2store-2: schedule ==
  u20 exactly (24/24); piped timing inconclusive (noise +-40%); V3 diets are
  pure-redundancy removals. Consumed: routed by port-side phase split.
- NEEDS honored: N1 FULL byte gate held by this lane (sec4). N2 (Air
  in-process e00 medians on 16 memo cells) OWED BY GATE LANE (Air slot;
  this lane did no Air timing). Staged on ASK: fine flip map, certainty
  features, soup-entropy ladder (not needed: V2b dead, V2c optimal).
- Sibling check: w-store Q (keymatch) unrelated; r2enc9 (L9 duel) no overlap;
  r2-memo beds read-only (regenerated inputs, never copied oracle bytes).

## 7. Filing + commit

- tmp/gate-queue/r2-store/V1-fused-l0try/: lzmesh_enc.c (md5 0fff43ee...),
  README.md, prescreen logs (FULL/memo/cap/huge/units/smoke/ABBA), beds/
  (sweep.c, abba.c, abbu.c, captest.c, huge.c, timing.c), regen_memo.py.
- Commits on lanes/r2-store (local only, NEVER push): see git log.
- Gate lane: run Air byte gate (FULL+HOLDOUT+FRESH) + Air ABBA on
  {text-256k, mixed-128k, rand-256k, ramp-95, splice} e00; N2 medians double
  as the V-timing adjudication.
...[truncated 245 chars]