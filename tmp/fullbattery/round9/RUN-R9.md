# RUN-R9 — campaign run log (ENCBATTERY-R9, M39 DUT)

Role: grind runner R9. FULL 77-seed ENCODE battery on post-M39 merged-tree
DUT (Block per ENCODE-BATTERY-PLAN). Sibling ONLY. No commits. Zero
port-source reads (CLI + make + ls/sha only). Write-allow: round9/ ONLY.
No portrepo source edits (GRIND ONLY). r7r1_confirm.py cloned, NOT run
(needs round7/ read, outside allow; decode-0 confirmatory via vacuous
dec_triage + zero DEC rows instead).

## FLUSH 1 — Task 1 + DUT-verify (DONE ~17:10)

DUT-verify answers (brief task 1):
- enc sha 0a4122e0? YES — `tmp/portrepo/src/lzmesh_enc.c` 7413 lines /
  262577B, sha256 `0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59`
  == M39-LOG B0 pin. Verified BEFORE build; binary frozen AFTER from same tree.
- dec sha 549d27ab? YES — `tmp/portrepo/src/lzmesh_dec.c` 1928 lines /
  70901B, sha256 `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`
  == M38 freeze == M39 B5. Re-confirmed post-run (zero source edits).
- unit 934/0? YES — `make unit` exit 0, 934 PASS / 0 FAIL / 20 XFAIL /
  6 XPASS (grep ^PASS 934, ^FAIL 0), zero warnings. == M39-B1 EXACT.
  Log: unit.log. `make selftest` OK (PASS 1232 + sabotage FAIL-as-expected).
  Log: selftest.log.
- oracle pin? YES — oracle_probe sha256
  `60080c8a0680384b9fbad2a2dbf228a3fdad8d2eb742833500b97b902d2d228d`
  == R7/R8 pin, no drift.
- cache-audit 112/112? YES — live in slice 0-6 (harness slice-1 audit).
  R8 recipe audit scripts cloned.
- zips present? YES — all 4 zips + manifest in tmp/oraclecache/
  (mtime 13:36, R7 regen set). NO regen. Sizes: e00 75195320 /
  e01 50429935 / e05 49211569 / e09 49150228 / manifest 11341775
  (== R8 record EXACT).

Task 1 (done same pass):
- Preconditions: M39 MERGED (M39-LOG C6/B0-B5 green) + R8-GREEN via
  R31-supplement (per #97; parent sanctioned this grind explicitly).
- Build: results/ was EMPTY pre-build (backed up to
  round9/portrepo-results-backup/, 0 files); `make clean && make all`
  rc=0, zero warnings (-O2 -std=c11 -Wall -Wextra). Log: build.log.
  Post-run results/smoke/ (unit/selftest output) moved to
  round9/portrepo-results-after/smoke/; results/ restored EMPTY as found.
- Freeze: round9/bin-port-r9-1709-128248, cmp FREEZE-OK, 128248B
  (R8 109720 — growth expected, enc 5735L->7413L), sha256
  7dcf41edca95152e262700798456c83da9b9d475c627fcde42ac1d4b72252d21.
  FREEZE-HHMM.txt: 1709.
- Probe: F1-n29 IDENT RAW35, n39 IDENT COMP32 (u28 live), zeros43-e00
  IDENT COMP23, s14shape-e01 IDENT RAW30. ALL match R8 probe legs
  exactly. s313-maxlen leg SKIPPED (round5 out-of-wall; adv tier runs
  in-campaign). probe.log: PROBE-DONE.
- Rig: 10 scripts cloned round8->round9 (probe/triage_pre/triage_deep/
  census_all/plo_census/shapes/audit_supplement/dec_triage/floor_check/
  r7r1_confirm); `round8`->`round9` + PORT re-point via sed, zero
  residual refs. (probe.py keeps cosmetic var name R8; path = round9.)
  New: closed_cells.py (narrowed-seed scan) + smallest_live.log method.

## Task 2 — campaign slices (11 x 7 seeds + --resume)

Target: 59752 cells + 180 adv, 0 skipped. Per-slice rc=1 expected.
Bar (plan §3): G1 DEC 0 + ADV 0; G2 ENC < 16794; G3 E2a 0 + E1 drops +
e00 E1 4515 EXACT + E2b/E2c baseline-held; G4 COMP-match >= 13746/30432.

- Slice 0-6 DONE 17:17:29, rc=1. 5432/5432 cells, 0 skipped, adv 180/180.
  cache-audit 112/112 live==cache HELD. ENC_DIFF 1586 (R8: 1586 EXACT),
  DEC buckets ZERO. Per-seed 214/243/204/215/237/228/245, all R8-exact.
  Wall 433.6s. Checkpoints: seed-00..seed-06.
- Slice 7-13 DONE 17:26:23, rc=1. Slice ENC +1544 (cum 3130 — R8 EXACT),
  DEC +0. Wall 404.7s. Checkpoints: seed-13.
- Slice 14-20 DONE 17:39:44, rc=1. Slice ENC +1510 (cum 4640 — R8 EXACT),
  DEC +0. e00.zip presence re-verified pre-slice. Wall 694.5s (seeds
  17-20 slow this round). Checkpoints: seed-20.
- Slice 21-27 DONE 17:46:20, rc=1. Slice ENC +1531 (cum 6171 — R8 EXACT),
  DEC +0. Wall 351.5s. Checkpoints: seed-27.
- Slice 28-34 DONE 17:52:59, rc=1. Slice ENC +1533 (cum 7704 — R8 EXACT),
  DEC +0. Wall 241.1s. Checkpoints: seed-34.
- Slice 35-41 DONE 17:57:42, rc=1. Slice ENC +1564 (cum 9268 — R8 9274,
  FIRST NARROWING -6: s35 217/-3, s41 218/-3, rest R8-exact), DEC +0.
  Wall 278.5s. Checkpoints: seed-41.
- Slice 42-48 DONE 18:03:59, rc=1. Slice ENC +1446 (cum 10714 — R8 10720,
  -6 held; all seeds R8-exact), DEC +0. Wall 370.6s. Checkpoints: seed-48.
- Slice 49-55 DONE 18:15:40, rc=1. Slice ENC +1459 (cum 12173 — R8 12182,
  -9: s55 195/-3, rest R8-exact), DEC +0. Wall 631.8s (seed 49 slow).
  Checkpoints: seed-55.
- Slice 56-62 DONE 18:22:32, rc=1. Slice ENC +1578 (cum 13751 — R8 13760,
  -9 held; all seeds R8-exact), DEC +0. Wall 337.0s. Checkpoints: seed-62.
- Slice 63-69 DONE 18:31:04, rc=1. Slice ENC +1514 (cum 15265 — R8 15274,
  -9 held; all seeds R8-exact), DEC +0. Wall 426.3s. Checkpoints: seed-69.
- Slice 70-76 DONE 18:39:33, rc=1. Slice ENC +1517 (cum 16782 — R8 16794,
  -12: s75 214/-3, rest R8-exact), DEC +0. Wall 452.1s. Checkpoints: seed-76.
- CAMPAIGN COMPLETE 18:39:33: 11/11 slices rc=1, CHAIN-DONE, no BREAK,
  no kills (resume path exercised 10x, zero mismatch). cells 59752,
  ENC_DIFF 16782, DEC buckets ZERO, adv 180/0.
  Sliced wall sum: 433.6+404.7+694.5+351.5+241.1+278.5+370.6+631.8+337.0+426.3+452.1 = 4621.7s.
  Narrowed seeds: s35/s41/s55/s75 (-3 each); other 73 seeds R8-identical.

## Task 3 — classify + audit (DONE)

- Full-tier summary recomputed: 77 checkpoints (59752 cells) + counts.json
  + findings 16782 lines all agree; 0 skipped; adv 180/180, 0 findings.
  summary_fulltier.json written.
- ENC split (plo_census): E1 16020 (e00 4515/e01 3875/e05 3807/e09 3823),
  E2b 654 (e01 458/e05 98/e09 98), E2c 108 (58/25/25), E2a 0. Sum 16782.
  Deltas vs R8: E1 -12 (e00 EXACT, -4 per non-e00 sel), E2b/E2c EXACT.
  p<=o legs 750/750 exact both sides, 0 bad (== R8 count).
- Tag census: fail+01 16674, fail+00 108, pass+01 13758, pass+00 28596,
  pass+ff 616. Oracle totals COMP 30432 / RAW 29320 == R8 EXACT.
  COMP byte-match 13758/30432 = 45.21% (R8 13746, +12, no regression).
- plen split: p>o 16032 (-12, all RAW-shaped closures), p<o 723 EXACT,
  p==o 27 EXACT. RAW-shaped fails 16020/16782; port tag sample 40/40 00;
  stored-form bytes 40/40.
- Cache audit: slice-1 112/112 live==cache + supplemental live re-encode
  of ALL 16782 failing vectors 16782/16782 + per-cell input/output sha
  validation (harness inline; 0 cache-miss rows) → campaign VALID.
- Shapes: E2b firstdiff@5 627/654 + @14 27/654; port bo/fo 15/15+16/16 =
  543/654, oracle spread 14..47. E2c firstdiff@0 108/108. All R8-exact.
- Smallest repros live-verified 4/4 EXACT (lens + tags): e00 n43
  s01-zeros o44[01]/p49[00]; e01/e05/e09 n25 zeros-v1 o31[00]/p26[01].
  Log: smallest_live.log.
- DEC: ZERO rows (decode-0 bar holds; dec_triage redrive vacuous — see
  dec_triage.log). NONDET/CRASH/TIMEOUT/ORACLE_BAD/CROSS/ROUNDTRIP: 0.
- Floor check: s14-n24-runs-v1 IDENT COMP25 e01/e05/e09 (conversion
  holds); s01-n43-zeros e00 still DIFF (floor holds). 8/8 lines
  byte-identical to R8 floor log.
- Closed-12: proven E1-class (RAW->COMP-identical), -4 per non-e00 sel,
  one cell per non-e00 sel in each of s35/s41/s55/s75. Exact input
  identities need R8-failset diff (R8 findings outside read-allow;
  owed to a granted lane). closed_cells.py + closed_cells.log record
  the narrowed-seed scan (600 passing-COMP cells; no single
  (family,size) isolates the 12 — per-seed inputs differ).

## Task 4 — report + verdict (DONE)

- DIVERGENCE-R9.md written. Verdict: FAIL (valid campaign) +
  M39-NARROWING-CENSUS (16794->16782, -12 E1, e00 exact, E2b/E2c exact,
  COMP +12, decode-clean). Zero contamination triggers (plan §3: DEC 0,
  ENC<16794, E2a 0, e00 static, COMP up, pins held).
- No commits (per brief). Portrepo results/ restored EMPTY as found.
  Zero port-source reads; enc/dec shas re-confirmed post-run.
  No LZMESH/ contact of substance (all paths under LZMESH-cleanroom).
