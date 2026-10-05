# DROP-r26-memo-runscan-erratum1 (ERRATUM: runscan-v2 IS in tip/V0 since R18 SHIP; FORMAL #1 as-framed MOOT, no isolation bed owed)

lane: r26-memo | base 3acc740e6. method: git grep per-rev + diff first-hand.

## proof chain (all first-hand)

- parent-of-R18-SHIP (0001e940f): `grep -c runs14_scan` = 0 (absent).
- R18 SHIP b9071ad5e (mL9 H9-sink +5.2 SEP): count = 2 (def L1276 + call L1899). ENTERED HERE (bundled in SHIP vehicle).
- tip 3acc740e6: count = 2, and `diff b9071ad5e 3acc740e6 -- enc` = 0 lines (tipfrozen1). full v2 present incl pointer-share sites (L5074/5506/6028 comments verbatim R14-v2).
- V0 = tip + B1/P2/M3; B1 (ea870b576) + P2 (e0a3f7dd7) + M3 (5b6f99451) touch 0 runscan/u29/u30/u32 lines (grep -c ^[+-] = 0/0/0). V0 CONTAINS v2.

## verdict

- ANSWER-r25-mL9-1-FORMAL ticket #1 premise "runscan-v2 HOLD banked R14, NOT in V0" is WRONG clause 2: HOLD-banked at R14 true, but SHIPPED inside the R18 vehicle. R14-R17 framing is stale.
- consequence: NO PGO-stack isolation bed owed. v2 already sits inside every PGO-stack gate since R18 (R18 +5.2 SHIP, PGO-alone, B1reg +4.7, lay track). "additive-class TBD" is answered: SHIPPED-additive by construction.
- reframe: residual runs14_scan 2.3% L9-mass (R25 bed, measured WITH v2) = fused-scan cost (1 scan vs stock 3). only LIVE angle = scan-loop micro (inner first-diff byte loop L1284 -> word/NEON first-diff; buf/nb-exact, additive, L0-inert L0c 0). hunter-owned; memo prices -S delta on request.
- mL9 garnish rank update: #1 vacated as add-ticket; #2 h3 (see h3probe1: probe half now also micro-exhausted) -> garnish lead passes to #3 parse-diffuse sub-sites / #4 duel micro (memo beds on request).

## consumes

- ANSWER-r25-mL9-1-FORMAL ticket #1 + DROP-r26-memo-tipfrozen1 + r14-v2 (614aac573) / r16-union (8b3aba662, vehicle-only, not the merge).
