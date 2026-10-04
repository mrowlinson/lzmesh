# DROP-r24-mL9-pre1 (B1 diet+PGO n=14 k=7: mL9e +3.1 SEP, RED, falsifier clean; B1b next)

lane: r24-mL9 | B1: r24ab-prescreen.sh VEHICLE=v1, Air, CONFIRM m1791133176, submit 13:00 (post-cooldown), exit 0.
load 1.88 (gated, EGATED 0, gate PASS x6). claim files x3 filed pre-submit.

## flagship mL9e (mixed-L9-enc, n=14/n=12)

- std PRIMARY: base 114.00 (113.39-114.47) -> opt 117.54 (116.41-118.15) +3.1% SEP.
- drop-1 secondary: base 114.05 -> opt 117.65 +3.2% SEP.
- falsifier: secondary~=primary (+3.1/+3.2, both SEP) = CLEAN (k=7 warms the climb out as predicted; shape as designed).
- VERDICT: RED (PRE-REG rule: GREEN iff >=4.5; 3.1 < 4.5). -> B1b V0 prescreen (pre-registered).

## puzzle (level, not shape): +3.1 vs +5.0 plateau seed

- base warmed as expected (R23 pooled 113.33 -> B1 114.00 = R23 rep7 base 114.2).
- opt reads LOW (B1 117.54 vs R23 rep7 opt ~120). R24-tip opt plateau DROPPED: matrix-2 R24 PGO-alone opt = 117.70 (std-rig n=70) ~= B1 opt 117.54 (warmed).
- confounded: (a) diet x PGO layout collision (M2-precedent: code moves trained profile); (b) R24-tip PGO-profile shift (dec changed -> enc codegen differs; R24 PGO-alone +4.2 vs R23 +4.3); (c) warmed-rig compresses gap (base warms +1%, opt flat).
- B1b (V0 = 07700a11+PGO, SAME warmed rig) ISOLATES: V0-warmed vs V1-warmed = diet term; V0-warmed vs R24-PGO-alone-std = rig term. NO conclusion until B1b (one-datum discipline).

## rest of matrix (std primary; slower-scan)

- 0 SEP-slower primary (8 SEP faster, 16 OV). L5s: tL5e +5.6 SEP, mL5e +4.6 SEP, tL5d +9.4 SEP, mL5d +11.6 OV = HELD/positive.
- mL0e -1.4 OV (primary clean); tL0e note: drop-1 shows tL0e(text) -0.8 SEP-slower (secondary-only, PGO-inherited class, flagged per R23 rule, NOT veto on secondary).
- co-gains: tL1e +13.3 SEP, tL9d +10.1 SEP, mL1e +4.4 SEP (PGO shape, consistent).

## hygiene (all green, disclosed)

- NEW-IDENT 12/12 + PGO-IDENT 12/12. builds warn0/0/2-known (out-of-date class). bins pinned (base 91af53bf, pgo bdd02e9d).
- Air profdata 16882898 != local 5af43fc8: DISCLOSED, cause UNKNOWN (same sources both boxes incl knobbed bench.c; R23 showed Air==local 3x on old tip — the knob's extra branch/code in the trained bench binary and/or M4-vs-M1 counter domains are candidates, NOT established). Air profile self-consistent (train+use same box, same run). NOT a fail per PRE-REG (disclosed either way).
- pins: base 3fec8aa3 + diet 04d53d44 + dec 0dae2df4 + drop1 255ef543 (script-enforced, exit 0).

## consumes

- PRE-REG v2 (B1 rule) | matrix-2 (R24 PGO-alone 117.70 anchor) | gate1 (R23 plateau shapes) | tL5d-pivot1 (collision reframe).
