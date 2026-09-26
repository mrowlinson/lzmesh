# LANE-W-MERGE (wave-W parent landing: w-merge7 onto lane-4). verdict: 5 flips pure union, NEW 0. ship.

base lanes/lane-4 @ 8f010cf3 (M1 memo-only; port/ == ea59f563 8e159cf8).
merge: 2b32d654 (lanes/w-merge7: w-pins-3 + w-e01bulk-1 + w-store-1,
w-e09bulk falsified 0-flip). 0 conflicts.
NOT merged: 4afa54ff (w-consume TC2-narrow: 22=22 NEW 0, EVO 8 with 2
DIV s07/s09 e09 — net-negative churn, carried to wave-X for rework).

## 0. score (parent fresh builds, default env, base tmp/verify-v/merged 22/8)

- m7-full (12784): 22 -> 17, NEW 0, all ENC_DIFF. healed s01-n100000
  e01 + s04-n1000 e01 + s06-n65536 e09 + s09-n16384 e01 + s16-n9999 e09.
  byte-identical to filed findings (sets + p_sha).
- EVO 13 (report msg said 17 — first-hand count 13): 12 CONV + 1 LAT +
  0 DIV. s04-n100000 e01 gap 8146->7; s03 e01 gap 81->0; s12/s13 e01
  gaps 322->89, 172->23.
- m7-hold (3008): 8 = 8, NEW 0, all ENC. EVO 4 (s17/s18 e01+e09 twins;
  synth said 2 — recount says 4 in filed data too, byte-identical).
- consume-full: 22 = 22 NEW 0, EVO 8 (6 CONV + 2 DIV) -> DROPPED.
- landing port/ tree == merge-7 port/ tree (edfaad2e): verified battery
  transfers exactly, no re-run.

## 1. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 6/6 (incl new w-s04n1000
  pin) + comp-roundtrip 90/0 (xfails pre-existing).
- evidence: tmp/verify-w/{m7,con}-{full,hold} + filed-*/ (main checkout).

## 2. repro

git worktree add --detach tmp/wt-verify-w-land 8f010cf3
git merge --no-commit 2b32d654 && git commit  # 0 conflicts
test port/ tree: git rev-parse HEAD:port == 2b32d654:port  # must match
make -C <wt>/port -j4 && make -C <wt>/port unit
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port <wt>/port/port_cli --out <dir> --seeds 17 --seed-offset 0 \
  --selectors e00,e01,e05,e09 --tier full  # 17 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 8=8 NEW 0
