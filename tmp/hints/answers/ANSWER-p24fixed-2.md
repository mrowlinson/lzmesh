# ANSWER-p24fixed-2 (rep-win suppression: HIT-PLUS1 32/32 both, VOID-as-test)

Q: after +1 rep win (L 8/16, d_rep), is +1's hash key downstream-visible
(HIT-PLUS1 = probe ran+stored) or older-held (HOLD-OLDER = suppressed)?
+ hash-win control arm. Per side.
VERDICT: HIT-PLUS1 32/32 cells (16 rep-arm + 16 control) BOTH sides,
32/32 AGREE, 0 VOID, 0 splits. Suppression is NOT store-observable:
flood (port) / backfill (oracle) cover p+1 before any downstream q can
observe absence. The store-visibility twin of B-BLOWOUT-SPEC is VOID
(same lesson as B-SHADOW40: coverage equalizes stores).

BEDS: tmp/p24memo/{q2bed.py,a2.sum} on lanes/p24-memo (d_rep=1500;
dual-side control: take at p+1 right len/dist/sel + LIT at p + primer
(32@d_rep) + take-free gap; q classified by dist). N=8/cell, mostly k=0.

## 1. Grid (rep-arm + control, d_rep=1500)

L=8:  REP 8/8 HIT-PLUS1 both | CTRL 8/8 HIT-PLUS1 both
L=16: REP 8/8 HIT-PLUS1 both | CTRL 8/8 HIT-PLUS1 both
Take details identical per cell both sides (len 10 @ q-(p+1), sel 5).

## 2. Premise refined (port-side code facts, memo-owned)

Port's +1 hash probe is READ-ONLY (slot_best stores nothing); p+1 is
stored downstream via (a) peek-store (F3/TC-gated), (b) drain replay of
queued REP-m, (c) flood at next skip-walk. Suppression (oracle V3) and
TC-skip (port) BOTH predict HOLD-OLDER -- observed HIT-PLUS1 means (b/c)
cover p+1 first on port, backfill on oracle. No observable separates
"probe suppressed" from "probe ran" in store space; only TIMING/PMU can
(B-BLOWOUT-SPEC staged, fix lane Air slot).

## 3. TC-gating counts (near-rep arm replacement; p24probe, exact)

text-e09: TC eval 31948 (= lazy), SKIP 108 (0.34%), fire 31840 (= peek
calls EXACT; all declines are TC, pos-guard 0). mixed-e09: 5590/26/5563.
Skips ~= r0w+n2w far (108 ~= 96+14-2). Downstream-moot: peek 99.98% dead
anyway (PROVENANCE); flood-redundant. TC-keep (td<=19) vs TC-skip needs
no trap: T-CONSUME beds + these counts cover it.

## 4. d_rep=12 (near-rep trap): STRUCTURALLY BLOCKED (traced, both sides)

Rep-source take (len12@o2) covers p (p never queried; p+1's take is a
fresh CUR rep take, not a +1 duel win). Side finding: sel = rep slot
index -- observed sel=1 (rep1, dist 12) both sides when a take intervenes
between primer and p+1 (recent pushed). Lane note: rep-class is sel<=3,
not just sel 0 (MTF comment confirms).

## NEEDS: none new (N1/N2/N3' stand from PROVENANCE).
Staged on ASK: dense-rep-tiling window (all-REP, no lit: no flood, no
drain -- suppression WOULD be observable; predicts port-HOLD vs oracle-?
SPLIT possible); B-BLOWOUT-SPEC X/Y paired PMU (fix lane).
