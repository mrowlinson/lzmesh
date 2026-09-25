# LANE-U3 (e09 takes: short-NEW-FAR span immediate). verdict: 1 fixed (s10-n63), NEW 0. ship.

branch lanes/u3-e09res @ tmp/wt-u3-e09res. base 8e168145. style: caveman.
verify: wave-Q redo of 10984d7a gates (evidence tmp/wt-u3-e09res/tmp/u3v/).

## 0. score

- targets: 53 e09 cells (rescore-t).
- flipped 1: s10-n63-alphabet e09 (IDENT).
- full-4sel: 85 -> 84, fixed EXACTLY s10, NEW 0, all ENC_DIFF (999s redo).
- holdout seeds17-20: 16 -> 16 NEW 0 (neutral; K0-vs-G1 identical sets).
- slice byte-split (K0-vs-K3 port bytes): FIXED 1 / EVO 3 / SAME 49.
  lane log said EVO 2 (len-based); redo finds s09-n16384 same-len byte-EVO
  too (p0/p3 9379B, div@3930, oracle-div@1 both: benign, still DIV).
- K=0 control: 0/53 (causality: K=3 heals s10, nothing else moves).

## 1. fix (port/src/lzmesh_enc.c, L9 takes only, +28/-1)

- L9 NEW take clen<=3 AND cdist>19: i5_catchup immediate, bypass T4 queue
  (T4 queue lands 1 query late: s10-n63 m38 NEW L3 td21 span must show at
  query@41). REP takes always queue (T4). td>19 gated by s05-n129 (NEW L3
  td8 must queue; ungated K=3 NEW-failed it). knob LZMESH_U3_IMM (def 3,
  0=off).
- bed s10-n63 (n=63): K=3 IDENT; K=7 DIV (over-fire len5/7); K=4==K=3 on
  s10 (no len4 take); ship K=3 conservative. mechanism OPEN, 1-cell
  support (M3-precedent narrow ship).

## 2. stays (52 e09, takes-first classified)

- TAKESDIV 15 more: skip/h3/evict (s01/s08/s07/s11/s02) + 10 duel-shape
  (sameD=0, unbedded).
- TAKESIDENT 12 (tables lens-identical, body fd: suffix/pack?, unbedded).
- DECFAIL 25 (multiblock STORE/COMP incl fd0 quartet port-STORE vs
  oracle-COMP n47/50/53; takedec2 single-block limit).
- naive-L9-J4 DEAD: 2100 fire sites in 24/46 passing textlike (over-fire;
  oracle e09 backext gates narrower than S4 L1/L5).
- -> QUESTION-U3-1 filed (skip/h3/evict/keep residue classes).

## 3. gates

- build 0 warn; unit 971/0 PASS (38 bins, 6 xfail pre-existing, 6 xpass);
  smoke PASS x4 (1232 each); ROOT-TEST-GREEN.
- slice: ksweep textlike 46/46 + fail85e09 1/53 (s10); S4 pins same DIV x3
  (R748/R760/L1cap); byte-split FIXED1/EVO3/SAME49 (u3v_slice.py).
- full 85->84 NEW 0 (tmp/u3v/full redo); holdout 16->16 NEW 0 (tmp/u3v/
  hold-g1 vs hold-k0 redo).
- mailbox: U3-1 filed; answers/ rechecked, none for U3.

## 4. repro

git worktree add tmp/wt-u3-e09res lanes/u3-e09res
make -C tmp/wt-u3-e09res (build/); cp build/port_cli port/port_cli
python3 tmp/wt-u3-e09res/tmp/u3/u3_ksweep.py  # 46/46 + s10
LZMESH_U3_IMM=0 python3 tmp/wt-u3-e09res/tmp/u3/u3_ksweep.py  # 0/53 control
python3 tmp/wt-u3-e09res/tmp/u3v/u3v_slice.py  # FIXED1/EVO3/SAME49
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-u3-e09res/build/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
