# LANE-MATRIX-PINREFRESH (tree-pin refresh P29 -> R2)

- Base: lanes/lane-4 @d8726b6d (R2 shipped). Tip verified, no drift.
- Local-only lane. NO Air contact. No timing claims — pin refresh only.
- No port/ functional edits. port/src, port/include, port/tests untouched.

## Numbers

- EXPECT_SHA: d8726b6dd82e56849ae8c52fad1ca491b39174c3 (was e4d30839e8c0e2c74acb8fe3dfb1eb6dd2450965)
- EXPECT_ENC_MD5: 1cdcc2a9b40b887fc708a349277070c0 (was 2771cff648f03f940525e843dffd726f)
- EXPECT_DEC_MD5: dcfcb8832355526a13479aca8427e1a4 (was 84c00b6ba2f2c9ed4f0fb5f33b1d3738)
- Build: `make matrix-bins` from worktree rc=0 (bench/abench/encdump all link).
- Pin source: `md5 -q` on worktree port/src bytes (blobs 61db57be / b5924705,
  verified == lanes/lane-4 committed blobs before reading).

## Proofs

- (a) Harness diff = pin lines ONLY: 5+/5- on lines 45-47,49-50
  (EXPECT echo x3 + md5 check x2); line 48 display + line 51 TREE-PIN-OK
  untouched; `git diff --name-only -- port/` = air_matrix.sh alone.
- (b) Local pin-check: exact lines 48-51 evaled from the edited file with
  P=<worktree>/port -> prints both R2 md5s + TREE-PIN-OK, rc=0.
  Stale P29 pins correctly reject R2 bytes (both). No Air job run.
- (c) Independent recompute: python3 hashlib.md5 agrees on both files
  (enc 1cdcc2a9... / dec dcfcb883...).

## Files (branch lanes/matrix-pinrefresh)

- port/bench/air/air_matrix.sh — pin lines only (EXPECT_SHA + 2x md5 echo/check).
- tmp/byteexact/LANE-MATRIX-PINREFRESH.md — this report.
- Build outputs (liblzmesh.a, *.o, bench/abench/encdump) are git-ignored,
  not committed.
