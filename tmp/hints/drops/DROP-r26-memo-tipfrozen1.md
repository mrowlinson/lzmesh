# DROP-r26-memo-tipfrozen1 (tip src frozen: enc R18->R26 0 lines, dec R23->R26 0 lines; all R25 static beds carry verbatim)

lane: r26-memo | base 3acc740e6. method: git diff first-hand (0 lines each), git grep pins.

## numbers

- enc: `diff b9071ad5e 3acc740e6 -- port/src/lzmesh_enc.c` = 0 lines. frozen since R18 mL9 H9-sink SHIP (pin 3fec8aa3, still the pin).
- dec: `diff 40b6f4499 3acc740e6 -- port/src/lzmesh_dec.c` = 0 lines. frozen since R23 tL9d D1P4 SHIP (pin 0dae2df4, still the pin).
- R25-bed base carry: `diff 7b4e78291 3acc740e6 -- port/src/` = 0 lines (R25 delta is results-only, 418 files).

## verdict

- every R25 -S census, llvm-cov mass table, fire table, locus number carries to R26 verbatim. no tip-drift re-bed owed by any lane.
- V0-locus re-bed (assigned): REDUCED to carry + V0-delta only. V0 = tip + B1 (ea870b576, 36/8) + P2 (e0a3f7dd7, guard del) + M3 (5b6f99451, 4/1); tip half already bedded (DROP-r25-memo-mL0e1 + FORMAL sec Q2).

## consumes

- R25 land src pins + DROP-r25-memo-mL0e1. scratch: NVME waves/r26-memo/ (asm/enc-tip.s built, -O2 clean).
