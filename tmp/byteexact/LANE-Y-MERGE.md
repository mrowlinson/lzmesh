# LANE-Y-MERGE (wave-Y parent landing: y-merge9 onto lane-4). verdict: 6 flips pure union, NEW 0. ship.

base lanes/lane-4 @ fa75992e (M1Y memo-only; port/ == c64ea926 53fc823d).
merge: 668cd6cc (lanes/y-merge9: e01quad-2 + e09finder-4 finder-rooted;
s07small bed-only; divexp falsify-only; consume replicate+falsify-3).
0 conflicts.
NOT merged: 040e9f6f divexp (experiment by design; verdict DIV FREE,
price +2B s07-n4095 — wave-Z input, owner-visible).

## 0. score (parent fresh builds, default env, base tmp/verify-x/m8 16/7)

- m9-full (12784): 16 -> 10, NEW 0, all ENC_DIFF. healed s04-e01 +
  s07-e01 + s05-e09 + s09big-e09 + s14-e09 + s15-e09 (exact union).
  byte-identical to filed findings (sets + p_sha).
- m9-hold (3008): 7 = 7, NEW 0, all ENC. EVO 2 (s17/s18 e01).
- EVO 2 full (s12/s13 e01) + EVO 2 hold, ALL lane-SAME CONV byte-exact
  vs quad finals; 0 LAT 0 DIV 0 interaction.
- landing port/ tree == merge-9 port/ tree (b04380d0): verified battery
  transfers exactly, no re-run.

## 1. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 8/8 + comp-roundtrip 90/0
  (xfails pre-existing).
- evidence: tmp/verify-y/{m9-full,m9-hold,filed-*} (main checkout).

## 2. repro

git worktree add --detach tmp/wt-verify-y-land fa75992e
git merge --no-commit 668cd6cc && git commit  # 0 conflicts
test port/ tree: git rev-parse HEAD:port == 668cd6cc:port  # must match
make -C <wt>/port -j4 && make -C <wt>/port unit
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port <wt>/port/port_cli --out <dir> --seeds 17 --seed-offset 0 \
  --selectors e00,e01,e05,e09 --tier full  # 10 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 7=7 NEW 0
