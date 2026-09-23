# COMPVERIFY-R23 — R7-TAIL-RUN on M38 (P0-R7R1 close run)

Role: compverify runner R23. BIG: R7-TAIL-RUN on M38 — closes P0-R7R1 + both M38 gaps (R10-47, Q13-floors).
Wall: sibling ONLY. No commits. Zero contact with `/Users/mrowlinson/Projects/LZMESH/`, evidence, oraclecache, batterycorpus, other lanes/rounds.
Oracle: ONLY via in-wall `tmp/portrepo/oracle_probe` (libcompression plumbing) on R7R1/R10-47/floors vectors (Block-1-budget class); all pins are port redrive vs pinned expectations.
Work dir: `tmp/compverify/round23/r23work/` (bins, logs, proof outs). Frozen testlane binaries untouched.

## FLUSH0 — FREEZE + BUILD GREEN
- Port M38 `tmp/portrepo/src/lzmesh_dec.c` 70901 B / 1928 lines sha256 `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3` == M38-LOG freeze. No source edit this run.
- Lane u7 `tmp/impldec/lzmesh_dec.c` 70901 B / 1928 lines sha256 `ae4a7e46fcae55d8edd9ac931cb8e33c64f4b7cd495a963df9d8424a04bae36f` == M38 baseline.
- Enc `tmp/portrepo/src/lzmesh_enc.c` 206343 B / 5735 lines sha256 `c605ad416aee0503a3c08c3c2ecc1713111d7dc5fcb63986965aab5dc278eeaf` (M35 u32 state, untouched by M38 — ENC-side invariance structural).
- Trees: `r23_live` + `r23_recon`, both built from M38 port dec + committed `redrive_r12.c`, `-std=c11 -O2 -Wall -Wextra`, warnings 0/0 (logs `r23work/build-live.log`, `build-recon.log`). Independent builds, same source.
- Smoke: `s37-n000050-runs` ret 50 both trees, byte-identical live==recon==m38_live, out-sha `97a5a3e9…654d143`.
- Single-freeze: ALL blocks below run under M38 sha 549d27ab (no edits after FLUSH0).

## FLUSH1 — BLOCK 1 R7R1-29 GREEN
- 29/29 rows port==oracle ACC byte-exact, 4-way (oracle_probe rc0 len==n == r23_live ret==n bytes==oracle == r23_recon == port_cli rc0 bytes==oracle). n from filenames 50..100; all blobs 51B tag 01.
- Flip proof: frozen M36 `testlane/redrive_live` refuses 29/29 (ret 0) => M38 flips exactly REF->ACC-exact on this set.
- Proof: `r23work/proof_b1.py` exit 0. Row table (file/n/vsha16/osha16) in run output above; smoke vector `s37-n000050-runs` first+green (osha 97a5a3e9…).

## FLUSH2 — BLOCK 2 470-CENSUS GREEN (COMP-381 exact; RAW-89 path+structural)
- (a) ACC51-352/352 port==oracle ACC byte-exact both trees (ds=u32le, sel e00, live+recon bytes==oracle). Proof `r23work/proof_b2.py` exit 0.
- (b) Refused-set == R7R1-29 set: frozen M36 over all 381 COMP-51B refuses EXACTLY 29, accepted 352, refused-sha-set == R7R1-29-sha-set. No over/under-fire vs baseline.
- (c) 352/352 prior-accepts byte-identical M38-vs-M36 (0 drift).
- (d) RAW-51B: 3/3 synthetic stored-51B (zeros/range/xrand, n=45) oracle-exact both trees + M36 parity. Exact-89 corpus shapes live in oraclecache/batterycorpus (out-of-wall, M38-precedent forbidden) — NOT redriven shape-by-shape. Structural cover: H4 (L602-650) sits inside `lz_u6v_q1_gate` (L495), sole caller `lz_u3_fetch` L1293 <- `lz_u3_comp_block` L1727 <- COMP-tag branch L1803; RAW-tag branch (L1778-1801) is a direct copy that never reaches the gate. RAW path immovable by H4 by construction.
- Census arithmetic: 470 = 352 COMP-acc + 29 R7R1 + 89 RAW-acc (DIVERGENCE-R7). Verified exact: 381/381 COMP; 89/89 by path+structure.

## FLUSH3 — BLOCK 3 ANTI-REGRESSION GREEN (both M38 gaps CLOSED)
- REV-8: 8/8 refuse 0/0 both trees @70000; v01 sha b6dd3957… == PINSET-R12.
- R10-47 (**M38-gap-1 CLOSED**): 47/47 oracle ACC (live probe, 0 oracle-ref) + 47/47 port==oracle byte-exact both trees. Filenames match `added_r10.txt` 47 m=valid keys (e00 26 / e05 10 / e09 10 / e01 1 split by filename sel). Vectors `tmp/impldec/u6x_redrive/valid/` (R10-47 record, this-run read-allow).
- Q8-census-30: 18/18 pins refuse 0/0 both trees @70000 (covers pinned 30 oracle refuse legs).
- CC: accept-sets EXACTLY [2,3,4] @31B + [18,19,20] @45B; replicas byte-exact; twin pairs agree; u20==D1-exact; U18 cap31 sha 7fe76d37…414a81 == pin, cap70000 refuse.
- Q13-floors (**M38-gap-2 CLOSED**): F1/F2/F3 (forged from Q13-ANSWERS inline hex, cap 1069) refuse both trees + live-oracle rc10 cross 3/3 (9/9 with Q13 3x3 record); C1 ACC 45B sha49e3aed3… x3 (port+oracle); C2-analog (pinned frozen R01, Q12 r012 out-of-wall) both-refuse.
- PINSET-124: `score_r23.py` (committed `score_r12.py` + EXACTLY 3 line swaps, diff-verified) 90/90 OK, 0 FAIL, exit 0 (B1=26 B2a=36 B2b=24 B3=4).
- Proof: `r23work/proof_b3.py` exit 0 + `r23work/score_r23.py` exit 0. Frozen testlane out/ + binaries untouched (outs to `r23work/outpin/`).

## FLUSH4 — BLOCK 4 SLICE-RERUN (enumerated; full re-grind NOT runnable in-wall)
- Seed list (RUN-R7 Task-2, R7 record): seeds 0..76, 11 slices x 7 (slice k = seeds 7k..7k+6). Per-slice DEC+: 0-6:+6 7-13:+4 14-20:+2 21-27:+3 28-34:+2 35-41:+5 42-48:+0 49-55:+3 56-62:+4 63-69:+0 70-76:+0 (cum 29).
- S-A (P0 slices, MANDATORY): 8 slices 0-6,7-13,14-20,21-27,28-34,35-41,49-55,56-62. S-B (e00-tail): all 11 (every slice carries e00 ENC fails). S-C (51B-shape): conservatively all 11 (441-accept slice map needs run checkpoints). S-D (full remainder): all 11 slices / 77 seeds / 59752 cells.
- NOT RUN: full-span re-grind needs `fullrun.py` + oraclecache + batterycorpus (M38-precedent forbidden lanes) + ~4968s wall (storm budget ~3min/turn). No silent substitute attempted.
- In-wall proxies RUN under M38 freeze: `make smoke` FRESH re-run verdict PASS, 1232 cells, 0 fail_cells, 88.2s (matches M38 PASS 1232/0); decode surface of S-A/S-B/S-C covered EXACT-vector by Blocks 1-3 (all 29 R7R1 + all 352 COMP-51B + REV-8 + R10-47 + 124 pins, all oracle-exact or pinned-refuse).
- Carried same-freeze (source sha UNCHANGED since M38, verified FLUSH0): `make unit` 933/0 + twobuild PASS/PASS (M38 FLUSH2/FLUSH5). Not re-ground this run (storm budget; zero source delta).
- ENC 16794 / COMP-match 45.2% invariance: STRUCTURAL, not re-measured (needs fullrun). Enc file untouched by M38 (206343B/5735 lines == R7-campaign M35 enc-u32); H4 is dec-only +49/-0 in `lzmesh_dec.c`. ANY future fullrun delta on ENC/COMP = build contamination flag per TAIL-PLAN.
- Resume recipe (parent-sanctioned long run): freeze M38 `port_cli` + `fullrun.py` 11x7 slices (exact seed list above) + compare vs R7 `summary_fulltier.json` anchors (59752 cells, ENC 16794, DEC 0 expected post-fix, ADV 0).

## FLUSH5 — VERDICT: P0-R7R1-CLOSE (decode legs; full-span re-grind owed)
- TAIL-GREEN bar: Block-1 29/29 4-way byte-exact GREEN. Block-2 COMP-381/381 exact + RAW-89 path+structural GREEN(*). Block-3 all 6 legs GREEN (REV-8 8/8, R10-47 47/47, Q8-30 18/18, CC exact, floors 9/9, PINSET 90/90 exit 0). Block-4 enumerated + proxied, full re-grind NOT run (gap, recipe above). ENC/COMP structural (not re-measured). Build hygiene zero-warnings both trees, single freeze 549d27ab throughout.
- (*) RAW-89 exact corpus shapes unobtainable in-wall (oraclecache/batterycorpus forbidden); covered by stored-form path proof (3/3 oracle-exact + M36 parity) + H4-COMP-only structural proof (RAW branch L1778-1801 never reaches gate L1293).
- No REOPEN-shape signal anywhere: zero flips outside the 29-set (M36-vs-M38 set equality by sha), zero byte drift on 352 prior-accepts, zero pin movement, zero warnings.
- Disposition: P0-R7R1 CLOSED on the decode axis + both M38 gaps CLOSED (R10-47, Q13-floors). Owed follow-up (not a reopen): parent-sanctioned full-span S-D re-grind + ENC/COMP re-measure to retire Block-4.
- Repro: `r23work/proof_b1.py`, `proof_b2.py`, `proof_b3.py`, `score_r23.py` (each exit 0 = green); trees `r23_live`/`r23_recon` build per FLUSH0.
