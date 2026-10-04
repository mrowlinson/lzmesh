# DROP-r23-land-gates1 (LAND recompute: tL9d SHIP accepted +23.8% SEP n=35; mL9 HOLD; matrix RANKED; drop-rep1 blessed prospective-only)

lane: r23-land | base 9a4c6fc0c. every number below re-derived first-hand by land (see tmp/r23land/RECOMPUTE-LOG.md).

## ship: tL9d D1P4+PGO (merged, dec 0dae2df4)

- gate n=35 cmp EXACT: tL9d 728.86 (712.25-739.64) -> 902.53 (850.34-924.56) +23.8% SEP margin 110.7; 6 SEP all faster / 18 OV / 0 slower.
- pp land-recomputed: rel +23.8pts + gap-share +11.3pp (gap -52.8 -> -41.5 vs apple 1543.21 R23 anchor, corroborated).
- laypad n=35 EXACT 0/24 (CFLAGS-only, replay shift proven) => win is LOGIC. prescreen + drop-1 EXACT.
- Q-tL9d-1 land-gate: Q1 CONCUR (gates verified: maxlen<=10, lens<=maxlen, Kraft-complete => checks dead) + Q2 CONCUR (lit_used<=lit_n<=lit_bound links verified in code) + Q3 moot-per-ship.
- ruling: SHIP on std primary. tL0e -1.1 drop-1 SEP-slower is PGO-inherited (enc source identical both arms, script-pinned; same lean in PGO-alone matrix-2) => flagged limitation, not veto. secondary-analysis slower in a code-identical cell does not fail the bar; L0/drop-1 ruling still owed for encode-side PGO ships.
- bytes union re-measure on merged tree: units x2 1076/6/6/0/0 streams-identical + smoke x2 1232/0 + FULL 12784/0 + HOLD/FRESH 3008/0 + d77 57904/0 + PGO retrain d8fd4122 EXACT (determinism proven) + PGO-IDENT 24/24 + -S land census (bl 40==40, cond-br -3, fn no-add/drop).

## hold: mL9 07700a11+T0-PGO (banked, src NOT merged)

- gate n=35 std/drop-1 EXACT: mL9e +4.4 SEP (margin 0.15) / +4.3 SEP (margin 2.98), short 0.6-0.7 both => HOLD. pre1/pre2/t3 std+drop1 ALL EXACT (M2-kill +3.7>+6.3, T3-kill +4.5 OV + L5 collapse).
- pp: std rel +4.4pts/gap +1.7pp; drop-1 rel +4.3pts/gap +1.7pp (hunter wrote +1.6pp, 0.1pp slip, moot).

## matrix: RANKED + PGO repriced (merged)

- n=70 23 SEP/1 OV, HOLD 1/1 + UNMOVED 23/23 (land script), top-7 identical, DIV 5d68b09c == R22 bytes. MATRIX/PGO EXACT-24/24 x4, recomputes IDENTICAL.
- PGO 6 SEP/18 OV 0 slower (tL9d +6.0 resolved margin 1.96; mL9e OV +4.3 5th). anchors x5 corroborated.

## methodology: drop-rep1 BLESSED prospective-only (R22-held condition met)

- tool uniform (code read) + drop0 IDENTICAL + R21/R22 EXACT replications + R23 8/16 + matrix 0-flip + mL9 live gate (falsifier clean) + climb1 mechanism (alloc/page/ctx DEAD, heap-reuse partial). retro OPPOSED (filed verdicts stand).

## consumes

- 5 LANEs + 15 drops + 2Q/1A + RULING-PGO-SHIP + branch TSVs/scripts (all first-hand).
