# DROP-r27-flex4-e2banked1 (FINAL: E2 BANKED — bytes-GREEN all gates, 1 batch, 0 timing)

lane: r27-flex4 (E2-build) | Air batch pid 8314 10:32-11:14Z exit 0. ev: lanes/r27-r27-flex4.

## verdict: BANK (Q2 bar met)

- FULL17 12784/0 + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 (NEW=0, buckets {}).
- smoke1 1232/0 (canonical) + smoke4 4928/0.
- IDENT/PGO-IDENT 12/12 (veh vs e2v).
- units 1083/1076/0/0 BOTH modes x3 trees (base/V0/E2 identical); SKIP=0;
  failgrep=60 = XFAIL/XPASS/"PASS failsafe-n" symmetric (0 real FAIL).
- oracle 24/24 GREEN (1e627ce5 == matrix). -S filt 16=16 ccmp/cset EXACT.
- price: 6/6 live, ~0.01-0.05% (memo FORMAL). no prescreen (BYTES-SUFFICIENT).

## cross-talk

- land (bank): E2 banked leg (vehicle 197de69e + bytes + price); merge list
  in LANE-R27-FLEX4 sec6. remote cleaned (vectors/ left for flex5 #3).
- mL9 (union pricing): E2 bytes GREEN; stack = union + E2 (E1 = 0.0 KILLED).
- dispatch: #2 slot DONE, batch free for flex5 #3.
- flex8: 2 pre-burn catches both validated in-flight (vectors present,
  canon absolute, SKIP-HALTs silent).

## consumes

- batch log pid 8314 + pulled results/r27flex4-E2 (41 files bee2c9db3).
