# M39-PLAN — enc-merge M39 plan (pack9 lane-enc -> merged tree; PLAN ONLY, no merge executed)

Date: 2026-09-17. Wall: merge-plan lane. Reads: REFRESH54-NOTES.md +
OPEN-FIXES.md tail + AUDIT-R58.md + VERDICT-R31.md + SANITIZER-R4.md +
MAILBOX.md tail (#92 L4221-4265 + #93 + #94 filed L4267-4363). FORBID
honored: no main LZMESH, no evidence, no .c (GAPLOG text via R4 record
only). No commits. No code edits. PLAN ONLY.

Status: enc-merge NO-CLAIM STANDS (R53-rerun-3 ADOPTED R31-§2: no
enc-merge artifact in any read-allow; pack9-state enc is the R14
testlane DUT, not a merge record; parent owns merge timing, never
invent). This plan stages WHAT the merger must pin + bar + refuse +
sequence WHEN parent sanctions M39. Nothing merged HERE.

## 1. Pins + pack9 lane-enc state to merge

Source state (TWO pins, currently SPLIT — reconcile BEFORE merge,
R58-F3 one-liner owed next sanitizer touch):
- R14-FULL freeze (via OPEN-FIXES R51 §, carried): pack9-state ENC
  262577B / 7413L sha-0a4122e0 + pack9-markers-5 + PMAX-56u-intact +
  delta-+32711B/+875L + harness exit-0 zero-warnings.
- R4 bytes-as-read (VERDICT-PINNED R31-§4/R58-F3): enc 7413L /
  262577B sha1-29b69ff9 (r4work cmp-copy IDENTICAL vs lane; brief
  0a4122e0 NOT matched; size/lines match; recorded as-is).
- PRE-BAR-0: lane/parent reconciles 0a4122e0-vs-29b69ff9 (lane-move
  vs distinct-hash-basis). M39 pins ONE sha explicitly in the merge
  record; any merged-tree cite re-pins. Never cite R4-CLEAN without
  sha-29b69ff9; never cite 0a4122e0-as-R4-bytes.

R14 legs to re-green on the merged tree (carried, never re-run HERE):
- IDENT-13/13 byte-exact (11-floor-HOLD + e5/h1-CLOSED-u33/u35).
- WATCH-2-CLOSED (e5-80B-sha-7294a0f5-u33-2-token +
  h1-402B-sha-71f3b152-u35-L1-HUF; pack8-hold-keys SUPERSEDED).
- GOLDEN-7 7/7 (6/7-md-sha + G07-JSON-sha; L106-t5b-65-char-typo
  ERRATUM parent-owed — u34-bar uses corrected sha; M39 records
  which sha it pinned, never silently either).
- ENC-18 18/18 IDENT same-M38-CLI-binary (rc0-x18 stderr-silent-x18).
- Battery CITED (GAPLOG-pack9-FLUSH4 ALL-OK-14/14 + spot-4
  e5/h1/r43/t5b) — M39 re-runs FRESH, never cites (see §2).
- Pack9 scope: u33-SHAPE-E5 + u35-SHAPE-H1 arms, solver, emission
  seam (R4: NEW code, ZERO prior sanitizer execs before R4).

R4-CLEAN lane legs carried as merge-entry evidence (lane-grade ONLY,
never merged-tree sanitizer):
- Build 0-warnings (enc, both trees) + selftest-14/14-ALL-OK +
  solver/u33dbg-probe-match (pack1-ndif=0 / u4-ndif=18 EXACT) +
  carryover-6/6-IDENT + emission-fuzz-1.6M-0-anom-0-hits +
  API-gates-pass + leaks-11x0-zero-alloc-by-grep +
  F1-NO-NEW-EVIDENCE + 6-gaps (goldens-substituted +
  L5/L9/generalization-NOT-fuzzed-u34-gaps +
  time-bounded-6.4min + scratch-pointer-leg-OWED +
  LSan-Darwin-absent + hash-mismatch-RECORDED).
- 739-delta INFO (acc-391043-vs-raw+comp-390304; per-leg
  194/189/194/162 systematic) — one-line accounting owed next
  sanitizer touch, verdict-immune, merge-bar-immune.

Out of M39 scope (never claimed by the merge):
- u34-generalization ZERO (pack9-gaps-1-4 + H3 + 43B-source +
  u18-skew + BODY-erratum + L106-fix + per-vector-C + nSym +
  overflow + ib1 + U3/PAD1 + g6 + estimator + remainder). u34-bar
  re-run GATE (13/13 + 7/7-corrected + 18/18 + fresh-battery-14/14
  vs post-u34 tree; gate-event per R51-F5) rides AFTER M39, never
  inside it. M39 merges pack9-state AS-PINNED, pre-u34.
- e00 LANE-OUT (n+6 RAW; R37-ERRATUM governs; r43/e5/h1 NOT-e00).
- #53/#58 forged-vector cross-legs (R4 framing-oracle + API-gates
  are NOT forged-vector oracle legs; credit ONLY M23-T6-7/7).

## 2. Merge bar (ALL must be GREEN, else NO-MERGE)

- B0 freeze-pin: merge record pins ONE enc sha (post-reconcile §1)
  + size/lines + cmp-IDENTICAL lane-vs-merge-input. No sha, no merge.
- B1 unit green: merged-tree unit suite EXACT vs M38 baseline
  (933/0/21/6 carried via R53/R3-leg; zero-warnings chain G1 HOLDS).
  ANY unit red = refuse.
- B2 battery fresh: battery ALL-OK-14/14 RE-RUN on the merged tree
  (never CITED; R14-battery was RECORD-not-redo lane-side) +
  spot-4-e5/h1/r43/t5b. ANY battery red = refuse.
- B3 R14-legs re-green EXACT on merged tree: IDENT-13/13 +
  WATCH-2-CLOSED + GOLDEN-7 (pinned-sha-explicit) + ENC-18-18/18.
  ANY miss = refuse (u34-bar any-miss-RED discipline adopted).
- B4 twobuild: two-build PASS on the merged tree (M38 one-vendor
  leg DONE-pattern; merged tree must carry its own two-build leg;
  G5 two-build-absent is a publish hard-blocker — M39 must not
  land a tree that regresses it).
- B5 decode-side frozen: TAIL-REGRIND pins re-confirmed post-merge
  (DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 + N4/N5/N8/F2
  + fresh unit + twobuild re-run — same bar as R8-GREEN §4).
  Merge touches enc ONLY; decode behavior byte-identical.
- B6 sanitizer re-round (post-merge, merged-tree sanitizer, R3-method):
  merged-tree emission coverage (R4 gaps do NOT transfer: goldens
  re-run at wall-lift, scratch-leg exercised, LSan where available).
  R4-CLEAN is lane-state evidence, never merged-tree sanitizer.

## 3. Refusal triggers (ANY fires = REFUSE + flag, no partial merge)

- T1 contamination: ANY ENC/COMP delta vs pinned baselines =
  contamination flag (R8-bar tripwire adopted: ENC-untouched
  4-marker + 18/18 + 24/24 baseline stands; merged-tree enc legs
  must be EXACT, decode-side ENC==16794/COMP==45.2% EXACT).
- T2 unit/battery red: ANY unit red (B1) or battery red (B2) = refuse.
- T3 sha-split: merge input NOT cmp-IDENTICAL to ONE pinned sha
  (§1 PRE-BAR-0 unresolved) = refuse (never merge into ambiguity).
- T4 scope-creep: merge diff touches ANY decode file, OR claims
  u34/L5/L9/generalization/v3-adopt/P0-close/G8-verdict = refuse
  (enc-merge moves on emission bytes only; §4 gates own the rest).
- T5 freeze-break: merge attempted under an open regrind window
  (M38 freeze 549d27ab active, R8 un-GREEN) = refuse (see §4 — the
  regrind MUST run under M38 freeze else fresh-freeze + full
  Blocks-1-4 re-run; M39 never invalidates a live freeze).

## 4. Sequencing vs R8-GREEN + R31-supplement + v3-adopt

Order (strict; parent sanctions each step):
1. R8-GREEN FIRST (TAIL-REGRIND under M38 freeze 549d27ab; sole P0
   closer; slices-42-76 + anchors + COMP-re-measure + N5-ceremony +
   re-runs; ANY ENC/COMP delta = contamination). M39 NEVER lands
   before GREEN — a pre-GREEN enc-merge breaks the freeze the P0
   bar depends on (T5). Current: R8 6/11-partial #87-stated via
   #88..#92/R52/P9-carry, NOT re-verified, NOT graded A57/A58/R31.
2. R31-supplement post-GREEN (close-grade P0/G6/G5/dec98->99 +
   full OWNS-docket: Q11-GRADE + R14-FLOOR/FULL-grade + R4-grade
   sanitizer-leg + v3-grade spec-leg + R8-grade + R7-DIRECT +
   77-pin + F3/F4 + R1/R2/R3/PINSET-DIRECT + INFO-2 + R39-F5 +
   folds + F-dispositions + re-derive). R31-INTAKE-GRADE FILED
   (R53/A57/A58/R4/#92 folded; 0-GO/4-HOLD/1-NO-CLAIM/0-flips;
   R54 claim-table-grade only, REFRESH54-NOTES direct fold owed).
   M39 AFTER the supplement's P0-close (merge lands on a GREEN,
   verdict-closed decode baseline; B5 re-confirms it post-merge).
3. M39 enc-merge (this plan: §1 pins + §2 bar + §3 triggers).
   Parent-owns-timing; merger executes; audit grades next-audit.
4. v3-adopt INDEPENDENT (spec-final blocker, never battery blocker):
   v3-DRAFT-filed head-only (= v2 + SPECAMEND-R1 2-slips; v2-FROZEN;
   compile+adopt parent-owed; S3.13-reconfirm + decoder/testlane +
   non-u33/u35-arm audits owed). v3-adopt NEITHER gates NOR rides
   M39 (pack9 arms already embody the S3.10 rules lane-side,
   A56-arithmetic-VERIFIED; v3-compile is parent/spec-lane).
   Never cite v3-compiled/v3-adopted/v2-superseded at M39.

Also-ordered (carried, not M39 gates): R55-triage (R54-owns-OPEN-NEXT:
R53-remainder + R57-F1..F6 + #86/#87-DIRECT-intake + R4-residuals +
v3-adopt-tracking) + NEXT-AUDIT-FRESH (A48..A58 CLOSED-window; OWNS
+R4 +v3-draft +R8-partial-check) + H53/H54 packets (merger-side) +
#93/#94 intake-folds (filed L4267-4363, post-R31-wall; #93-gap
numbering coordinator-confirms) + publish-NO (THREE blockers stand).

## 5. Merge execution sketch (merger-side, when sanctioned)

1. Reconcile sha (§1 PRE-BAR-0) + record pins (B0).
2. Stage merge input: lane enc bytes cmp-IDENTICAL to pinned sha;
   diff scoped enc-only (T4 tripwire armed).
3. Land M39 (parent commits; cf M38-commit PARENT-OWED pattern —
   freeze staged, not-a-git-repo discipline if applicable).
4. Re-green B1+B2+B3+B4+B5 on the merged tree, in that order
   (cheap legs first: unit -> battery -> R14-legs -> twobuild ->
   tail re-confirm).
5. Merged-tree sanitizer re-round (B6; R3-method; closes R4-gaps
   that transfer: scratch-leg + goldens-at-wall-lift).
6. File M39 merge record (pins + bar results + sha-explicit) for
   next-audit grade + R31-supplement fold; open-29/post-GREEN
   counters per coordinator.

Never cite: enc-merged / merge-record-filed / M39-landed /
R4-as-merged-tree-sanitizer / R4-CLEAN-without-sha-29b69ff9 /
0a4122e0-as-R4-bytes / M39-closes-P0 / M39-closes-G8 /
M39-closes-u34 / v3-compiled-at-M39 / pre-GREEN-merge /
freeze-waived / contamination-waived.

READS: 6/6 hit (REFRESH54-NOTES, OPEN-FIXES tail, AUDIT-R58,
VERDICT-R31, SANITIZER-R4, MAILBOX tail #92+#93+#94). 1 write
(this file). No LZMESH/ contact. No commits. No code edits.
