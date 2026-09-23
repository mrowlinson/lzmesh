# R2 FLUSH4 — triage complete
- R1 1,179 valid-asym -> 987 both-ok-equal (re-driven 987/987) + 131 still-refused + 61 now-DIFF.
- DEC_DIFF valid 61/61 oracle==raw (port silently corrupts, same length); only e05/e09, raw>=1024.
- DEC_DIFF mut 620: e05/e09 only; 5 rows port plen>DECODE_SIZE, max 1,526,727,168B from 49B mutant, stable 3x.
- REVERSE_ASYM 16, all DEC_MUT same-len single-point ops; 8/16 e00.
- ZA remainder: valid 131 (e00 zero; e01 49/e05 41/e09 41; raw>=31); mut 1,475 (same 8 ops as R1).
- Repros R2R1..R2R6 live-verified in round2/repros/.
