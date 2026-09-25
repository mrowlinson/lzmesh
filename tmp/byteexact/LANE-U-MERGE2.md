# LANE-U-MERGE2 (wave-R batch: U5+U6 on wave-Q base). verdict: 3 flipped, NEW 0. ship.

branch lanes/u-merge2 @ tmp/wt-u-merge2. base baa9db60 (wave-Q U-merge, full 80).
merges: c652d604 U5 e05res re-verified (c17260c4: LANE-U5R 80->78 NEW 0) +
b396e1ff U6 e09res G1-margin (fc8d1241: 22-line margin pass, no prior
re-verify commit; verified by delta here). conflicts: 0 (ort auto-merge;
U5 hunks ~12463-13071, U6 hunks ~1336-1419, no overlap).
skipped: none (0 red). batch-A prior-result refs carried no hashes/status
(8 bare acks), so status re-derived from repo: U5 green per LANE-U5R,
U6 green per healed-vs-u5r delta below.

## 0. score

- full-4sel (12784 cells, seeds 0/16/17): 80 -> 77, all ENC_DIFF (625s).
- healed EXACTLY 3 vs base: U5 s05-n1025-sparse e05+e09; U6
  s12-n50-alphabet e09. healed vs u5r-78 exactly the U6 cell.
- NEW 0: merged fail set subset of base-80 and of u5r-78.
- EVO 0 vs base (all 77 shared cells byte-identical p_sha).
- probes pre-run: s05 e05/e09 + s12-n50 e09 all oracle-IDENT.
- holdout seeds17-20 (3008 cells): 16 -> 16 NEW 0, set-identical, EVO 0.

## 1. gates

- build 0 warn; unit 41+152 PASS 0 fail; smoke e00/e01/e05/e09 +
  determinism/garbage/empty PASS; ROOT-TEST-GREEN.
- mailbox: no questions filed (mechanical merge); answers/ rechecked,
  none for u-merge2 (U5/U6 answers pre-existing).

## 2. repro

git worktree add tmp/wt-u-merge2 lanes/u-merge2
make -C tmp/wt-u-merge2 && make -C tmp/wt-u-merge2 test
python3 tmp/umerge2/probe.py
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-u-merge2/build/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
holdout: same with --seeds 4 --seed-offset 17
evidence: tmp/umerge2/{full,hold,probe.py} (main checkout, uncommitted)
