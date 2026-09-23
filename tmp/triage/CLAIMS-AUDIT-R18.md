# CLAIMS-AUDIT-R18 — adversarial audit of R18 oracle-less round + verdict-r15 HOLD + refresh17 closes (STAGE-6 BUILD)

Auditor: cleanroom-re. Wall: read-allow only (COMPVERIFY-R18; DECISIONS.md
M1-M34; REFRESH15-NOTES; REFRESH17-NOTES; FUZZDEC-R10; CLAIMS-AUDIT-R17;
SPECFINAL-v2 S1-S7; MAILBOX tail #18/#19). No main LZMESH, no evidence,
no .c. No commits.

Target claims: (1) R18 M34 TC1-CONFIRMED + TRAIL/R12CD-REPROVEN on
port-side-only proof + second-hand M34-T5 oracle legs; (2) verdict-r15
9/21 HOLD with P0 open; (3) refresh17 P0-row + 9 closes; (4) S5.2
conformance standing.

## Task-1 — R18 oracle-less verdict: legs VERIFIED as cited, label FLAGGED (narrow)

M34-T5 leg check (three sources: DECISIONS M34-T5, MAILBOX-#18, R15-notes
restatement — mutually consistent, zero contradictions):
- Sizes C1-C6 26/29/30/28/30/34 + n32/43/35/42/302/39 + R1/R2/R3/R1/esc/R8:
  present in all three; R18 §2 first-hand re-derives EXACT.
- C6 litc10 keep + C3/C5/C6 modes 0x00 + C1/C2/C4 0x40 len-REPEAT +
  bo==fo + ds==n + tag 01: DECISIONS and R18 agree verbatim.
- SELF 18/18 + o-dec-p 18/18 + oracle-ident 18/18 + p-dec-o 18/18 + e00
  RAW + determinism + freeze (run22/u19n24/u28n39/o79) + vetoes:
  present as cited. 279/279 arithmetic taken as recorded.
- YES, M34-T5 was really oracle-legged as cited — on paper.

Transfer chain for the 6 golden shapes is INTACT: R18 re-measures every
port-side pin first-hand and matches exactly, so the T5 record pins onto
live M34 bytes with no drift. R1/R2-inherit (audit-R16 flag) stays
CLEARED for goldens.

Downgrades (two, both load-bearing):
- (a) M34-T5 probe was transient ("rm after, zero files kept",
  DECISIONS T5 close). Oracle legs are SINGLE-SOURCE record-only: no
  bytes, no script, no hex to re-check. Corroboration count for the
  oracle-ident 18/18 leg = 1 (the merge record itself). R18 cannot
  re-verify (wall-blocked). This is weaker than M32-T5 (202/202, same
  zero-kept practice — systemic, not M34-specific — but load-bearing
  HERE because R18 leans the CONFIRMED label on it).
- (b) Sweep 132 flips: port-side ONLY. Oracle-accepts/ident unmeasured
  (R18 admits E1 re-baseline owed). "0 refutes" = 0 PORT-SIDE refutes;
  true refutation status needs the wall-blocked legs.
- Process note (positive): R18 harness off-by-one on LC2-family caught
  pre-verdict, fixed, rerun green. Honest catch; no verdict impact.

Verdict T1: TC1-goldens oracle chain INTACT-second-hand; TC1-sweep
oracle chain ABSENT. Label "TC1-CONFIRMED" DOWNGRADED to
"TC1-PROVEN port-side (goldens oracle-recorded via M34-T5, sweep
oracle-owed)". Narrow label FLAG — NOT an audit-R15-class
transfer-flag (pins transfer cleanly; only oracle-accepts on new
flips is unmeasured). TRAIL/R12CD "REPROVEN (port-side)" label is
honest as qualified; unqualified citation BANNED (trap below).

## Task-2 — verdict-r15 9/21 HOLD with P0 open: UPHELD as justified, one FLAG

- NO gate SHOULD flip color. P0 rides G6/G16, both DOWNGRADED within
  red with explicit re-green criteria (u6x + R11 + Q1-probe). G2/G4
  green = build-gate (zero FAIL = no REFUSE trigger) and corpus-gate
  (1232/0 on frozen corpus); flipping them red double-counts the
  defect G6/G16 already carry. G7 = merge-mechanics green; hazard
  correctly assigned to G6/G16, not the landing gate. Color-hold is
  the correct mechanism; downgrade-within-state was applied where
  the defect lives.
- FLAG (within-green qualifier owed): G4 smoke PASS on M10-identical
  corpus, now PROVEN blind to TC1 + Q1/B1 shapes (R10) — "PASS"
  without a STALE-corpus qualifier misleads downstream readers.
  Should read GO-STALE (corpus re-baseline owed, R7). Same caveat
  already applied to G2; G4 deserves the identical tag.
- Percent ~95% (decoder 98->96): JUSTIFIED-lean-lenient. First
  valid-breakage ever + T5 single-shape pin falsified + R9 baseline
  void argues the -2; bounded defect (47 shapes) + named remedy +
  explicit re-green argues against more. HOLD as watch item, not
  a downgrade.
- Verdict T2: 9/21 HOLD UPHELD; one qualifier FLAG on G4 (GO-STALE).

## Task-3 — refresh17 P0-row + 9 closes: weakest 2 CHALLENGED

P0 row TOP: UPHELD. Correct rank (47 valids refusing in tree > all
encoder work), split <=26/>=21 carried honestly, bake warning
present, M35-blocked-on-u6x correct, REV-8 re-close debt explicit.

Closes audit (9): R10-fold, REV-8-closed-binary, AUDIT-R17-fold,
R16-probe-supersede, u6x-intake, u32-1R-intake, r15-FLUSH1-partial,
IOS-R2-second-hand, G2-proven-blind-note.
- Other 7 UPHELD: REV-8 folded-with-debt honestly flagged (re-close
  owed post-narrow); u6x/u32/r15 intakes are folds not proofs,
  correctly labeled; R10/AUDIT-R17/G2 folds are direct-read.
- WEAKEST (a) IOS-R2 GO folded second-hand via #19: CHALLENGED.
  GO on second-hand evidence with no file in read-allow; the note's
  own trap says "direct fold owed... Never cite as direct-measured"
  yet counts it CLOSED. A GO-grade close on hearsay is the softest
  close in the batch. DOWNGRADE close -> intake-only (PENDING-direct).
- WEAKEST (b) audit-R16 Q1-misfire probe SUPERSEDED by Pass0/1:
  CHALLENGED. An UNRUN experiment superseding a FILED cheap gate;
  and different targets (R16 = Q1-misfire on QA frozen tag-11 blobs;
  Pass0 = split attribution on 259 e00 rows). Supersede conflates
  two questions and loses the cheapest pre-rework Q1 gate.
  RE-OPEN R16 probe as COMPLEMENTARY (run both; R16 decides
  misfire-existence, Pass0 decides split-attribution).

Verdict T3: 7/9 closes UPHELD; 2 DOWNGRADED (IOS-R2 -> intake-only;
R16-probe -> re-open complementary).

## Task-4 — S5.2 conformance gap: port-side-only does NOT meet it

S5.2 rule: "Conformance MUST be byte-compare vs Apple output per
cell, never formula-alone." R18 legs (SELF-exact, GOLDEN-byte pins,
FRAMING-spec, DETERM, PINSEL, e00-RAW) satisfy STRUCTURAL clauses
(S2 framing, S5.3 gates, S5.4-shape behavior) — ZERO of them are
Apple byte-compare.

S5.2 scoreboard on M34 DUT (per-cell byte-compare vs Apple):
- TC1 goldens: 18/18 byte-compared per M34-T5 RECORD-ONLY (zero
  files kept; single-source). Holds unless refuted, not proven.
- TC1 sweep flips: 0/132 byte-compared (oracle-confirm owed).
- TRAIL: 0 cells re-compared on M34 (R17 dual-decode 514/514 was M32
  DUT; u30-additive-last no-effect argument is first-hand REASONING
  from DECISIONS diffs, not byte-compare — sound but S5.2-insufficient).
- R12CD lane-exact: 0 (inputs out-of-wall; 75 family-proxy legs clean
  but proxy != lane cells).
- Carryovers: E1 re-baseline (132 new idents) + R6 rerun still owed.
- S5.2 generator-coupling warning respected: R18 records sizes as
  pins/INFO, no universal hardcode — no finding there.

Verdict T4: GAP CONFIRMED. Port-side-only proof meets S5.3/S2-shape
but NOT S5.2's per-cell Apple gate. Owed at wall-lift: full oracle
cross-leg battery on M34 DUT (T5-replay + sweep sample + TRAIL/R12CD
re-compare). Nothing in R18 may be cited as S5.2 conformance.

## Task-5 — verdicts + refutation experiment

Per-claim verdicts:
- R18 TC1-CONFIRMED (unqualified): DOWNGRADED -> TC1-PROVEN
  port-side, goldens oracle-recorded, sweep oracle-owed (T1).
- M34-T5 legs as cited: UPHELD present-and-consistent (record-only
  caveat: single-source, zero files kept).
- R18 TRAIL/R12CD-REPROVEN (port-side): UPHELD as qualified;
  unqualified citation BANNED.
- R18 "0 refutes": UPHELD port-side-only; oracle-side refutation
  status UNKNOWN (wall-blocked).
- Verdict-r15 9/21 HOLD: UPHELD (T2); G4 qualifier FLAG (GO-STALE).
- Refresh17 P0-row: UPHELD; 7/9 closes UPHELD; IOS-R2 DOWNGRADED to
  intake-only; R16-probe RE-OPENED complementary (T3).
- S5.2 standing: GAP CONFIRMED, port-side insufficient (T4).

ONE refutation experiment (weakest claim = record-only M34-T5
oracle-ident 18/18 underpinning the CONFIRMED label):
- T5-REPLAY: reconstruct the 6 TC1 golden inputs (GAPLOG-u30
  run-structures, in-wall per R18 §2), run port-enc + oracle-enc +
  o-dec-p + p-dec-o (18 cells x4 legs, ~72 execs + freeze spots).
- Prediction if claim holds: 18/18 oracle-ident + all cross-legs
  exact at pinned sizes/modes/counts.
- ANY nonident or refuse REFUTES the load-bearing leg and voids
  TC1-CONFIRMED (goldens drop to port-side-only) until re-proven.
- Cost trivial; QUEUED at wall-lift (oracle contact currently
  blocked). Extension if replay holds: 12-cell sweep-flip
  oracle-accepts sample (decides whether the 132-flip census
  generalizes Apple-side).

Gaps (owed, not findings): T5-replay at wall-lift; sweep 132
oracle-confirm (E1 re-baseline); TRAIL/R12CD oracle re-compare on
M34; R12CD lane-exact inputs (GAPLOG-u27 out-of-wall); Pass0/1 +
R16-probe runs before u6x bakes split; R11/R7 reruns; primes defs
(r0l/r3c/x8vo); G4 corpus re-baseline; IOS-R2 direct fold.

Traps (do NOT regress):
- Never cite R18 "TC1-CONFIRMED" unqualified; use the T1 label.
- Never cite "0 refutes" without port-side-only qualifier.
- Never cite M34-T5 oracle legs beyond record-only (zero files kept).
- Never cite "26 Q1 / 21 B1" as measured (<=26/>=21, T2-R17 stands).
- Never cite IOS-R2 GO as direct-measured (intake-only until fold).
- Never cite R18 as S5.2 conformance (gap confirmed, T4).
