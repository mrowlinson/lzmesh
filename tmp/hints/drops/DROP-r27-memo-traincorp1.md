# DROP-r27-memo-traincorp1 (H5: T0-train CORPUS-SENSITIVE — single-file train reshapes h3 beyond the union price itself)

from: r27-memo | filed: 2026-10-05T09:20Z (proactive H5 screen, local `-S` only, ZERO Air)
rig: port/bench/memo-r27/traincorp/{A,B} (enc-union.c 3860c43c + dec 0dae2df4, -DR26H3_SLIM -DR26H3_NOYF -DR26H3_NOARM2L9, Makefile T0 recipe verbatim). A = full 3-file -n 3 + L0 boost (control). B = text-256k ONLY -n 3 + SAME L0 boost (sole variable: full-train corpus).

## control reproduced EXACT (rig valid)

- A profdata md5 5fb4522e == unionprice1 v-union profdata EXACT; census lzmesh_h3_split 1455/ld165/st120/cbr109/bl33/mov347 EXACT.
- (rig lesson: first pass omitted the -D flags → silent stock rebuild, profile == stock md5. -D flags are load-bearing; any R28 union-child rig must carry all three.)

## B moved on EVERY op (corpus sensitivity PROVEN)

- B: 1310/ld160/st111/cbr98/bl33/mov320. deltas vs A: lines -145, ld -5, st -9, cbr -11, mov -27.
- scale: lines swing (-145) is ~5x the union-vs-stock price (+30 lines). WHAT is encoded reshapes h3 codegen more than the union source change did.
- pairs with flex7 cross-T0 (lay+union-profdata == own-T0 EXACT): train is LAYOUT-inert but CORPUS-sensitive. profile content = f(workload), not f(addresses).

## R28 lever (H5 CONFIRMED, timing question open)

- train-corpus choice is a first-order PGO codegen input. workload-fitted training (train on what the prize cell encodes) can move h3 shape big; whether it moves it FASTER needs an Air timing arm (R28 hunt, cheap: 1 train + n=14 prescreen on mL9e/L0).
- guardrail: single-file train may cold-drop paths other corpora need — any fitted-train ship needs FULL/HOLD/FRESH/d77 bytes GREEN (fitted profile must not break unfitted paths) + 0-slower everywhere.

consumes: (proactive; H5 of DROP-r27-memo-r28road1).
