# XWALL-R1 — cross-wall DERIVATION merge prep (round 1)

Date: 2026-09-17. Basis (derivation lane ONLY): DERIVATION-CLEANROOM.md (wall
statement + 3 session entries + wall incident); MAILBOX.md tail #91/#92
(R52 formal 1+2+2, A56 SOUND, 10/21 HOLD, ~98%, open 29, G21-65/18, publish
NO); REFRESH53-NOTES.md full (R53: A56-DIRECT + PUBLISH-R9-DIRECT + H52 +
#90/#91/#92 folded); OPEN-FIXES.md tail (top-3 verification, M31-era base).
No .c contact. No main-tree reads. No commits.

## 1. Cleanroom side owes at wall-lift

- FINDINGS.md CR-001..062 + per-clause tags (MEASURED/SYMBOL/INFERRED/
  APPLE-DOC) with Apple-artifact provenance (sha256+size+source path ONLY,
  zero Apple bytes in tree).
- Spec-lineage table: every SPECFINAL clause main side cites ← CR-xxx or
  marked UNLINED (INFERRED-only, no MEASURED/SYMBOL leg). Unlined clauses
  cannot ride a GO claim at lift.
- Battery pins cleanroom measured: golden bytes main-side tests assert
  (MTF V1/V2, N35, o53, U20-B1, O32-32B, M12 79B 3-block frames, sliver-8
  windows, E-long, TOKREPEAT modes). Each pin ← CR-xxx or probe artifact.
  Orphan pins (no CR lineage) get quarantined, never promoted.
- Probe artifacts + harness sources + run logs (mesh_probe lineage onward):
  what ran, on which Apple binary (265/270 shas + DSC UUIDs on file), what
  bytes came out. Decompiler output stays in own tmp dirs, never committed.
- DERIVATION-CLEANROOM.md log itself (setup + clause-writer + relocate +
  wall-incident entries) for merge into root DERIVATION (G21 promote).
- H-series packet queue: H38..H52 STAGED (merger applies, additive). H53
  owns next (R52-row + A56-row + R31-if-filed + R8-when-GREEN + intake
  remainder). Cleanroom must NOT pre-merge; stage only.
- Wall-incident containment record: E1 (~25 Part-B lines, uncapped search)
  + Xbuild (docs/10 34-line overrun). Both agents retired, zero post-contact
  bytes, mechanism fixes (no search on docs/02+docs/10; single pinned
  window). Included verbatim so main side can re-audit.
- L0 posture statement: what cleanroom MEASURED re L0 (if anything) vs
  main-side e00-RAW-n+6 posture + L0-COMP ticket v2 addendum gaps (HUF-mass
  32.9%, option-B run-list, option-C criteria). e00 stays LANE-OUT until
  ticket rules; cleanroom must not be cited as closing e00-E1 unless a CR
  clause says so.

## 2. Main side owes at wall-lift

- M38 COMMIT (freeze 549d27ab staged, uncommitted, parent-owed). Nothing
  merges before the freeze is a commit.
- R8 TAIL-GREEN regrind (slices 42-76, same freeze): FULL 59752 DEC=0 +
  ENC==16794 + COMP==45.2% EXACT + RAW-89 + N4 + N5-ceremony + N8/F2 +
  fresh unit + twobuild. Sole P0-R7R1 closer. Storm-runners cannot satisfy.
- R31 VERDICT (owns, not filed): P0-close grade, Q11-GRADE DIRECT, R7-DIRECT
  + 77-pin, R1/R2/R3/PINSET-DIRECT → G19 REAL, pack6d/6e/6f/7/8 + Q15 +
  R14-FLOOR/FULL + SPECAMEND + IOS-R4 + PUBLISH-R5..R9 + A48..A56 folds,
  ~98%→? re-derive.
- SPECAMEND v3-compile parent-side (Slip-1 L329 + Slip-2 L327/L328, S3.13
  re-confirm) + decoder/testlane S3.10 audit + non-u33/u35 packer-arm audit
  (walled bug-shapes filed: +255+u32 / absolute-255-5B).
- G21 DERIVATION promote: 65/18 STALER — §2/§3/§4 rewrite + root DERIVATION
  absorbs H38..H52 + DERIVATION-CLEANROOM log. Merger-owned, line-addressed.
- DIRECT folds still owed: A44, A47, H44, H46, A50, A51, A54, PUBLISH-R5
  (all second-hand-only today). R31 or NEXT-AUDIT grants.
- #53/#58 wrap-probe rerun (79B 3-block offsets) + oracle cross-legs.
  Credit today = ONLY M23 T6 7/7 merge-proof. No PROVEN upgrade without it.
- Battery pins main-side: DIVERGENCE two-build PASS (G5), fullbattery
  post-M38, R-130 breadth (G14), battery-14 enumerate (parse-fold leg).
- Test-pin hygiene: n39-shape pins (M28-T4 gap), L106-t5b corrected sha at
  u34-bar, u18-cap caveat (exempt-or-re-cap), m22/m25/m27 pins green.
- Publish batch: G20 license decision (memo only today), G18 harness
  asserts, G19 full re-audit verdict-grade, PERFMUST-R4 post-M38, A2
  quiet-rig + Linux LSan, cleanup (0 freed, HELD).

## 3. Merge checklist + conflicts to resolve

Checklist (order matters):
1. M38 committed. Freeze sha on record. No merge on a staged tree.
2. R8 GREEN filed + R31 verdict filed. P0 formally closed, not lane-closed.
3. Lineage join: build CR-xxx → spec-clause → port-hunk → test-pin table.
   Columns: clause, CR lineage (or UNLINED), port hunk, pin file, status
   (PROVEN / MERGED-lane-only / UNLINED / CONFLICT).
4. Orphan-pin quarantine: any pin with no CR lineage → re-pin to a
   cleanroom MEASURED value or demote to load-bearing-caveat. Precedent:
   m19-m12 even-split pins (oracle-refuted, test-lane fixed).
5. Conflict adjudication (below). MEASURED beats INFERRED, always. Oracle
   byte-identity beats lane prediction (M28-refusal precedent: u25-35B
   refused on live-oracle refutation).
6. H38..H52 + DERIVATION-CLEANROOM merged into root DERIVATION by the
   merger (line-addressed, blind-copy precedent from relocate-wave1).
   Stale-marks applied AT MERGE (packet-15 "A56/R52-absent", G21 counters).
7. Wall-lift verification runs: T5-replay-EXTENDED (closes G2 single-source
   caveat), S5.2 sweep, wrap rerun + cross-legs, M12-62879/80 re-probe vs
   3-block frames, MTF V1/V2 + N35 + o53/B1 + O32 re-pin.
8. Docs re-pin + verdict re-derive + publish re-grade (G2/G5/G6/G8/G16/G19/
   G21). Publish stays NO until B1+B5 CLOSED + H2/H3 resolved.

Conflicts to resolve (known at R53/#92):
- C1 #53/#58 forged-vector: main-side u6r match-FAIL merged on 7/7
  merge-proof only; compverify-grade 7/7 + oracle cross-legs owed across
  R11/R12/R19/R3/M36-T5/R21/Q12/Q13/R7/R28/u7/R29/M38/…/R52/A56 (zero wrap
  probes anywhere). At lift: run them or carry the tension explicitly.
- C2 UNLINED spec clauses: any SPECFINAL clause with INFERRED-only support
  and no CR-xxx leg. Options: cleanroom backfills MEASURED, or clause
  demotes to PROBABLE. No silent promotion.
- C3 Split-schedule style deltas (53B 2-blk vs oracle 79B 3-blk, F5-x3 +
  43-bandext E2b→E1 moves, g2b reverse): both-valid posture needs
  cleanroom confirm that oracle accepts port frames (legs-exact both
  directions on record) — else count-neutral ENC_DIFF stays open.
- C4 L0-COMP ticket: main-side e00-RAW posture vs cleanroom L0 evidence.
  Keep e00 LANE-OUT; ticket v2 addendum (mass-gated 32.9%, B-list,
  C-criteria) must land before any e00-E1 emission claim crosses the wall.
- C5 Battery-14 enumerate: R47..R52 all lapsed; parse-fold leg carries.
  Lift needs the enumerate or an explicit verdict-grade waiver in R31.
- C6 u18-cap caveat pins (c042/c043): absolute-pins-CLI-path,
  rig-compare-exempt-or-re-cap. Resolve before pins promote.
- C7 G2 single-source caveat: M36-T5 transient proof + T5-FROZEN replay
  owed; T5-replay-EXTENDED (oracle legs) is the lift closer. No lift-green
  on G2 without it.
- C8 SPECAMEND v2-FROZEN vs v3-compile: lift pins which spec version the
  battery certifies. v3-compile + cross-arm audits must complete first or
  the battery certifies v2 explicitly.

## 4. No-contact rules until lift

- Wall statement (DERIVATION-CLEANROOM.md) stays in force verbatim:
  READ-ALLOW/READ-FORBID unchanged, no search on docs/02+docs/10, single
  pinned docs/10 window (offset 133 limit 166), tags on every finding.
- Cleanroom lanes: no main-tree reads (no root DERIVATION.md, no Part B,
  no .c, no vectors/tools/tests). Mailbox + named tmp/ paths only.
- Main lanes: no cleanroom-probe re-interpretation; consume FINDINGS CR
  clauses as filed. Disputes go to spec-queries, never to re-reads.
- Merger applies packets blind by line number (relocate precedent). No
  content edits at merge; stale-marks per packet D5-deltas only.
- Mailbox is the sole coordination channel. Packet contents cross via
  staged H-files; verdict/triage grades cross via mailbox rows.
- No L0 contact expansion: Q15-r43 / SPECAMEND e5-h1 legs are defined
  inputs, NOT e00 — cite forms fixed by R37-ERRATUM + R53 carry.
- Long runs (TAIL-REGRIND, fullbattery, FUZZDEC sweeps) are parent-side or
  storm-safe lanes only; derivation clerks never launch them.
- Violation/contact = STOP + report, never continue. Retire the lane on
  contact (E1/Xbuild precedent).
