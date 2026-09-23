# CLAIMS-AUDIT-R24 — refresh24 rigor (grade-split + fence + narrowing/self-correction/qualifier)

Scope: (1) refresh24 4+1+1 grade-split (each close justified?);
(2) SIB-DIVERSITY fence (well-formed? frozen correctly?
zero-decodes honest?); (3) F9a-label narrowing + R5
self-correction + ios qualifier; (4) ONE refutation experiment
for weakest claim.
Method: read_file ONLY (REFRESH24-NOTES, OPEN-FIXES,
CLAIMS-AUDIT-R23, GAPLOG-u6x, IOS-R3, verdict REFRESH18-NOTES,
MAILBOX tail). No .c, no base search, no commits.
Caveat: AMENDLOG-R10 + GAPLOG-pack1 + Q7-dir NOT in read-allow;
R10/pack1/Q7-probe claims graded via audit-R23 + mailbox
corroboration, flagged where direct verification owed.

## 1. Grade-split 4+1+1: all closes JUSTIFIED, split HONEST

Claimed: 4 substance (AUDIT-R23 FULL + IOS-R3 DIRECT +
SPECAPPEND-R10 DIRECT + u6x-FLUSH9b/9c) + 1 intake (MAILBOX
#30+#31) + 1 time-bounded note (Q7-absent) + R23-bundle ROLLED.

- AUDIT-R23 FULL fold: FAITHFUL. T1 (SOUND + reopen CORRECT
  triple-agree F8->F9a->F9b same 3 rows + R11-falsifiable YES
  + 2 label downgrades verbatim + thin-tail FLAG feeds §5),
  T2 (GO-scoped floors+no-regress + M35-delta CONDITIONAL +
  qualifier-carry MANDATORY), T3 (HONEST zero-unmarked,
  normative NONE), T4 (R5 intake-downgrade + FLUSH9a labels +
  R23-u6x-row STALE), T5 (fence) — every element matches the
  audit file text, including arithmetic and row IDs. UPHELD.
- IOS-R3 DIRECT fold: FAITHFUL, verified field-by-field vs
  IOS-R3.md: DUT md5s 4a99a054/9d14f2c0 + mtimes frozen +
  Xcode 27/clang 21/SDK 27 + u31/u6x 0 refs; 558/558 sim+host
  byte-identical; pins + mutant 51/51 + M20 4/4 + 231/231 enc
  + 14/14 hexpins + determ 8/8; fire-nowhere; floors
  7.0/7.0/14.0-ld + nm set-identical 19/19/18 11th round +
  libSystem-only + 138 = 135+3; sim-arm64 FOR REAL,
  device/x86_64 static-only; __text +7,420; T5 GO + 3 gaps.
  Grade GO-scoped + CONDITIONAL + qualifier per audit T2.
  Intake-only caveat PARTIALLY relieved (smoke axis only) —
  exact right scope. UPHELD.
- SPECAPPEND-R10 DIRECT fold: FAITHFUL-as-corroborated
  (no direct verify in-allow). H38-H44 + normative NONE +
  7-entry list + numbering-slip ("Tasks 1-6", file = 5 tasks)
  + 2-rounds-stale basis all corroborated by audit-R23 T3
  (marks HONEST zero-unmarked) + mailbox #31 (same entries,
  same slip). perf-R5 SECOND-direct-fold recorded WITHOUT
  stealing triage-direct — honest split ("triage direct
  STILL OWED, file not in read-allow"). UPHELD with
  corroborated-not-direct tag.
- u6x-FLUSH9b+9c fold: FAITHFUL, verified vs GAPLOG text:
  17/47 (13/13 + 0/8 + 0/5 + 4/21) + 5/8 exact-3-reopen +
  B1-L0-uniform 17/17 + full-SKIP REJECTED + Q1-fix + 30/47
  + 5/8 + 27/43 monotonic + freeze EXACTLY-1-hunk + HONEST-
  PARTIAL + blockers B1-17/R8-3 + a8 AUTHORIZE-OWED zero
  bytes. Overfit watch (2-sample triples) carried. UPHELD.
  TIMING NOTE (not error): GAPLOG now carries FLUSH10a
  (attempt-8 census + fix SHAPED-UNCUT, dec.c still unedited)
  — R24 predates it; F10a fold owed next round (same pattern
  as R23-u6x-row -> F9b/F9c).
- Intake MAILBOX #30+#31: staleness calls VERIFIED: #31 "No
  audit-R23" STALE (filed); #30 "FLUSH9a zero-edits / IOS-R3
  ENOENT / R9 latest / R22-latest" all STALE (baseline+fix
  filed, R3 GO filed, R10 filed, R23 base). "pack1 code-zero
  / Q7 ENOENT" HOLD verified. UPHELD.
- Note Q7-absent: ENOENT + probes-in-flight dir-listing-only
  + NOTE-not-close per T3b. Honest; no Q7-owed row. UPHELD.
- Split honesty: "4 substance + 1 intake + 1 note — never
  cite bare 4/5" enforced in counts + traps. R23 back-split
  (3+1+2n) consistent with mailbox #32/#33. Open 29 = 28+1
  fence; Q7/packer/ios all net-0 with stated reasons (ios:
  R3-DIRECT replaces absent-note, absolute-pins follow-up).
  Arithmetic HOLDS. UPHELD.

Task-1 VERDICT: 4 substance UPHELD (1 corroborated-not-direct),
1 intake UPHELD, 1 note UPHELD. Split honest.

## 2. SIB-DIVERSITY fence: faithfully folded, ONE well-formedness GAP

Triage fold vs audit-R23 T5: THIN = sibs<3 OR single-op, FAT =
>=4 sibs >=2 op fams, freeze pre-R11, THIN-concentration
prediction, FAT-mismatch REFUTES recon method -> re-open ALL
47, zero-mismatches retires, script-only zero decodes,
freeze-before-results guard with M31-tuning rationale. Every
element matches audit text. Fold FAITHFUL.

- Frozen correctly? YES-as-owed: filed as NEW experiment with
  pre-R11 freeze gate (rerun item 3, M36/R11 critical path
  carries the gate). No table claimed frozen yet — correctly
  owed, nothing stolen. UPHELD.
- Zero-decodes honest? YES: re-run analyze.py report mode over
  existing 47 recons -> per-row (sib count, op-family list,
  agreeing-fields mask). No new oracle contact by
  construction. UPHELD.
- Well-formed? GAP — middle-band ambiguity (inherited from
  audit, not triage's error): rows with EXACTLY 3 sibs
  spanning >=2 op families are NEITHER THIN (sibs not <3,
  multi-op) NOR FAT (<4 sibs). Prediction covers THIN-only
  vs FAT-clean; a mismatch on a 3-sib-2-fam row has NO
  assigned meaning (tail error? method refutation?
  undecided?). FLAG. FIX before freeze (pick one, freeze
  with table): (a) conservative — sibs==3 defaults THIN
  (widens tail, never weakens the FAT-refutes leg); or
  (b) explicit 3-class rule (THIN/MEDIUM/FAT with stated
  MEDIUM attribution). Recommend (a): one line, no new
  semantics, keeps FAT-refutes sharp.
- Scope check: fence covers valid-row mismatches; REV-8
  re-close stays its own leg (M36 T5 LOAD-BEARING) — no
  overlap, no gap. Reference rows R10R1/R10R3 stay reference
  regardless of class — carried correctly.

Task-2 VERDICT: fold UPHELD; freeze discipline UPHELD;
zero-decodes UPHELD; well-formedness FLAGGED (middle-band
rule owed pre-freeze, recommend sibs==3 -> THIN).

## 3. Narrowing + self-correction + qualifier: all ADEQUATE, GO SOUND

- F9a-label narrowing (audit-R23 T1 -> triage): "REAL-RECONNED,
  proof pending (F9a); CONFIRMED at F9b" + "59/75
  recon-indicated (F8 Q9/Q11 predicted exactly this)" —
  verbatim match to audit downgrades. Traps enforce
  never-cite-old ("never REAL-PROVEN / never CONFIRMED-at-
  F9a; substance confirmed at F9b"). R23-u6x-row SUPERSEDED
  by F9b/F9c with never-cite-again. Vindication direction
  correct (one round late, pair credited not F9a solo).
  ADEQUATE. UPHELD.
- R5 self-correction (audit-R23 T4(i) -> triage): R23
  "FOLDED-SECOND-HAND" -> R24 "intake-fold (audit-grade
  hold), direct owed", text UPHELD (MUST COMPLETE + enc
  QUANTIFIED) grade DOWNGRADED per R20/R21-cut precedent.
  Traps: "never cite R5 numbers beyond audit's grade until
  triage direct fold". Verdict-R18 cites R5 at audit-grade +
  spec-record only — consistent downstream. Self-correction
  complete and enforced. ADEQUATE. UPHELD.
- ios qualifier (audit-R23 T2 -> triage): "GO (no-drift +
  floors; new-shape coverage blind)" enforced in counts +
  traps + OPEN-FIXES + intake row. GO-scoped (floors + no-
  regress) + ANY M35-delta citation CONDITIONAL (absolute
  pins owed: u32-golden + over-long-5B). Fire-nowhere =
  untested-new-code carried as file's-own-disclosure,
  finding-for-citers. Intake row correctly restated (R2
  PENDING-direct + R3 absolute-pins follow-up). ADEQUATE.
  UPHELD.
- GO still sound? YES on its scoped legs: regression-grade
  rests on 558 byte-identical sim-vs-host + set-identical
  imports (11th round) + libSystem-only + DUT triple-pinned
  (shas + mtimes, no racer window) + 12th zero-warning round
  — no-drift PROVEN, floors PROVEN. Coverage leg honestly
  BLIND with named pins owed. Inference-direction safe per
  audit (identical-bytes firing still satisfies no-drift).
  No new evidence in scope disturbs either leg. UPHELD.

Task-3 VERDICT: narrowing ADEQUATE; self-correction ADEQUATE;
qualifier correctly enforced; GO-scoped SOUND.

## 4. ONE refutation experiment (weakest claim in scope)

Weakest NEW load-bearing claim: F9c exact-triple arm
completeness — arm 59B iff (04,02,00), 75B iff (12,00,00)
generalized from 2 REV-8 samples, now BAKED in dec.c. Triage
carries "overfit watch at R11 + q1-gate review" but no
frozen prediction: if R11 refuses a 59/75 valid on an
off-triple ctx, attribution (arm-incomplete vs recon-wrong
vs fix-wrong) is ambiguous — same hole the sib-fence plugs
for recon. (Not repeating queued probes: dense-island
R21-T5, L0[6] R20-T5, T5-replay R18/R19, Pass0/R16,
S5.5-predicate R22-T5, sib-fence R23-T5 — all owned
elsewhere. Fence middle-band fix is §2 flag, not the ONE.)

TRIPLE-ARM census + R11-accept-set probe (u6x lane, BEFORE
R11; script-only, zero new decodes):
- Enumerate (report mode, existing data only): every 59/75-
  shape row's L0[4..6] triple across the 47 recons + Q1
  census pools (59B:82 / 75B:52) + 43/422 mut-spot rows.
  Classify each under the F9c rule (on-triple ARM vs
  off-triple SKIP). FREEZE the predicted-R11-accept-set:
  on-triple valids ACCEPT, off-triple 59/75 valids SKIP
  (= ACCEPT via fail-open — the arm only gates the FAIL
  path, so off-triple valids still decode; the risk is
  off-triple valids that DON'T decode, i.e. arm needed
  widening... and off-triple REV-8-shaped rows that DO).
  Sharpen: freeze (i) predicted ACCEPT list, (ii) the
  full observed-triple inventory with counts.
- Prediction if arm-complete: at R11, 59/75 valids go 13/13
  ACCEPT regardless of triple (fail-open carries
  off-triple), 59B/75B REV-8 stay 2/2 HELD, and NO valid
  row's R11 outcome depends on triple membership.
- Falsifiers: (i) ANY 59/75 valid-row R11 refusal on ANY
  triple REFUTES arm-sufficiency (fail-open did not carry
  — arm region or downstream wrong, widen to Q5(a)-keyed
  ctx set); (ii) ANY REV-8 ACCEPT on an on-triple arm row
  REFUTES arm-safety (exact-triple admits a forgery —
  tighten or add N-kill); (iii) a 59/75 valid carrying a
  triple OUTSIDE the frozen inventory DOWNGRADes the census
  (arm built on incomplete ctx sample — re-census before
  M36 bakes it further).
- Cost: one reviewable script + frozen table; R11 already
  runs the true vectors. Converts an ambiguous R11 59/75
  outcome into a DECIDED one (arm-complete vs
  arm-incomplete vs census-incomplete) at zero oracle cost.
- Guard: freeze BEFORE R11 results land (same M31-class
  discipline as sib-fence; may share its freeze artifact).

## 5. Final verdicts

- Refresh24 grade-split 4+1+1: 4 substance UPHELD (R10
  corroborated-not-direct), 1 intake UPHELD, 1 note UPHELD.
  Split honest; open-29 arithmetic holds. UPHELD.
- SIB-DIVERSITY fence fold: UPHELD; freeze discipline
  UPHELD; zero-decodes UPHELD; well-formedness FLAGGED
  (middle-band rule owed pre-freeze; recommend sibs==3 ->
  THIN).
- F9a narrowing + R5 self-correction + ios qualifier:
  all ADEQUATE; GO-scoped SOUND. UPHELD.
- Refutation experiment: TRIPLE-ARM census + R11-accept-set
  probe (§4) — frozen on/off-triple inventory pre-R11;
  valid-refusal REFUTES sufficiency, REV-8-accept REFUTES
  safety, off-inventory triple DOWNGRADes census.
- Gaps (owed, not findings): FLUSH10a fold (census filed,
  fix shaped-uncut, dec.c still clean); verdict-R18 fold
  (9/21 holds, G6/G16/G17 UP-in-red, G21 staler — next
  triage round); fence THIN/FAT table + middle-band rule
  freeze pre-R11; triple-arm inventory freeze pre-R11;
  ios absolute pins; Pass0/R16/L0[6] pre-gates CRITICAL+;
  a8 cut+proof (B1-17 + R8-3); R5 triage-direct fold;
  pack1-P1 start (S5.5-experiment + fallback FIRST);
  sanitizer PRE-M36; R11 post-M36; T5-replay wall-lift.
- No fabrication signal anywhere in scope; all findings are
  fold-fidelity (pass), one fence well-formedness gap
  (inherited from audit, fix owed pre-freeze), and timing
  folds owed next round — not data.
