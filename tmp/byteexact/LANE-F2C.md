# LANE-F2C (wave-S ROUND-F2 consume: M1 answers on s08/s14/s15 + leg-D trial). verdict: 0 flips, leg-D blanket FALSIFIED (NEW 5). opt-in-off.

branch lanes/lane-4 @ 3f9d881b + leg-D trial (knob LZMESH_F2_KEYED default 0).
cells: s08/s14 e09 (A-lane-4-2 finder-keep, HERE) + s15 e09 (duel handoff, W) + leg-D battery set. NOT s01/s10/s12 (merge3/U9) NOT s06-sparse (U9) NOT s12 (merge3).

## 0. score

- full-4sel knob-ON (12784 cells): 55 -> 59, FIXED 1 (s09-n65536-sparse e09) NEW 5 (s01-n100000-sparse + s04-n1000 + s04-n255 + s06-n512 + s09-n256, ALL e09 ENC_DIFF), 6/6 reproduced cell-direct. NEW 5 > 0 => blanket leg-D FALSIFIED as ship.
- pins knob-ON vs tip: KEEP trio IDENT both (no pin regress); s01/s10/s12-n4096 DIFF both (untouched, U9-owned); s08/s07-n4095/s07-n65535/s16-n9999 EVO (still DIFF); s14/s15/s03-n262144 unmoved.
- knob-OFF == tip (pins tip-column matches committed 55 on 9/9; unit/root/smoke green).

## 1. trial (H-KEYED-STICKY diff-key leg, A-U9-2 + A-lane-4-2)

- code: h3 small-table skip iff occupied AND head3 differs, on direct3 + flood3 + span3-store (span REQUIRED: I5SLOT s07-358 proved span3 re-stores 1980 behind direct3KD). knob LZMESH_F2_KEYED=1, default 0 = stock. L9-only (i5 sites).
- s07-358: 1980 skipped all 3 paths, 1473 kept (oracle-correct per A-U9-2) BUT 2088-self pre-store persists (same-key; BED-QPS blocks s07 flip).
- s08: 2927 keeps 209 (329 KD-skipped; port tip evicted it -> src+1 take shape) + 3959 skips 494-self (oracle-correct, no-pre-store). +1-len leg blocks flip (oracle len4 vs port len3, same-d 286). CONVERGING.
- s14/s15: zero movement (finder-miss/duel legs, NOT diff-key-keep; Q3/Q4 ask memo).

## 2. gates (knob-off tree = ship state)

- build 0 warn; root test ROOT-TEST-GREEN; port unit all pass fail=0 (xfails pre-existing); smoke e05 1232/0 PASS (Makefile target; per-sel x4 deferred to ship wave since no ship).
- full battery evidence: tmp/f2c/full-keyed/findings.jsonl (59) + full-keyed.log; pins tmp/f2c/f2c_pins.py.

## 3. mailbox (quota: 3 Qs filed)

- Q-lane-4-3 (H-KEYED-STICKY trial spec + BED-KA status) + Q-lane-4-4 (s15 duel handoff) + Q-lane-4-5 (leg-D falsify + narrowing bed: s04-n255 overwrite datum vs s09-n65536-sparse keep datum). no answers yet at commit; rechecked <=15min.
- consumed: A-lane-4-1 (key-gate DEAD, stays reverted, no re-attempt) + A-lane-4-2 (0/5 relax; cell routing: s08/s14 HERE trialed, s15 W, s01/s10 U9-merge) + A-U9-2 (synthesis 16/16 PENDING BED-KA; s07 pair) + A-U7-1 (SS2-open clause) + A-F1-1/2 (read; U9/F1-owned, not applied here).
- PARTIAL-lane-4 touched; CLAIM-lane-4 removed at end.

## 4. findings for parent/merge3

- worktree shipped with UNCOMMITTED U9 hunk (reverted, not mine): while present it faked 3 IDENTs (s01/s10/s12-n4096). datum: U9 hunk applies clean on 3f9d881b and heals those 3 (merge3's setdiff will confirm).
- leg-D keeps code as OPT-IN-OFF (U7-NOA2 precedent): narrowing needs memo's s04-n255-overwrite vs s09-keep discriminating bed (Q5). no narrowed retry this wave.

## 5. repro

git worktree list # tmp/wt-lane-4 lanes/lane-4
make -C tmp/wt-lane-4/port -j4 # 0 warnings
python3 tmp/wt-lane-4/tmp/f2c/f2c_pins.py # trio IDENT both; s08/s07/s16 EVO; 0 flips
LZMESH_F2_KEYED=1 python3 port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe --port tmp/wt-lane-4/port/port_cli --out <dir> --seeds 17 --seed-offset 0 --selectors e00,e01,e05,e09 --tier full # 59 = 55 +5 -1
