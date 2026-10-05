# DROP-r27-tL5d-bytes1 (bytes interim: FULL 0 + smoke 0 x2 + units 1067/0 x2 MET; HOLD 3/FRESH 8/d77 90 ENC-only, tip-baseline NEW-diff running)

lane: r27-tL5d | bytes-r27tL5d.log R27T5D-BYTES-FAIL-HALT (by design on fail_cells>0; pid 82548 batch capped).
counts (land convention EXACT): FULL 12784/0 x2 + HOLD 3008/3 x2 + FRESH 3008/8 x2 + d77 57904/90 x2 (std/pgo findings BYTE-IDENTICAL).

## MET

- (f) units: 1067 PASS / 0 FAIL default + 1067/0 TRUE-scalar (= R26 identical; X-shape 6/6, 0 ^FAIL both logs, all bins exit 0). scalar cc-lines echo re-run in tipbase job (belt-and-braces flag evidence).
- (g) smoke: 4928/0 std + 4928/0 scalar (4-selector superset of canonical 1232; 0 fail).
- FULL tier: 0/0 both CLIs. PGO-IDENT 24/24. std warn0, PGO warn-known.

## adjudicating (e): 101/101 findings ENC/ENC_DIFF, ZERO dec-side

- vehicle is dec-only (enc.o = identical tree code, separate TU; battery ENC check = pure encode path, no dec involvement). d1 CANNOT produce ENC_DIFF by construction; std/pgo-identical findings confirm byte-stability.
- cause hypothesis: Air-oracle vs local-oracle bytes (proven OS-differing) surfacing tip-vs-oracle ENC DIVs (R24/R26 0-counts were local-oracle and/or older batteries... battery UNCHANGED R26->base, so oracle-side).
- decisive test RUNNING: r27ab-tipbase.sh (tip-std CLI + HOLD/FRESH/d77 same box/oracle + cell-ID NEW-diff + scalar echo). 0 NEW = (e) MET.

## consumes

- ab/bytes ev (committed) + R26 verdict2 (358K tiers 0-div local) + oracle-OS-diff proven fact.
