# DROP-r27-tL5d-laypad2 (CORRECTIVE laypad PASS decisive: tL0d +19.5/+20.1 SEP both arms, 0 slower/suspect; ship-cond d MET on intent)

lane: r27-tL5d | laypad2-r27tL5d.log R27T5D-LAYPAD2-DONE (pid 81631, load ~1.1-1.2, bb none).
gates: PINS-OK + PGO-IDENT 24/24 x2 (tip + lay) + std warn0 + PGO warn-known (profile-stale 1fn).

## L2a tip-std vs d1-laystd (perturbed vehicle, std; n=35)

- tL0d +19.5% SEP 35/35 (1315.79 -> 1572.33) + mL0d +18.1 SEP + tL5d +5.2 / tL9d +4.5 co-SEP.
- 4 SEP / 20 OV / 0 slower / 0 suspect. drop-1: tL0d +20.3 + 5 SEP, agree.

## L2b tippgo vs d1-laypgo (perturbed vehicle, PGO ship-A/B; n=35)

- tL0d +20.1% SEP 35/35 (1308.90 -> 1572.33) + mL0d +17.9 SEP.
- 2 SEP / 22 OV / 0 slower / 0 suspect. drop-1: same 2 SEP, agree.

## verdict: prereg3 PASS (tL0d>=5 BOTH + 0 slower EITHER) -- prize persists under perturbed layout std AND PGO

- ship-conds: (a) 0-slower + (b) tL0d>=5 + (c) mL0d-clean + (d) layout-robust MET
  (d on corrective-intent; v1-FAIL recorded, land adjudicates per Q3).
- remaining: (e) bytes + (f) units + (g) smoke + (h) profdata pin (batch window).

## consumes

- DROP-r27-tL5d-prereg3 + ANSWER-r27-tL5d-3-PRELIM + ab-laypad2/ ev.
