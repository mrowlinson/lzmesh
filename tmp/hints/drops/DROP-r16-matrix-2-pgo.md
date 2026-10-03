# DROP-r16-matrix-2-pgo (PGO re-measure on shipped tip c5ed7082)

- job: pgo --ab pid 50073 exit 0, NO voids. try-0 pass (1.29); build-port rc=0
  warn 0; build-pgo rc=0 warn 2 (profile-data text byte-identical to R15);
  PGO-IDENT 12/12; 20/20 runs 168 rows (+2 warmup discarded); pin uniform.
- EXACT: PGO values+verdicts 24/24 + uplifts 24/24 (NVME shim, rm'd after).
- verdicts: 6 SEP (all opt-faster, 0 slower, 7th straight round) / 18 OV, SAME 6 cells.
  NEW uplifts on shipped tip: tL1e +7.2 (was +12.0: ship consumed ~40% of
  PGO-stack headroom; closer now +7.2) / tL5e +2.7 (was +4.5) / tL9e +3.0
  (was +5.8) / mL1e +8.9 (was +6.4, ROSE) / mL5e +6.8 (was +6.3) / mL9e +5.2 (was +5.3).
- tL9d sliver persists OV (+6.4, was +4.9; touch 739.64 EXACT 3rd round, watch R17).
  L0 PGO ~0 4th round (tL0e -1.1 / mL0e -4.1 OV). zeros L0d n=63/68 floor OV.
