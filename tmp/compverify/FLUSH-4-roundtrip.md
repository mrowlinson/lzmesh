# FLUSH-4 — self-roundtrip port dec(port enc): 49 PASS / 52 non-pass

- All 49 port-RAW cells roundtrip PASS. Determinism confirmed (re-enc identical).
- 48 port-COMP cells: port dec exits 10 (fail-closed, MERGE-M4 fetch gap).
  NOT PASS — expected one-sided enable state, zero crashes.
- 4 n=0 END cells: port dec(ff) exit 10; oracle dec(ff) exit 10 too —
  symmetric empty-framing refusal, harness artifact, not a regression.
- Adjusted: 49 pass + 4 symmetric-empty + 48 COMP-blocked-on-decode.
