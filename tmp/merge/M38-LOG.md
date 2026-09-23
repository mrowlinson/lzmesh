# M38-LOG — H4 merge (lane u7 FIX-LIVE → port) + FULL proof

Role: merge engineer M38. BIG: H4 → port + FULL proof.
Wall: sibling ONLY. No commits (parent commits). Storm guard: flush after EACH stage.

Baselines (pre-merge, verified):
- Lane (u7 FIX-LIVE): `tmp/impldec/lzmesh_dec.c` 1928 lines,
  sha256 `ae4a7e46fcae55d8edd9ac931cb8e33c64f4b7cd495a963df9d8424a04bae36f`
- M36: `tmp/impldec/u6y_work/dec_m36.c` 1879 lines,
  sha256 `be43628b6a3633eebe35023c7b5cf9665e192b1d411c8dc3bb7465270f106aa2`
  (== PINSET-R12 freeze)
- Port pre-merge: `tmp/portrepo/src/lzmesh_dec.c` 1879 lines,
  sha256 `2724056c5837f9d1f58f049fcc0a2a9b14578ee93581440c222039ffc89bc912`
- Lane-vs-M36: EXACTLY 1 hunk @@ -599,6 +599,55 @@ (+49/-0), H4 at lane L602-650.
- Port-vs-M36 pre-merge: 1-line COMMENT-ONLY diff at L1317
  (`lit rejects (C18), match clamps` vs `both callers reject (lit C18, match C16-class)`).
  Pre-existing port-tree deviation, NOT touched by M38 (zero-other-edits rule).
  => Post-merge freeze diff-vs-M36 expectation: H4 (+49/-0) + that 1 comment line.
- H4 anchor in port (`return (nn != 1) ? ...` L600 + FLUSH9 comment L602):
  byte-identical to M36 anchor, unique occurrence. Insertion point: after port L601.

## FLUSH1 — PORT (H4 byte-exact) GREEN
- Applied: lane L602-650 (49 lines) inserted after port L601, zero other edits.
- Port-vs-lane H4 region (L602-650): cmp IDENTICAL.
- Port post-merge: `tmp/portrepo/src/lzmesh_dec.c` 1928 lines,
  sha256 `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`
- Port-vs-lane FULL diff: ONLY L1366 (pre-existing comment, untouched by M38).
- Port-vs-M36: 2 hunks: @@ -599,6 +599,55 @@ (H4 +49/-0) + @@ -1314,7 +1363,7 @@
  (pre-existing 1-line comment, shifted +49). No other delta.

## FLUSH2 — UNIT/SMOKE GREEN
- `make unit` (M38, -O2): exit 0, 34/34 binaries, pass=933 fail=0 (exact),
  xfail=21 xpass=6, warnings=0. m31-q1-gate 20/0 + m31-q1-skip 17/0 (H4 breaks
  no Q1 pins); m24-e2a-tail 18/0 + m24-u6q-dec 19/0 (u7 gap-1 closable port-side).
- `make smoke` (battery, oracle_probe+port_cli): verdict PASS, 1232 cells,
  0 fail_cells, 76.2s. (results/smoke/ refreshed by the run.)
- Both redrive trees from M38 source (redrive_r12.c + port dec, -O2, indep
  builds): m38_live + m38_recon, warnings=0/0.
- Smoke both trees: R7R1-29 all-accept (rets 50..100, zero 0s, identical
  distribution live/recon); REV-8 (vec-r12 v01-v08) 8/8 refuse both trees.
- Work dir: tmp/merge/m38work/ (logs, bins, proof outs). Frozen testlane
  binaries untouched (no rebuild of redrive_live/recon).

## FLUSH3 — R7R1-29 byte-exact vs oracle CLI GREEN
- 29/29: oracle (portrepo oracle_probe, rc0, len==n) == m38_live (ret==n,
  bytes==oracle) == m38_recon (ret==n, bytes==oracle) == port_cli (rc0,
  bytes==oracle). n parsed from in-wall filenames (u7_work/r7r1/).
- Proof: tmp/merge/m38work/proof_r7r1.py, exit 0. Zero forbidden contact
  (no fullbattery/oraclecache; oracle via in-wall libcompression probe).

## FLUSH4 — ANTI-REGRESSION (port-side) GREEN (*2 gaps, out-of-wall)
Scorer: score_m38.py = committed score_r12.py with EXACTLY 3 line swaps
(OUT->m38work/outpin, LIVE->m38_live, RECON->m38_recon); all 124 pins from
in-wall vec-r12; frozen testlane out/ + binaries untouched.
- REV-8: 8/8 refuse 0/0 both trees (B1 v-pins); v01 sha b6dd3957... verified
  vs PINSET-R12 table. Zero reopen.
- Q8-census-30: 18/18 pins refuse 0/0 both trees (B1 r-pins), covering the
  pinned 30 oracle refuse legs. Q12-CC-accept / Q8-refuse honored.
- CC: B2a 36/36 (6 replicas byte-exact + 29 twin-agree + accept-set exact
  [2,3,4]) + B2b 24/24 (6 replicas byte-exact + 13 twin-agree + accept-set
  exact [18,19,20] + u20==D1-exact + 3x acclen-45B).
- PINSET-124: 90/90 OK, 0 FAIL, exit 0 (B1=26 B2a=36 B2b=24 B3=4).
  U18 cap31 out-sha 7fe76d37...414a81 matches pin; u18 bin sha matches pin.
- m24 (port-side): test_m24_e2a_tail 18/0 + test_m24_u6q_dec 19/0, fresh rerun
  => u7 gap-1 CLOSED.
- ACC51-352 (bonus, u7 parity): 352/352 accept-exact both trees, bytes equal.
- R10-47: GAP — vectors in tmp/impldec/u6x_redrive/valid (other lane,
  out-of-wall); mint_b1 route needs tmp/queryprobe/q8 + u6y vec (also out).
  Mitigation: ACC51-352 + R7R1-29 + CC-96 valid-decode legs all green.
- floors (Q13 F1/F2/F3 9/9): GAP — vectors in Q13 record (out-of-wall).
  (u7 carried no floors leg either; never in-wall for this line.)

## FLUSH5 — TWOBUILD (rig.sh on M38) GREEN
- `sh tmp/twobuild/rig.sh tmp/portrepo`: exit 0, VERDICT a=PASS b=PASS.
- Gate (a) unit: TC-A(-O2) make_exit=0 pass=933 fail=0 warnings=0;
  TC-B(-O0) make_exit=0 pass=933 fail=0 warnings=0. Equal + zero-fail.
- Gate (b) cli-bytes: cells=194 enc_match=194 dec_match=194 self_ok=194
  fails=0 (A==B incl. SELF roundtrip both).
- Hashes: 141 lines recorded in tmp/twobuild/hashes.txt (not gated, per rig).
- One-vendor note: single toolchain (Apple clang 21.0.0), two opt levels
  (-O2 vs -O0) — toolchain-diversity leg, not two-vendor; no cross-vendor
  claim. Rig overwrote its own build-A/B + logs under tmp/twobuild/ (its
  designed scratch, mandated by this stage).

## FLUSH6 — FREEZE + VERDICT
Freeze (M38, PINSET-R12 §Freeze format):
- `tmp/portrepo/src/lzmesh_dec.c` 70901 B / 1928 lines
  sha256 `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`
- diff-vs-M36 (unified, sha256 `98758962014afd68ffd98513faf02151b98d9c3cdfdb1d802686753f7f3daf9f`):
  EXACTLY 2 hunks: @@ -599,6 +599,55 @@ (H4 +49/-0) + @@ -1314,7 +1363,7 @@
  (pre-existing 1-line comment, pre-merge port-tree state, shifted +49).
  Non-H4 code untouched by M38 (port-vs-lane FULL diff = L1366 comment only;
  c19 region + all other code byte-identical lane-vs-port).
- Build log: `-std=c11 -Wall -Wextra` zero warnings on -O2 (unit+port_cli),
  -O0 (unit), and both m38 redrive trees. (Not a git repo: no commit hash;
  no commits per brief — parent commits.)
- Single-freeze note: unit/smoke/R7R1/PINSET/ACC51/twobuild ALL ran under
  M38 sha 549d27ab... (no source edit after FLUSH1; port_cli + m38 trees
  built from it).

## VERDICT — MERGE-CLEAN
H4 ported byte-exact (H4 region cmp-identical lane-vs-port); every in-wall
proof green with zero flips/drift: unit 933/0 on BOTH opt levels, smoke PASS
1232/0, R7R1-29 4-way byte-exact, PINSET-124 90/90 exit 0, REV-8 8/8 refused,
Q8-census 18/18 (30 legs) refused, CC accept-sets exact + replicas byte-exact,
ACC51-352 352/352, m24 37/0 (u7 gap-1 CLOSED), twobuild PASS/PASS. No
REVERT-shape signal anywhere (no unit break incl. m31 Q1 pins, no pin flip,
no byte drift, no warnings). Gaps carried (both out-of-wall vector
unavailability, NOT failures): (1) R10-47 (u6x_redrive/valid + queryprobe
route forbidden; mitigated by ACC51/R7R1/CC valid-decode legs); (2) Q13
floors 9/9 (Q13 record forbidden; u7 never had this leg either).
