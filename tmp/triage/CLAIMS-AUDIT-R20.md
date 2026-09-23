# CLAIMS-AUDIT-R20 — post-M35-fold rigor (2026-09-17)

Scope: (1) P0 mechanism-closed vs Q5 source; (2) refresh20 weakest-2;
(3) sanitizer-GO staleness (M34 DUT vs M35 tree); (4) SPECAPPEND-R8
second-hand audit; (5) ONE refutation experiment.
Method: read_file ONLY (REFRESH19/20, OPEN-FIXES, AUDIT-R19, Q5-ANSWERS,
AMENDLOG tail, DECISIONS M35 L1286-1375, SANITIZER-R1, MAILBOX tail).
No .c, no base search, no commits.

## 1. P0 mechanism-closed — per-sub-question vs Q5 source

### 1a. P0-Q1 (26 e00): tables UPHELD, attribution DOWNGRADED
- Fold fidelity VERIFIED: A1 dual-class C01/C11 + S7 positional +
  tag-11-only-09/low2/N=1; A2 (led,L0[6],T) keys + P1-refuted
  (09,00,T=1)->popcount2-even; A3 lo-sets + lo=0-ACCEPTS outside s01;
  A4/A6 hold; A5 REFUTED (L0[6] FULL n=255 NONZERO, s01ctx-n100);
  (d) 4 corrections (41/3, 91-dual, 0222/count, 09-L0[6]-split) +
  led-never-keys-N-alone. All match Q5-ANSWERS (a)/(d) verbatim.
- "CLOSED" OVERSTATES one half: the 26-row attribution (R10's 26 span
  cells outside Q3-QA / outside P1 L0-sets) rests on log-derived cell
  census (added_r10.log read, vectors NOT read) + oracle-native
  equivalents (every base RT-verified, but NOT true R10 bytes).
  True-bytes census is Q5-open-5 = Pass0 lane. Triage already keeps
  Pass0 + R11 owed — the schedule is honest, the LABEL is not.
- VERDICT: tables PROVEN-grade (oracle-direct, n=750+1046+512 subleg
  decodes); attribution PROBED-predicted, close-owed-at-Pass0.
  DOWNGRADE "P0-Q1 CLOSED" -> "P0-Q1 tables-closed, attribution
  predicted (Pass0 confirms)". No schedule impact.
- GAP-1 (minor): R19 trap "59/75 FILLABLE, never cite OPEN as
  blocking" vs Q5-open-3 (09-led 59B: NO Q5 instance). 59B coverage
  is partial (42/82-led only). u6x MUST SKIP-unknown (fail-closed
  accept per (e)) in 09-led-59B — safe direction, but the trap
  overstates FILLABLE. Re-word: "59/75 partial-fill; 09-led-59B
  SKIP-unknown".

### 1b. P0-B1 (21 e05/e09/e01): mechanism UPHELD, prediction OPEN
- Fold fidelity VERIFIED: floor knife-edge [23,0xFE] n=33 /
  [55,0xFE] n=65, NO u8 cap, 0xFF REF u32-chain; misfire = fixed-
  offset L-read parses DATA byte as L on multitok RAW -> bogus
  out-of-range -> refuse; predicts 21 = tc>1; FLUSH6 R10R1 head
  (L=0 vs [27,28]) confirms B1 FAIL vs oracle-ok. Matches (b).
- Prediction half OPEN: tc>1 census on the TRUE 21 needs Pass0
  (Q5-open-5). Single multitok family detailed (sp3A-n512-35B);
  breadth rests on probe counts (324 minted multitok), writeup
  details one. Adequate for gating, not instance-proof.
- GAP-2 (minor): re-gate rule "tc==1 + tok-pattern + L-form" —
  tok-pattern/L-form components unpinned in (b) (floor rule exact,
  pattern part P1-carried). Pin from P1 + (b) edges BEFORE HUNK1;
  u6x docket item, not a refutation.
- VERDICT: UPHELD as PROBED-predicted (triage's label already says
  CLOSED-by-Q5(b)+FLUSH6 — same label correction as 1a: mechanism
  closed, attribution predicted).

### 1c. P0-exclusion (B2/B3): UPHELD
- B2-NO empirical small-n (5/5s + tail + L0[9]-FREE); B3-NO B1-side
  STRUCTURAL (bo==fo parse-proof); B3 Q1-side live-but-passing
  (P1 re-confirmed). Matches (c). Load is low (u6x gates nothing
  on B2; documents only). CLOSED stands.

### 1d. P0-REV8 predicate: UPHELD as ANSWERED (not closed)
- Keyed conjunction + impossibility proof (s02 N-pass/L0-fail vs
  N-kill L0-pass/N-fail; same-led cross-regime byte sharing) match
  (e). Triage honestly says PREDICATE-ANSWERED + re-close owed.
- Note: impossibility grounded in s01ctx-n100 analogs; 59B-s07p /
  75B-s11 legs P1-carried (N 2->1 own-ctx), not re-probed. 59/75
  N-checks ctx-keying is a design requirement riding (a) tables.
  Re-close at R11 is the proof. No label change needed.

### Task-1 VERDICT
- Mechanism-PROBED: UPHELD (fold faithful to Q5 source throughout).
- "CLOSED" wording (Q1/B1 subs): DOWNGRADED -> tables/mechanism
  closed, true-row attribution predicted, Pass0/R11 close owed.
  Triage schedule already reflects this; label-only correction.
- Gaps: GAP-1 (09-led-59B unprobed vs FILLABLE trap), GAP-2
  (B1 tok-pattern unpinned pre-hunk).

## 2. Refresh20 weakest-2 challenge

7 closes: M35-T3T6-CLOSED / AUDIT-R19-fold / SANITIZER-R1-fold /
STAGE-R7-fold / MAILBOX-#22+#23 / Q6-absent / REFRESH16-absent.
5 UPHELD (checked):
- M35-closed: counts match DECISIONS M35 direct (T3 zero-warn;
  T4 925/8 = m24 14/5 + m26 21/3, 32 green incl L0cap/B1-len/
  Q1-gate+skip/match-wrap/roundtrip; T4b OK; T5 178/178 transient;
  goldens/flip-cell/c19-12/12/o79/freeze/vetoes as filed; T6 PASS;
  enc 5735/206343B + dec 1767; zero u6x racer re-check). UPHELD.
- AUDIT-R19-fold: summary matches file (SOUND, TC2 PROVEN-grade,
  B2 LIVE + c19a/c19b, 7/9 + 2 downgrades, S5.2 narrowed,
  replay queued). UPHELD.
- SANITIZER-R1-fold: counts match file (933/0, strict 34/34,
  2082 cells, Linux 33/34, F1/F2, gaps). UPHELD as fold;
  staleness judged in Task 3, not here.
- STAGE-R7-fold: NOT in my read-allow (second-hand for THIS
  audit); cross-checked R20 vs MAILBOX-#23 — pin 60080c8a,
  5432/5432, ENC_DIFF 1586, DEC_ZERO_ASYM 153, 112/112, 300.8s
  all consistent. UPHELD-as-consistent-second-hand. Minor flag:
  "SHRINK visible" (1586 vs 1664) is uninterpretted dry-run
  delta, not census — never cite as result (triage already
  says NOT-triaged + re-stage + rm shards; holding it to that).
- MAILBOX-#22+#23: match MAILBOX tail direct (supersede chain,
  staleness notes, gate deltas). UPHELD.
- (Corroborating non-fold: TESTLANE-GREEN correctly NOT folded —
  M35 record ends "m24/m26 pin flips owed", zero re-pin entry
  in L1300-1375. Triage's absence claim independently verified
  within the M35 record. Scope limit: "anywhere in file" not
  fully checked, but M35 owns T4 — absence there suffices.)

- WEAKEST (a) Q6-absent "CONFIRMED no-round": CHALLENGED.
  Absence-of-file is not a completable item — audit-R19's OWN
  T3b precedent (Q5-absent VACATED on exactly these grounds).
  Content true at fold (ENOENT direct), but counting it a CLOSE
  repeats the vacated pattern one refresh later. DOWNGRADE
  close -> time-bounded note (Q6-owed row itself stands).
- WEAKEST (b) REFRESH16-absent "CONFIRMED R15-latest": CHALLENGED.
  Same absence class, same precedent. ENOENT true at fold; not
  a close. DOWNGRADE close -> time-bounded note (R15-latest
  carry stands).

### Task-2 VERDICT: 5/7 UPHELD; 2 DOWNGRADED (Q6-absent,
REFRESH16-absent -> time-bounded notes per audit-R19 T3b
precedent). No content falsified; close-count 7 -> 5 + 2 notes.

## 3. Sanitizer-GO staleness (M34 DUT vs M35 tree)

- DUT pinned: M34 (enc f3b2fbd1 5158 + dec f1997067 1751).
  M35 tree: enc 5735/206343B (+577 = 566-line u32 section +
  wire/docs) + dec 1767 (+16 c19 region + 1-line wire).
  Unsanitized delta: ~566 lines NEW encoder code + 16-line
  decoder region on an accept path. GO is DUT-pinned; it does
  NOT transfer to M35 bytes. Triage's trap ("re-run owed
  post-M35/M36") is CORRECT and I hold it as the standing.
- c19/u32 unsanitized: FLAG, not accept. c19 sits on the len
  FAIL arm parsing attacker-influenced length bytes (over-long
  escapes incl escape-31 full-u32-range per S3.10) — exactly
  the shape class ASan/UBSan exist to check, and its new
  decode-through path has ZERO sanitizer executions. u32 adds
  566 lines with zero coverage. "Accept-only" is a direction
  proof, not a memory-safety proof — no transfer.
- F1/F2: lane-owned, correctly non-blocking (F1 gcc-only
  -Wmaybe-uninit lenb[1..2], no runtime evidence; F2 test
  harness leaks, zero port frames). NOTE: F1 is M34-DUT; post-
  u32 persistence unknown — re-triage at re-run, don't carry
  "low" blindly.
- Corpus note (no flag): 2082 synthesized cells, no true R10
  vectors — adequate for crash-finding (memory safety), not a
  correctness corpus. No overclaim in R1 (claims GO on memory
  safety only). UPHELD.
- Recommend: re-run on M35 tree BEFORE M36 (M35 exists now;
  cheap; de-risks the c19 accept-path before u6x stacks new
  decoder code beside it), not deferred to post-M36. Label
  until then: GO-M34-STALE. Never cite sanitizer-GO for M35.

### Task-3 VERDICT: GO-M34 UPHELD on its DUT; transfer to M35
REFUSED. Standing = GO-M34-STALE, re-run owed pre-M36 (sooner
than triage's post-M35/M36 window — sharpen, don't defer).

## 4. SPECAPPEND-R8 second-hand audit (8 entries)

- M35-close: direct (DECISIONS L1300-1375 cited; counts verified
  in Task 2). Honest direct. UPHELD.
- testlane-green 933/0: marked SECOND-HAND (brief + derived
  925+8) + "no direct re-pin record in wall, not independently
  verified". The MARK is honest. The CLAIM stays unproven: no
  re-pin entry in the M35 record (verified Task 2), and R20 +
  MAILBOX-#23 both stand RED-ON-PINS 925/8. NOTE per brief: a
  coordinator-inline 933/0 corroboration exists outside my wall
  — if so it raises corroboration count but does NOT repair the
  record: a re-pin unrecorded in DECISIONS is still unrecorded.
  Standing: RED-ON-PINS until a re-pin record lands in-wall
  (test-lane log or DECISIONS addendum). Line HONEST, claim
  UNPROVEN — treat as contested/intake-only, never cite green.
- Q5 batch: direct, matches Q5-ANSWERS (a)-(e) + counts. UPHELD.
- audit-R19: direct, matches file (SOUND + flags + 7/9 + 2 +
  S5.2-narrowed). UPHELD.
- refresh19: direct, matches (6 closes + #21 supersede + P0
  re-scope); sequencing note honest (folds T1-T2 checkpoint
  only; close + audit-R19 landed after — points at the M35/
  audit lines). UPHELD.
- sanitizer-R1: direct, matches file; DUT=M34 labeled. UPHELD.
- R7-stage: in R8's wall (direct for R8); second-hand for THIS
  audit — consistent across R20 + MAILBOX-#23 (Task 2).
  UPHELD-as-consistent.
- MAILBOX-#22: marked SECOND-HAND cross-check only. Honest.
  Content matches MAILBOX tail direct. UPHELD.

### Task-4a VERDICT: R8 second-hand marks HONEST (2 marked, both
genuinely second-hand; 6 direct verified or consistent). One
claim correction: testlane-green line honest, claim unproven —
RED-ON-PINS stands.

## 5. ONE refutation experiment (weakest claim)

Weakest load-bearing claim: L0[6]-treatment generalizes across
09-led contexts in the u6x narrow (A5 refuted one-hot-8 with
NONZERO-FULL at exactly ONE point — s01ctx-n100 active@H1 —
while Q5-open-1 (T=0 outside 09/one-hot), open-3 (09-led 59B),
open-6 (one-hot-vs-nonzero boundary) all cluster on 09-led
non-s01 contexts; HUNK1 bakes one choice for all of them).
- L0[6]-BOUNDARY probe (oracle lane, pre-hunk gate): sweep L0[6]
  over {00, one-hot-8 members, nonzero-non-one-hot x4} x
  {s01ctx-n100, S1 (09,00,T=1), 09-led 59B mint} all-else-fixed
  (~30 cells + controls, <60 decodes, existing o5.py harness).
- Prediction if tables extrapolate: s01ctx accepts all-nonzero;
  S1-context follows A2-keyed sets; 59B follows own-ctx sets.
- ANY mismatch (nonzero-non-one-hot REF in s01ctx variant, or
  one-hot-only acceptance in another 09 ctx) REFUTES the
  extrapolation and draws the ctx boundary BEFORE HUNK1 bakes
  either the A5-trap (one-hot-universal) or its mirror
  (nonzero-universal, which risks REV-8 re-close). Complements
  Pass0 (true-bytes) and the queued TC2/B2 replay; unqueued
  nowhere else.

## 6. Final verdicts

- P0 mechanism-PROBED: UPHELD (Q5 fold faithful). "CLOSED"
  wording: DOWNGRADED -> tables/mechanism closed, attribution
  predicted (Pass0/R11 close owed). Schedule unaffected.
- Refresh20 closes: 5/7 UPHELD; Q6-absent + REFRESH16-absent
  DOWNGRADED -> time-bounded notes (audit-R19 T3b precedent).
- Sanitizer GO-M34: UPHELD on DUT; transfer REFUSED ->
  GO-M34-STALE, re-run owed PRE-M36 (sharpened).
- SPECAPPEND-R8: second-hand marks HONEST; testlane-green claim
  UNPROVEN (RED-ON-PINS stands; coordinator-inline note does
  not repair the missing DECISIONS record).
- Triage non-fold of testlane-green: UPHELD (absence verified).

Gaps (owed, not findings): Pass0 confirmatory + R16-probe BEFORE
HUNK1 (urgency rising); L0[6]-boundary probe (this audit, pre-
hunk); GAP-1 09-led-59B SKIP-unknown re-word; GAP-2 B1
tok-pattern pin; testlane 8-pin flips (cheapest); sanitizer
re-run pre-M36 + F1 re-triage; TC2/B2-T5-replay + extensions at
wall-lift; Q6 round (Q5-open-1-6 + Q4b+); M36 + R11 (P0-close);
R19 census (runnable now); R7 re-stage + campaign; SPECAPPEND-R6
direct; G4-stale tag; #53/#58 wrap-rerun (STANDS).
