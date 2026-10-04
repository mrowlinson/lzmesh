# DROP-r23-mL9-t3 (T3 prescreen n=14: mL9e +4.5 OV; L5 collapse +0.4/+2.0 vs T0 +5.6/+6.5; T3 KILLED — diet-gamble lost, strictly dominated by T0)

lane: r23-mL9 | arm: tip-noPGO vs 07700a11+T3-PGO (Air-trained, T0+ -n 25 -l 9 L9-boost, pgoclose2 recipe) | Air exit 0, load1 1.16 flat, WARMUP discarded, pins 3/3, warn0/0/2-known, NEW-IDENT 12/12, PGO-IDENT 12/12. REPS=7 gate-comparable (gate1 lesson). evidence: branch port/bench/air/r23mL9/ab-t3/ (bins stripped, profdata e79ee5b4 kept; == local T3 profile: deterministic trains 3rd confirmation).

## numbers (n=14 std / n=12 drop-1) vs T0-gate

- mL9e std: 113.22 (110.59-114.68) > 118.37 (107.10-119.47) +4.5% OV (opt band WIDE: run1 reps 1201/1210ns excursion; run2 all fast). drop-1: +4.6% OV (105.21 lo). T0-gate: +4.4 SEP. T3 median ≈ T0, verdict worse (OV).
- L5 COLLAPSE (load-bearing direction): tL5e std +0.4 OV (vs T0 +5.6 SEP) / mL5e std +2.0 OV (vs T0 +6.5 SEP). L9-mass 3.7%>10.4% starves L1/L5 codegen (pgoclose2: build ld +118% bloat).
- tL1e +9.3 SEP (vs +12.3 worse) / mL1e +7.8 SEP (vs +6.0 better — sole T3 win) / tL9e +3.7 SEP (vs +4.9 worse).
- std 5 SEP/19 OV 0 slower; drop-1 8/16 with tL0e -1.0 + mL0e -3.8 SEP-SLOWER (L0 flag persists across trains).
- pp (apple 296.91): rel +4.5pts / gap-share +1.7pp. below-bar evidence.

## kill (with cause)

- T3 strictly dominated by T0 on ship math: flagship verdict worse (OV vs SEP), L5 far worse (+0.4/+2.0 vs +5.6/+6.5), same L0-slower flag. diet-gamble LOST (ld-heavy growth = bigger icache for worse layout). no T3-gate (prescreen 4.5 << 5.5 bar). T3-train line CLOSED for R23 (recipe + profdata + binaries banked in ab-t3/ + NVME).
- L9-boost lesson: shifting profile mass INTO L9 does not buy L9 medians (+4.5 ≈ +4.4) but spends L1/L5 codegen. PGO mass allocation is zero-sum; T0 mix (L0-heavy!) is the better L9 closer — counterintuitive, measured.

## consumes

- ab-t3/ TSVs + cmps (first-hand) | DROP-r23-memo-pgoclose2 (T3 recipe + static) | DROP-r23-mL9-gate1 (T0 +4.4 baseline) | ANSWER-r23-mL9-1-ADD1 (T0-first sequence).
