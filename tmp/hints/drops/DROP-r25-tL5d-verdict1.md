# DROP-r25-tL5d-verdict1 (G1 GATE n=35: RED HOLD — tL5d +3.3% OV stack / +2.0% OV code)

lane: r25-tL5d | vehicle B1B2a 0c86de68 (B1 fuse + B2a zero-delete, P2 dropped).
prereg-v2 witnessed 761f2e77 (+v2.1 laypad shape). Air exit 0, all gates green
(pins/builds/PGO-IDENT 12/12/load/bb; std warn0, PGO known-class).

## G1 verdicts (std primary, REPS=7 n=35, drop-1 secondary)

- code (tip vs bb): 0 SEP / 24 OV. flagship tL5d +2.0% OV. 0 slower
  (min -0.2% text-enc OV noise). drop-1: 0/24 (falsifier clean).
- stack drop-1: 1/24 (same tL0d +1.6 SEP). falsifier clean (no flips).
- stack (tippgo vs bbpgo = ship math): 1 SEP / 23 OV. flagship tL5d +3.3%
  OV (base 896.06 [844.59-925.93], opt 925.93 [862.07-950.57]). tL9d +5.2%
  OV (median there, bands overlap). only SEP = tL0d +1.6% (not flagship).
  0 slower. BAR MISSED (>=5 SEP flagship) -> HOLD. no laypad (RED path).
- regression note: B1 +8.0 (P1 n=14) -> +3.3 (G1 n=35). n=14 magnitude was
  noise (wide bands); direction real (uniform +). B2a-add ~+0-0.5 (inferred).
- P2-collider stands (P1 14/14 uniform -5.6): single-alloc hurts under PGO.
  B1P2-stack failure explained: P2 drag (-6) cancels B1 (+3..8).

## bank (HOLD)

- B1B2a 0c86de68 src (lane tree) + B1P2 b9f61d10 (staged, superseded) + B1
  98420507 / P2 d49f4128 splits. bytes: B1B2a 9/9 + units 1076/0 x2 + smoke
  1232/0 x2; tiers (FULL/HOLD/FRESH/d77) + d77-NEW running, owed pre-land.
- R1m CLOSED (bed 16/16 + sidecar 48/48, KEEP check1). S4 KILLED (ILP-bound).
  scout: no pivot (shared engine). replay at chain floor (read, no bed).

## pp (both conventions; gap-share = rel x (1+gap), R25 matrix gaps)

- stack tL5d: +3.3 rel-pts OV; gap -45.5% (#11) => gap-share +1.8pp.
- code tL5d: +2.0 rel-pts OV => gap-share +1.1pp.
- P1 (n=14): code NEW +2.7 => +1.5pp; B1 +8.0 => +4.4pp (regressed at n=35).

## consumes

- PRE-REG-v2 (+v2.1) | P1 (prereg1) | ANSWER-r25-tL5d-1-FORMAL | DROP sym1/r1m1.
