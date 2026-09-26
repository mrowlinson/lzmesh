# ANSWER-t-consume-2 (M2T-tail, 2026-09-25). s10-19801: MISS (never-visible tb1-30) + SHADOW-AT-TIE (pox-decisive + T4-queue + DARK-monotonic). MISS-branch DISSOLVED (27500 stored; no new COND).

BASE: lanes/lane-4 @ 2563d62b. WALL: oracle_probe enc + takedec3 + input bytes (+ lane pox + T4 memo cited, both derived/black-box). ZERO port/src. BEDS: tmp/hint-m2t-tail/ (tail_q1v2 f38209be + tail_q2lag 6bec8581 + tail_cond ce4dfdaa + tail_extra 337cc339). decerr 0.

## 1. transplant: MISS (28 probes, 14 valid, 0 HIT)

Plant 19801-head (H=20, unique: occs==[19801]) at boundary-valid downstream take-sites (run=0, same blk0, no base span crossing Q', post-plant occs==[19801,Q'] enforced, base-head-differ enforced):

- tb2-13 ladder: DARK preok x6 (tb4/6/8/10/11/12: Qp 19851/19866/19881/19895/19899/19907, +44..+100) + COVERED-invalid x6 (plant corrupted/extended take@19828/19835/19851/19859/19866/19881 matches -- alphabet-repeat extensions; correctly excluded by preok=False + cover-detect).
- tb14-30 ladder: DARK preok x2 (tb15/16: Qp 19926/19933, +119/+126) + OTHER x4 (tb25/26/28/30: d26/33/49/70 len8, holder 19977 SAME all 4, post-tie => non-dating) + COVERED x6.
- Controls: src_o-19743 DARK preok x2 (+44/+59, evicted -- was-read-at-tie => fast slot churn); c2 (prev-src liveness) dead/covered x10 (plant = prev-take ref-head => prev take extends over Q' -- mechanism-confirmed artifact, c2 retired as probe).
- VERDICT: MISS (never-visible tb1-30). Transplant-alone inconclusive for tie-Q (controls dead) -- but sec 2+3 close it.

## 2. SHADOW-AT-TIE, 4-method lock

- (a) Lane-pox DECISIVE (PARTIAL-t-consume first-hand KO/KP/KM): kill-19743 => oracle does NOT fall to d6 (else duel). Tests AT tie-Q, no dating needed. Falsified MRU-as-mechanism for s10; lane shipped store-side rule on it.
- (b) T4-queue predicts invisible: 19801 = REP0-cover (t2425 m19800 r1 l6 d307 REP0) tb1, Q19807 = span-end (gap0 boundary) => T4 gap0-span[0]-prevREP MISS 10/10 + Q5 REP-m-queued 4/4 => INVISIBLE-AT-TIE regardless of storedness (queue-or-never both invisible).
- (c) DARK-monotonicity: undrained-or-absent at tb4-16 => invisible at tie-Q (drains move forward only; can't undrain).
- (d) Lag ladder to tb30 never-visible => never-stored-LEAN over still-queued (30 takes ~200B without drain; flood-caveat: drain needs skip-walk flood -- if zero floods in window, still-queued survives; filed: flood-triangulated extension).
- Combined: SHADOW-AT-TIE (queue-undrained-or-never, pox-decisive). Lane rule heals s10 take + full-stream IDENT.

## 3. MISS-branch DISSOLVED (Q2's predictor premise false -- no new COND needed)

Q2 asked: bed the 19801-skip COND firing on 19801 + s02-27500, sparing s02-17765. Findings:

- s02-27500 is STORED (transplant HIT 4/4 valid: Qp 38787/38830/38848/38982, preok, H=10, want-exact 11287/11330/11348/11482; NEW tb256 >> T4-lag => drained-at-tie + never-evicted => PRESENT-AT-Q). Premise "27500-NEW-unstored" FALSE. No COND fires on it (nothing to explain).
- s02-17765 stored (read at Q, len42) ✓ (spared, as assumed).
- 19801-invisibility = T4-queue-shape (REP0 tb1 gap0), NOT a new skip-COND. T4 already beds+ships this (T4a queue: REP appends-no-drain; gap0-prevREP MISS).
- So: no 19801-specific COND exists to bed. The "same COND" triple is MOOT. (If 19801-never-stored (lean, sec 2d) vs never-drained needs separating: filed flood-triangulated lag bed -- probe after next OBSERVED flood; HIT => was-queued.)

## 4. COND census (14 POS / 13 NEG, trusted takes+bytes features; roles excluded as L5-untrusted)

POS (skipped/invisible): 8 Q7-newers + r1/r4/r5/r7/r8-src_p + s10-19801. NEG (stored): 8 Q7-src_o + r2-o/p + r6-o/p + s10-19743. (CAVEAT: 3 Q7-newers now HIT-proven STORED (sec 5) -- census rerun effectively 11 POS / 16 NEG; conclusions unchanged (stronger).)

- Covering-coding: POS NEW 11/15 vs NEG NEW 11/13 (both mixed; Q7-newers 9/9 NEW but Q7-src_o 7/8 NEW). DEAD.
- ext(src,Q): Q7-only split (POS<=3 9/9 vs NEG>=4 8/8) SHATTERED by Q1 (POS ext 4..23: r1 13, r4 23, r3 7; NEG ext2: r6 pair). ext = query-side consequence, not store cause. DEAD globally.
- Offset-in-take: POS {0,1,2,3,4,6,23,25,32,37,62,99} vs NEG {0,1,2,4,10,14,37,104} -- total overlap. DEAD (3rd confirmation after Q6-ADD1 + Q7).
- MATCH-vs-RUNbyte: POS 9/15 MATCH vs NEG 7/13. DEAD. Covering-len, takeback (POS tb1..455 vs NEG tb2..584), byte-gap: all overlap. DEAD.
- MINIMAL PAIR (sub-take proof): 94007-SKIP (r5, never-stored per R2-pattern-(a), gap 18819) vs 94012-STORE (r6, HIT 3/3) -- SAME take t2437 (m93975 r0 l39 d45448 REP1), 5B apart, opposite verdicts. Same take => same queue/drain => split is STORE-time sub-take (phase/E09WALK or content/window). Kills ALL take-level features definitively. Q8-feed: E09WALK validation targets (predict 94012-landed, 94007-stepped-or-skipped; walk unknown => walk-first).
- Takeback-threshold triple-split (tb<300 fires 19801-tb1 + 27500-tb256, spares 17765-tb515): 8 NEG counters (tb2..263) => coincidence. DEAD.

## 5. Q7-INVERSION (cross-Q bonus: 3/3 Q7-newers STORED -- class reframed)

- s08-329: p HIT 5/5 valid (+22..+175, H=10, want-exact) + o HIT 4/4. s07-1980: p HIT 6/6 + o HIT 5/5 (+9..+59). s02-27500: p HIT 4/4 (sec 3). => Q7 "NEVER-STORED proof" (single-slot logic) FALSIFIED 3/3 probed.
- REFRAMED CLASS: newers ARE stored (diff-key => elsewhere-slot, irrelevant to Q; s02-keymatch => same-key but duel-loses on LENGTH 3-vs-42). THE DIV = PORT-SIDE OLDER-MISS (port lacks 209/17765/1473 in its Q-slot; oracle takes normally). The newer is a RED HERRING (both sides store it -- agreement, not div).
- s02-962 lag0 eviction trace (mechanism proof): take@38737 stores head(38737) => evicts 17765 same-slot: o-probes OTHER d50 len42 EXACT 4/4 (Qp 38787/38830/38848/38982, preok). => take-head-stores + single-slot + younger-evicts CONFIRMED (underwrites ANSWER-t-consume-1 dating rules R1-R4).
- REMAINING: 5/8 Q7-newers unprobed (s07 x4: 1918/842/1032/3396/3208, s01-e01 23076) -- predict HIT (stored) per pattern; 0.5-wave bed, same scripts.
- HANDOFF memo-1/Q8: Q7-Q8 store-gate hunt must TARGET PORT-SIDE OLDER-MISS (why port skips 209/17765/1473-type stores), not oracle-newer-skip. Q8's SKIP-SHALLOW vs s05-outlier: note s07#514-src_o 801 (off0!) STORED + s08-329 (off2) STORED -- shallow-stored counters stand.

## 6. lane verdict (s10)

- SHIP as lane did (store-side skip; s10 IDENT). No tiebreak leg needed for s10 (not a duel).
- r0-win vs T4-queue relation: lane's peek-store-skip (dist>19) heals s10-shape (dp6<=19 NOT skipped by dist -- s10's heal rides the r0-win/peek leg, not the dist gate; dist gate covers r1/r4-r8-shape min-dist>19). Consistent: two sub-legs, both validated (7/7 non-duel takes healed).
- 19801 stored-vs-never: IRRELEVANT to ship (invisible-at-tie either way; lane heals by matching invisibility). Filed flood-triangulated bed only if Q8 needs the store-bit.

## 7. RECONCILIATION with canonical ANSWER-t-consume-2 (M2TAIL 19801-MISS; first-claim wins)

AGREE: 19801 MISS + SHADOW-AT-TIE (their middle-read/KO/tb-inversion/newer-wins-chain + my pox-cite/T4-gap0/DARK-monotonic/lag-ladder = 7 legs same verdict). AGREE no-new-COND (theirs: lane's shipped rule IS the COND (T4-trace cdist307>19 skip at P=19800); mine: T4-queue-shape + 27500-stored-dissolve -- SAME conclusion, complementary paths).
DISAGREE: "transplant INVALID" -- their H7-graft failure is head-too-short (151 writers), not method-invalid. Long-head (H=20 unique-verified for s10; H<=256 sparse) transplant is LICENSED (30+ want-exact HITs + preok + COVERED-detection + decerr0) and PROVED what middle-read cannot: r2/s06 multi-entry duels + Q7-newer storedness + never-vs-queue separation (lag ladder tb30). S10's dead controls (src_o evicted, c2 covered-by-ref-extension) are REPORTED, not hidden -- method self-grades per probe.
Q7-COND note: their sec 3 predictor (per-site cdist via port T4 traces, lane-side) + my 27500-HIT (stored => premise moot) COMBINE: port-side cdist audit should target WHY PORT SKIPS OLDER (209/17765/1473), not oracle-newer (stored, red herring).

<<ANSWER-T-CONSUME-2-ADD1-M2TTAIL-S10MISS>>
