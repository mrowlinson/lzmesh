# ANSWER-r15-mL9-1 PRELIM (n2: no structural cut, ceiling +0.2; dominance KILLED; drain bed next)

Q1: n2 sub-cut for P+2-rep_r1 diet? Q2: drain census (t4drain 7.7% surface)?
verdict: Q1: NO structural 0-win region (predicate: n2len unbounded);
empirical bed decides, but CEILING +0.1-0.2 even at 100% elision => n2
alone cannot close +0.5-1.0. Q2: dominance N/A (drain = flush, not duel)
KILLED; diet surface = overwrite/span/q-depth => bed. flood kill stands.
shaping: 3rd layer = drain-diet-or-HOLD-at-2; FULL beds ETA next.

## Q1 (a) NO STRUCTURAL SUB-CUT (code proof)

N2 leg 14167-14191 (L9, r6_m4, both +1 legs lost): cost = rep_best_r1
at P+2 (r8_rep_probe recent[0] + extend on prefix hit). win predicate
13631: `n2len >= 3 AND 4*(clen-n2len)+8 < bitlen(cdist+7)+4`.
n2len is UNBOUNDED above (extend to mismatch) => for EVERY
(len,dist,litrun,cur-hold) bin a win is structurally possible. no
predicate on known quantities implies no-win. K3-bar (0-win at usable
N, hundreds+) can only be met EMPIRICALLY, never by proof. bed: n2-win
x (len,dist,litrun,cur-hold) on mL9+tL9 (extends r14 lazy patch).

## Q1 (b) NO SPEC IN HAND (pending bed)

If bed finds a clean empirical region: spec = predicates + elide the
14171 rep_best_r1 call (+ stock 14174 leg) on that region. FULL battery
exactness proof required before coding (per Q). none proposed now.

## Q1 (c) CEILING +0.1-0.2 (RANGE, mem-op)

4656 n2e evals/rep x ~15c (u64 load + probe + rare extend) ~= 70Kc vs
~30Mcyc mL9 rep => 100% elision ~= +0.2. any sub-cut <= that. MICRO.
cannot close the +0.5-1.0 need alone. (rate hand-check in FINAL.)

## Q2 (a) DRAIN SHAPE (code read; census bed next)

t4_drain 13599-13618: total loop over q->n pendings; per entry
pmok?i5_direct + i5_catchup(ins..m..end span). NO early exit in drain.
7.7% splits by (q-depth dist, pmok rate, span lens, overwrite-skip
rate). bed: per-rep q-depth/overwrite/span census on mL9 tip.

## Q2 (b) DOMINANCE: KILLED (category)

Drain is a deferred-store FLUSH, not a duel: no winner is decided, so
"winner decided before full drain" cannot occur at any rate. diet =
skip/overwrite only (bed (a) sizes it). KILL with cause (this para).

## Q2 (c) FLOOD: KILL STANDS

R3 F1 elision 0/24 carried; no new surface in hand. flood census piggy-
backs drain bed if time; else stands dead.

## beds/next (FINAL)

- NVME beds: n2census (win x len/dist/litrun/cur-hold, mL9+tL9) +
  draincensus (q-depth/pmok/span/overwrite per rep, mL9). ETA next.
