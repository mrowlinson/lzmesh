# CHECKPOINT-03 — 3 cells 5x deterministic, IDXHIST5 vals reproduced
- c13 5/5: A2 [21,2027] T0, B1 [4] T1111. enc sha 6/6 same.
- c15 5/5: A3 [24:2,4072:1] T0, B1 [16] T0. order A: 24,4072,24. enc sha 6/6 same.
- c18 5/5: A0, B1 [63] T0. x8=2111=litc. enc sha 6/6 same.
- all stops/exit/locs1 clean. phase=dec all. gates hold (T3=T1=c7, T2 only live<=7, blocked 0T).
- aux notes: x25 looks like match output offset (1, boundary, boundary+). x8 sometimes =litc, sometimes =x25. not interpreted for verdict.
- next: neighbors per cell (period +-1, size x0.5/x2, seed variants).
