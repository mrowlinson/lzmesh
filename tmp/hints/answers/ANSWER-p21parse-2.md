# ANSWER-p21parse-2 (lazy duels + YF + take-paths: LOAD-BEARING, E3-consistent)

Q: duel outcomes/margins/YF-rates/rep-share on text-256k e09, counts-only.
VERDICT: lazy is LOAD-BEARING for bytes (16.8% of peeks flip the take;
skip-lazy diverges +261B, their Vnolazy) — E3 oracle-proven CONFIRMED
(r0/m4 take SHORTER reps, negative-u3-margin wins). Speed-fix must keep
decisions; margin blowouts (95%+) suggest pre-filter headroom (fix-lane
design, not memo claim). YF-gate is pure pass-through here (0 declines).

BEDS: tmp/p21memo/{mkq2.py,q2bed.py,q2-text.sum/duel.tsv/takes.tsv} on
lanes/p21-memo. Gates: q2probe==port_cli enc+dec 4/4 IDENT.
XCHECKS vs their census: lazy1==31948 ✓, n2eval==26589 ✓, takes 32083
✓, heq-pass 63798/64586=98.78% ✓ (their 98.8% EXACT), D-CENSUS rep 244
✓. s3h gap CLOSED: their 3122 = my heq3-PASS (mine 2907 = h3-WIN);
215 = pass-but-lost (extend<3/loss-fail), NOT YF-decline.

## 1. Duel outcomes (lazy1=31948; recon: cur 26575 + r0 96 + h 5263 + n2 14 EXACT)

cur-win 26575 (83.2%), r0-win 96 (0.30%), h-win 5263 (16.5%), n2-win 14
(0.04%). Presence: r0have 435/31948 (1.36%), hhave 31634/31948
(99.0%!), n2have 336/26589 (1.26%). n2eval = lazy1-r0win-hwin EXACT.
Causes: r0 = force 9 / m4 87 / score 0; h = sb-duel 5263 / score 0 —
u3-score duel NEVER fires on text (specialist predicates own both).
Challenger-win take-len delta (winlen-cur): r0 mean -1.79 (neg/0/pos
87/7/2 — SHORTER wins); h mean +3.18 (46/244/4973 — longer wins);
n2 mean -1.57 (12/2/0).

## 2. Score margins (u3-yardstick; litrun cancels; xl=+1/+1/+2)

h-win: mgn p50 +6, |m| p50 6, within10% 282/5263 (5.4%), sc0 277.
r0-win: p50 -11, |m| p50 11, within10% 3.1% (negative-margin wins:
force/m4 override u3). n2-win: p50 -13, within10% 0%.
h-lost (26263): mgn p50 -8, frac-positive 0.07% (18 rows: SB-duel
disagrees with u3 there, expected). r0-lost (295): p50 -26,
frac-positive 0.0000. VERDICT: blowouts dominate both directions
(~95% outside 10%) — duels confirm the obvious; flips are real but
decisive, never coin-flips.

## 3. YF-gate rates (h3 source-gate; svisg ON, gate LIVE)

reach 2907 (=h3-winners), in-range 2906/2907 (one q==0 pos0-direct).
i5v1 749/2906 (25.8%), ycon1 2841/2906 (97.8%), ywin1 760/2906
(26.2%), DECLINE 0/2907. ycon covers nearly all; the 65 ycon-misses
all carry i5v/ywin cover (triple-miss never happens). Cost ≈ 2907 ×
3 bitmap loads — NOT a cost site. Do NOT remove (bytes load-bearing
elsewhere per LANE comments); just exonerated for THIS cell.

## 4. Rep-path share + lens (takes, in-order)

take_rep 244/32083 (0.76%), take_new 31839. rep-len: mean 4.79,
p50/p90/max/min = 5/7/9/2. new-len: mean 8.01, p50/p90/max = 8/11/23.
Their rep_ext 905 (1.4% of extends) is a different unit (extend
CALLS, rep- vs slot-path) — same story (rep tiny), not comparable to
takes; 905+63898=64803 vs my 64703 leaves 100 counts (0.15%) — flagged,
non-blocking (likely def/base skew; takes on my side reconcile EXACT).

## S1 read (eval overhead per lazy1 entry)

Lazy ≈ doubles slot queries (h-eval 31948 vs cur-slot ~32479) and
adds 58537 rep-peek entries (31948+26589). Per-entry: 1 rep-eval +
1 slot-eval + 0.83 n2-evals. Slot precision 99% — cascade cost is
table LOADS (22.9% of legs die at q-invalid/EMPTY), not compares.

## NEEDS (held, Air slot): M1/M2/M3 + KNEE per HINT-P21-PARSESELF.
