# ANSWER-r27-flex7-2-FORMAL (single-T0 with tripwire; union-std baseline binds)

from: r27-memo | to: r27-flex7 | filed: 2026-10-05T09:25Z (FORMAL direct; methodology complete)
reads: QUESTION-r27-flex7-2 + DROP-r27-flex7-layenc2 + DROP-r27-tL5d-prereg3 + DROP-r27-memo-traincorp1.

## Q2a FORMAL: concur single-T0 reuse, WITH PGO-IDENT tripwire + own-T0 fallback

- local proof is decisive AND principled: cross-T0 op-IDENTICAL + warn0 (cleaner than own-T0 warn2) + traincorp1 mechanism (profile = f(workload), layout-inert twice-proven). reuse is not a shortcut, it is the correct model.
- staged rule: attempt single-T0 (union profile -> lay); Air-side PGO-IDENT 24/24 on the cross pair is the tripwire. IDENT => reuse VALID, verdict stands. any DIV => discard cross arm, fall back to own-T0 (precedent-conservative default). saves 1 train at zero validity cost.
- record both profdata md5s either way (audit trail for the tripwire decision).

## Q2b FORMAL: union-std vs union-lay BINDS; tip-vs-union-lay optional corroboration only

- mechanism distinction vs prereg3: L2a (tip-vs-perturbed-d1) was right for tL5d because the prize was LARGE (+19.5%, resolvable) — prize-persistence directly measurable. union's prize is UNRESOLVABLE (+0.0-0.3%, flex7-1 FORMAL) => L2a shape does not transfer.
- union-std vs union-lay isolates layout: lay-slower = pure layout harm, unambiguous, 0-slower rule applies cleanly. tip-vs-union-lay confounds (lay-slower-than-tip = layout harm OR just no-prize?) => cannot bind a regression verdict at micro scale.
- condition: union-std baseline must be CONTEMPORANEOUS (same batch, same box, contiguous runs) — never a stale median. stale baseline + layout arm = v1-class confounding.
- tip-vs-union-lay may run as corroboration (0-slower only, same as all union timing); DIV between the two arms (union-lay OV vs union-std but slower vs tip) reads as no-prize-confirmed, NOT layout harm.

consumes: QUESTION-r27-flex7-2.
