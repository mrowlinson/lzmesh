# DROP-r17-matrix-2-pgo (PGO re-measure on R16-land tip 5ec2d5d4d)

- job: pgo --ab pid 60985 exit 0, NO voids. try-0 pass (1.89); build-port rc=0
  warn 0; build-pgo rc=0 warn 2 (profile-data text byte-identical to R16);
  PGO-IDENT 12/12; 20/20 runs 168 rows (+2 warmup discarded); pin uniform.
- EXACT: PGO values+verdicts 24/24 + uplifts 24/24 (NVME shim, rm'd after).
- verdicts: 6 SEP (all opt-faster, 0 slower, 8th straight round) / 18 OV, SAME 6 cells.
  uplifts (repriced noise +/-0.3, no ship): tL1e +7.5 (was +7.2) / tL5e +2.6
  (was +2.7) / tL9e +2.8 (was +3.0) / mL1e +8.6 (was +8.9) / mL5e +6.5
  (was +6.8) / mL9e +4.9 (was +5.2).
- tL9d sliver persists OV (+4.9, was +6.4; bands overlap 737.46<739.64, no exact
  touch this round; watch R18). tL5d OV +6.2 (was +5.5).
  L0 PGO ~0 5th round (tL0e -1.2 / mL0e -4.7 OV). zeros L0d n=66/65 floor OV.
