# CLAIMS-AUDIT-R25 — u6x-LIVE pre-M36 verification + Q7 rigor

Date: 2026-09-17. Auditor: cleanroom-re (this session). Wall: read_file ONLY
GAPLOG-u6x + Q7/Q6/Q4-ANSWERS + DECISIONS tail + REFRESH25-NOTES + MAILBOX tail.
NO base search, NO main LZMESH, NO evidence, NO .c. No commits.

## T1 — u6x-LIVE verdict audit (GAPLOG-u6x ## VERDICT U6X-REFINE LIVE)

### Counts: CLOSE (all arithmetic exact)

| claim | check |
|---|---|
| VALIDS 47/47, delta EXACTLY 17 | F9c 30/47 + 17 = 47 ✓; split 13+8+5+21 = 47 ✓; F9c split 13+8+5+4 = 30 ✓; B1 4+17 = 21 ✓ |
| 34 diff lines | 17 rows x pre/post, nothing else ✓ (shape-consistent) |
| REV-8 5/8 -> 8/8, delta EXACTLY 3 | 3 sig-path + 2 ctx-arm + 3 keyed = 8 ✓; re-close sizes 100/64/64B match F9b reopened rows exactly ✓ |
| MUT-SPOT 27/43 -> 43/43, 16 UP, 0 DOWN | 27+16 = 43 ✓; F9c 16 stillref ALL non-e00 B1-side -> all 16 flip B1-side ret==raw ✓ |
| 0 DOWN anywhere | 30/30 valids + 5/5 REV-8 + o79 6/6 + spot 27/27 identical ret ✓ |
| 422-census 103 / 45+58 | 45+58 = 103 ✓; 45 in-key ALL (N=1, no-tag11) PASS, 58 out-of-key SKIP ✓ |
| Baseline reproduces F9c EXACTLY | 30/47 + 5/8 diffs-empty control ✓ (real control, not self-compare) |
| Compile | C11 -Wall -Wextra syntax+cc+link CLEAN zero warnings, shim header, ZERO portrepo contact ✓ |

No arithmetic gap. No count contradicts any other count across F9b/F9c/F10a/F10b.

### Deltas: EXACT (17 flips, 3 re-closes, 0 DOWN)

- 17 flips ALL B1-side 0->raw, ret==raw exact, verified vs added_r10.log bad=0.
- 3 re-closes EXACTLY the F8-predicted + F9b-reopened rows (s07-m39, s09-m31,
  s15-m38); F7-regression self-caught by own redrive, repaired, re-closed.
  Self-correction signal STRONG (regression disclosed with exact rows, not buried).
- 0 DOWN: direction-plausible by construction (HUNK-B pure SKIP-insertion =
  widen-accept; HUNK-A close-direction ONLY on non-sig in-key N-kill/tag11).

### Discriminants: SOUND within observed set, honestly bounded

- B1 tc==1: mechanism-PROVEN not just correlated (fetch order lit,tok,len ->
  blk[10]/blk[11] are LIT-data for tc>1; s01-n31 worked example; Q5(b)
  multitok prediction CONFIRMED EXACTLY). All 17 refused B1 valids tc in
  {2,4,5,9}, ALL tc>1, measured on real bytes. tc==1 leg byte-untouched =
  P1 intent kept. Sound: the L-parse is layout-WRONG for tc>1, so any FAIL
  there is meaningless and SKIP is the only sound action. Zero-loss holds
  structurally, not just empirically.
- 51B keyed N-only: key exact-observed (led=09, L0[4]==02, L0[6]==00,
  L0[8]==02, L0[5] in {00,04,08}); rule refuse-iff-tag11-or-N!=1,
  S1-consistent per Q5(a). Splits verified on real rows (s14-n65 N=0 valid
  via L0[8]=06; tag11 valids via L0[4]=00; N=2 via L0[4]/L0[6]). 422-census
  closes EXACTLY the N-kill class, zero collateral. Fail-open design
  (unknown ctx SKIP) puts future-risk on the REV-reopen side (R11-decided),
  never the valid-refusal side. Sound posture.
- Caveats (all CARRIED by the log itself, none hidden):
  (i) keyed sets n=small (5 valids + 3 REV) -> overfit watch, gap (3);
  (ii) HUNK-A tag11-FAIL branch has ZERO real-row traversal (3 re-closes
  are N-kills, not tag11) -> untested-branch, fail-safe direction;
  (iii) armed-B1 path traversed by ZERO real R10 rows post-fix (4 pre-fix
  accepts SKIP at modes-narrow; 17 SKIP at tc) -> B1-cover-kept rests on
  code-untouched argument only. M36-T5 should re-run M33's B1 lo-1/hi+1
  legs (not explicitly in the #35 T5 list -- T5-completeness note).

### Gaps: HONESTLY CARRIED

(1) 62880B scratch-ceiling redrive impossible (no vector in rig; F8
gate-level only) -- stands since F8, never upgraded. (2) B1 hi-leg vs
Q5(b) no-cap tension UNTOUCHED (zero tc==1 large-L vectors; leg kept as
proven P1 intent). (3) keyed sets exact-observed n=small, revisit on new
N-evidence. Freeze method honestly qualified (not-git -> edit-records +
behavior). No gap-closure claimed without evidence.

### M36-T5 load-bearing items: NAMED (one soft spot)

Named with exact rows: 3 keyed re-closes (s07-m39/s09-m31/s15-m38),
17 B1 flips, o79-shape 6/6, L0cap 6/6 ARM, gaps (1)-(3). Soft spot: the
2 tag11 valids are triple-described but family-UNNAMED, and no T5 leg is
proposed for the untested tag11-FAIL branch -- q1-gate review must cover
it (see T4 experiment, which turns Q7's ACCEPT-11 evidence into the test).

### T1 verdict: u6x MERGE-GRADE (process-conditional)

Lane work is merge-grade: counts exact, deltas exact, discriminants sound,
gaps honest, regression self-caught. Tree-close still needs M36 T3-T6 +
R11 + pre-gates Pass0/R16/L0[6] (CRITICAL+, THREE hunks baked) + SIB +
triple-arm freezes pre-R11. No FLAG on the lane verdict.

## T2 — Q7 rigor + Q7<->Q6/Q4a consistency

### Rigor: MEASURED, budget EXACT

- Decode arithmetic: 5+45+197+227+130+4+110+95+48+0+0+29 = 890 EXACT vs
  budget <=6000 MET. Enc uncounted per Q3 precedent (disclosed).
- UB/nondet: NONE (0 crash/timeout/partial; re-runs identical).
- Measured-not-modeled: RT'd 1-step boundaries, smoke 12/12 incl enc0/enc1
  spec vectors, Q4a/Q6a parity cells, win63-e05 byte-identical repro,
  B2/Q6 EXACT repro. Independent-PRNG repro (D5: q7lcg-u8 n62 -> 63B m000a
  at the SAME n as Q6's win63) is the strongest rigor signal in the batch.
- Honest negatives: Q4c-H2 exact R6 base unreproducible (input outside
  read-allow; adjacent-cell stands, disclosed); s01 low2/N=1 NOT reproduced
  (~370 screened, 0 sigs; P1 never-11 stands P1-only); F1 map DISCARDED
  (43B blob x 51B geometry -- methodology correction owned openly).
- Still-OPEN list (6 items) is real docket, not findings-laundering.

### Consistency: VERIFIED at two arithmetic pins + zero conflicts

- K(n) vs Q4a onset (Q7d->Q4a): K = 42:2 45:2 48:2 51:4 55:4 60:6 65:6 70:8.
  Q4a first-HUF: u2:42 (K=2 AT 42) ✓; u3/4:50 (inside [48,51] flip) ✓;
  u5/6:58 (inside [55,60]) ✓; u8:66 (inside [65,70]) ✓. "PREDICTS every
  Q4a onset" HOLDS arithmetically.
- 27+u law vs Q6a (Q7d->Q6a): Q6a first-COMP u11:38 = 27+11 ✓; u14:41 ✓;
  u26:53 ✓. Q7d u32:59 / u48:75 / u64:91 all = 27+u EXACT ✓. Law joins
  cleanly; break-form (fo==bo->fo>bo) stated.
- Higher-u vs first-HUF-none: NO conflict (different selectors: Q7a = e00
  onset table; Q6a = e01/e05/e09 never-HUF<=4000 on periodic). T3-4pt
  extends Q6 (n<=1200 -> 4000 + e00) in the same direction.
- (k,g) vs Q6 k-gate: explicit REFINEMENT (n=51 HUFs at k=4 iff g<=2;
  same-k g=4 RAW), B2 Q6 EXACT repro kept. No refutation.
- H1/H2 vs Q4c: Q4c "H2 ZERO tolerant" REFUTED AS CLASS RULE, replaced by
  instance rule (H1a 8 vs H1b 5 same-class-different-input; H2a/H2b 3-byte
  DIFF window + ib SAME); Q4c-H1 EXACT repro kept. Open refutation of a
  prior claim, both directions evidenced. Legit.
- Tag-11-r2 vs Q4d/P1: p12-ctx extends Q4d to L6/L7; s01 never-11 NOT
  replicated (stands P1-only). ACCEPT-11 in 4/5 families is new measured
  data, no prior claim contradicted (Q4d was p12-pinned).
- Islands: u28 island (107-110H/111-113R/114+H) + u96+ m004a->m000a flip +
  dense-island 142/142 + Q6-u14 correction cohere (islands recur at
  amortization boundaries; 5th oscillation instance Q7d-D5).

### T2 verdict: Q7 UPHELD

890/6000, 0 nondet, parity+repro discipline, negatives owned, two
independent arithmetic cross-pins hold exactly. NOTE the live interaction:
Q7 ACCEPT-11 (09/51B bit0 regimes, incl uc2 N=1 native-11) vs HUNK-A
tag11-refuse-in-key -- no observed R10 row collides (45 in-key all
no-tag11), but the branch is untested and the oracle evidence is new.
This is the T4 experiment, not a Q7 demerit.

SUPERSEDE note: R25 + MAILBOX-#35 "Q7 ENOENT (6th+ miss)" is STALE as of
this filing -- Q7-ANSWERS EXISTS, (a)-(e) ANSWERED. R25 docket items
(tag-11-r2, bisection 11..50, tok/len/dist, higher-u, island-micro,
dense-island, T3-4pt) move from OWED to FOLD; sub-43B + s01-regime-input
+ census-tokc-11 stay OPEN per Q7's own Still-OPEN.

## T3 — M36-checkpoint vs GAPLOG + refresh weakest-1

### Merger reads: FAITHFUL (one prose nit, not load-bearing)

- T1 verdict-read matches GAPLOG L93-94 (47/47 ret==raw + 8/8 + o79-shape
  + L0cap + 43/43 + freeze + compile) ✓.
- Diff composition "H1 + HUNK-A + F9c + H2 + HUNK-B + M23 = 118 diff lines":
  SUBSTANTIALLY right, prose LOOSE -- HUNK-A REPLACED the F7 pre-gate
  (F10b: "replacing F7 L541-564"), so vs port the Q1-51B region is ONE
  combined block, not H1+HUNK-A separately. The 118 count SUPPORTS the
  replacement reading (~58+31+10+10 + markers ~= 118; separate H1+HUNK-A
  would exceed ~133). So: counts faithful, hunk-enumeration double-names
  one region. Zero T3-T6 impact (T2 wholesale already landed 1879/68842B,
  residual EXACTLY M23 line 1317c1317 ✓; lane mtime 12:54 stable ✓).
- Sizes: port 1767 -> lane 1879 (+112 net) consistent with 118 diff lines ✓.
- Enc "port==lane cmp-silent 5735": TRUE at T1/T2 time. TIMING NOTE (not a
  contradiction): pack1-Task2 (+137 lines -> lane enc 5872, first code
  bytes, zero behavior change) flushed AFTER the T1/T2 snapshot -- so the
  T1 rationale "pack1 survey/planning-only" is now STALE prose. Harmless
  (enc untouched either way; Task2 has no want-arm/seam/emission), but T6
  racer re-check must confirm post-T2 lane-enc movement is pack1-only.
- T3-T6 PENDING correctly recorded everywhere (DECISIONS, R25, #35).

### REFRESH25 weakest-1

R25's u6x-F10 fold is FAITHFUL throughout (spot-verified: B1 tc-set,
s01-n31 br bytes, s14-n65 triple, key, hunk line-ranges, 47/47+34-lines,
3 re-closes with sizes, 43/43+16-UP, o79 6/6, census 103/45/58, gaps
(1)-(3) -- all match GAPLOG text). Its M36-T1T2 + mailbox-intake folds
also verify. The weakest-1 is therefore not a fold error but the item
with the shortest half-life:

WEAKEST-1 = R25's Q7-ABSENT note ("ENOENT verified, 5th+ miss", carried
into #35 as 6th+). It is SUPERSEDED by the Q7 filing this audit grades
(UPHELD, 890 decodes, (a)-(e) ANSWERED). Consequences: (i) R25's Q7
docket needs re-grade at R26 (most items now FOLD, three stay OPEN --
  see T2 SUPERSEDE note); (ii) the live load-bearing cross-point Q7
  ACCEPT-11 x HUNK-A tag11-refuse is unowned until the T4 experiment
  runs -- q1-gate review at M36-T5 must own it.

Honorable mention (live-claim weakest, already carried): the 51B keyed
sets n=small (gap (3)) -- exact-observed, R11 + triple-arm/SIB freezes
pre-R11 decide. No action beyond the owned plan.

## T4 — ONE refutation experiment: Q7-native-11 x u6x-key cross-check

TARGET (weakest load-bearing claim): HUNK-A's tag11-refuse-in-key branch
(refuse iff tag11 OR N!=1 on 51B-non-sig in-key rows). It has ZERO
real-row traversal in R10 (3 re-closes are N-kills; 45 in-key census rows
all no-tag11), and Q7(e) now measures oracle-ACCEPTED native-11 in 09/51B
bit0 regimes (incl a NEW uc2-family N=1 regime) -- the same shape class
the branch gates. No observed collision, but the branch is untested and
the oracle evidence postdates it.

PROCEDURE (zero oracle decodes; filed artifacts only):
1. From tmp/queryprobe/q7/ artifacts (res_q7e*.txt + probe_q7e*.py),
   extract per-cell (led, L0[4], L0[5], L0[6], L0[8], tag11?, N, verdict)
   for EVERY (e) native-11 ACCEPT cell (09/51B bit0/N=2 11 cells +
   09/51B bit0/N=1 uc2 5 cells + 01-p16 + 91-abc) and every forced-11
   DIFF cell.
2. Evaluate u6x-key membership per cell: 51B-non-sig AND led=09 AND
   L0[4]==02 AND L0[6]==00 AND L0[8]==02 AND L0[5] in {00,04,08}.
3. Record the splitting coordinate for every out-of-key cell.

FALSIFIERS (any one REFUTES the branch as baked):
- F1: any oracle-ACCEPTED native-11 cell lands IN-KEY (HUNK-A would
  refuse an oracle-accepted shape) -> branch needs a regime
  distinguisher (Q5(e)-keyed ctx) or removal before R11.
- F2: any forced-11 DIFF cell lands in-key with N=1 (HUNK-A refuses a
  shape the oracle decodes-through) -> same consequence.

PASS = all ACCEPT-11 cells out-of-key WITH the splitting coordinate
recorded (prediction: L0[4]!=02 or L0[8]!=02 or L0[5] outside {00,04,08};
uc2 N=1 cells are the sharpest test -- same N as the 5 in-key valids).
Pass output becomes a PINNED prediction for R11 (any future in-key
native-11 valid re-opens F1).

OWNER: q1-gate review at M36-T5 (before R11). Cost: script-only, zero
decodes. May share the triple-arm-inventory artifact (audit-R24 T4).

## FINAL VERDICTS

- u6x-LIVE: MERGE-GRADE (process-conditional: M36 T3-T6 + R11 + pre-gates
  Pass0/R16/L0[6] + SIB/triple-arm freezes pre-R11 still owed; T5 should
  ADD re-run of M33 B1 lo-1/hi+1 legs + own the T4 experiment).
- Q7: UPHELD (890/6000 exact, 0 nondet, parity+repro discipline, K(n) and
  27+u cross-pins exact, negatives owned).
- M36-checkpoint: FAITHFUL (H1/HUNK-A prose double-name nit; pack1-Task2
  timing note for T6 racer re-check; neither load-bearing).
- R25 weakest-1: Q7-ABSENT note, SUPERSEDED by Q7 filing (R26 must re-grade
  the Q7 docket: most items FOLD; sub-43B + s01-regime-input +
  census-tokc-11 stay OPEN).
- Gaps carried (unchanged, all honest): 62880B TRUE-79B vector absent
  (M36-T5 needs vector); B1 hi-leg untouched; keyed sets n=small.
