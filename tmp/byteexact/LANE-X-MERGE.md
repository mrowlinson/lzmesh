# LANE-X-MERGE (wave-X parent landing: x-merge8 onto lane-4). verdict: 2 flips (1 full + 1 holdout), NEW 0. ship.

base lanes/lane-4 @ 45e33a6d (M1B memo-only; port/ == 8deb6b13 2296d774).
merge: 2025f7b1 (lanes/x-merge8: e01razor s03-e01 + s18-n128-e01 holdout
flip; TC2N x3 skipped red div-1; e09bulk falsified; consume bed-only).
0 conflicts.
NOT merged: dc7d85b5/a32fe080/f7b4b979 TC2N x3 (byte-identical findings,
17=17 NEW 0, EVO 8 with 1 DIV s07-n4095 2->4 — veto-narrow DEAD 3x).

## 0. score (parent fresh builds, default env, base tmp/verify-w/m7 17/8)

- m8-full (12784): 17 -> 16, NEW 0, all ENC_DIFF. healed s03-n16384
  e01 (razor gap-0 cell). byte-identical to filed findings.
- m8-hold (3008): 8 -> 7, NEW 0, all ENC. healed s18-n128 e01.
- EVO 2 full (s12/s13 e01, LAT sha-only same-lens) + EVO 1 hold
  (s18-n65536, LAT). 0 DIV.
- landing port/ tree == merge-8 port/ tree (497ac42f): verified battery
  transfers exactly, no re-run.

## 1. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 8/8 + comp-roundtrip 90/0
  (xfails pre-existing).
- evidence: tmp/verify-x/{m8-full,m8-hold,filed-*} (main checkout).

## 2. repro

git worktree add --detach tmp/wt-verify-x-land 45e33a6d
git merge --no-commit 2025f7b1 && git commit  # 0 conflicts
test port/ tree: git rev-parse HEAD:port == 2025f7b1:port  # must match
make -C <wt>/port -j4 && make -C <wt>/port unit
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port <wt>/port/port_cli --out <dir> --seeds 17 --seed-offset 0 \
  --selectors e00,e01,e05,e09 --tier full  # 16 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 7 NEW 0
