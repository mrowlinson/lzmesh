# LANE-U5R (wave-R: U5 re-verify on wave-Q base). verdict: 2 fixes hold, NEW 0. ship.

branch lanes/u5-e05res @ tmp/wt-u5-e05res. merge 46ce0afd (baa9db60 into
5c5012db). conflicts: 0 (ort auto-merge). merged diff baa9db60..HEAD ==
U5 119+/92- exactly (211 lines, lzmesh_enc.c only).

## 0. score

- full-4sel (12784 cells, seeds 0/16/17): 80 -> 78, all ENC_DIFF (794s).
- healed EXACTLY 2: s05-n1025-sparse e05 + e09 (U5 pair, NEW 0, EVO 0).
- holdout seeds17-20 (3008 cells): 16 -> 16, set-identical, EVO 0 (172s).
- slice 13: 2/13 IDENT (s05+s12 e05); s05/s12 e09 IDENT probe.

## 1. gates

- build 0 warn; unit 41+152 PASS 0 fail; smoke x4 + determinism/garbage/
  empty; ROOT-TEST-GREEN.
- mailbox: no questions (mechanical re-verify); answers/ rechecked, none new.

## 2. repro

make -C tmp/wt-u5-e05res && make -C tmp/wt-u5-e05res test
python3 tmp/u5/u5_slice.py
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-u5-e05res/build/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
holdout: same with --seeds 4 --seed-offset 17
evidence: tmp/u5r/{full,hold} (main checkout, uncommitted)
