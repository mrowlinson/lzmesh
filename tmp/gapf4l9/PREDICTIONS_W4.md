# GAPF4L9 wave-4 predictions (10 cells, pred-before-meas)
CK0-W4: this file BEFORE any wave-4 probe. Standing: L9 len5/6=H0 (unpenalized), len4 short P>=2, len3 surfaces.

## sb pre-check (verify in run log)
- far3000: v3007 f11 sb8. far20000: v20007 f14 sb11. far40000: v40007 f15 sb12.
- far1000000: v1000007 f19 sb16. far5000000: v5000007 f22 sb19. far20000000: v20000007 f24 sb21.

## Cells
| id | L | far_d(sb) | near_d(sb) | Dsb | 4Dlen | H0? | P2-short? | pred | lvl | role |
|---|---|---|---|---|---|---|---|---|---|---|
| L9-31 | 6 | 3000(8) | 8(0) | -8 | -4 | -4>-4 F tie | H0 (not short) | STAY | 9 | len6 tie; skip-all killer #1; H3 killer |
| L9-32 | 5 | 40000(12) | 8(0) | -12 | -8 | -8>-8 F tie | H0 (not short) | STAY | 9 | len5 tie; skip-all killer #2; H3 killer |
| L9-33 | 5 | 20000(11) | 8(0) | -11 | -8 | -8>-7 F | H0 (not short) | STAY | 9 | len5 margin-1; skip-all killer #3 |
| L9-34 | 4 | 5000000(19) | 8(0) | -19 | -12 | -12>-15 T SKIP | -12>-13 T SKIP | SKIP | 9 | len4 margin3; P upper (P=2 exact iff SKIP) |
| L9-35 | 5 | 1000000(16) | 8(0) | -16 | -8 | -8>-12 T SKIP | H0 (not short) | SKIP | 9 | TRUE D-16 B34 repl |
| L9-36 | 5 | 1000000(16) | 8(0) | -16 | -8 | -8>-12 T SKIP | L5-P10 STAY | TAKE | 5 | TRUE D-16 at L5 (expect TAKE) |
| L9-37 | 4 | 1000000(16) | 8(0) | -16 | -12 | -12>-12 F tie | -12>-10 F | STAY | 9 | len4 tie (both STAY) |
| L9-38 | 7 | 3000(8) | 8(0) | -8 | 0 | 0>-4 T SKIP | adequate | SKIP | 9 | adequate small-delta (trap sanity) |
| L9-39 | 3 | 20000000(21) | 8(0) | -21 | -16 | -16>-17 T SKIP | -16>-15 F STAY | STAY | 9 | len3 short test (n=20M) |
| L9-40 | 6 | 3000(8) | 8(0) | -8 | -4 | -4>-4 F tie | L5-P10 STAY | TAKE | 5 | E05 tie geometry (expect TAKE) |

## Rival predictions
- R-CLOSED (len>=5 H0 strict> ; len<=4 short P=2; thresh4): STAY 31,32,33,37; SKIP 34,35,38; TAKE 36,40; STAY 39.
- R-skip-all-L9 (L9 always skips len<=6): SKIP on 31,32,33 (dies iff all three STAY).
- R-H3-L9 (>=): SKIP on 31,32,37 (ties; dies iff STAY).
- R-len4-hardblock (len4 never skips): TAKE on 34 (dies iff SKIP).
- R-P1-len4: SKIP on 25/26-class already dead (margin1 TAKE W3); 34 SKIP bounds P<3 => P=2 exact with 18 (m2 TAKE).
- R-len3-notshort: SKIP on 39 (H0 margin1; dies iff STAY).
- R-L5-tie-nonstrict: SKIP on 40 (dies iff TAKE; GAPF4 H3 already dead at L5, confirmatory).

## Kill conditions
- 31/32/33: need 3/3 STAY (skip-all dead, H0-ties hold). Any SKIP => STOP, L9 len5/6 not-H0 (bonus? rethink).
- 34 SKIP => len4-P=2 EXACT (m1/m2 TAKE + m3 SKIP). 34 TAKE => len4 hardblock to margin3 (P2 form wrong; narrowed).
- 35 SKIP + 36 TAKE => TRUE B34 level-split replicates (no inversion at exact delta).
- 38 SKIP (else small-far trap suspect; recheck 31/40 before scoring).
- 39 STAY => len3 short (thresh<=3). 39 SKIP => thresh={4} exactly (len3=H0?! report as-is).
- 40 TAKE (else L5-tie question; confirmatory only).
