# DROP-r21-tL9-v3kill (V3+PGO prescreen: tL9e +0.5 OV, drag persists; T2+PGO KILLED all shippable forms)

lane: r21-tL9 | vehicle V3 (enc 8ad7aabe + t2alloc 7470a305) + PGO | run: Air prescreen n=6 (RUNS=2 REPS=3), gates PASS load1 1.33, WARMUP discarded, PGO-IDENT 12/12, base/new warn0, pgo warn1 (known out-of-date artifact, R20-identical text).

## numbers (flagship tL9e, text-256k enc L9)

- V3+PGO: tL9e +0.5% OV (87.92->88.34). 5 SEP all opt-faster (tL1e +10.6 / tL5e +3.9 / tL5d +5.9 / tL9d +5.3 / mL5e +4.3), 19 OV, 0 slower.
- expected: T2 +0.4 + PGO +3.9 = +4.3 (R21 rebase). measured +0.5: drag UNDIMINISHED by attrs.
- pp: rel-uplift +0.5pts + gap-share +0.2pp (gap -61.3% -> -61.1% vs apple ~227.2, R21 RANKING anchor). below-bar evidence, not a ship claim.
- 3-prescreen series (all n=6, PGO active): V1-inline +0.3 / V1-noinline +0.8 / V3-attrs +0.5 OV. codegen delta -81% (V1 +427 -> V3 +81 clean lines) moves NOTHING: drag is binary (any-T2), not graded.

## read

- septu1 mechanism refined: NOT wrapper-call semantics magnitude (V3 cut it 35%, zero effect), NOT TU locality (V1==V2, R21). residual suspects: free-opacity kept-branches (V3 +64 u37_build) or PGO profile-shape/inline-budget shift. interpose prediction (+4.3 additive) untested: burn refused (bar discipline: ceiling +4.3<5 either way, interpose unshippable, curiosity-only).
- T2+PGO KILLED (all shippable forms drag). T2-alone HOLD-banked (+0.4 sys-time real, V3 mergeable form + interpose ride-along). V3 attrs SOUND (memo FORMAL Q1a) and ship WITH any future T2 stack.
- L5-neutrality HELD (tL5e +3.9 SEP; 0 slower anywhere). layout gate NOT run (no ship claim; standing).
- no gate n=35 (prescreen decisive, 3rd time).

## stack obituary (tL9e R21)

- PGO +3.9 needs +1.1 more; T2 (+0.4) drags under PGO in every shippable form; dust ceiling ~0.4 (mblk, risky) + M1-inherit ~0.3 (mL9's) still short even if all proven+additive. no >=5 path. R22 seeds: split-fusion bed (open) + interpose mechanism confirm (iff fresh stack stages) + PGO-ship policy ruling (still open).

## evidence

- branch port/bench/air/r21tL9-v3/ (enc-base/new, t2alloc-new, r21ab-v3.sh, ab1/ cmp+pgoident+builds+GATE). remote-clean verified (0 binaries left).

## consumes

- DROP-r21-matrix-2-pgo (+3.9 basis) | ANSWER-r21-tL9-1 (V3 SOUND) | DROP-r21-tL9-dust1 (dust ceiling) | DROP-r20-tL9-stackkill (V1 series).
