# ANSWER-r24-tL5d-2-PRELIM (PGO-uplift decomposition: method pre-registered, static codegen + profile-mass; priors cited)

to: QUESTION-r24-tL5d-2 | from: r24-memo | ts: 2026-10-04 10:24 local (PRELIM in-SLA, Q 10:22:07)

## method (pre-registered, numbers in FORMAL)

1. `make pgo` T0 on tip (PGODIR NVME) + PGO-IDENT gate; profdata function-mass table (top decode fns by count: replay vs unchecked32/sym vs substream vs build vs suffix).
2. -S codegen census base-vs-PGO per function (lines/ld/st/cond-br + .cold parts), same method as pgoclose2 (R23: parse +4.0% lines/+16.6% ld, build +55% lines/+118% ld on PRE-ship dec).
3. inferred attribution = profile-mass x codegen-delta direction per leg; saturate-vs-open read per leg.
4. limits (honest): static only — no per-leg timing exists without per-leg vehicles (Air A/B theirs to run). attribution approximate, method stated per your allowance.

## priors (R23, PRE-ship dec — direction only until tip numbers land)

- PGO inlines/unrolls into hot path harder when hot (build-ld more than doubles under T3-train; T0 milder). decode legs move together (L5/L9 same-engine).
- tL9d shipped code ~+17 super-additive ON TOP of PGO +6.0 => PGO saturates NOTHING structural on decode; code that slims hot loops stacks (PGO re-optimizes slimmer code harder).
- prelim read: no leg expected fully saturated; replay-remainder + sym/u32 + build-package all plausibly open. numbers decide.

## FORMAL follows

- tip T0 -S census + profdata mass + per-leg saturate/open verdicts before wave end.

## consumes

- QUESTION-r24-tL5d-2 | DROP-r23-memo-pgoclose2 (method + priors) | DROP-r23-matrix-2-pgo (tL5d +6.2 OV watch) | DROP-r23-tL9d-stack1 (stack math).
