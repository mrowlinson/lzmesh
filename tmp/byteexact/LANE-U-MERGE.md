# LANE-U-MERGE (wave-U parent merge: u-pins + u-e09bulk onto lane-4). verdict: 1 flip (heads redundant), NEW 0. ship.

base lanes/lane-4 @ d413b46c (full 33, holdout 8).
merges: f04813cf (lanes/u-pins: C2EMPTY legA remove) + f9bd29e4
(lanes/u-e09bulk: J5-h3 arm-1 remove). content conflict in
lzmesh_enc.c i5_span (1 hunk): SAME arm, same predicate — resolved to
pins side (evidenced: LANE-U-PINS.md + committed findings); e09bulk
dropped as redundant (port-only, no findings).

## 0. score (parent fresh builds, default env, base tmp/verify-t/merged 33/8)

- heads first-hand: pins-full 33->32 (s03-n262144 e09, NEW 0, all ENC);
  e09-full 33->32 (SAME cell, NEW 0, all ENC); behaviorally IDENTICAL
  (same 32-set, same p_sha all cells). pins-hold + e09-hold 8=8 NEW 0.
  builds 0 warn both.
- merged-full (12784): 33 -> 32, NEW 0, all ENC_DIFF. healed s03-n262144
  e09 (EVO-converging under wave-T, pushed over). EVO 1: s06-n65536 e09
  (converging, carried).
- merged-hold (3008): 8 = 8 set-identical, NEW 0, all ENC.

## 1. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 2/2 + comp-roundtrip 90/0
  + boundary 64/0 + framing 18/0 + e00-vectors 4/0 (xfails pre-existing).
- evidence: tmp/verify-u/{e09,pins,merged}-{full,hold}/ (main checkout).

## 2. repro

git worktree add --detach tmp/wt-verify-u-merge d413b46c
git merge --no-commit f04813cf && git commit (clean)
git merge --no-commit f9bd29e4  # 1-hunk conflict, same arm
git checkout --ours -- port/src/lzmesh_enc.c && git commit  # pins side
make -C tmp/wt-verify-u-merge/port -j4 && make -C tmp/wt-verify-u-merge/port unit
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-verify-u-merge/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full  # 32 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 8=8 NEW 0
