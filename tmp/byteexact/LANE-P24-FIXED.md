# LANE-P24-FIXED (fixed-cost gap: attribution + V6a/V6b micros)

lane: p24-fixed | base: lanes/lane-4 @9cac34c0 (tip verified, drift 0)
branch: lanes/p24-fixed | box: MacBookAir M1 8-core, clang 21, pin t0l0 (timing);
counts/census LOCAL (load-robust) | oracle via oracle_probe plumbing ONLY
TARGET: fixed-cost gap 82ns/take port vs 12ns oracle (job23a: slope 11.5x shipped
in V5, fixed 70ns/take remains = 2.25ms of the 5.24ms text-256k gap)
evidence: tmp/p24fixed/ (mkq5.py/q5.h/q5main.c, q5-base.tsv, q5-v6.tsv,
presmoke-*.txt, stage/p24a+b/, air/remote/job24a+b/) | status: LANDED (job24a:
V6a KILLED; job24b: V6b GREEN-NEUTRAL; Q3 sweep pending memo-side)

## 0. HEADLINE (attribution delivered, V6a killed, V6b green-neutral)

q5probe census attributes the 70ns/take fixed gap: per-probe COST not count
(6-7 calls/take via globals + 52 stores/take 6.36/pos eager vs oracle 1x +
doubled query: +1 ext 1.00/take == cur 1.00); reconciles EXACT with
HINT-P24-PROVENANCE (96.1% of stores die unread; FLOOD feeds 76.6% takes).
V6a KILLED by Air (byte GREEN, timing -2.8%/-1.9% SEP-slower, fully reverted).
V6b-alone GREEN-NEUTRAL (FULL 90=90 HOLDOUT 3=3 FRESH 8=8 NEW=0, units 4/4,
target +0.0% OVERLAP, dense-60 -0.2% OVERLAP, matrix 24 OVERLAP 0 slower):
meets the bar's letter but moves nothing measurable — recommend HOLD on
lanes/p24-fixed as diet-stack base (Q3 FULL-corpus sweep → PEEK-trim round is
the next flip attempt); merge to lane-4 only as hygiene if parent prefers.

## 1. q5probe census (LOCAL, instrumented enc copy, bytes IDENT stock)

Tool: mkq5.py patches 40 anchors (stores/probes/extends/takes/duels/visits/
drains) into q5_enc.c + q5main.c harness; q5-base.tsv (4 inputs x L9).
Stock bytes: text 79169 mixed 32708 dense60 8433 dense20 16440, all IDENT.

text-256k (n=262144): takes 32083 (NEW 31839 REP 244, meanlen 7.99);
lazy entries 31948 (= every NEW-cur; matches ANSWER-p22fix-2 lazypre);
r0win 96 (0.30%) hwin 5263 (16.5%) n2win 14 curwin 26575 (83.2%);
bypass_long 0 bypass_repcur 134 j4 1; miss 537 (step-1 all).
- stores/take 52.00, stores/pos 6.36: direct 193416 (12%), span 688527 (41%),
  flood 786405 (47%), skip/win2 0. Flood sites 262135 ~= n (covers ~every pos
  once); span sites 229509 (interiors once); direct sites 64474 (queries).
  Multiplicity structural: interiors flood+span (6 stores) + direct-if-queried;
  gaps flood (3) + direct. Oracle ~1x/pos (dirty-lazy V4) = 5.6x store gap.
- probes/take 4.85: cur 32620 (= takes+miss), p1rep+p1hash 31948 each (hash
  probed even on the 96 rep wins = short-circuit waste 0.3%), p2rep 26589
  (= curwin+n2win, already short-circuited on chal_win).
- reads/take 2.61: h1 100% h2 24% h3 6% cascade; ctx cur 1.33 + p1 1.28 + p2 0.
- ext/take 2.02: h1 75%; ctx cur 1.00 + p1 1.00 + p2 0.01 (+1 DOUBLES extends).
- visits/take 1.02; drains 64324 (2.00/take: peek 31948 + NEW-take 31839 +
  skip 537; entries 32083 total, ~99% of drains empty).
- nm: survivors as real calls: slot_best, extend, i5_direct, k2_drain (L5);
  globals bitlen/score/sb_of/backext/lazy_on (cross-TU, ~200k calls/enc);
  rep_best/best/span/flood/t4_drain/gates all inlined (0 syms).

mixed-128k: takes 5823 (meanlen 19.4); miss 16290; reads/take 11.6 (h1 miss
78% fallthrough); stores/take 137.9, stores/pos 6.13; r0win 38; win2/skip ~830.
dense-60: takes 4352 (meanlen 60.2); lazy 0 (bypass_long 4056); stores/take
361.4 (slope input), stores/pos 6.00; reads/take 1.15, ext/take 1.00.
dense-20: takes 13002 (REP 12950); lazy 12608, r0win 12607 (100%), hwin 0;
p1hash probed 12608x, won 0 (short-circuit deletes all 12608 here).

## 2. V6a: drain early-out + duel short-circuit (34d62cf9, job24a KILLED)

(a) t4_drain + k2_drain `if (q->n == 0u) return;` (~63k empty drains/enc on
text; unobservable: no trace lines print for empty drains even when armed).
(b) Duel short-circuit (dirty-lazy V3 order): evaluate the rep-win predicate
(exact stock expression, pure arithmetic) BEFORE the +1 hash probe; on a rep
win skip the read-only hash probe (hhave=0). Duel branches untouched (rep
checked first); bedding traces preserved (probe anyway when T4PEEK/W9Q armed).
V6a-q5 (mkq5b.py): skip_p1hash == r0win EXACT (text 96, dense-20 12607,
dense-60 0, mixed 38); duel outcomes + stores + bytes IDENTICAL all inputs.
Prize: text 96 probes (~0.05%, ships only stacked); dense-20 12607 probes.
Local presmoke 20/20 IDENT (5 inputs x e00/e01/e05/e09) + ROUNDTRIP-OK, 0 warn.
Air job24a LANDED (air/remote/job24a/): oracle-gate 24/24 PASS, SMOKE-IDENT 79169,
ROUNDTRIP-OK; byte gate GREEN (FULL 90=90 HOLDOUT 3=3 FRESH 8=8 NEW=0 FIXED=0,
units 4/4 rc=0; baselines 90/3/8 = P23 91/3/9 minus V5's 2 fixes). Timing:
target text-256k L9 enc n=70: base 45.33 (45.00-46.15) vs V6a 44.04
(43.82-44.96) = -2.8% SEPARATED(opt slower); dense-60 L9 enc n=70 manual:
2174us (2142-2189) vs 2215us (2200-2241) = -1.9% disjoint (cmp.py verdicts only
pinned corpus, 0/0 there); matrix 1 SEP-slower + 23 OVERLAP; dec OVERLAP.
VERDICT: V6a KILLED (ship bar 0 slower). Both legs reverted (tombstones in
code): duel gating (~75us+/enc) exceeded its 96-probe prize, and dense-60 (0
lazy entries, duel-dead) still slowed -1.9% => insertions' alignment cost too.
Drain early-out died unproven-with-stack (no isolated positive run).

## 3. V6b-alone: call-diet + L9 store fusion (V6a reverted; job24b GREEN-NEUTRAL)

(a) Call diet: p24_ file-static twins of bitlen/score/sb_of/backext (EXACT
bodies, P11 clz idioms; globals kept for test API test_p11_sb_clz.c); hot
sites redirected (sb_win x2, hash-win fallback, j3/l2_cost, J4 backext, sc,
V6a+stock rep predicates, dist_split_nc = 10 emit sites); lazy_on snapshotted
at parse-top. nm: 0 p24_ syms (fully inlined); ~200k calls/enc deleted =
~6-7 calls/take ~30-35ns (whale of the fixed gap).
(b) L9 store load fusion (P11 pattern; L5 g6_store already fused = proven
twin): one u64 replaces 7 narrow loads/site in direct/span/flood (+skipback
5->1); tails keep stock guards. ~3.3M loads/enc deleted (~10% of all loads).
win2 skipped (mixed-only 830 sites, prize ~0). V6a fully reverted out from under
it (no residue: diff vs base shows V6b + 3 tombstone comments only). Local
V6b-alone: 20/20 IDENT + ROUNDTRIP-OK, 0 warn. job24b LANDED (air/remote/job24b/):
byte gate GREEN (FULL 90=90 HOLDOUT 3=3 FRESH 8=8 NEW=0 FIXED=0, units 4/4,
SMOKE-IDENT, ROUNDTRIP-OK, oracle-gate 24/24); timing n=70: target text-256k
L9 enc base 45.85 (45.17-46.21) vs V6b 45.87 (45.62-46.64) = +0.0% OVERLAP;
dense-60 L9 enc 2174.5us vs 2169.5us = -0.2% OVERLAP (manual); matrix 24
OVERLAP, 0 SEPARATED either way (enc leans +0.2..+2.4% incl L1 +2.4%, all
OVERLAP; dec ~0). VERDICT: GREEN-NEUTRAL — ~200k calls + ~3.3M loads deleted
yet unmeasurable (calls were predicted + L1I-resident; loads L1-overlapped;
bottleneck is the +1-probe doubling + cascade branches, not unit costs).
Meets bar (0 slower); recommend HOLD (no gap progress; keep as diet base).

## 4. Kills (local proof, no Air burned)

1. always_inline trio (slot_best+extend+direct): 9/9 rounds +2-5% SLOWER both
   orders (binary +6%; bytes IDENT) — compiler -O2 right; I-cache/reg-pressure
   beats call savings. KILLED, never pushed.
2. Duel short-circuit: Air-KILLED (job24a target -2.8% + dense-60 -1.9% SEP-slower;
   gating + alignment exceeded the 0.3% text prize) — fully reverted.
3. Drain early-out: died unproven-with-V6a-stack (no isolated run; theory +0.7%
   overwhelmed by stack's -3%; not re-proposed).
4. rep1/rep2 cur-scan cut: load-bearing takes (slot>0 real) — not attempted.
5. no-flood: STRUCTURAL kill locally (encode fails 4/4 inputs, 0 bytes) — flood
   stores required, not just byte-relevant. Span/flood dedup PARKED for Q1.

## 5. Mailbox + hazards + protocol

- Q1 CLOSED by A1 (HIT-INTERIOR 36/36 both, 0 splits; coverage prompt; volume
  not coverage is the diet target: 52 writes/take, 96% dead) + Q2 CLOSED by A2
  (HIT-PLUS1 32/32 VOID-as-test; flood/backfill equalize; duel timing-only) +
  HINT-P24-PROVENANCE (reconciles EXACT with q5; FLOOD feeds 76.6% takes, PEEK
  17; LWW 40/40) + HINT-P24-SHORTCUT (duel prize <=0.30% KILL, confirms job24a).
  Q3 filed (ASK: staged FULL-corpus provenance sweep for a PEEK-trim round).
- NEEDS honored (PROVENANCE N1/N2/N3): N1 gate HELD (no diet variant yet; sweep
  unblocks); N2 diet timing rides N1, N3' ACK + slot-deferred to parent; N3
  text anchor FILED (base 45.33 (45.00-46.15) n=70 job24a; P23 45.37).
- 3 hazards: quiet-wait (Air load 1.14-1.15 < 3/4 at submit; job quiet-waits +
  60s cool-down pre-timing) + serial slot owned (Air ps idle pre-submit, no
  overlap: job24b queued strictly after job24a) + pipe-floor (in-process
  ploop/bench only for timing; spawn untimed; local presmoke disclosed, never
  quoted; sizes via cmp).
- Sizes/pins unchanged (all presmoke outputs byte-ident base-vs-new).

## 6. Closes banked (jointly with memo arms when answers land)

1. Fixed-gap attribution: per-probe COST (~30-35ns calls + scaffolding), not
   probe count; +1 doubles query cost (1.00 + 1.00 ext/take).
2. Store double-cover quantified: 6.36/pos = flood-everywhere + span-interiors
   + direct (oracle 1x); flood 47% span 41% direct 12%.
3. Duel short-circuit volume: text 0.3% / dense-20 100% / dense-60 0%.
4. Drains 2/take ~99% empty (V6a deletes); calls ~6-7/take via globals (V6b).
5. always_inline pessimize (+2-5%): -O2 inline judgment trusted henceforth.
6. V6b GREEN-NEUTRAL: unit-cost diet (calls/loads) unmeasurable; the fixed gap
   needs VOLUME diet (Q3 sweep → PEEK-trim; 96% dead) or +1-probe discipline
   change, not cheaper units. NEXT: diet round on lanes/p24-fixed + memo sweep.
