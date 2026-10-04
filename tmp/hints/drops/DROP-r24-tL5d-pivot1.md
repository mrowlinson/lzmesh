# DROP-r24-tL5d-pivot1 (PIVOT: matrix-2 PGO-alone +8.4 SEP on ship tip reframes verdict; gating pure-PGO ship + B1P2-PGO isolation)

lane: r24-tL5d | flagship tL5d-DECODE | trigger: DROP-r24-matrix-2-pgo (tip-T0 relift: tL5d PGO-alone +8.4 SEP n=70, was +6.2 OV pre-ship).

## the reframe

- my stack gate: B1P2+PGO +6.3 OV n=35 (HOLD verdict2). matrix: PGO-ALONE (zero code)
  +8.4 SEP n=70 on the SAME tip. cross-run+n differ, but direction demands resolution:
  either my code COLLIDES with PGO (M2-precedent: -2.6 layout kill) or it's n=35-vs-70
  band width. same-rig isolation REQUIRED before any verdict finalizes.
- pivot: (1) gate pure-PGO ship candidacy (base-std vs base-PGO n=35 + drop-1);
  (2) isolate code interaction (base-PGO vs new-PGO n=35 + drop-1). B1P2-code HOLD
  stands regardless (code-only +2.4 OV, below bar alone, banked).

## decision tree (pre-registered)

- pgoonly SEP >=5 + 0 slower + PGO-binary bytes green + laypad PASS => SHIP pure-PGO
  (ruling allows; merge = profile + recipe + pins, land mechanics).
- pgoonly OV => HOLD everything (bank B1P2-code + T0-PGO; next wave hunts stacking code).
- pgoiso newpgo < basepgo SEP-slower => KILL B1P2-code (collides; do not bank).
- pgoiso neutral/faster => BANK B1P2-code (stacks-or-neutral, needs separation).

## in flight

- Air script v2 committed (r24ab-pgoonly.sh, OUT ab-pgoonly/ separate dir).
- PGO-binary bytes: units 1083/1076/6/0 + smoke 1232/0 + hold 3008/0 GREEN;
  fresh/full/d77 running. PGO-scalar x2 owed. profdata local 16683192... prefix-matches
  memo tip-T0 (determinism corroboration).
- prior HOLD (verdict2) SUPERSEDED pending isolation (not withdrawn: B1P2-stack HOLD
  stands as a banked result whatever the pivot finds).

## consumes

- DROP-r24-matrix-2-pgo (trigger) | DROP-r24-matrix-1-matrix (ship-tip base 823.73,
  my gate base in-band) | DROP-r24-mL9-prereg2 + DROP-r24-mL9-huf1 + STATUS-r24-{matrix,mL9}
  (sibling posture, no contend) | ANSWER-r24-mL9-1 FORMAL pattern (via mL9 drop).
