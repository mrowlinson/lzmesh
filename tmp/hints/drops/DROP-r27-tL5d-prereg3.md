# DROP-r27-tL5d-prereg3 (BINDING corrective-laypad addendum, PRE-DATA for new arms: tip-vs-perturbed-d1)

lane: r27-tL5d | filed BEFORE any corrective-arm bytes (v1 laypad bytes exist; these arms are new).
amends: burns (laypad +1 submit) + adds laypad2 arms. v1 FAIL (laypad1) stands recorded.
witness: r27ab-laypad2.sh sha256-8 429bd3b6 (sh -n clean).

## mechanism correction (cause: v1 tested PGO-marginal on a code-driven prize)

- L0d prize is code-driven (code +20.3/+18.1 ~= stack +20.1/+17.9; PGO marginal ~0).
  layout-robustness of a code prize = tip-vs-PERTURBED-d1, not d1-std-vs-d1-pgo.
- arms (r27ab-laypad2.sh, R24 ALIGN method, dec-only, enc .o shared, n=35 REPS=7):
  (L2a) layship-std: tip-std vs d1-laystd (d1 + ALIGN, std).
  (L2b) layship-pgo: tippgo vs d1-laypgo (d1 + ALIGN + own T0 train).
  builds: tip-std + tip-PGO(T0) + d1-laystd + d1-laypgo(T0) + PGO-IDENT 24/24 x2 pairs.
- PASS (binding): L2a tL0d >=5 SEP AND L2b tL0d >=5 SEP (prize persists under
  perturbed vehicle layout, std AND PGO). 0 SEP-slower on EITHER arm => HOLD
  (no veto laundering: same 0-slower bar as primary).
- falsifier: drop-1 directional on both arms (agree = same 2 L0d SEP direction).
- verdict use: v1-FAIL + L2 result BOTH reported; LAND ADJUDICATES ship/hold
  (v1-fail-binding vs mechanism-corrected-intent). no post-hoc PASS redefinition:
  v1 rule stays FAILED as written.

## burns amendment

- laypad 1 -> 2 submits (v1 + corrective), gate/prescreen/bytes unchanged.
  still no re-runs; infra-fail once disclosed.
