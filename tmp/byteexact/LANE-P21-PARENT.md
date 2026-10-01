# LANE-P21-PARENT (parent landing report, Thu Oct 01 2026)

## Wave verdict: criterion-MISSED-but-PROGRESS-on-closes — 0 SHIPS

P21 ships nothing: evidence-only wave, port/ untouched (merge tip
port/ == base EXACT, 0 files). Criterion MISSED: bar = single site
>=50% of the 5.24ms text-256k L9 gap; best measured site = lazy
(Vnolazy -1037us = 20%) < 50%. PROGRESS on closes: 6 banked (S2/E5/
S5/E2-warm DEAD, retry ladder CLOSED, zeros-orc + s3h both closed).
lane-4: 6969fb9c -> (FF to this commit) incl. this report; filing
2d30e6d4. Q/A 2/2 filed
(QUESTION-1/2 force-added disk-identical, ANSWER-1/2 cmp-verified).

## Closes banked (first-hand Air beds, bytes IDENT unless noted)

1. S2 footprint DEAD: knee 9+2 all IDENT (.e09 = P20 blobs both
   sides); no knee, ratio flat 5.3-5.8x n>=32k.
2. E5/S5 hash op-class DEAD: E5 0.08%, S5 0.
3. E2-warm DEAD: 0.
4. Retry ladder CLOSED (ANSWER-1): rule = outer TRY/want x inner
   F1-fixpoint; text 1 build/1 attempt; ramp-94 1/2; ramp-95 2/4;
   per-attempt tab = 8421376 EVERY attempt (full re-zero); NO chains
   on L9 (single-slot cascade, W9 off, max depth 3 legs).
5. zeros-orc anomaly CLOSED as scratch-state (5-arm triangulation).
6. s3h gap CLOSED (ANSWER-2): 3122 = heq3-PASS (2907 h3-WIN + 215
   pass-but-lost); NOT YF-decline (DECLINE 0/2907).

## Attribution (Branch B text beds, NO SHIP)

- Vnolazy -1037us (20%), Vnorep -326 (6%); Vnoext/Vnoh1 SLOWER
  (net-negative optimizations, bytes DIVERGE, NON-GATE).
- e05-vs-e09 increment 2936us = 56% of 5.24ms gap = byte-load-bearing
  machinery -> no minimal fix at this site.
- Lazy is LOAD-BEARING for bytes (ANSWER-2): 16.8% of peeks flip the
  take (cur-win 83.2%/h-win 16.5%/r0-win 0.30%); skip-lazy diverges
  +261B; E3 oracle-proven CONFIRMED (negative-u3-margin wins).
- S1 read: 83.8k hash mults cannot hold 510c/query — look to
  loads/branches/call-overhead (2.79 rep + 1.98 slot entries/query,
  17.8 cmpB, ~2 ext calls/query), not mults or chains.
- PMU infeasible (xctrace/Xcode, root) -> software census (Air==local
  EXACT) + ablations; M3 counters still held.

## Open / owed

- ANSWER-2 UNCONSUMED by parse lane (Q2 open at land) -> P22 input.
- Fix headroom (memo design note, not claim): duel margins blowouts
  ~95% outside 10% -> margin pre-filter candidate; rep takes tiny
  (244/32083 = 0.76%).
- HALT question KILLED by P20=PROGRESS ruling (closes banked two
  waves running; no consecutive NO-PROGRESS).

## NEXT (P22)

P22 = margin-prefilter + store-diet: (1) margin pre-filter design
against ANSWER-2 duel/margin beds (keep decisions, skip blowouts);
(2) store-diet = A1 store-short-circuit TIMING cost (P20 close 1,
separable second whale) diet design. Both behind byte-gates.
