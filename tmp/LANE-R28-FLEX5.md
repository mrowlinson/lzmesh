# LANE-R28-FLEX5 (sfx-spec: SFX floor close-out spec, feeds S44/SKIPPED)

lane: r28-flex5 | sub: sfx-spec | branch: lanes/r28-r28-flex5 | base: fdd6327ba | ZERO Air.
pool: h1n1-solo DONE (flex1) / stack-math-assist DONE (flex2) / p1-locus DONE (flex3) /
docs-readme ACTIVE (flex4, docverify1, no overlap) / mL5e-watch COVERED (mL9-t4watch1) /
warmed-lottery tL5d-owned. pick sfx-spec: T1-CLOSED close-out, tL5d on T2 + shell-faulted.

## 1. mission + verdict

- mission: formal SFX floor spec — base/2-gen, F1, F2, mask-table, floor theorem, no-cut scope,
  reopen rule, u32-token pins, SKIPPED-entry draft. deliverable: tmp/flex5/SPEC-SFX-FLOOR-R28.md.
- verdict: T1 CLOSED no-vehicle (4-way: mask-table DO-NOT-BURN + F1 VALID-prizeless + F2 slower +
  floor-minimal). floor = 1 ld64 + 9-10 ALU/site bic-form (3-way concur: FORMAL-1(b) + r29road1 + flex5 -S).

## 2. numbers (first-hand; ev tmp/flex5/)

- F1 differential 0/10240 (sb0..31 x ssh0..7 x low3-0..7 x 5 w64, INDEPENDENT pats; sfx_verify.c, 0.3s).
  extends memo 2232/2232 (sb1..31) to sb=0. tL5d 0/10240 corroborated with different pats.
- -O2 -S (Apple clang 21): base 9 ALU [lsr/mov/lsl/bic/mov/lsl/bfxil/add+lsl#3/sub] vs F1 8 ALU
  [mov/lsl/lsr/sub#8/and+lsl#3/bfxil/add/sub] — OPCODE-IDENTICAL to sfxf11 (indep repro).
  bic-form mask at plain -O2. F1 sb-chain +1c. (sfxmicro_f5.c/.s)
- 3-site audit @BASE: S1 L2549-51+2564 / S2 L2912-14+2927 / S3 L3195-97+3204 (port/src/lzmesh_dec.c).
  sb=(u32)dsym>>3 3/3, slow3&7 3/3, sb!=0 guard 3/3, suffix init 0, lz_u3_dist L375-79 NO base==0 arm.
  sb=0 → d=1+low3 both forms (guard-analysis + brute).
- F2 staged-form footnote (new): (v<<(32u-sb))>>(32u-sb) = shift-by-32 UB at sb=0 (unreachable via
  guards; unshippable-form as written; verdict unaffected — compiled-depth killed it).
- cited (sibling, consumed): F1 tip-PGO +7/-2/+2/0/0/+2 wash +1 depth (128495b7); F2 -10/-17 churn,
  depth 3v2 (5ff23742); mask-table +11/+2 L1-serialized; ubfx/bfxil 13=13 const-only.

## 3. Q/A (2 filed, PRELIMs owed at commit; re-check answers/ before DONE)

- Q1 (floor BINDING a/b/c for S44/SKIPPED): QUESTION-r28-flex5-1. Q2 (sb=0 + u32 tokens): QUESTION-r28-flex5-2.
- status at wrap: 0/2 (PRELIMs owed 35min+; memo backlogged on flex4/6/7; nudge sent m1791209527).
  SPEC sec 6/7 stay DRAFT-pending-Q; upgrade DRAFT→BINDING on FORMALs per PARTIAL tail.
- tail (land-can-do, flex1-precedent): PARTIAL-r28-flex5 filed — consume PRELIMs/FORMALs into SPEC sec 6/7 + flip status + 1 commit (~10min).

## 4. bus (all sub-1s; lane id r28-flex5 verbatim)

- claims: CLAIM-r28-r28-flex5 + CLAIM-r28-flex5-sfx-spec (remove at DONE).
- sends: memo Q-notify (m1791208793-5881) + dispatch adopt (m1791208793-5883) + dispatch Re-ACK (m1791208876-10864).
- inbox drained every turn: 2 in (BUSUP-late routine; NOTE-r28-flex5busup routine + drain-lesson: waitmsg to file, never head — 1st body truncated, dispatcher confirmed no-resend-needed).
- heartbeats: STATUS-r28-flex5 hb1/hb2(/hb3-DONE) at brief path.
- drops: DROP-r28-flex5-sfxfloor1 (filed with measurements). x-talk: tL5d pointer inside drop (T1-close consumed, revert/S44 noted, no action asked).

## 5. reads ledger

- per SPEC sec 9 (11 USED with section refs + 3 IGNORED with reasons). r29road1 close-out item 2 concurring.
- flex4-docverify1 read (no overlap: README/WAVES fold; finding-6 PGO-flip + finding-11 tip-pair noted, SFX unaffected).

## 6. land banks

- branch head (commit below) + SPEC + vehicles + LANE + Q1/Q2 (+PRELIMs/FORMALs at merge) + drop.
- SKIPPED-entry draft = SPEC sec 8 (S45 text; land edits + files). claims removed at DONE; no PARTIAL if FORMALs consumed, else PARTIAL-tail (sec 3).

## 7. carry / risks

- web research: NOT triggered (ground familiar: sibling-FORMAL-verified SFX; no unfamiliar API/platform).
- wall intact: git-show reads only (tL5d sfxmicro.c, staged SHA cited not merged); no vendor bytes (hashes cited).
- risk: memo FORMAL latency (RESIDENT HOLD but r29road1 shows active) → PRELIM-finalize + PARTIAL-tail fallback.
