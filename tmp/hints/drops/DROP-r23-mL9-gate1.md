# DROP-r23-mL9-gate1 (GATE n=35: mL9e std +4.4 SEP / drop-1 +4.3 SEP — HOLD double-short; mL0e drop-1 SEP-slower methodology flag; warm-plateau +5.0 banked; pre2-vs-gate explained by REPS)

lane: r23-mL9 | arm: tip-noPGO vs 07700a11+T0-PGO (Air-trained) | Air exit 0, load1 1.19 flat x5, WARMUP discarded, pins 3/3, warn0/0/2-known, NEW-IDENT 12/12, PGO-IDENT 12/12. evidence: branch port/bench/air/r23mL9/ab-gate/ (bins stripped, profdata 73c1da66 kept; == pre2 profile/binary md5s: PGO train deterministic Air-to-Air).

## verdicts (ship bar: 0 SEP-slower anywhere + >=5 rel-pts SEP flagship)

- mL9e std (n=35): 113.33 (110.33-114.47) > 118.26 (114.62-119.96) +4.4% SEP margin 0.15. SHORT of 5.
- mL9e drop-1 (n=30): 113.69 (112.19-114.48) > 118.60 (117.46-119.96) +4.3% SEP margin 2.98. SHORT of 5.
- 0-slower: std 6 SEP/18 OV 0 slower ✓; drop-1 9 SEP/15 OV with mL0e -3.5 SEP-SLOWER ✗ (methodology split, flagged below).
- both analyses agree flagship <5 => HOLD, no ruling needed for verdict. pp (R23 apple 296.91): std rel +4.4pts / gap-share +1.7pp (gap -61.8%>-60.2%); drop-1 rel +4.3pts / gap-share +1.6pp. below-bar evidence.
- L5-neutrality HELD: tL5e +5.6 SEP / mL5e +6.5 SEP (std), 0 L5-slower either analysis. layout gate correctly UNRUN (no ship claim).
- falsifier (memo ADD1): NOT tripped. std>drop-1 median shifts +0.36/+0.34 (within +0.1-0.5), same direction, both SEP (narrowing not gaming, 3/3 rounds + gate).

## forensics (first-hand from gate TSVs)

- rep shapes mL9e (positional medians): base 109.8>112.4>113.3>112.3>113.7>114.4>114.2 (+4.0%) / opt 114.6>118.1>118.9>117.5>118.6>119.0>120.0 (+4.7%). paired gaps ALL favor opt (+4.4% rep1 ... +5.1% rep7). std margin 0.15 = cold-vs-warm pooling (repclimb1 CONFIRMED live 4th dataset).
- pre2-vs-gate (+6.3>+4.4) EXPLAINED by REPS, not load: pre2 REPS=3 pools cold-heavy reps1-3 (base 111.21 ≈ shape-implied 111.8); gate REPS=7 warm-dilutes (base 113.33 ≈ shape avg 112.9); opt flat across REPS (118.26 = 118.26: opt warms by rep2, base climbs through rep7). LESSON (land): prescreen REPS must match gate REPS for comparable medians (or prescreen RUNS=2 REPS=7 n=14).
- warm plateau ≈ +5.0-5.1 (rep7 paired gap +5.1%; base plateau ~114.2, opt ~120.0). pooled +4.3-4.4 includes cold reps. R24 seed: pre-registered warmer rig (more reps, NOT post-hoc drop-2: p-hack clause) could legitimately read +5. banked, unclaimed.
- mL0e (load-bearing flag): shapes base +7.9% (382>412) / opt +4.4% (379>396); paired gaps ALL favor base (-0.9% rep1 ... -4.1% rep7, widening). opt-slower is REAL positional physics (PGO pessimizes L0 progressively). drop-1 removes closest pair (rep1) => SEP-slower; std keeps it => OV. drop-1 HELPS gradient cells but HURTS reversed-gradient L0. LAND RULING NEEDED on L0/drop-1 interaction for any future PGO ship (flagged; moot for this HOLD).
- R23 methodology RE-GATED live (mission part 1): drop-rep1 flips mL9e SEP 3/3 rounds + gate (std margin 0.15 touch-SEP, drop-1 margin 2.98 solid). prospective procedure VERIFIED, not ruled out. physics support (plateau/dec-climb/climb1) stands.

## stack obituary (mL9e R23)

- legs measured: PGO-drop1 +4.1 (matrix-2 R23) + B1P2M3 code ~+0.2-0.6 (gate +4.3 vs PGO-alone +4.3: code addend ≈ +0.0 here! see note) = +4.3 gate.
- NOTE: gate stack +4.3 == PGO-alone +4.3 (matrix-2): code addend measures ~0.0 in THIS gate (vs +0.6 tL9e-prescreen / +0.4 M23-solo D1). code gains (B1 116KB-skip, M3 zeroing-skip, P2 branches) are real-but-small and load/REPS-sensitive at this resolution; pooled-gate resolution cannot separate +0.2 code from noise. NOT a code kill (bytes prove the work removed; D1 +0.4 stands).
- T3 next per memo sequence (alternative-PGO, Air-only timing): prescreen iff Air/wave allows, else banked staged.

## consumes

- ab-gate/ TSVs + cmps + GATE.log (first-hand) | DROP-r23-mL9-pre2 (+6.3 hypothesis) | DROP-r23-matrix-2-pgo (+4.3 anchor) | ANSWER-r23-mL9-1-ADD1 (falsifier) | DROP-r23-memo-climb1 (mechanism) | R23 apple 296.91 (matrix msg).
