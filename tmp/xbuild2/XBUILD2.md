# XBUILD2 — cross-build level-behavior verifier (3 Apple builds)
Style: terse fragments. 36/36 cells SAME across builds. 0 DIFF.
Date: 2026-09-16. Operator: cleanroom-re xbuild2. No commits.

## Builds (own acquisition, XBUILD recipe)
- host macOS 27.0 26A428 arm64: no standalone file (cache-only;
  `ls /usr/lib/libcompression.dylib` = absent). dlopen explicit path resolves
  via host dyld cache, UUID C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50.
- b265 iOS 26.5 sim 23F77 (Pal gen): standalone 961088 B,
  sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e,
  UUID FB37CBA8-EE5B-3937-91D0-6CB3112F7D7F. Matches XBUILD bytes.
- b270 iOS 27.0 sim 24A434 (Msh gen): no standalone (only sim shared cache
  2043297792 B + .01 1786019840 B). Tested via cache bytes under 27.0 root,
  UUID C189795A-010B-3A19-A300-E1925AA9F62D. Matches XBUILD UUIDs.
- Route: own harness (xharness-host macOS + xharness-sim IOSSIMULATOR SDK 27.0),
  explicit-path dlopen /usr/lib/libcompression.dylib, DYLD_ROOT_PATH per sim root,
  dlsym 4 entry points. DYLD_PRINT_LIBRARIES proves deps resolve inside each
  root; host cache untouched for sim cells. Inputs own (gen.py seeds fixed).

## Smoke (anchor to XBUILD prior art)
- A*100 E05 all 3 builds: 23B sha 6f123198315fb3fe...75fea,
  bytes `01 64000000 0c00 0c00 41 07 5a 4900 0100 0100 0100 0000 ff`.
  = XBUILD smoke byte-identical. SAME.

## (a) L9-vs-L5 differ replay — 11/11 AGREE on differ verdict, SAME bytes per sel per build
Within-build E05-vs-E09 (out bytes + delta; sha full in table):
(deltas identical on host/b265/b270; cross-build bytes SAME every cell)

| input | E05 out | E09 out | delta | verdict x3 | E05 sha16 | E09 sha16 |
|---|---|---|---|---|---|---|
| textwords64K | 16748 | 16717 | -31 | DIFFER AGREE | e02b231d5cbc | 872fa2b130ce |
| textwords256K | 64538 | 64449 | -89 | DIFFER AGREE | ee8f36565f45 | 0edbc7aeaf85 |
| code64K | 25601 | 25477 | -124 | DIFFER AGREE | 053a458e7c88 | 9d3d95596195 |
| code256K | 99739 | 98767 | -972 | DIFFER AGREE | 9b1766c8932c | 125dd4e8c1af |
| sparse256K | 2695 | 2695 | 0 | IDENT AGREE | 6fab901b8ab2 | 6fab901b8ab2 |
| sparse1M | 10429 | 10429 | 0 | IDENT AGREE | 56d6c5aaaeb0 | 56d6c5aaaeb0 |
| alpha2_64K | 11396 | 11390 | -6 | DIFFER AGREE | c71ebde66b82 | 054b00341208 |
| alpha4_64K | 19870 | 19781 | -89 | DIFFER AGREE | fc36964d88e2 | 48fa1c69cacc |
| alpha8_64K | 30387 | 29982 | -405 | DIFFER AGREE | 2d9bdd004481 | efdfb019e215 |
| alpha16_64K | 38054 | 37977 | -77 | DIFFER AGREE | 47b30164cd5b | 39dbecb1bd60 |
| alpha32_64K | 42734 | 42736 | +2 REGRESS | DIFFER AGREE | 7e6ffeedcd51 | 0694255066fe |

Shapes: 9 DIFFER = small parse shifts (splits +-30..500B, counts +-1..40);
code256K nb 6v5 (block-count differs, all builds); alpha2 blk0 mode f0412v0492
(all builds); alpha32 E09 2B WORSE all builds (regress reproduces cross-build).
2 IDENT (own sparse = zeros+sparse inserts, single-block, E09==E05 bytes).
ENCPERF-pattern note: own inputs differ from ENCPERF hunt inputs (own seeds),
so ENCPERF deltas (-14..-423, sparse DIFFER) not expected to match numerically;
what replicates: 9/11 differ incl. alpha8 biggest win + alpha32 regress, all
with small-parse-shift shapes. Cross-build verdict: SAME every cell.

## (b) Level-census spots — 6/6 SAME across builds
| input | sel | out | nb | shape0 | verdict |
|---|---|---|---|---|---|
| text100 | E00 | 106 | 1 | R100 | SAME (sha e9bb578d...) |
| text100 | E05 | 70 | 1 | C100/69/f0208/t1n2l41d1 | SAME (sha 8bcb6e95...) |
| text100 | E09 | 70 | 1 | C100/69/f0208/t1n2l41d1 | SAME (E09==E05 bytes) |
| mixed1M | E00 | 842295 | 19 | C16385/13229/f000a/t1n5l16385d0 (t1/lit=ds/d0 all) | SAME |
| mixed1M | E05 | 264485 | 6 | C60844/16308/f0090/t32n99l16140d24 | SAME |
| mixed1M | E09 | 264485 | 6 | identical to E05 all 6 blocks | SAME (E09==E05 bytes) |
text100 E00 106B + E05/E09 70B = XBUILD (f) byte-identical (sha e9bb..., 8bcb...).
E00 = literals-only 19 blocks; E05/E09 match blocks identical to each other here.

## (c) Knees — 5/5 SAME bytes+shapes across builds (ns noted, NO verdict)
| input | out | nb | shapes | host min | b265 min | b270 min |
|---|---|---|---|---|---|---|
| mixed1K | 116 | 1 | C1024/115/f0002/t7n11l69d6 | 20us | 107us | 95us |
| mixed8K | 124 | 1 | C8192/123/f0002/t8n16l70d7 | 47us | 116us | 94us |
| mixed16K | 4517 | 1 | C16384/4516/f0000/t9n26l4443d8 | 98us | 103us | 114us |
| mixed64K | 16946 | 2 | C60844/16308/f0090/...;C4692/637/f0000/... | 102us | 179us | 286us |
| mixed256K | 66500 | 3 | C60844/16308; C130547/32508; C70753/17683 | 307us | 528us | 421us |
K1 (fixed overhead): 1K->16K perB collapses all builds (same block verdict: 1 COMP).
K2 (block steps): 64K nb2, 256K nb3, identical splits all builds.
K3 (content): 8K->16K out 124->4517 (first rand chunk enters, 36x, still 1 blk).
Timing: sim 1.5-5x slower than host on small inputs; noisy box; excluded by
brief (bytes only). No timing verdict taken.

## (d) Threading — single-thread verdict holds all 3 builds
mixed8M (8388608 B) E05/E09, sampler = tight task_threads loop on own process:
| build | sel | out | nb | enc_min | base | max | verdict |
|---|---|---|---|---|---|---|---|
| host | E05 | 2112499 | 36 | 13207us | 1 | 2 | SINGLE (2 = main+sampler) |
| host | E09 | 2112499 | 36 | 15598us | 1 | 2 | SINGLE |
| b265 | E05 | 2112499 | 36 | 9774us | 1 | 2 | SINGLE |
| b265 | E09 | 2112499 | 36 | 13121us | 1 | 2 | SINGLE |
| b270 | E05 | 2112499 | 36 | 10186us | 1 | 2 | SINGLE |
| b270 | E09 | 2112499 | 36 | 18001us | 1 | 2 | SINGLE |
E05==E09 bytes on 8Mmix (sha 1069f434...). No worker threads at any build/size.

## Scratch sizes — identical all builds
E00 323468 / E01 n/a / E05 1388428 / E09 8728460; dec 65536 x4. All 3 builds.

## Global
108 runs (36 cells x 3 builds): rt=1 all, det=1 all, walk-ok all.
36/36 cross-build SAME (bytes+sha+nb+shapes). 0 DIFF.

## Files
- XBUILD2.md (this), CHECKPOINT.md, RESULTS.csv (108 rows), log-host.txt,
  log-b265.txt, log-b270.txt, xharness2.c, xharness-host, xharness-sim,
  gen.py, walk.py, run.py, inputs/ (20), out/ (108), vec/ (smoke).

## Unresolved
- U1: ENCPERF hunt inputs not reproduced (own seeds; sibling gen unreadable by
  wall). Deltas differ numerically from ENCPERF; differ-pattern replicates.
- U2: b270 tested via sim-cache bytes (no standalone exists); same limitation
  as XBUILD U1. UUID + DYLD log recorded.
- U3: timing compared informally only (brief excludes verdicts); no quiescent-box
  rerun; sim-vs-host ns gaps are harness/platform overhead, not codec findings.
- U4: E01 not probed (brief: E00/E05/E09 only). E01-vs-E05 split untested xbuild.
- U5: thread sampler single-shot per cell (1 encode + 1 decode); no 18-rep
  retest like ENCPERF (e). Verdict unanimous 6/6, low risk.
