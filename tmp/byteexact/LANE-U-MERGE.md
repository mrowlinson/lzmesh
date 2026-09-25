# LANE-U-MERGE (wave-Q batch-A: U1+U2+U3+U4). verdict: 5 flipped, NEW 0. ship.

branch lanes/u-merge @ tmp/wt-u-merge. base lanes/lane-4 @ 8e168145.
merges: ccbd295b U1 e01 (e15c5f6c) + cbf4482b U2 e05ship (95a87f97) +
247b1189 U3 e09res (c6e4d28f incl LANE-U3.md backfill) +
6979046c U4 e05pads (cf93221e). conflicts: 0 (all ort auto-merge).
skipped: none (0 red/uncommitted; U1 worktree has untracked port/results/
build output only).

## 0. score

- full-4sel (12784 cells, seeds 0/16/17): 85 -> 80, all ENC_DIFF (640s).
- healed EXACTLY 5: U2 s14-n65537-sparse e05 + s12-n262144-sparse e05;
  U3 s10-n63 e09; U4 s12-n1024-sparse e05+e09. U1 0 flips (takes-only).
- NEW 0 triple-proven: merged subset of u2-83, u3-84, u4-83 fail sets
  (lanes each NEW-0 vs base; tmp/umerge/setdiff.py).
- EVO 4, all lane-owned: s07-n4095 e01 plen 2107->2131 (=oracle, U1 takes
  1->9); 3 e09 byte-identical to U3 own run (U3 documented EVO-3).
- holdout seeds17-20 (3008 cells): 16 -> 16 NEW 0, set-identical to u3/u4
  holdouts; merged byte-identical to u3 holdout all 16 (1 EVO vs u4 =
  U3-owned s18-n65536 e09).

## 1. gates

- build 0 warn; unit 41+152 PASS 0 fail; smoke e00/e01/e05/e09 +
  determinism/garbage/empty PASS; ROOT-TEST-GREEN.
- mailbox: no questions filed (mechanical merge, no cells bedded);
  answers/ rechecked, none for u-merge.

## 2. repro

git worktree add tmp/wt-u-merge lanes/u-merge
make -C tmp/wt-u-merge && make -C tmp/wt-u-merge test
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-u-merge/build/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
holdout: same with --seeds 4 --seed-offset 17
evidence: tmp/umerge/{full,hold,setdiff.py} (main checkout, uncommitted)
