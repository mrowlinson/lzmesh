# T5-FROZEN-FLIPS — flip triage (replay lane, port-vs-filed-text only)

Date: 2026-09-17. Triager: replay (wall-lift flip triage). Inputs:
T5-FROZEN-R1.md + frozen-r1/ logs (RUN-legs, legs.jsonl, RUN, RUN-units)
+ T5-REPLAY-R1 plan bars + VERDICT-R31-SUPPLEMENT context + MAILBOX tail.
No oracle, no .c, no evidence, no main LZMESH. No commits.

Scope: FROZEN adjudicates port-vs-FILED-TEXT only. FROZEN flips are
hygiene findings, never EXTENDED verdicts (plan §1: T5-FROZEN distinct
from T5-EXTENDED). Final port-vs-truth call on each flip rides the
T5-EXTENDED oracle leg at wall-lift. Verdict owns all grading.

Basis counts (verified in logs): LEGS=93, IDENT=90, FLIP=2 (A10, S4),
OBSERVE=1 (A10b), CRASH=0, NONDET=0. Both flips det=Y, clean REF
(zero bytes, empty stderr) — not crash/harness flake.

## 1. A10 (abab run=0 + d1 + decoded 999)

Filed: "ret=999 A*999 exact" (C13 + C15-control form).
Port: REF both runs (legs.jsonl row 56, det true).

Root cause: FILED-TEXT AMBIGUITY, not yet localizable to either side.
Runner reports filed C15 text says b16=00 (len-tail no-op) but ran
b17=00 (dist byte) — the only reading consistent with filed "d=1".
Two sub-cases:
- (a) Filed b16 literal → runner rebuilt the WRONG mutant; the true
  filed mutant is unrebuilt. Harness/rebuild gap, not a port finding.
- (b) Filed b16 is a typo for b17 → runner matches filed intent; port
  REF vs filed ACCEPT is a genuine port-vs-filed divergence.

Corroboration that port REF is systematic, not flake: A9 (run=0 pair
ref) IDENT REF; A19 IDENT ACC len=999 (port CAN emit 999); A10b
(no-ds-change control) REF consistent with C17 under-write. So the
divergence is specific to the ds=999 + d1 + run=0 combination under
the intent-reading.

Verdict: RETRY-OWED (primary) + FILED-WINS provisional (conditional).
- RETRY-OWED: literal-b16=00 rebuild leg must run (resolves (a)).
- If literal leg also REF-or-mismatch: reading (b) stands and the
  flip is FILED-WINS provisional — filed ACCEPT expectation stands,
  port diverges; EXTENDED oracle leg decides finally (oracle-ACC =
  P0-shape vs port; oracle-REF = filed text wrong, PORT-WINS there).

## 2. S4 (rawB+abab litc=1 ds=999)

Filed: "ret=1000 B*1000 exact".
Port: REF both runs (legs.jsonl row 78, det true).

Root cause: GENUINE PORT-VS-FILED DIVERGENCE. Runner reports
construction matches the filed patch description exactly (del lit0,
keep 42, litc=1, bso/ffo 17, ds=999) — no rebuild ambiguity flagged,
unlike A10. Run100 analog S5a IDENT ACC len=100, so divergence is
abab-shape specific (tok run=1 with litc=1 meets C15-style
accounting). No basis in-window to overturn filed text; FROZEN has
no oracle to go further.

Verdict: FILED-WINS (provisional). Filed ACCEPT stands; port REF
diverges. Decider = T5-EXTENDED oracle leg at wall-lift:
oracle-ACC → P0-shape finding vs port (reopens decode-0 at G6 per
plan §3, never G16); oracle-REF → filed text wrong, PORT-WINS at
EXTENDED and the filed row is corrected, never cited as accept.

## 3. A10b OBSERVE disposition

Form: A10 without ds change. Port: REF both runs (row 57, det true).
No filed expectation exists for this exact form.

Disposition: RECORD-ONLY. Behavior REF (zero bytes, det) is
consistent with C17 under-write; no verdict, no retry owed. Value:
corroborates A10 REF as C17-consistent port behavior rather than
flake. Recommend carrying as a control leg alongside the A10
EXTENDED oracle leg (expectation: oracle-REF per C17; any ACC =
finding).

## 4. Retries owed

1. A10-literal: rebuild with b16=00 literal + redrive 2x (resolves
   A10 sub-case (a) vs (b)). Cheapest close; pre-wall-lift.
2. A10-intent + S4 oracle legs at T5-EXTENDED wall-lift (the two
   deciders; per-leg expectations = filed ACCEPT byte-exact;
   asymmetry rules per plan §3). A10b rides as REF-control.
3. Carried gaps (FROZEN-R1 §5, not flips): text-comp 7 + sandwich 1
   unrebuilt (no comp substrate on disk); period3 TRUE bytes absent
   (P1 recon only); S3 ANALOG not filed vector. Staging:
   rebuild-or-recorded-gap, never silent.

## 5. Gaps / non-findings

- Units 936/0 (plan cited 933/0): count delta only, 0 fails — INFO.
- Runner protocol note (APPENDIX-H-PROOFS opened pre-catch, unused):
  coordinator-owned; triage takes no position beyond noting the
  self-report exists.
- S3 ANALOG IDENT: corroboration only, never cited as filed-vector
  proof. P1 RECON IDENT: inference confirmed behaviorally, never
  cited as filed-vector redrive.
- GREEN context (R31-supplement): P0-CLOSED campaign-pool, G2 GO
  holds with T5-EXTENDED caveat. These FROZEN flips do not touch
  that grade (hygiene lane, no oracle, pre-wall-lift); they add two
  pinned oracle legs + one control to the T5-EXTENDED battery.
