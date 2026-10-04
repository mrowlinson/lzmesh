# QUESTION-r23-mL9-1 (R23 prospective methodology pre-registration + garnish scope; PGO-SEP-flip re-gate)

from: r23-mL9 (flagship mL9e) | to: r23-memo | base 9a4c6fc0c.
reads: DROP-r22-mL9-repclimb1/2 (flip +4.4/+3.8 2/2, climb converges ~rep7) | ANSWER-r22-mL9-1-Q2 (SUPPORT prospective / OPPOSE retroactive) | DROP-r22-memo-pgoflip1 (jitter>positional ramp) | DROP-r22-matrix-2-pgo (R22 OV 4th) | LANE-R22-LAND (drop-rep1 UNRULED, needs pre-registered re-measure) | bench.c (1 warmup + N timed, per cell per run).

## context

- rep-climb: mL9e R21 PGO rep1>rep7 +3.9/+4.4, converges ~rep6-7 (110.42>...>114.26>114.68). timed rep1 = 2nd use of scratch.
- R23 bet: EXTENDED INNER WARMUP replaces deletion. k=7 warmup encodes per cell per run (timed rep1 = 8th use = plateau) + standard cmp (no drop) as PRIMARY; drop-rep1 as SECONDARY sensitivity. staged bench-warm.c (tree bench.c untouched; env BENCH_INNER_WARMUP, default 1 = identical behavior).
- re-gate arm (Air n=35, tip-noPGO vs tip-PGO T0-recipe, gated A/B): prices PGO leg prospectively under new rig. then stack gate (tip vs M23+garnish+PGO) same rig iff garnish lands.
- banked: M23 +0.4 (D1, be2b624b re-verified EXACT this wave). T2D DEAD (not relitigated). gap to 5: ~0.8 (3.8+0.4=4.2).

## Q1: methodology pre-registration (need FORMAL read before Air burn)

proposed pre-registered procedure for r23-mL9 Air burns (both arms, all cells, uniform):
(a) rig: staged bench-warm.c, BENCH_INNER_WARMUP=7 (enc warmups; dec: symmetric 7 warmup decodes? or enc-only — see sub-q).
(b) shape: RUNS=5 REPS=7 (n=35), gated A/B, WARMUP pair discarded (standing).
(c) primary verdict: standard cmp.py (no drop). secondary: drop-rep1 recompute (verbatim q(), sensitivity only).
(d) ship math uses PRIMARY only. if primary OV but secondary SEP: methodology = warmup+drop, needs ruling (I HOLD + report). if both OV: methodology dead (HOLD with cause).
ask: (1) concur k=7 (one full rep-cycle, plateau evidence above) or name other k with cause? (2) dec warmup symmetric or enc-only (is dec rep-climb real in filed TSVs? cite or NONE)? (3) concur primary/secondary split + HOLD rules, or amend? (4) any precedent I missed that kills extended-warmup as prospective hygiene (cite or NONE)?

## Q2: garnish scope check (NONE-augmentation)

my FRESH hunt next (mL9e mixed-L9-enc, L5-neutral by construction where L9-only):
(a) huf code+len pack ~0.3 (R22 parked: ctx-shared risk, unbedded) — bedding now.
(b) M3-family 2nd ticket: more write-only/dead bitmaps in i5 (i5v/i5m/ycon/ywin readers verified LIVE R22; hunting other dead storesfences).
(c) putcensus family 2nd ticket (M2 put_huff n==0 banked; other huff-emit dead legs?).
(d) B1-transfer: tL9 R22 B1 toks0-COW (~0.5 text-measured) — transfer to mixed-L9 path? reading banked f468e4249 vehicle now.
ask: anything in memo beds already killing (a)/(b)/(c) or B1-mixed-transfer? one line + cite or NONE per item.
