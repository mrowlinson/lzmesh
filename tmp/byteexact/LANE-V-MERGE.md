# LANE-V-MERGE (wave-V parent merge: v-merge6 + v-consume onto lane-4). verdict: 10 flips pure union, NEW 0. ship.

base lanes/lane-4 @ 312890f5 (port/ == 40b0eb8f c6411058, memo-only on top).
merges: b3c8fb4a (lanes/v-merge6: e05trio-6 + e01bulk-1 + e09bulk-2 +
vpins-0, 3-hunk union resolved) + bd9128d1 (lanes/v-consume: L9 u21
newmatch-veto, s11-n257 e09; stale parent 40b0eb8f, port/ same).
conflicts: encoder clean; test_s3_padsim.c + manifest union-resolved
(HEAD one_case_sel kept + consume s11 fixture added; s3padsim 5/5).

## 0. score (parent fresh builds, default env, base tmp/verify-u/merged 32/8)

- heads first-hand: m6-full 32->23 (exactly the 9, NEW 0, all ENC,
  byte-identical to filed findings incl p_sha); con-full 32->31
  (s11-n257 e09, NEW 0, all ENC, EVO 0); m6-hold 8=8 NEW 0 EVO 2
  (s17/s18); con-hold 8=8 NEW 0 EVO 0. builds 0 warn both.
- merged-full (12784): 32 -> 22, NEW 0, all ENC_DIFF. healed exactly
  9+1 union (s00 e05+e09 twins, s02 e01, s05 e05, s07 e01, s08 e09,
  s09 e05, s09-n65536sp e09, s11-n4097 e01, s11-n257 e09).
- merged-hold (3008): 8 = 8, NEW 0, all ENC. EVO 2 (s17/s18, m6-owned).
- EVO 10, ALL m6=SAME byte-exact (consume contributes 0):
  s03/s04/s05/s07-n4095/s07-n65535/s09-n16384/s11-n4097/s12/s13/s15 e09.

## 1. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 5/5 (4 merge-6 + 1
  consume) + comp-roundtrip 90/0 (xfails pre-existing); full+hold above.
- evidence: tmp/verify-v/{m6,con,merged}-{full,hold}/ + filed/ (main).

## 2. repro

git worktree add --detach tmp/wt-verify-v-merge b3c8fb4a
git merge --no-commit bd9128d1  # encoder clean; test files conflict
test_s3_padsim.c: keep HEAD one_case_sel + add s11_want + main call;
manifest.txt: append vc-s11 block. commit.
make -C tmp/wt-verify-v-merge/port -j4 && make -C tmp/wt-verify-v-merge/port unit
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-verify-v-merge/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full  # 22 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 8=8 NEW 0
