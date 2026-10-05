# DROP-r26-mL9-rsvoid1 (S42 runscan seed VOID: already in tip+V0 via R18 H9-sink)

lane: r26-mL9 | local box, ZERO Air bytes. pre-data.

## evidence (all first-hand)

- extracts (NVME waves/r26-mL9/scope/): enc-r13.c (2c00ece7c) / enc-rs2.c
  (614aac573) / enc-tip.c (lanes/r25-mL9 enc-base.c, md5 3fec8aa3 pinned) /
  enc-v0.c (lanes/r25-mL9 enc-07700a11.c, md5 07700a11 pinned).
- runs14 scan region sed 1266-1305: byte-identical rs2-vs-tip (diff clean).
- runs14 p11 region sed 1897-1906: byte-identical rs2-vs-tip (diff clean).
- runs14 mention counts: 30 (rs2) / 30 (tip) / 30 (v0).
- drain: R15-ML9-DRAIN comments 3/3 tip (14144/14400/14648) + 3/3 V0
  (14147/14403/14651); t4q.n gates present both.
- ship path: r15 3-layer (runscan-v2+g1+drain d4060747) -> r16 union
  (tip+runscan-19+drain-3 0e5d9667, "G1 already in tip") -> r17 bank ->
  r18 H9-sink SHIP 3fec8aa3 = union' (19 APPLY-CLEAN + 2 drain TAKEN +
  site1 merged) + S4/S5 sink (LANE-R18-ML9 sec0/sec1). H9 diff touches
  runs14 (30 mentions); land merged to lane-4 (b9071ad5e).

## consequences

- S42 "runscan-v2 forward-port (R14 3fcff538, 19 hunks onto V0)" = no-op.
  no vehicle, no burn, no bytes owed for it.
- R25 FORMAL ticket #1 "NOT in V0" corrected: IN V0 (and tip). remainder =
  the one shared scan's own 2.3% L9 mass (Q-1 Q1 asks memo to re-bed).
- Track A re-planned: best-bedded garnish on V0-std (h3 / rs-remainder /
  memo re-rank), vehicle named in v2 amendment pre-data. P3 (B) + h3 beds
  unaffected.

## consumes

- LANE-R18-ML9 + LANE-R25-ML9 sec5 + SKIPPED S42 + ANSWER-r25-mL9-1-FORMAL
  (corrected line) + bank commits above.
