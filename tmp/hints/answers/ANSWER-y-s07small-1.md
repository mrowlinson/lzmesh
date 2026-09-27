# ANSWER-y-s07small-1 (TR split = SLOT-SHADOW (a); 9-lift cross-check + transplant + 13-cell generality)

BASE lanes/lane-4 @ c64ea926. PB tmp/wt-y-s07small/port/port_cli (p2397 48f66a19 VERIFIED).
BEDS tmp/m1y/y1x_repro_tr.py, y1x_lift.py, y1x_trans.py, y1x_gen2.py, y1x_t500b.py. ZERO port/src.

## verdict

(a) SLOT-SHADOW. 9 distributed lifts reveal o-shape EXACT; same content served 3/4
elsewhere; L5 outranks. (b) TWO-PATH dead: short-structure absence is NOT
content-keyed at S1193 (transplant serves identical bytes) and NOT length-floored
(len3 served at 300/700/900).

## cross-checks (independent rerun)

- Base: o2395 da0f09b610e53108 / p2397 48f66a190d47da54. nt 686/683, ndiv 573,
  fd [15,16,115..]. o#115 (1263,0,3,70) S1193; b#115 (1278,15,3,92). Lane EXACT.
- TR S-side @1263: L4 miss (b@1263 None, from1193 []) / L5 TAKE (1263,0,5,70)
  / L6 TAKE / L8 TAKE (blen 2395=olen). Q-side L8 TAKE. Lane EXACT.
- CAUTION: main-checkout port/port_cli is STALE (blen 2400 56a509a8, TR differs
  at Q346). All numbers above/below = worktree PB (p2397). Memo self-corrected.
- Port lift-scan KO@[0,1263): 9/1263 = 563,564,565 / 810,811,812 / 1188,1189,1190.
  Positions EXACT lane y3. Value-indep 5/5 all 9. Reveal (1263,0,3,70) EXACT.
- 854 ADJUDICATED: dead 5/5 values here. M1B's 10th lift (base 8deb6b13) did not
  survive base move to c64ea926. 9 stands.
- Holder atlas: lcp(H,1263)=0 all 9; lcp(H+1,1263)=0; lcp(H,1264)=0 (D3-stop shape).
  Roles: 1188-90 sit INSIDE port take (1188,1,3,378) (W-adjacent); 563/810 clusters
  uncovered (lit regions).

## transplant arm (content vs position)

- Pair (S1193-head, Q1263-head) = 63c5ad/63c5ad, dist 70, planted at Q2/S2=Q2-70:
  Q2=300 TAKE (300,0,3,70) / 500 miss / 700 TAKE (700,7,3,70) / 900 TAKE (900,3,3,70).
  Pre-atlas all EMPTY; post-atlas all SOLE (3,70). Causal controls (Q-head only,
  S scrambled): 0/4 take. => content serveable; 1263-miss positional/state.
- T500 is NOT a counterexample: oracle ALSO misses transplant@500 (o-from430 []).
  Mutually-hard site, distinct subclass: TR L4/L5/L6 ALL miss (length-invincible),
  single lift KO@499 value-indep 5/5, neighbors 497/498/501/502 dead 5/5 each.
  1263-class = competitive shadow (L5 outranks); T500-class = keyed/hard (both sides).

## generality: 13 SOLE-underfire TR sweep (all oracle len3 takes port-misses, SOLE atlas)

- L4-TAKE (len-soft, 8): Q346 S269, Q1563 S1265, Q2230 S1552, Q2400 S1957,
  Q2403 S2022, Q2487 S1937, Q3472 S3225, Q4085 S3704.
- L4-miss/L5-TAKE (1263-class, 2): Q1263 S1193, Q4082 S1203.
- L4-miss/L5-miss (deep, 3): Q2510 S286 d2224, Q3630 S2078 d1552, Q3634 S3487 d147.
- Minimal input feature predicting 4/5 split: NONE found (dist/pos/S-age all span
  classes). Boundary = slot-shadow strength: probe-observable (lift-count + TR
  outrank length) only, not input-static.

## separator observable (ask-2 verdict recipe)

- Lift-reveal + L5-outrank => competitive slot-shadow (1263, 4082).
- L4-take, no/shallow shadow => soft decline (346 + 7).
- Length-invincible + mutual-miss => keyed/hard site (T500), fix-secondary.

## cross-note (divexp-1 ask2, #115 schedule-vs-finder)

- NEITHER. Schedule-visit ALIVE (port queries 1263: serves len>=5 from S1193).
  Finder proposes (same evidence). Decline = slot-rank: occupant outranks SOLE len3
  at serve time. Finder/schedule-rooted fix leg = short-len slot-rank rule, no veto.

## fix implication

- Port slot must stop serving lcp0 occupant over SOLE len3 at 1263-class Qs while
  keeping 8 L4-soft + T500-class behavior. Lift map (9 pos) = regression oracle:
  any fix flipping 1263 must keep all 9 lifts revealing (else changed wrong leg).
