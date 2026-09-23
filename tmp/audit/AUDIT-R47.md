# AUDIT-R47 — R43-fold (pack6f + A45 + #69) + A46-carry (audit lane)

Date: 2026-09-17. Wall: audit lane. Reads ONLY: tmp/triage/REFRESH43-NOTES.md +
tmp/triage/OPEN-FIXES.md (R43 head/tail) + tmp/audit/AUDIT-R46.md +
tmp/implenc/GAPLOG-pack6f.md + MAILBOX.md tail (#71 filed, L3255-3351: #70 rows +
#71 rows). No .c. No commits.

Verdict: R43 SOUND (pack6f-fold faithful incl g1/g2 closes, residue-refuted,
PAD1-split, header-seam-live, 8-gaps disposition; A45-fold faithful on
second-hand convergence via #70; #69 intake-grade correct; counts exact 2+1+0;
open 30 HOLDS; 0-row discipline holds). A46-F2/F3 SATISFIED, A46-F1 PARTIAL
(R2 leg rides R44/A48), A46-F4/F5 CARRY. 0 refutes. 6 INFO findings (all
sequencing/label-precision/bookkeeping notes, no faults).

## 1 — Pack6f-fold (g1/g2, residue, PAD1, emission, gaps)

- S3.3-VERIFY + g1-CLOSE UPHELD. R43 (decode lane-split 17/17 + encode
  round-trip 17/17 + middle-zero 17/17; h1/h2/i1/i2/l1 =pack6d EXACT; ib
  1/5/6/7/8 covered; j1-min-SAVE 38B; ib1-trunc-L0=2 OPEN, h6-L0=1 not the
  trunc case) matches GAPLOG FLUSH1/FLUSH2 point for point (L-vectors
  L21-37, margins L40-49, round-trip L83-88). g1 CLOSED-direct HERE: sound.
- h6 FULL DECODE UPHELD. 59B = 51 lit + tok ff ESC + len 2f-ff-aa010000
  (lit_run 50+1=51, mc=457 ml=459) + dist 12 (sb=2); suffix d=51; totals
  1+50+459=510=ds EXACT; tc1 lc6 litc51 dc1 — matches GAPLOG L93-101
  exactly. A46 §3 arithmetic re-verified in-allow; no re-check needed.
- Residue REFUTED@h6 UPHELD as scoped. Region 1B lane0 + 4B index
  every-bit-explained; 59B pre-data fully parsed; n=1-rollback-sample
  caveat + "spec claim stands on own evidence" both carried (R43 L14-15).
  Matches GAPLOG L106-112. Never cite beyond h6/n=1 — R43 never-cites
  ("residue-confirmed") enforce the right direction.
- PAD1 SPLIT UPHELD. h6-lane0 CONFIRMED (C=2 suffix-only, m=2 k=6,
  fb=07 data=3 padfield=1 padbit0=1, hi-5b-zero) matches GAPLOG L102-105;
  dc=0 PARTIAL (needs per-lane C) + U3/GATE-L00-hi OPEN both carried.
  Matches GAPLOG L113-114 + gap 8.
- SOLVER DONE + g2-CLOSE UPHELD. PM-vs-DP 300/300; q=8/q=10 both
  non-binding same result; 20x5+24x6 ONLY-Kraft-exact (0x10000, A46
  re-verified); PM-279=DP-min; meta-72=DP-min; len-shape h-skew PREDICTED
  byte-checkable-next; lit-C 33+32+72+279=416>=408 TAKEN-by-8b S5.5-HOLDS;
  falsifier RESOLVED-for-spec; near-tie CONFIRMED; pack6e-~395 21b-low
  explained (payload 275->279, table ~120->137). Matches GAPLOG FLUSH3
  (L123-156). g2 CLOSED-direct HERE: sound. Estimator-revision direction
  corroborated, revision still owed — carried correctly (never claimed).
- Tie-break + pack6d-gap-4 CLOSE UPHELD with qualifier (see A47-F6).
  uniform44 len5=25-44 EXACT + h1-meta 0->2/5->2/6->1 EXACT + h-shape
  match = GAPLOG L144-149 verbatim. Close is pack6f-mediated (pack6d
  record never DIRECT in any wall); consistent with H1-precedent.
- EMISSION header-seam LIVE UPHELD as scoped. Gate CLEAN (single-region
  stub->PM ~150 lines, zero-regression argument) + COMPILE zero-warnings
  + oracle-re-green selftest 0-fails; C vectors EXACT (H6/U44/META +
  edges used0/used1/nsym300/33-syms); FUZZ 400/400 C-vs-Python EXACT;
  h1 8/8 theory-exact (lane0 74b + 7x9b) + 8/8 oracle-prefix masked-last
  (lane0 shared 2b=3, lanes1-7 e3+1 payload bit); 137b = 33+32+72 EXACT;
  payload rides parse gap-4. Matches GAPLOG FLUSH4 (L160-192). G8 stays
  PRE-EMISSION until R31 — correct grade discipline (lane bytes exist,
  verdict grade untouched). "Emission ZERO -> STARTED-lane-side" + never
  "emission-ZERO-bare": correct.
- 8-gaps disposition UPHELD. R43 line-internal carries map 1:1 onto
  GAPLOG L196-213 (1 per-vector-TOTAL-C/parse-counts; 2 nSym-interp +
  R1-call-kept + L=10 side note; 3 overflow-untested-live; 4 payload
  rides-parse/H3-owed; 5 2nd-T5-shape h-check; 6 Q11-errata queryprobe-
  owned CONFIRMED-via-Q14; 7 ib1-trunc-L0=2; 8 U3/GATE + dc=0-PAD1).
  Never-rows treatment correct. Gap-5/g5 label collision noted (A47-F4).
- H2-rollback-TAKEN@h6 VERIFIED-direct-via-pack6f FIRST-HAND: matches
  GAPLOG L138-140; pack6e-RECORD DIRECT still owed — honest split,
  correct.

## 2 — A45-fold (second-hand convergence via #70)

- A45 record out-of-audit-wall; fold checked against #70 A45 rows
  (L3269-3273, in-allow tail) — same intake-grade discipline as A46 §1
  #67. No direct verification claimed or possible here.
- R30-UPHELD + A44-UPHELD + R41-fallback-UPHELD: R43 texts (HOLD-right,
  P0-tail-substantial, 3-asterisk-bar, G6-overdetermined, ~98%,
  sequencing; R23-upholds + fallback-superseded + next-step-partial;
  convergence Q14/#68 + A42/A43/#66 + Q15-rescope + redirect) converge
  with #70 rows with zero contradiction. UPHELD intake-grade.
- F-dispositions converge: F1 half-SATISFIED-at-R42 (R30 folded) +
  half-carries-R31 (R41/Q14-grade) = #70 "R42 folds R30 DONE; R31 folds
  R41/Q14" ✓; F2 vehicle-stale SATISFIED-at-R42 ✓; F3 PARTIAL (R23/#67
  satisfied; PUBLISH-R5-direct carries) ✓ modulo bundling nit (A47-F5);
  F4 N5-phrase ADOPTED ("demonstrated, acceptance-owed") ✓; F5
  post-GREEN-split ADOPTED (pre-GREEN FILED; close-grade OWED R31/
  supplement) ✓; F6/F7/F8 carry ✓ (F7 "after-GREEN" = R42-renamed
  AFTER-REGRIND-GREEN, consistent); F9 H41-EXTENDS ADOPTED (+R30-grade
  +R41 rows, G21-41/17-mailbox-18-verdict) + R42-row added HERE
  (disclosed triage extension, merger-queue carry, net-0) ✓; F10
  no-action ✓.
- A45-CLOSED (A46 owns next): in-window-true at R43; overtaken by
  A46-filed (A47-F2). No fault.

## 3 — #69-intake fold

- R43 (R30-rows VERIFIED vs R30-direct MATCH + A44-rows STAGED
  second-hand NO-direct-claim + R41-recap no-op + Q14-round=Q15-mapping
  CONFIRMED + A44-DIRECT/#68/R41-fold/PUBLISH-R5-direct owed, no fork)
  matches #69 text in-allow (L3201-3254: R30 rows, A44 rows, R42-ENOENT
  ->R41-fallback recap, "R30-Q14-round = R41-Q15-ROUND adopt Q15").
  A46 §1 already verified point-for-point convergence of the same rows.
  Intake discipline correct. UPHELD intake-grade.

## 4 — Counts + posture

- Counts UPHELD. Closed 2 substance (pack6f + A45 DIRECT) + 1 intake
  (#69) + 0 notes; split 2+1+0 enforced with never-bare cites in BOTH
  files (REFRESH43 L37 + OPEN-FIXES L238-239). Open 30 HOLDS (R42 30
  +0 -0, every fold net-0). Zero-new-rows adjudication explicit and
  sound (run legs line-internal / audit grade / intake / 8 gaps
  line-internal / byte-identity-push watch / asterisks gate conditions /
  H41 merger-queue — none are rows).
- Posture UPHELD: P0 1->1 refuse-side TAIL-SUBSTANTIAL regrind-gated
  (close bar complete: 59752 DEC=0 + ENC/COMP EXACT + RAW-89 + N4 +
  N5-acceptance + N8/F2 + fresh unit + twobuild); P1 1->1 ZA-415;
  L0-COMP (refuse-side only, R37-ERRATUM, addendum gaps still owed,
  e00 LANE-OUT RAW n+6); R37-erratum cites clean throughout (no
  inverted form found); #53/#58 STANDS with pack6f/A45/#69 correctly
  added to no-probe list (legs-only, credit still ONLY M23 T6 7/7 —
  GAPLOG has zero wrap probes ✓); Q15 AFTER-REGRIND-GREEN kept;
  rerun closes (R42-rerun-2 R31-owns post-GREEN-split; rerun-3
  Q11-CONSUME advanced g1/g2/tie-break/residue/H2; rerun-6 A44
  PARTIAL + A44-DIRECT still owed) all sound.
- REFRESH43 vs OPEN-FIXES: R43 head + Closed-this-refresh43 +
  New-this-refresh43 restate identically. No fork.

## 5 — A46-carry dispositions

- A46-F1 (staleness): PARTIAL. pack6f-DIRECT leg SATISFIED (folded
  HERE). sanitizer-R2-DIRECT leg NOT folded at R43 → rides R44
  (triage) / A48 (audit check; R2 out of A47 wall). R43 correctly
  avoids repeating "sanitizer-r2? none" (its "none" lines cover only
  pack7/R8/sanitizer-r3, all true-absent). No fault — R2-allow at
  R43 unverifiable in-wall. See A47-F1.
- A46-F2 (N5 tension): SATISFIED. R43 adopts "N5 demonstrated,
  acceptance-owed" per A45-F4; converges A46-F2 recommendation.
  Never-cites updated (N5-accepted out). DONE.
- A46-F3 (numbering): SATISFIED-then-overtaken. A45 filed+folded as
  predicted. R43-rerun-6 "A46 owns next" now overtaken by A46-filed
  (different scope: R42-grade + R2 + pack6f) → fresh A47 owns R43
  (THIS audit). See A47-F2. No fault (Q9/Q10 pattern).
- A46-F4 (M9-stateless assumption): CARRIES. No R2 round in window;
  next sanitizer round cites-or-re-verifies M9. No action at R43.
- A46-F5 (DUT-targeting): CARRIES. Next sanitizer round names M38
  freeze 549d27ab + refusal-path exit-10 by execution + full tier +
  CLI sample + Linux LSan. #71 anticipates M38 re-round in regrind
  window — consistent, no conflict.
- A46 §5 carry-overs all land in R43: TAIL-REGRIND TOP ✓; R31-grade
  (expanded w/ pack6f-grade + R41/Q14-grade per A45-F1) ✓;
  PUBLISH-R5 DIRECT owed ✓; Q11-CONSUME remainder pack6f-updated ✓;
  post-R11 ✓; Q15 AFTER-REGRIND-GREEN ✓; #53/#58 ✓; M38-commit ✓;
  H41 extends +R30+R41+R42 ✓ (derivation-side H44 reconcile, A47-F3);
  R22/COMP-R10/S5.2/pins/budget/cleanup/e00 ✓.

## 6 — NEW findings (6 INFO, 0 faults, 0 refutes)

- A47-F1 (INFO, R2 fold rides R44/A48): sanitizer-R2-DIRECT triage
  fold NOT done at R43 (A46-F1 second leg). R44 OWNS (R2 CLEAN M36
  first-hand per A46 + #71 rows; residuals narrow G19). Audit-grade
  R2 check out of A47 wall → A48 OWNS (with estimator-revision +
  #70/#71 folds + H44 check per #71-item-6, plus this AUDIT-R47).
  Never cite R2-ungraded (A46 graded SOUND) or R2-folded (no
  triage fold yet).
- A47-F2 (INFO, numbering carry): R43-rerun-6 "A46-AUDIT owns
  R31/R43 + R30/R42..." + "A46 owns next audit" overtaken by
  A46-filed (R42-grade + R2 + pack6f scope; A44 stays closed).
  A47 (THIS audit) owns R43-fold. Next audit needs FRESH number
  A48 (coordinator confirms). A46 stays closed on its scope, never
  re-open. R44 to re-point the rerun line. No fault to R43.
- A47-F3 (INFO, H-packet reconcile): R43 "H41-extends (+R30+R41
  +R42)" + G21-41/17-mailbox in-window-true (A45-F9 + #69 basis)
  but derivation-side already H43-staged with H44 owning
  R42/A45/pack6f/R2 per #70/#71 (out of R43 wall). R44 must
  reconcile: adopt H44-owns language, retire "H41 extends R42";
  mailbox G21 now STALER-44/18 (verdict -18 stands). No fault.
- A47-F4 (INFO, label precision): R43-L33 gaps-carried shorthand
  "pack6e g3/g4/g5/g6" over-carries g4/g5 (CLOSED at R41 via Q14
  per R43-L45 + OPEN-FIXES — operative dispositions correct).
  Companion collision: gap-5 "(=pack6e g5)" still owed while "g5
  CLOSED" — true split is g5-TAKEN closed-R41 vs g5-shape-check
  rides gap-5. R44 reword; no grade/count impact (all
  line-internal, nothing double-rowed).
- A47-F5 (INFO, booking nit): R43 F3-PARTIAL carry bundles two
  non-F3 items (#68 intake, A43-F6-remainder one-liner) under the
  A44-next-step label. Both genuinely owed; no grade impact. R44
  track separately (#68 under mailbox-intake, F6 under A43-carry).
- A47-F6 (INFO, directness qualifier): pack6d-gap-4 CLOSED-direct
  rests on pack6f-restated pack6d values (uniform44 25-44, h1-meta;
  pack6d record never DIRECT-folded in any wall). UPHELD as
  mediated close — precedent H1-symbolic-PINNED on pack6d evidence;
  tie-break numbers are byte-checkable predictions, both EXACT.
  Never cite pack6d-direct. No re-open.

## 7 — Carry-overs (consolidated, none are rows)

- TAIL-REGRIND TOP (parent long run ONLY): 59752 DEC=0 + ENC==16794
  + COMP==45.2% EXACT under 549d27ab + RAW-89 redrive + N4 + N5
  acceptance + N8/F2 + fresh unit + twobuild. Closes P0. Gates G6 +
  G5-decode-leg + dec98->99. Sole P0.
- R31-grade (owns next): P0-close post-GREEN + Q11-grade DIRECT incl
  pack6f (S3.3/g1/g2/H2-rollback/solver/emission-header) + Q14-grade
  + R41/Q14-grade (A45-F1 second half) + R7-DIRECT + 77-pin + F3/F4
  + R1/PINSET-DIRECT + A38-INFO-2 + R39-F5 + #67/#68/#69 + PUBLISH-R5
  + R23-fold + ~98% re-derive. Grants per R43-rerun-2.
- R2-DIRECT triage fold (R44) + R2 audit-check (A48). PUBLISH-R5
  DIRECT owed (second-hand via #67). Publish NO (THREE blockers:
  P0-tail-substantial + emission-header-only-payload-ZERO + H2/H3
  parent-side; B1+B5 gate).
- Q11-CONSUME remainder: pack6f-gaps-1-8 + H3 + table-cost-revision
  (Q14 erratum; pack6f-416 corroborates UNDERpredict) + exact
  bit-margins + 2nd-HUF + meta/maxlen + bo-fold + Test4-T-HUF +
  T6-enc + enc-reverify + rig HUF rows + Q11-F1/F2 + d17 + pack6d
  gaps 1/2/3/5 parent-side + pack6e-H2-DIRECT + g6. Byte-identity
  watch rides parse pack (payload must preserve header-seam bytes).
- A48-audit (fresh number): R31/R43 + R2-check + estimator-revision
  + #69/#70/#71 + H44-packet + AUDIT-R47-fold checks. Post-R11
  confirmatory (sanitizer residuals ride here; no sanitizer-r3).
  Q15-ROUND fresh number AFTER REGRIND-GREEN. #53/#58 STANDS
  (credit ONLY M23 T6 7/7). M38-commit PARENT-OWED. H44 packet
  (R42/A45/pack6f/R2 rows). R22-direct + COMP-R10 + S5.2/T5-EXTENDED
  + pins + G21 queue + budget-cap + cleanup-HELD + e00-LANE-OUT.

## VERDICT-line

- R43: SOUND. pack6f DIRECT fold faithful (S3.3 both-dirs, h6
  ds-510-EXACT, residue-REFUTED-scoped, PAD1-split, solver-DONE
  C416-TAKEN-8b, tie-break-2/2, header-seam-LIVE-137b, 8-gaps
  1:1); g1/g2 + pack6d-gap-4 closes justified (gap-4 mediated,
  F6); A45 DIRECT fold faithful on second-hand convergence (#70);
  #69 intake-grade correct; 2+1+0 exact; open 30 HOLDS; P0
  refuse-side tail-substantial regrind-gated; zero new rows.
  R43 "A46-owns-next" + "H41-extends-R42" lines are windowed
  truths, globally overtaken — folds/renames owed R44 (F2/F3).
- A46-carry: F2/F3 SATISFIED; F1 PARTIAL (R2 rides R44/A48);
  F4/F5 carry to next sanitizer round. All §5 carry-overs land.
- Findings: A47-F1..F6 INFO (fold-carry x1, numbering x1,
  H-reconcile x1, label-precision x1, booking-nit x1,
  directness-qualifier x1). 0 flags, 0 refutes, 0 re-opens.
- AUDIT-R47 COMPLETE. No commits.
