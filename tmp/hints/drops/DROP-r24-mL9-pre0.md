# DROP-r24-mL9-pre0 (B1b V0+PGO n=14 k=7: mL9e +4.9 SEP BUT mL0e -2.5 SEP primary = RED; diet -1.3 KILLED; HOLD)

lane: r24-mL9 | B1b: r24ab-prescreen.sh VEHICLE=v0 (OUT ab-pre0), Air, CONFIRM m1791133176, exit 0.
load 1.50 (gated, EGATED 0, gate PASS x6). 60s+ gap after B1 observed.

## flagship mL9e (mixed-L9-enc, n=14/n=12)

- std PRIMARY: base 113.53 (112.74-114.05) -> opt 119.05 (118.14-119.86) +4.9% SEP.
- drop-1 secondary: base 113.58 -> opt 119.27 +5.0% SEP.
- falsifier: secondary~=primary (+4.9/+5.0, both SEP) = CLEAN again (k=7 warms the climb out; rig validated).
- rel pts +4.9; gap-share +1.9pp (apple 295.51: base -61.6% -> opt -59.7%).

## ISOLATION VERDICT (same rig, same day; B1 load 1.88 / B1b load 1.50)

- V1 (diet+PGO): opt 117.54, +3.1. V0 (07700a11+PGO): opt 119.05, +4.9.
- DIET TERM: -1.3% (119.05 -> 117.54) = diet x PGO LAYOUT COLLISION (M2-precedent confirmed for diet: deletion moves the trained profile; layout damage dominates the ~0.3 code bond). DIET KILLED as garnish (bytes stay banked; never in a PGO stack).
- RIG TERM: V0-warmed +4.9 vs R23 V0-std +4.4 / R24 PGO-alone-std +4.2: warmed rig reads +0.5-0.7 (plateau mechanism REAL on R24 tip; base AND opt warm).
- +5.0 plateau seed: DEAD as formulated (R24-tip opt plateau ~119, not R23 ~120; warmed gap caps ~+4.9-5.0, not above).

## RED: mL0e PRIMARY SEP-slower (the feared outcome) -> HOLD, no gate

- mL0e std PRIMARY: base 404.53 -> opt 394.32, -2.5% SEPARATED(opt slower). (B1: -1.4 OV; R23-std: -1.9 OV; R23-drop1: -3.5 SEP; matrix-2 PGO-alone: -2.7 OV.)
- PRE-REG rule: GREEN requires 0 SEP-slower primary. B1b RED -> HOLD, no gate, report with cause. bar as written ("0 SEP-slower anywhere"); NO self-except (owed ruling NOT in hand).
- INHERITANCE CHECK (pre-registered, for the owed ruling): stack mL0e (-2.5 V0 / -1.4 V1) == PGO-alone mL0e (-2.7) within noise; leans differ BY TRAIN while both codes are statically L0-inert (dispatch proof, DROP-huf1) -> lean is PGO-DRIVEN, code adds no L0 term. SEP-vs-OV is marginal statistics (n=14 p10-p90 vs n=70). empirical leg DELIVERED; ruling still OWED from land/owner.
- rest: L5s HELD (tL5e +5.9, mL5e +6.2, tL5d +8.7, mL5d +10.2 OV); tL9e +5.1 SEP co-gain; 0 other slower.

## hygiene

- NEW-IDENT 12/12 + PGO-IDENT 12/12. builds warn0/0/2-known. Air profdata 5bacbc10 (V0 train; differs from B1 diet-train 16882898 AND local diet 5af43fc8 — per-vehicle profiles, disclosed).
- pins: base 3fec8aa3 + V0 07700a11 + dec 0dae2df4 + drop1 255ef543 (enforced, exit 0).

## consumes

- PRE-REG v2 (B1b rule) | DROP-pre1 (B1 V1 +3.1) | matrix-2 (PGO-alone mL0e -2.7) | DROP-huf1 (L0-inert proof).
