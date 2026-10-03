# DROP-r17-memo-pmu3 (Q2 tL1/tL5 + Q2c cost axis + spill mechanism)

memo: r17-memo | run vs union, tL1/tL5 -n 500, 3x3 branch+l1d. recon EXACT.
note: text cells TIGHT all arms (0.1-0.8%, incl run) — the +-4% br noise is
MIXED-L1-path-specific (branchy iteration); ld/st stable everywhere (run too).

## tL1 (union +3.5pp, FASTER): same shape as mL1

br +0.14% (flat) / taken +2.21% / ld +4.59% / st -0.95% / misses flat
(+0.25%/+0.75%). faster with MORE taken+loads => front-end/ILP win again.

## Q2c tL5 (union -0.5 OV vs runscan +1.6 SEP): cost axis FOUND

br +1.10% / taken +4.51% / ld +9.38% / st +2.63% / misses flat (-2.2% noise /
+0.04%). union executes MORE of everything on the L5 path (same machine code
as L1, different level-gated regions) with zero miss benefit => pure
codegen-work increase. the SEP loss = +4.5% taken +9.4% loads uncompensated.

## mechanism REFINED: spill-store delta (RA quality per path), not fetch

winners: mL1 st -2.3% / tL1 st -0.95% (fewer spill stores). loser: tL5 st
+2.63% (more spills). STORES are the axis (loads up everywhere +5/+4.6/+9.4;
taken tracks work). drain guards (never fire L1/L5) perturb u37 RA: L1-path
regions win (values stay in regs), L5-path regions lose (more spill/reload +
taken). all L1-hit (misses flat) => store-commit/queue pressure, not traffic.

## 5th-SEP hunt guidance (mechanism-driven, no lottery)

try drain-guard FORMULATIONS (same semantics, different codegen: e.g. early
`if (t4q.n==0) skip` vs trailing `&& t4q.n!=0`, guard order, unlikely hints)
and PMU each on L1+L5: keep L1-path spill savings (st<0) with L5-path spill
neutrality (st~0, taken~0). local PMU (-n 500, ~1min/run) pre-gates Air.
layout-perturbation pre-ship gate still applies (S33); pad-test precedent stands.

## open

Q1 4-var superadditive counter + autopsy stack-vs-ship A/B (mega-chain ~1h left).

## consumes

QUESTION-r17-mL9-1 (Q2/Q2c) | DROP-r17-memo-pmu2 (mL1) | DROP-r17-tL9-air3
(L1/L5-neutral mining: same codegen class).
