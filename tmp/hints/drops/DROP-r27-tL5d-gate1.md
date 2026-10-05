# DROP-r27-tL5d-gate1 (GATE n=35: tL0d +20.1/mL0d +17.9 SEP, 0 slower, falsifier clean; ship-conds a-c MET)

lane: r27-tL5d | gate-r27tL5d.log R27T5D-GATE-DONE (pid 80057, load ~1.2-1.4, bb none).
gates: PINS-OK + ORACLE 24/24 + PGO-IDENT 24/24 x2 + std warn0 + PGO warn-known.

## stack PRIMARY std (tippgo vs d1pgo, n=35 REPS=7)

- tL0d +20.1% SEP 35/35 (1308.90 -> 1572.33). mL0d +17.9% SEP 35/35 (1262.63 -> 1488.10).
- 2 SEP / 22 OV / 0 slower / 0 suspect. tL0e -1.3 OV / mL0e -0.6 OV.
  L5-neutral (tL5d +2.9 OV / mL5d -1.4 OV). medians EXACT vs R26 G1 (3rd reproduction).
- pp (R27 anchors): tL0d rel +20.1 / gap-share +31.8pp (263.43/827.85, anchor 2136.75);
  mL0d rel +17.9 / +21.4pp (225.47/1052.18, anchor 2314.81).

## falsifier (prereg1+2, all clean with 1 disclosure)

- run-parity: odd +20.1/+16.7 SEP + even +19.8/+17.9 SEP, same direction. CLEAN.
- drop-1 directional: same 2 SEP (tL0d +20.1 / mL0d +17.3). AGREE.
- opt-tail scan: bnew L0d run-medians dead-stable x5/x5; single-run run1 low on
  tL0e (non-flagship OV) = tail luck, disclosed, NO TRIP (needs multi-run/flagship).
- drop-1 tL0e -1.2 SEP-slower: FLAGGED limitation (primary clean + dec-only
  vehicle inert for encode cell + inheritance -1.2 ~= PGO-alone -1.4), NOT veto.

## stackW SECONDARY (non-binding, lean reproduce as pre-registered)

- 3 SEP: tL0e -1.0 SEP-slower + tL0d +19.5 + mL0d +17.9 faster. expected shape, quarantined.

## verdict: ship-conds (a) 0-slower + (b) tL0d>=5 + (c) mL0d-clean MET; (d)-(h) pending laypad+bytes

## consumes

- DROP-r27-tL5d-prereg1/2 + ANSWER-r27-tL5d-2-FORMAL + DROP-r27-r27-matrix-{1-matrix,2-pgo} + ab-gate/ ev.
