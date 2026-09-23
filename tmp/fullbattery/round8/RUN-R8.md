# RUN-R8 — campaign run log (GRIND-R8-RUN, M38 DUT)

Role: grind runner R8. FULL 77-seed re-grind on M38 + ENC/COMP re-measure
(Block-4 S-D retirement per COMPVERIFY-R23 resume recipe).
Wall: sibling ONLY. No commits. Zero port-source reads (CLI + make +
ls/sha only). Write-allow: round8/ ONLY.

## FLUSH 1 — Task 1 + DUT-verify (DONE ~15:25)

DUT-verify answers (brief task 1):
- sha 549d27ab? YES — `tmp/portrepo/src/lzmesh_dec.c` 1928 lines /
  70901B, sha256 `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`
  == M38-LOG freeze == R23 FLUSH0. No source edit (sha verified BEFORE
  build and binary frozen AFTER build from same tree).
- unit 933/0? YES — `make unit` exit 0, 933 PASS / 0 FAIL (grep ^PASS
  933, ^FAIL 0), zero warnings. Log: unit.log.
- cache-audit 112/112? PENDING — verified live in slice 0-6 (harness
  slice-1 audit). R7 recipe audit scripts cloned.
- e00.zip present? YES — all 4 zips + manifest present in
  tmp/oraclecache/ (mtime 13:36, R7 regen set). NO regen needed.
  Sizes: e00 75195320 / e01 50429935 / e05 49211569 / e09 49150228 /
  manifest 11341775.

Task 1 (brief task 3, done same pass):
- Preconditions: M38 MERGE-CLEAN (M38-LOG) + R23 P0-R7R1-CLOSE on
  decode axis (29/29 4-way, 470-census, PINSET 90/90). HELD.
- Build: results/smoke/ backed up to round8/portrepo-results-backup/,
  then `make clean && make all` rc=0, zero warnings (-O2 -std=c11
  -Wall -Wextra). Build via make ONLY.
- Merge-state: M38. enc 5735 lines / 206343B sha c605ad41... (M35 u32,
  untouched by M38) + dec 1928 lines / 70901B sha 549d27ab... (M36
  u6x + M38 H4 +49/-0 + pre-existing 1-line comment). Matches
  M38-LOG + R23 FLUSH0 exactly.
- Gates: `make unit` exit 0, 933/0 (M38-LOG FLUSH2 + R23-carried
  baseline reproduced exactly); `make selftest` OK (PASS 1232 +
  sabotage FAIL-as-expected). Log: unit.log.
- Freeze: round8/bin-port-r8-1524-109720, cmp FREEZE-OK, 109720B
  (same size as R7 M36 snap — H4 dec-only), sha256
  4685bac2056f97092099662362545c2d6820a4f9ad16879a690b31f0f343fcb1
  (differs from R7 8fcc95b8 — expected, dec changed).
- Oracle pin: 60080c8a0680384b9fbad2a2dbf228a3fdad8d2eb742833500b97b902d2d228d
  = SAME as R7 staged pin (no drift).
- Smoke: enc e05 "test" oracle==port IDENT. probe.py re-pointed at
  R8 campaign binary; s313-maxlen leg SKIPPED (vector in round5 =
  out-of-wall per brief; adv tier runs in-campaign instead).
  probe.log: F1-n29 IDENT RAW35, n39 IDENT COMP32 (u28 live),
  zeros43-e00 IDENT COMP23, s14shape(range24)-e01 IDENT RAW30.
  ALL match R7 probe legs exactly. PROBE-DONE.
- Rig: 7 scripts cloned round7->round8 (probe/triage_pre/triage_deep/
  census_all/plo_census/shapes/audit_supplement); probe.py edited
  (PORT re-point + R5-leg skip noted above).

## Task 2 — campaign slices (11 x 7 seeds + --resume)

Target: 59752 cells + 180 adv, 0 skipped. Per-slice rc=1 expected.
Expectations (R23 recipe + R7 anchors): cells 59752, ENC 16794
(structural invariance — ANY delta = build contamination flag),
DEC 0 (post-H4 fix), ADV 0.

- Slice 0-6 DONE 15:33:19, rc=1. 5432/5432 cells, 0 skipped, adv 180/180.
  cache-audit 112/112 live==cache HELD (DUT-verify item closed).
  ENC_DIFF 1586 (R7 same slice: 1586 — EXACT, structural invariance holds),
  DEC buckets ZERO (R7: 6 R7R1 rows — H4 fix holds on campaign pool).
  Per-seed: s00 214 / s01 243 / s02 204 / s03 215 / s04 237 / s05 228 /
  s06 245, all ENC-only. Wall 482.7s. Checkpoints: seed-00..seed-06.
- Slice 7-13 DONE 15:40:16, rc=1. Slice ENC +1544 (cum 3130 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 10). Wall 345.3s. Checkpoints: seed-13.
- Slice 14-20 DONE 15:46:18, rc=1. Slice ENC +1510 (cum 4640 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 12). e00.zip presence re-verified
  pre-slice (no R7-style deletion incident). Wall 301.7s. Checkpoints:
  seed-20.
- Slice 21-27 DONE 15:54:08, rc=1. Slice ENC +1531 (cum 6171 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 15). Wall 383.6s. Checkpoints: seed-27.
- Slice 28-34 DONE 15:59:39, rc=1. Slice ENC +1533 (cum 7704 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 17). Wall 203.3s. Checkpoints: seed-34.
- Slice 35-41 DONE 16:06:54, rc=1. Slice ENC +1570 (cum 9274 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 22). Wall 409.9s (seed 36 slow this
  round). Checkpoints: seed-41.
- Slice 42-48 DONE 16:15:56, rc=1. Slice ENC +1446 (cum 10720 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 22). Wall 355.7s. Checkpoints: seed-48.
- Slice 49-55 DONE 16:21:56, rc=1. Slice ENC +1462 (cum 12182 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 25). Wall 260.7s. Checkpoints: seed-55.
- Slice 56-62 DONE 16:26:39, rc=1. Slice ENC +1578 (cum 13760 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 29). Wall 275.7s. Checkpoints: seed-62.
- Slice 63-69 DONE 16:34:26, rc=1. Slice ENC +1514 (cum 15274 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 29). Wall 460.2s (seed 67 slow).
  Checkpoints: seed-69.
- Slice 70-76 DONE 16:43:21, rc=1. Slice ENC +1520 (cum 16794 — R7 cum
  EXACT), DEC +0 (cum 0; R7 cum 29). Wall 420.4s (no slow tail).
  Checkpoints: seed-76.
- CAMPAIGN COMPLETE 16:43:21: 11/11 slices rc=1, CHAIN-DONE, no BREAK.
  cells 59752, ENC_DIFF 16794, DEC buckets ZERO, adv 180.
  Sliced wall sum: 482.7+345.3+301.7+383.6+203.3+409.9+355.7+260.7+275.7+460.2+420.4 = 3899.2s.

## Task 3 — classify + audit (DONE)

- Full-tier summary recomputed: 77 checkpoints (59752 cells) + counts.json
  + findings 16794 lines all agree; 0 skipped; adv 180/180, 0 findings.
  summary_fulltier.json written.
- Triage scripts re-pointed round7->round8 + campaign binary (probe.py,
  triage_pre/deep, census_all, plo_census, shapes, audit_supplement,
  dec_triage, floor_check) + new r7r1_confirm.py.
- ENC split (plo_census): E1 16032 (e00 4515/e01 3879/e05 3811/e09 3827),
  E2b 654 (e01 458/e05 98/e09 98), E2c 108 (58/25/25), E2a 0. Sum 16794.
  p<=o legs 750/750 exact both sides, 0 bad.
- Tag census: fail+01 16686, fail+00 108, pass+01 13746, pass+00 28596,
  pass+ff 616. COMP byte-match 13746/30432 = 45.2% (same as R7).
  Oracle-side totals (30432 COMP / 29320 RAW) identical to R7.
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 16794 failing vectors 16794/16794 + per-cell input/output sha
  validation → campaign VALID.
- Shapes: E2b firstdiff@5 627/654 + @14 27/654; port bo/fo 15/15+16/16 =
  543/654, oracle spread 14..47. E2c firstdiff@0 108/108. All R7-exact.
- DEC: ZERO rows (decode-0 bar holds; dec_triage redrive vacuous — see
  dec_triage.log). R7R1-close proof (r7r1_confirm.log): 29/29 R7 keys
  flip REF->ACC-exact on M38 DUT + e00-51B census 470/470 accept.
- Floor check: s14-n24-runs-v1 IDENT COMP25 e01/e05/e09 (conversion
  holds); s01-n43-zeros e00 still DIFF (floor holds).

## Task 4 — report + verdict (DONE)

- DIVERGENCE-R8.md written. Verdict: FAIL (valid campaign) +
  P0-R7R1-CLOSED (29→0, 470/470 census). R23 Block-4 S-D RETIRED:
  ENC 16794 + COMP 45.2% re-measured EXACT (structural invariance
  confirmed by grind, contamination flag negative).
- No commits (per brief). Portrepo results/ restored. Zero port-source
  reads all run (CLI + make + ls/sha only). Wall intact except one
  hygiene note: a slice-14-20 launch line carried an unset `$CR`, so
  `ls` printed workspace-root directory NAMES (incl `LZMESH`); no file
  under it was opened/read/executed. No LZMESH contact of substance.
