# LANE-T-MERGE (wave-T parent merge: t-merge4 + t-consume onto lane-4). verdict: 17 flips (16 union + 1 interaction), NEW 0. ship.

base lanes/lane-4 @ f72afbb9 (port/ == 2563d62b c68a80d5, memo-only on top).
merges: eca5a344 (lanes/t-merge4: t-e05res-2 + t-e09res-4 + t-s06veto-1) +
1c551766 (lanes/t-consume: r0-win peek-store skip iff dist>19, 9 e09).
conflicts: 0 both (ort auto; hunks disjoint).

## 0. score (parent fresh builds, default env, base tmp/verify-s/head 50/13)

- heads first-hand: m4-full 50->43 (exactly the 7, NEW 0, all ENC); con-full
  50->41 (exactly the 9 e09, NEW 0, all ENC); m4-hold 13->11 NEW 0;
  con-hold 13->10 NEW 0. builds 0 warn both.
- merged-full (12784): 50 -> 33, NEW 0, all ENC_DIFF. healed 17 = 16-union
  + 1 EXTRA s01-n65535-alphabet e09 (positive interaction: EVO under BOTH
  heads — m4 6be0* converging + con 9a83* — combined = fixed).
- merged-hold (3008): 13 -> 8, NEW 0, all ENC. healed exactly 2+3 union
  (s20-n1025/s20-n32768 e09 + s18-n262144/s19-n100000/s20-n65537 sparse e09).
- EVO 4, ALL lane-SAME (byte-exact vs owning head): s03-n262144 e09 (m4),
  s05-n65537 e05 (m4), s09-n262144 e05 (m4), s06-n65536 e09 (con).
  interaction EVO 0 (s01 interaction resolved as FIX, not EVO).

## 1. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 2/2 + comp-roundtrip 90/0
  (xfails pre-existing); full+holdout above.
- evidence: tmp/verify-t/{m4,con,merged}-{full,hold}/ (main checkout).

## 2. repro

git worktree add --detach tmp/wt-verify-t-merge f72afbb9
git merge --no-commit eca5a344 && git commit (0 conflicts)
git merge --no-commit 1c551766 && git commit (0 conflicts)
make -C tmp/wt-verify-t-merge/port -j4 && make -C tmp/wt-verify-t-merge/port unit
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-verify-t-merge/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full  # 33 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 8 NEW 0
