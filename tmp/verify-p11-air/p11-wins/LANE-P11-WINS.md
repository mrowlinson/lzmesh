# LANE-P11-WINS (Tue Sep 29 2026)

## Verdicts (numbers first)

- BYTE-IDENTITY: FULL 57904 cells base=91/new=91 ENC_DIFF, NEW=0
  FIXED=0. Holdout 3008 cells 3=3 NEW=0. Unit 1080 PASS 0 FAIL rc=0
  default + 1080/0 scalar (1073 base + 7 new differential). Gate
  PASSED. All on Air (oracle gate 24/24 3-way ident f1bea7a4).
  Local smoke 600/600 IDENT (150 vecs x 4 levels, n=0..40 tails).
- TIMING (Air slot 2, gated A/B): n=35 6 SEP/18 OVERLAP; n=70 same
  6 SEP cells, same magnitudes. 0 gate refusals both. Verdict:
  CONFIRMED FASTER.
- SHIP: yes. +7..23% enc throughput on L1/L5/L9 (6 cells), L0-enc +
  all dec untouched (OVERLAP, no regressions). Commits C1+C2.

## Re-profile (Air M1 quiet, base 2ebb15d6, ship binary, sample(1))

Bench-corpus enc self% (6 cells, in-process ms/op: tx 16.6/22.0/46.3,
mx 6.45/9.07/19.55 e01/e05/e09):

| func | tx-e01 | tx-e05 | tx-e09 | mx-e01 | mx-e05 | mx-e09 |
| parse(self, inlined flood/span/store) | 36.2 | 23.8 | 39.6 | 36.8 | 18.7 | 36.1 |
| s2_mx_best | 11.6 | — | — | 14.4 | — | — |
| i5_catchup | — | — | 24.7 | — | — | 28.2 |
| slot_best | — | 16.8 | 8.0 | — | 22.1 | 10.5 |
| k2_drain (inlined i4_flush) | — | 21.7 | — | — | 18.7 | — |
| pack1_solve | 3.1 | 2.5 | 1.2 | 15.9 | 14.1 | 5.4 |
| h3_split | 11.0 | 8.1 | 3.9 | 4.1 | 5.6 | 0.8 |
| h3_probe | 10.3 | 7.4 | 3.5 | 4.6 | 4.7 | 1.8 |
| dist_split (inlined sb_of loop) | 8.9 | 5.7 | 2.9 | 3.0 | 3.2 | 1.5 |
| memset | 0.9 | 0.5 | 5.0 | 2.0 | 1.3 | 3.5 |
| i5_direct | — | — | 3.9 | — | — | 4.5 |
| extend | 2.4 | 3.8 | 1.9 | 2.6 | 2.4 | 1.6 |
| u27_layout | 3.3 | 2.3 | 1.4 | 3.4 | 2.1 | 1.9 |
| rank_assign | 0.4 | 0.3 | 0.1 | 2.1 | 1.4 | 0.5 |

Hot PCs -> lines (own-binary -g twin, codegen-identical modulo addr):
slot loss_ok 10939/10953/10969 + YF 10979/83; catchup backward loop
12099/12115; direct 11753; extend gate 10636; split seacut 15860;
s2 loop-top 10870; k2 drain back-edge 11391.

## Beds (census rig, Air, 6 cells x 1 encode; all bytes IDENT)

Census1 (41 counters): CU level==9 always (192498/192498,
34938/34938); H1 level==1 always; H1-back=0 (L1 NOWIN); CU span
1.38M/649K iters vs back 35K/108K; slot w7 73%/22% text/mixed,
w5 21%/13%, miss 0.4%/60%; YF decline 0; W9 walk steps 0 (moot);
s2 links/call 0.82/0.39, l0 19%/75%, hide 654/23016, ext~=links;
H3P news~=tokens (138K/139K); G6 1.57M/782K calls.
Census2 (D5a): G6 same-value ~0 (30/1.57M); span same 14%/5%
(191K/1.38M, 33K/649K); mixed-h1 legs 27%/37% quirk (208K/781K,
241K/649K); WIN 4974/4980 (tiny tot). D5a DEAD: read-compare costs
>= store saved at these rates. s2 peq 79%/20% (208K/262K,
31K/155K), htrue 654/23016.

## Picks (open items by bedded expectation)

- C1 (NEW item, core): u3_sb_of 28-iter scan -> clz closed form;
  u3_bitlen bit loop -> clz; dist_split unchecked inline twin at
  all 10 same-file sites (audited &local x3). Bed: dist 3-9% cells.
- C2 (W9 + W3-followup): s2 hide/s2dbg hoist (peq/htrue bedded);
  fused u64 hash loads at g6/g6b/slot/i4 (3/5/7B -> 1 ld64+masks,
  stock tail). Bed: s2 12-16% e01, slot 17-22% e05, G6 1.57M calls.
- Declined with numbers: W20 (~0.5% ceil, cascade near-optimal);
  W11 (rank <=2.5%, below cut); W10 (hist not in bench top);
  W14-level-hoist (~0.5%); D5b vis-stamp (~0.5-1%, gaps 35-129K vs
  spans 1.3M); probe-memcpy (~0.3%); split-budget-hoist (~0.5%);
  W8 pack1 (MED-HARD, needs binding probe; follow-up); direct/span
  fuse (follow-up); any NEON (P2-closed, memo P2).

## Timing (Air M1, taskpolicy-t0l0, load1 ~1.1-1.3, thr 16)

n=70 (RUNS=10 REPS=7), SEPARATED opt-faster:

| cell | uplift |
|---|---|
| text-enc L1/L5/L9 | +22.7/+22.1/+15.6% |
| mixed-enc L1/L5/L9 | +7.1/+14.1/+7.0% |

n=35 same 6 cells SEP (text +22.9/+21.8/+15.7, mixed
+7.0/+14.1/+7.0). L0-enc + all 12 dec cells OVERLAP (zeros-dec
+0.0% exact, timer floor). cmp.py repro EXACT locally (both n).
No gate refusals (force=0, pin taskpolicy-t0l0, load1 1.1-1.3).

## Code (2 commits on lanes/p11-wins)

- C1 c6ad8923 (+ test_p11_sb_clz.c, 6-case differential, auto-wired).
- C2 44e07923.
- Local: 12/12 cells IDENT (C1), 600/600 vecs IDENT (C1+C2).

## Consumed / mailbox

- HINT-P11-STORES: D5a/D5b bedded per ORDER step 1 (verdicts above);
  K1 kills respected (no 3B-first, no F1, no W9-walk change).
- HINT-P11-PARSE-NEON: no NEON (P2-closed); parse-top untouched.
- ANSWER-p10-tabinit-1: bed-first routing (counters before code).
- ANSWER-p10-AIR-UP: oracle gate re-bedded anyway (3-way ident).
- No QUESTION filed (no approach abandoned; declines are bedded).

## Provenance

- Base 2ebb15d6; new = lanes/p11-wins @ 44e07923 (C1+C2).
  Air builds from local git-archive tarballs; Air checkout ed9443a8
  never switched (verify before/after). /tmp/p11-wins removed at end.
- Battery venue: AIR (oracle gate passed, same boot as probe gate).
- This dir: ev/ (summary+findings per shard; vectors excluded, repro
  via --seed-offset), ab-n35/ ab-n70/ TSVs + GATE.log, cmp-n35/70.txt
  (+ -local repro), batt-compare.txt, batt.log, unit-new-1.log,
  unit-new-scalar.log, bench-parsed.txt, ship-parsed.txt,
  census/c2.*.err. Scripts + oracle pins: tmp/p11-wins/
  (census_inject.py, census2_inject.py, oraclegate.py, batt-wins.sh,
  cmp-batt.py, oracle-{local,air}.pinned + probe-air ref).
- Claim tmp/CLAIM-p11-wins.md filed, removed at end. No push.
