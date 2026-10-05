# DROP-r27-flex7-layenc3 (corpus-sensitivity: T0 corpus LOAD-BEARING, static bar non-vacuous)

lane: r27-r27-flex7 (layout-perturb) | base 2b7238fd4 | ZERO Air bytes, local only.
rig: layenc-stage1c.sh (R27FLEX7-LAYENC-STAGE1C-DONE). feeds memo H5.

## numbers (union vehicle, T0+PGO h3; bounds ld<193/cbr<=117/st<=180/mov<=520/bl==33)

- T0 verbatim (3-corpus + L0-heavy): 1455/165/120/109/347/33 (ref).
- zeros-only train: 1220/117/104/108/323/55 — bl 55 VIOLATES bl==33
  (degenerate profile changes inlining; lines -235).
- text-only train: 1310/160/111/98/320/33 — IN bounds but shifted (-145 lines).

## verdicts

- corpus MOVES h3 shape (layout does NOT): T0 recipe must stay corpus-pinned
  in the staged gate (it is: 3 pinned files + fixed -n/-l; do not relax).
- static bar is NON-VACUOUS (proven failable): lay op-IDENTITY under ALIGN is
  therefore a real non-collapse signal, not instrument insensitivity.
- Q2a note: own-T0 vs single-T0 both use the SAME corpus recipe, so both stay
  valid under this finding; memo still binds the choice (precedent vs cost).

## consumes

- DROP-r27-memo-r28road1 (H5 direction) + ANSWER-r27-flex7-1-FORMAL (bounds).
- ev: lanes/r27-r27-flex7 port/bench/air/r27flex7-layenc/ab-stage1c/ (pending commit).
