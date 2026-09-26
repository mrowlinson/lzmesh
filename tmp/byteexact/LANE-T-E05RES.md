# LANE-T-E05RES (t-e05res, wave-T, 2026-09-25). F1 re-verify vs lane-4 tip.

base lanes/lane-4 @ 2563d62b. port f2c25ec5 (523-line T2-3a recut) onto tip.
full-4sel 12784: 50 -> 48 (FLIP s14-n32768 + s15-n262144 e05, byte-IDENT).
holdout 3008: 13 = 13, NEW 0, EVO 0 (byte-ident).

## flips (2, both expected)
- s14-n32768 e05: o=ac80e6bc47fc1260, base-p=51b3c9b6e2a84089 -> mine IDENT.
- s15-n262144 e05: o=15414de47fc01717, base-p=0efa613365b1f6fc -> mine IDENT.
- NEW 0 across full set (V1 cells, s06/V2, s13 head-TEST2 all covered).

## EVO (2, both lane-SAME, 0 interaction)
- s05-n65537 e05: base a65006cdf7fd542f -> mine b9fca184e8e27835 = F1true.
- s09-n262144 e05: base 761da05092f6ea1b -> mine 63b91f6709cf3420 = F1true.
- s00-n4096 e05: 4066851a65e8db29 all three (inert).
- F1true from rebuilt f2c25ec5 binary (shipped binaries in wt-f1-e05res
  were stale pre-F1 builds; rebuilt, worktree clean).

## merge
- 3-way (base ae661f84, ours 2563d62b, theirs f2c25ec5): 1 conflict.
- site: short-prospective arm. ours=V2 NEW-only (is_new), theirs=F1
  !seacut guard. resolved: combine (!seacut && mlen<LSTAR && is_new).
  orthogonal (seacut=lookahead-moot, NEW-only=arm-scope); ANSWER-F1-1
  (V2 arm_c INNOCENT, joins B/M-justified) supports keeping is_new.
- fidelity: base->ours == f1->merged (460 changed lines each).
- knob LZMESH_F1_RECUT default-on; =0 restores baseline byte-exact
  (s14 51b3c9b6, s15 0efa6133).

## gates
- make -C port -j4: 0 warnings (recomp-verified, grep count 0).
- full: 643.3s, 48 ENC_DIFF, NEW 0. holdout: 163.8s, 13=13.
- default env (LZMESH_F2_KEYED/LZMESH_F3_STOREG unset).

## mailbox
- filed QUESTION-t-e05res-1 (V1-padsim x F1-rescue builder verdict) +
  QUESTION-t-e05res-2 (U8 takes x F1 walk-reset T0/T1 landings). quota met.
- consumed ANSWER-F1-1 (conflict call) + ANSWER-F1-2(a/c) (EVO context,
  Q grounding). no new t-e05res answers at finalize (re-checked).

## verdict
F1 re-verified on tip: flips reproduce, EVO lane-SAME, holdout ident.
ship-ready wrt F1 scope; merge needs parent call (lanes/lane-4 untouched).
