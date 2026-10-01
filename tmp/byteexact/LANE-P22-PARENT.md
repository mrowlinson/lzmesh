# LANE-P22-PARENT (parent landing report, Thu Oct 01 2026)

## Wave verdict: criterion-MISSED-but-PROGRESS-on-closes — 0 SHIPS

P22 ships nothing: evidence-only wave, port/ untouched (merge tip
port/ == base EXACT, 0 files). Criterion MISSED: bar = faster-
equivalent win at margin-prefilter or store-diet site behind byte-
gates; all three candidates KILLED with Air proof (C1 unsound,
C1b SEPARATED slower, C2 median-negative). PROGRESS on closes: 5
banked (n2-gate unsound, parse loop register-tight, store path
latency-bound, h1-mirror exclusive, skip-gates dead on text).
lane-4: b954702c -> (FF to this commit) incl. this report; filing
7e1a6d3d; merges 9a6e5e0b (fix+memo+pmu, 0 conflicts). Q/A 2/2 filed
(QUESTION-1/2 force-added disk-identical, ANSWER-1/2 + HINT-P22-PMU
cmp-verified IDENTICAL live copies).

## Kills (first-hand Air beds, bytes IDENT)

1. C1 margin pre-filter KILLED unsound: mixed-128k n2win at
   sb-margin m=-48 (cl=18) forces any sound T to skip ~0 probes
   (T=16: 0.5% text, 0.3% mixed WITH a missed win); gate overhead
   (2x sb_of + branch x n2eval 26589) > ~0 savings = NET-NEGATIVE
   by construction. Memo ANSWER-1 corroborates EXACT (14 m-values
   identical; sound gate = 4.0%/3.8% of cheapest leg, m-arm fragile
   1 step, NOT recommended).
2. C1b n2-precheck KILLED -4.7% SEPARATED SLOWER (base 35.08
   [34.87-35.18] vs 33.44 [33.14-33.53] MiB/s, bands disjoint,
   n=70/side interleaved): +4 live vars spill in register-tight
   parse loop (all lazy entries pay). Kills "cheap precheck" class
   at this site.
3. C2 fused-load store diet KILLED: target -1.2% OVERLAP (35.04 vs
   34.61), full-matrix L9 enc -1.9% text / -3.0% mixed, 0 faster
   cells in 26. Store path LATENCY-bound on table loads (8MB),
   not ALU-bound; load_n uops hide under misses.
- Controls: dec cells OVERLAP ~0 everywhere (enc regressions are
  code-caused, not drift). Byte gate GREEN on killed code: FULL
  91/91 NEW=0 (57,904 cells/side, P11 EXACT) + HOLDOUT 3/3 +
  FRESH 9/9 NEW=0, oracle-gate 24/24, units base rc=0 x2.

## Closes banked

1. sb-margin n2-gate unsound (m=-48 mixed win; ANSWER-1 EXACT match).
2. Parse loop register-tight (prechecks spill; C1b -4.7% separated).
3. Store path latency-bound (ALU diet dead; C2 negative in 26 cells).
4. h1-mirror exclusive-load-bearing (48807/48807, ANSWER-2; drop FALSIFIED).
5. Skip-gates all dead on text (kd/f3/ns/tc 0; span pure overwrite
   229509/229509; ANSWER-2) — diet must be text-invisible.

## PMU verdict: COMPUTE-VOLUME (HINT-P22-PMU, 30 runs, M1 Max xctrace)

- Port retires ~9x uops (440 vs 48/B), 10x loads, 16x branches,
  2658x calls (348K vs 131/rep). L1D miss RATE favors port (2.3%
  vs 5.2%); cache-rate theory DEAD. Backend-stall fraction same-
  shape (28% vs 26%). Gap = instruction volume of per-query
  slot/i5/lazy/call machinery, not cache pathology.
- Vnolazy validated at counters: -21.6% cycles = ~1/5 of ALL uops
  (matches P21 -20% timing). E5/S5 PMU-BLIND (no mult/crc events)
  — stands retired-DEAD via P21 census.
- Direction: wins must DELETE calls/branches/loads per query
  (84 branches + 1.33 calls per byte), not tune rates.

## Mailbox

- Q/A 2/2: Q1 CLOSED by ANSWER-1 (kill corroborated, no design
  change); Q2 CLOSED by ANSWER-2 (diet sized, h1-mirror falsifies
  drop). Both filed <=30min, consumed pre-finalize.
- Q-files filing gap CLOSED (7e1a6d3d, same shape as P21 2d30e6d4).
- HINT-P22-MARGIN-STORE: h-prefilter DEAD (hold-transfer boxes
  <=0.5%, big boxes overfit); store-decline 2nd build = EXACT
  recompute (prize = HALF store-path parse on decline inputs;
  want-probe VALUE derivation still OPEN).

## No-halt ruling

- P21 (ablation attribution: lazy 20%, e05-increment 56% load-
  bearing) vs P22 (margin-prefilter + store-diet builds + PMU
  volume proof) = DIFFERENT approaches at different sites, both
  banking closes. No consecutive NO-PROGRESS, no same-approach
  stall -> no halt.

## NEXT (P23)

P23 = oracle-strategy-mirror: port's per-query slot/i5/lazy/call
machinery (9x uops, 2658x calls) cannot be tuned to oracle — mirror
oracle's STRATEGY (fewer queries, cheaper legs) instead of dieting
port's legs. Candidates: fewer-stores designs (unread-store proofs,
per ANSWER-2) + call/branch deletion. If P23 mirror designs fail
their byte+timing gates -> dirty-side escalation (re-derive oracle
parse strategy from black-box behavior, new dirty track).
