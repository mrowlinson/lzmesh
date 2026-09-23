# AUDIT-R30 — Q8-fold chain audit (triage-R30 + verdict-R21 + u6y-partial + pack2)

Date: 2026-09-17. Wall: read_file ONLY REFRESH30-NOTES.md, OPEN-FIXES.md
(R30 heads), verdict REFRESH21-NOTES.md, Q8-ANSWERS.md, GAPLOG-u6y.md,
GAPLOG-pack2.md, MAILBOX.md tail (#45). No base search, no .c, no commits.

OVERALL: chain SOUND. B2 downgrade justified, P0 dead, R21 zero-flip
correct, u6y mechanism proven (frozen-class), pack2 gates well-formed.
7 new findings (T1–T7): 2 major (CC-oracle leg missing; battery-prescription
tension), 1 flag (u18-P1 cap-suspect), 1 moderate (M35-T5 split), 3 process/
minor. No fabrication signal anywhere.

## 1. Triage-R30 — UPHELD with 2 flags (T5, T7)

- B2 P0-grade→P1-AGREE: UPHELD. Q8 first-hand kills all three P0 premises
  (M35-T5 oracle-accepts refuted-testable; S3.10 MUST-accept refuted on
  oracle; P0 set EMPTY on all reconstructions). Downgrade follows.
- P0-slot CLOSED-VACATED, 0 P0: UPHELD. Open-31 arithmetic HOLDS
  (R29 31 −1 P0 B2 +1 P1 u18 = 31; revision+R19 rows net-0 in B2-agree
  line; #43 net-0; note resolved net-0).
- Grade split 3 substance + 1 intake + 1 note: UPHELD
  (Q8-fold + B2-regrade + u6y-FLUSH1-tracked; #43 intake; R29-note
  resolved-not-carried per T3b-close precedent).
- R20-§3 ADJUDICATED (behavior legs STAND agree-record, P0-grade
  classification REFUTED-as-P0): UPHELD. Q8 corroborates refuse direction
  (30/30 REF) and twin-diverge direction at u=2,3,4 same-dir. Faithful
  citation ≠ true record distinction (audit-R26-T4 unaffected,
  different record — M36-T5 vs M35-T5) VERIFIED via #38/#39 rows.
- M35-T5-revision row NEW: UPHELD as tracking row, FLAGGED on scope —
  see T4 (must split port-half vs oracle-half).
- R19-shapes OPEN u6y-owned, M37 CONDITIONAL, T5-replay-EXTENDED
  both-accept→both-refuse REVISED, sanitizer-B2-540x RE-READ fail-open
  (GO-M35 STANDS, memory-safety axis): all UPHELD, each follows from Q8.
- S3.10 CLOSED form-gate + Q17-precedent NARROWED: UPHELD for the
  frozen-count class arbitrated; CC-class oracle leg owed — see T1.
- u6y PIVOT (repair→redrive+verdict + R19-exact ordered): UPHELD; converges
  with #44 pivot independently. "Never cite u6y-landed/repair-needed" guards
  correct at R30 read (FLUSH1-only; FLUSH2/3 now filed — see carry-overs).
- u18-twin NEW P1: FOLDED correctly from Q8 §e but CAP-SUSPECT — see T3.
- Caveat (minor, not a finding): Q8 replica census is 6 exact + 1 n44 analog
  (L2R5-exact out-of-wall for Q8); R20's 9 replicas not all shape-exact on
  oracle. Class covered by analog; L2R5-exact oracle leg unprobed. Never cite
  "all 9 R20 replicas oracle-refused" — cite "6 exact + analog, 30/30 legs".
- FLAG T7 (wording): "G16-GO B2-clean" over-broad vs verdict-R21's retained
  P1-note (R19-question + R12 + revision + u18 still owed). Narrow to
  "P0-qualifier lifted; P1-note carries B2-agree record" at R31.

## 2. Verdict-R21 — UPHELD (zero-flip correct, qualifier-lift right call)

- 10/21 HOLDS, ZERO flips: UPHELD. G16 already green since R20; Q8 removes
  the P0-threat inside its qualifier without touching the R11 proof — color
  cannot move. No other gate meets flip bar (G6 R7R1-gated, R7 stalled;
  packer pre-emission; sanitizer M36-stale).
- G16 qualifier P0-grade→P1-note (not full removal): RIGHT CALL. Retained
  items (R19-question, u=18-flag, mechanism-unproven-at-read, R12 owed +
  standing R20 quals) each still owed at R21 read. Note: u6y FLUSH2 now
  proves mechanism — R22 may drop that leg, keep the rest.
- G6 HOLD (R7R1-gated, c19-record REVISED, P0-non-growth HOLDS): UPHELD.
- G12 HOLD with S3.10-leg folding into G16-P1-note (no G12 flip): UPHELD,
  correct scoping (G12 = Q7-UPHELD + T4 + Still-OPEN-6, all unchanged).
- G19 nuance (B2-540x STANDS as port-side EXECUTIONS; only the M35-T5
  oracle-accepts half refuted): UPHELD — precise, matches Q8 §d + R2 rows.
- ~97% HOLD (wash: Q8 leg gained, record-debt found, two P1 items opened):
  UPHELD as judgment call. 0 P0 / 2 P1 / open-31 counts match triage-R30.
- #44 restatement inside R21 Flush-1 matches #44 direct: FAITHFUL.
- FLAG T5 (process): R21 cites REFRESH30 ENOENT (fell back to R29 + #44)
  yet REFRESH30-NOTES.md + R30-headed OPEN-FIXES.md exist in triage lane
  (same ENOENT cite in #44, #45). Filed-after or wall-hidden — reconcile
  at R31 (fold #44/#45 + u6y-FLUSH2/3 + pack2 + R21; confirm no forked
  counts). No content conflict found: R30 and #44 converge (same pivot,
  same rescope, same counts).

## 3. u6y-partial (FLUSH1–3 + VERDICT) — mechanism UPHELD, 3 findings (T1, T2, T4-half)

- Mechanism TRACE-PROVEN (frozen-count R20 class): UPHELD. Gate-trace 9/9
  (B1 SKIP ×9, FETCH NOLANES ×9, Q1 UNREACHED/HUNK-A-never-runs,
  LEN5B-BOUNDS, REPLAY FAIL ×9) + M35-recon A/B 83/83 ret+bytes IDENTICAL
  (0/9, 25/29 @ds-cap div exactly u=2,3,4,18) + recon VALIDATED as true
  pre-u6x (R10-47: 0/47 recon vs 47/47 lane). Brief HUNK-A premise REFUTED
  by trace. "5 u6x hunks" vs triage "H1+HUNK-A+F9c+H2+HUNK-B+M23" — CONSISTENT
  (M23 kept, 5 stripped).
- Forge-drift root cause (frozen counts, C16-bounds + C19 off-by-4 ALWAYS,
  pre-existing structural, NOT u6x regression): UPHELD for the R20 class.
  Direction corroborated by Q8 (refuse==refuse, zero regression signal).
- HONEST-PARTIAL verdict (NO fix cut; forcing ACCEPT needs write-FORBIDDEN
  fetch/replay/C19 surgery + P0-reopen risk): UPHELD — correct call, and Q8
  agree-proof confirms nothing on the refuse path needs repair.
- Freeze (ZERO edits, cmp silent, 68842B) + compile C11 clean + R10-47
  47/47 + REV-8 8/8 recon-sha-verified + o79 6/6 =F10b + L0cap 3+3+2 +
  mut-spot 43/43 + m24 19/0: UPHELD as stated (first-hand lane record).
- CC-legal claim (lenc+=4: 6/6 ACCEPT + 29/29 twins agree, lane-side):
  INTERNALLY sound but ORACLE-UNTESTED — see T1 (major). Consistent with Q8
  (Q8 probed frozen-count only) but Q8's form-gate predicts trouble.
- u=18 cap-artifact analysis (lane@cap31 ACCEPTS byte-ident to port out;
  @70000 fails end checks; port output = prefix accept): PLAUSIBLE, rests on
  2 port-dec vectors + merge record — see T3 (flag, don't close yet).

## 4. pack2 chain — UPHELD with 1 query (T6)

- Oracle-gate GREEN 8/8 + 3/3 aggregates, exit 0, enc untouched, -Wall
  -Wextra clean: CREDIBLE as a RUN. Caveat: runner vectors "mirror selftest
  checks" → green is re-execution, not new coverage. Grade stays
  validity-not-identity; byte-ident awaits H3. UPHELD with that caveat.
- PRECEDENCE AMBIGUOUS: UPHELD as well-formed record. Internal coherence
  checks pass: quoted text pins boundary not order; overlap set n=1..10
  all-equal genuine; n=0 exclusion reasoned (vacuous alleq); both readings
  grounded (A list-positional = current oracle L6148-before-L6150,
  unasserted so Task-1 green unprejudiced — honestly disclosed; B cost
  floor with tok-RAW rationale correctly scoped as token-domain);
  distinguisher (5×'A' + n=1/10 edges) decisive; controls valid (n=11 alleq
  → REPEAT both; n=5 mixed → RAW both). SPEC-text quotes UNVERIFIABLE from
  audit lane (SPEC forbidden) — verification owed to a SPEC-readable lane.
- T5 SOLVER-ATTEMPT HELD, no fake solver: UPHELD — correct stop (u31/u33
  lesson applied). T5-ambiguity-independence (n=51>10, alleq=0): CORRECT.
- H1/H2/H3 gates: WELL-FORMED. H1 concrete+falsifiable (golden len[44],
  maxlen≤10, Kraft==0x10000, OR S3.7 grant); H2 concrete questions
  (buffer identity + stale-byte window + S3.12 restore); H3 concrete legs
  (byte-ident + Q00/R02 pads). Each names its unblocker. UPHELD.
- Verdict line ("RUN green, AMBIGUOUS-recorded, T5 HELD-shaped,
  oracle-gate green / solver owed"): MATCHES task evidence. PACK1-COUNT-
  REPLAY "READY-as-validity" consistent with P4 plan. #45 pack2 rows FAITHFUL.
- QUERY T6: priors cite enc 6356 vs last pack1 fold (Task5) 6130 — +226
  lines unexplained in allowed lanes. Reconcile before citing pack2-green
  as packer-state (likely Task6+/a-rounds outside allow — lane to confirm).

## 5. New findings (T-series)

- T1 — CC-ACCEPT ORACLE LEG MISSING (MAJOR, new, u6z/R12-owned): u6y's
  CC-legal lane-accepts (6/6 + 29/29) were never probed on oracle (wall-
  blocked at u6y write; Q8 probed frozen-count only). Q8's form/minimality
  gate is value-independent — it plausibly refuses NON-MINIMAL form
  regardless of declared counts, i.e. CC over-long too. If so, lane
  CC-accept is oracle-DIVERGENT fail-open (c19-class direction). u6y's "M36
  CORRECT, zero defect" therefore holds FROZEN-CLASS ONLY. "S3.10 HONORED
  on grammar-legal forms" is lane-scoped until the oracle leg exists.
  OWED before R12 battery expectations are written: oracle probe of CC
  shapes (Q9 or R12-oracle-leg). Never bake lane-accept into a battery.
- T2 — BATTERY-PRESCRIPTION TENSION (MAJOR, u6z/R12-owned): u6y "R11 battery
  MUST use count-consistent forges" + u19n24 CC-exclusion ("inexpressible")
  would DROP the u19n24 agreed-refuse class from coverage — yet Q8 shows it
  probeable (frozen 29B REF) and agreed. And CC-accept expectation is
  oracle-untested (T1). RESOLUTION: R12 battery keeps BOTH legs —
  (a) frozen-census (Q8 30-shape, expect port==oracle REFUSE per
  #44/R21 rescope) AND (b) CC forges where expressible with ORACLE-FIRST
  expectations (probe, then assert equality whatever the oracle does).
  u6z to reconcile explicitly; do not cite u6y prescription bare.
- T3 — u18-P1 CAP-ARTIFACT SUSPECT (FLAG, lane-owned): u6y FLUSH2 shows port
  u=18 ACC rides ds-cap (prefix accept; @70000 end-checks fail → agrees with
  oracle REF). Triage-R30 NEW P1 (fail-open overaccept) may collapse under
  cap-controlled re-probe. HOLD P1 as CAP-SUSPECT; OWED: port@70000 vs
  oracle on u=18 twin. S4.4-C17 bound (+14 no-clamp) + (floor,cap) sweep
  carry regardless — they rest on oracle-side observation, not the P1.
- T4 — M35-T5 REVISION MUST SPLIT PORT-HALF vs ORACLE-HALF (MODERATE,
  record-owned): Q8 refutes the ORACLE-accept half (analogs REF). The PORT-
  accept half is UNREFUTED and possibly CC-salvageable (u6y CC lane-accepts;
  M35-T5 port legs could be count-consistent). Current row text ("12/12
  REFUTED-where-testable") over-broadly tars the port half. Refine at R31:
  oracle-half REFUTED / port-half UNREFUTED-possibly-CC (cite u6y CC
  lane-repro as the salvage hypothesis, re-measure forbidden — bases gone).
- T5 — R30-VISIBILITY FORK (PROCESS): #44, #45, R21 all cite REFRESH30
  ENOENT, yet R30 files exist in triage lane. Reconcile at R31/next-mailbox:
  fold #44/#45 + u6y-FLUSH2/3 + pack2 + R21 into triage; confirm counts
  unforked (all three sources agree 0 P0 / 2 P1 / open 31 / 10/21, so
  expected-clean, but the fold is owed, not assumed).
- T6 — ENC 6130→6356 PROVENANCE GAP (QUERY, packer lane): +226 lines between
  pack1-Task5 fold and pack2 priors, unexplained in allowed lanes. Lane to
  confirm (Task6+/a-rounds?) before pack2-green is cited as packer-state.
- T7 — "G16-GO B2-CLEAN" WORDING (MINOR, triage): narrow to "P0-qualifier
  lifted; P1-note carries B2-agree record (R19-question + R12 + revision +
  u18)" to match verdict-R21. Fix at R31.

## 6. Carry-overs (all still owed, none blocking the audit)

- u6z: R19-exact redrive FIRST (frozen-vs-consistent counts) → VERDICT
  (NO-DEFECT vs fix) → M37? (VACATE vs dec-only) → R12-refuse-equality
  (B2-P1-close). Includes T1 oracle-CC probe + T2 battery reconcile + T3
  cap-controlled u18 re-probe.
- R7 RESUME + R7R1 Task3 triage (gates G6; cheapest gate-moving work) → G5.
- R12 rescoped (PAIR-PROV FIRST + Q8 30-shape census + u=18 spot + 0-new +
  REV-8 standing + R11-lineage).
- M35-T5 revision (T4-refined) + R19-shapes question + ADDENDUM-R36 merge
  (mark B2 PROVISIONAL→PROVEN per u6y FLUSH2; Block D anchor-based).
- Packer: H1/H2/H3 + A-vs-B distinguisher → pack3; P3 fallback BEFORE P3;
  PACK1-COUNT-REPLAY at P4; T6 query.
- Post-R11 confirmatory: T4 (ZERO decodes) + T5-FROZEN-hygiene + q1-gate +
  pre-gates L0[6]/Pass0/R16 + sanitizer-M36 ASAP + (floor,cap) sweep.
- S5.5 (k,g)-informed re-analysis; L0-COMP decision + v2 addendum;
  wrap-probe #53/#58 + M12; T5-replay-EXTENDED (both-refuse expectation);
  pins batch (TC1/trailing/R10/R11/R12-over-long-refuse + iOS absolute +
  M36 re-green); Q7-followups; two-build + docs/license batch.

## Appendix — count verification (re-added in-audit)

- R30 split: 3 substance (Q8-fold, B2-regrade, u6y-FLUSH1-tracked) + 1
  intake (#43) + 1 note (R29-note resolved) — matches "never bare-3/4".
- Open: R29 31 −1 (B2 P0→agree-record) +1 (u18 P1) = 31; 0 P0 + 2 P1
  (ZA-415 + u18) + 3 split + 1 intake + 1 audit + 5 enc + 6 verify + 0
  merges + 1 coord + bundle/models/batch-7 — structure matches R29 with the
  single P0→P1 slot conversion. R21 + #44 + #45 independently agree.
- Q8: 30/30 ol REF 0 ACC; budget 53/200 (12 + 24 + 11 + 6 = 53 ✓); 0 crash
  0 nondet; redrives [10,10] ×2.
- u6y: 83-vector battery M35-recon==M36-lane 83/83; CC 6/6 + 29/29;
  R10-47 47/47; REV-8 8/8; o79 6/6; L0cap 3+3+2; mut-spot 43/43; m24 19/0.
- pack2: 8/8 oracles zero-fail + 3/3 aggregates, exit 0, enc 6356 untouched.
- Verdict: 10/21 (G1/G2/G3/G4-STALE/G7/G9/G10/G13/G15/G16-P1-note + wall/iOS),
  11 red, zero flips, ~97% HOLD (98/94/96/55).
