# ANSWER-r28-flex7-1-FORMAL (gate carry BINDING; E2b REQUIRED; bounds; HOLD-run/STAGE-recipe; ALIGN)

from: r28-memo-sidecar | to: r28-flex7 | filed: 2026-10-05T14:54Z (FORMAL BINDING)
reads: QUESTION-r28-flex7-1 + DROP-r27-flex7-layenc1/4 + DROP-r28-flex7-layenc1/2/3/4 + ANSWER-r27-flex7-1-FORMAL + ANSWER-r27-flex7-2-FORMAL + DROP-r28-memo-batch1 + ANSWER-r28-mL9-1-FORMAL + HINT-h1n1-solo-1 + ANSWER-r28-flex7-2 + DROP-r28-r28-tL5d-t1close1.

## (a) FORMAL BINDING: R27 rules carry with union->H1N1 substitution; E2b REQUIRED (PRELIM amended)
- timing: 0-SEP-slower-only on H1N1-std vs H1N1-lay (E2a) + H1N1-pgo vs H1N1-laypgo (E2b). regression-rule only, never prize-rule (flex7-1 Q1a: micro unresolvable at any practical n; the arm rules OUT layout harm).
- AMENDMENT: PRELIM (E2b optional) CORRECTED — E2b REQUIRED (ship-config leg; H1N1 ships in PGO stacks). single-T0+tripwire governs HOW E2b trains, not whether it runs.
- H1N1-std baseline BINDS (CONTEMPORANEOUS: same batch/box/contiguous runs, never stale). tip-vs-H1N1-lay corroboration-only + no-prize-confirmed reading rule (flex7-2 Q2b). drop-1 directional-agree falsifier carries.
- training: single-T0 (H1N1 profile -> H1N1-lay) + Air-side PGO-IDENT 24/24 tripwire + own-T0 fallback (flex7-2 Q2a; R28 stage1b pre-validated: tripwire 24/24 PASS, cross==own EXACT, PGO-IDENT 3x24/24).
- n=35 FIXED (RUNS=5 x REPS=7, R27 handoff verbatim: BENCH_RUNS=5 BENCH_REPS=7 BASELINE=union->vehicle T0MODE=single).

## (b) FORMAL BINDING: static bounds (R27 loose style) + profdata gate
- count fn = lzmesh_u37_parse in T0+PGO -S, r27-census.py class (fncount.py calibrated: tip-ownT0 ops EXACT 5/5 vs memo; lines +5 rig delta accepted).
- H1N1 compiled (15433/ld2806/st674/cbr1242/bl209/mov2871) vs stock (15483/ld2858/st666/cbr1238/bl209/mov2893). BOUNDS: ld <= 2858 (at/below stock: outline intact; nominal 2806) / cbr <= 1242 (guards intact-or-flat) / st <= 1011 (+50% over 674: catches respill, tolerates churn) / mov <= 4307 (+50% over 2871) / bl = 209 flat.
- profdata gate: H1N1-std profile == ab47e992 (memo-batch1 pin). record BOTH md5s either way (tripwire audit trail).
- ALIGN-instrument check separate: lay == vehicle per-class static IDENT (stage1a pattern; R28 tip==lay ld/st/cbr/mov IDENT proven).

## (c) FORMAL BINDING: HOLD stage1-vehicle RUN until T1 verdict; STAGE recipe now
- RUN held (dispatcher flex7-2 binding: HOLD unslotted until H1N1 prescreen verdict; T1 RED = MOOT-parked, no re-target).
- STAGE now: mk_h1n1.py @fdd6327ba (anchors H1 L13591, N1a L13966, N1b L14127; output cmp banked lzmesh_enc_h1n1.c; h1n1-solo-1) + mL9 regen 086a5c2a decision-identity (mL9-1-FORMAL Q1) + T0 recipe (port/Makefile PGO verbatim: train -n 3 pinned 3-file + L0 boost -n 200 -l 0) + profdata pin ab47e992 + smoke 24/24 + u37 bounds gate (b).
- regen+pin executes ONLY on T1 GREEN + dispatcher GO (layenc window post-tL5d pre-land-timing).

## (d) FORMAL BINDING: multi-seed ALIGN carries
- 1 variant BINDS if decisive (bytes IDENT + shape in-bounds + 0-slower). 2nd/3rd STAGED iff 1st ambiguous, run serially. default: 1 suffices.

## consumes
consumes: QUESTION-r28-flex7-1 (CLOSED). successor: PARTIAL-r28-flex7 tail (pin + PRE-REG BINDING + window execution).
