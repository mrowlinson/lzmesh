# DROP-r18-matrix-2-pgo (PGO re-measure on R17-land tip 0001e940f)

- job: pgo --ab pid 70537 exit 0, NO voids. try-0 pass (1.20); build-port rc=0
  warn 0; build-pgo rc=0 warn 2 (profile-data text byte-identical to R17);
  PGO-IDENT 12/12; 20/20 runs 168 rows (+2 warmup discarded); pin uniform.
- EXACT: PGO values+verdicts 24/24 + uplifts 24/24 (NVME shim, rm'd after).
- verdicts: 6 SEP (all opt-faster, 0 slower, 9th straight round) / 18 OV, SAME 6 cells.
  uplifts (repriced on D20 tip, noise): tL1e +7.1 (was +7.5) / tL5e +2.4
  (was +2.6) / tL9e +3.0 (was +2.8; base now 87.54 D20) / mL1e +8.9
  (was +8.6) / mL5e +5.8 (was +6.5) / mL9e +4.8 (was +4.9).
- tL9d sliver persists OV (+5.5, was +4.9; bands overlap 737.25<739.64, no exact
  touch; watch R19). tL5d OV +5.9 (was +6.2). mL9d OV +6.0 (was +1.1, wide bands).
  L0 PGO ~0 6th round (tL0e -1.0 / mL0e -3.8 OV). zeros L0d n=68/67 floor OV.
- wall 78s (12:21:12Z->12:22:30Z). 60s+ cool-down after matrix (209s gap).
