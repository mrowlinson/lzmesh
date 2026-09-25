# LANE-F2 (wave-S ROUND-F1: U8 re-verify stacked on F1). verdict: 3 flipped, NEW 0. ship.

branch lanes/lane-4 @ 3f05b8c7 + cherry-pick -n 8cc78716 (U8 e09 L9-relax).
port: U8 hunks only (u8_relax helper + 2 n1-peek legs + M4 +2 leg); V1 padsim_v1 kept. conflicts: 0.
base: 3f05b8c7 F1 V1 re-verify (full 58, holdout 14). ae661f84-vs run also done (77->74 exactly trio, NEW 0, holdout 16=16; evidence tmp/u8/).

## 0. score

- F1-base validation (f1base-cli over umerge2-77): V1FIXED exactly F1's 19 (e05x10+e09x9, n409x sparse twins + s16-n64 e05-only), STILL 58.
- full-4sel (12784 cells, seeds 0-16): 58 -> 55, EXACTLY KEEP trio (s09-n47/s14-n53/s15-n53 e09), NEW 0, all ENC_DIFF (522.1s).
- slice still58: FIXED exactly trio; knob-off (LZMESH_U8_RELAX=0) FIXED 0 (causality); textlike46 NEW 0 both ways.
- holdout seeds17-20 (3008 cells): 14 -> 14 set-identical, NEW 0 (133.7s; vs umerge2-16: FIXED exactly V1 s20-n4097 twins, NEW 0).
- EVO 1 lane-owned: s06-n65536-alphabet e09 (parse reshape b-vs-p 2567B; ndiff-vs-oracle 19703->19695, converges; still DIV). hold EVO 0.
- U5 pair (s05-n1025 e05+e09) + U6 s12-n50 e09: IDENT (no regress). V1's 19: still fixed (no U8/V1 interaction).
- unit s3padsim: 2/2 PASS (V1 fire pin holds under U8). ae661f84 pin FAIL (byte 67) proven pre-existing at pristine ae661f84 (detached worktree, identical diff) -> U8 innocent; V1 rewrote pin.

## 1. gates

- build 0 warn; root test 41+152 PASS + CLI smoke + ROOT-TEST-GREEN.
- port unit: 971 pass 0 fail (xfails pre-existing).
- smoke e00/e01/e05/e09: 1232 PASS x4 (0 fail).
- full 58->55 EXACTLY trio NEW 0 (tmp/f2/full); holdout 14=14 NEW 0 (tmp/f2/hold).

## 2. mailbox

- filed QUESTION-lane-4-1 (keep-gate vs H-STICKY-NS discriminator) + QUESTION-lane-4-2 (U8-signature screen on 5 short e09 alphabet residue). no answers yet at commit.
- consumed: ANSWER-U6-1 (KEEP-quartet take-shapes, Q2 scoping) + ANSWER-U7-1 (Q1 narrowed/H-STICKY-NS/SS2-open, Q1 basis).

## 3. repro

git worktree add tmp/wt-lane-4 lanes/lane-4  # --force if root holds branch
make -C tmp/wt-lane-4/port -j4  # 0 warnings; strings port_cli | grep U8_RELAX
python3 tmp/wt-lane-4/tmp/f2/f2_slice.py  # stage1 V1 19/58 + stage2 trio + textlike NEW 0
U8OFF=1 python3 tmp/wt-lane-4/tmp/f2/f2_slice.py  # stage2 FIXED 0 control
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-lane-4/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
