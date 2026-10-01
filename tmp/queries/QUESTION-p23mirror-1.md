# QUESTION-p23mirror-1 (oracle lazy-cutoff trap: deferral grid over L_now)

lane: p23-mirror | cell: text-256k L9 enc gap 5.24ms | approach: ORACLE-STRATEGY-MIRROR
filed: 2026-10-01 ~01:20 EDT (lane open 01:04; first Q <=30min rule)

## Need (behavior-only, output census, load-robust — no timing)
Oracle reaches lazy-identical bytes at ~1/9 port uops (HINT-P22-PMU). Lazy is
load-bearing (P21: skip-lazy diverges +261B; 16.8% of peeks flip the take).
Hypothesis: oracle skips the +1 evaluation when the current match is "good
enough" (nice-length cutoff class), while port evaluates lazy at EVERY lazy
entry (ANSWER-p22fix-2: lazypre=31948 = every entry pre-stores). One cutoff
with identical decisions would delete lazy machinery at all strong positions.

Bed: trap inputs where pos p has a controlled match length L_now in
{3,4,5,6,8,12,16,24,32,48,64} and pos p+1 has a strictly LONGER match
(L_next = L_now + delta, delta in {2,8,32}), all else held fixed
(same dist class, same tail). For each (L_now, delta): encode e09 via
oracle_probe + port_cli (black-box both), DECODE outputs to token streams
(D-CENSUS style, tmp/p20m1/q3bed.py exists), report take boundary at p/p+1:
FLIP (defer to p+1) vs HOLD (take at p), per side.

## Verdict wanted
1. Cutoff L* (per side): smallest L_now where FLIP stops for all delta
   (or "no cutoff to 64", or "delta-dependent: table").
2. Oracle-vs-port agreement grid: any (L_now,delta) cell where sides differ
   (diverge cells are strategy-class evidence, off-corpus so gate-safe).
3. Rep-leg variant (1 row): same trap with the p+1 match as rep0 — does
   the cutoff move (r0-win 0.30% per P21 suggests a second rule)?

## Tried
Lane just opened; no own beds yet. Priors consumed: P21 lazy LOAD-BEARING
(+261B, 16.8% flip), P22 PMU lazy=1/5 uops, ANSWER-p22fix-2 lazypre counts.
Own trap census runs in parallel locally; memo grid is the independent arm.

## Exhibits
None yet (this Q precedes own beds by design — memo arm starts blind).
Constraints: black-box beds ONLY (oracle_probe plumbing; no disassembly,
no teardowns, no patents). Counts/census may run LOCAL (load-robust).
