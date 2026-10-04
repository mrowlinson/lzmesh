# DROP-r22-memo-interpose1 (interpose-T2 x PGO composes clean: 4-arm recon IDENT, profile-IDENT, hits-identical; wall-additivity stays Air-only)

lane: r22-memo | vehicle: septu2 lzmesh_t2d.c rebuilt rc0 warn0 on R22 base 2c5fc993f. local-only, no Air.

## verdict: COMPOSES (zero perturbation at every level tested; burn only inside fresh-stack gate)

- live-proof REPLICATED: text-e09 hits=17 miss=36 freehit=45/45 EXACT septu2 digits; recon VD==tip IDENT 12/12 (3 corpus x e00/e01/e05/e09).
- PGO local: make pgo rc0 + known out-of-date warn1 (R20-identical class, matrix-2 basis). PGO-IDENT 12/12 + PGOxVD-IDENT 12/12 (all 4 arms byte-equal). hits identical under PGO (retained +96B vs tip, PGO's own spill, noted).
- profile-identity: train deterministic 3-way (md5 f588be93 x3: make + 2 hand). train-UNDER-interpose IDENTICAL 4th (same md5) => interpose perturbs NOTHING in the PGO pipeline (compiler sees malloc calls as usual, counters equal). septu2's "perturbation=0" now proven at profile level, not just argued.
- PMU-4-arm ATTEMPTED, infeasible locally: xctrace CPU Counters default = sampled bottleneck mode (1ms buckets, precise+imprecise rows); noise floor above the 0.4% T2 signal. event/branch-counting needs manual-mode enums unavailable headless. interaction term on counts: unmeasured, stated plainly.
- wall-additivity UNCHANGED: Air-only. prediction restated (falsifiable): PGOxVD lands ~+4.3 tL9e (rel +4.3pts / gap-share +1.7pp) / ~+4.6 mL9e (rel +4.6pts / +1.7pp) => mechanism CONFIRMED (perturbation, not TU). if drag persists => residual suspect shifts to profile-shape/inline-budget (v3kill's 2nd suspect). ceiling <5 standalone => burn ONLY inside a fresh-stack gate, never alone.

## consumes

- DROP-r21-memo-septu2 (vehicle + prediction) | DROP-r21-tL9-v3kill (drag-binary + suspects) | DROP-r21-matrix-2-pgo (+3.9/+4.2 basis) | RULING-PGO-SHIP (shippable form).
