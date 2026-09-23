# AUDIT-R49 — R45-fold + R3-basis audit (Q15/A48/PUBLISH-R6 folds, counts, 43B-row, M38 CLEAN basis)

Wall: AUDIT LANE. Read ONLY: tmp/triage/REFRESH45-NOTES.md, tmp/triage/OPEN-FIXES.md (R45 sections),
tmp/sanitizer/SANITIZER-R3.md, tmp/queryprobe/q15/Q15-ANSWERS.md, MAILBOX.md tail (#76).
No base search. No main LZMESH, no evidence, no .c reads. No commits.

Scope: (1) triage-R45 folds + counts + 43B-parent-owed row question;
(2) sanitizer-R3 as CLEAN-M38 basis (scope, H4 fuzz, counts, gaps);
(3) new findings + carry-overs. Grade: SOUND with 6 INFO (F1–F6), 0 faults, 0 refutes.

## T1 — triage-R45: UPHELD (all folds, counts, non-rows)

Q15-DIRECT fold UPHELD. Every R45 leg figure matches Q15-ANSWERS direct:
p e5 n510/u44 COMP-80B modes0008 tc2/lc8/litc44/dc2 bo64/fo69 body59B (C whole-block-x10,
reproduces Q11-REQUEST-L16 44-RAW+2-match EXACT); q h1 SHUF-seed7 n510/u44 COMP-402
modes000a litc510/dc0 bo15/fo391 body381B (byte-identical to filed Q11-h1 402B golden);
r r43 C[0:43] n43/u7 COMP-30B modes0248 litc7/dc1 bo==fo19 body9B; s d8 n504 COMP-36B
bo==fo25 empty vs d9 n504 COMP-42B bo26/fo31 +5B-region (+6B/+5B sb-boundary);
t t5a n51/u44 tag00 RAW-57B=n+6-exact + t5b n510/u51 COMP-84B modes0208 litc51/dc1
bo68/fo73 body63B + 12B-tail verbatim-shared-with-h6. Budget 14/30 (7-vecs-x2),
7/7 rt-ok, 7/7 rerun-ident — all MATCH. Pack7-asks 5/5 SATISFIED citable;
Q15-ROUND-remainder (gap-i/F4/F3/Q13-1B/tc14) still owed per A48-F1 — matches #76.

43B-parent-owed row? CORRECTLY NOT A ROW. Q15-r files a DEFINED 43B-input golden
(C[0:43]=[01..07]x6++01, sequential pattern, not corpus bytes) that unblocks compare;
pack2 43B-body source stays parent-owed (Q15 leg-r note + R45 caveat agree). R45
adjudication line-internal, net-0, open count untouched — SOUND. Same for listed
non-rows: pack8? none, R8? no filing in-window (both #74 + R6 NO-CLAIM),
G8 verdict-grade HOLD (lane-LIVE, re-grades R31), F2-JSON-verify carry (R31/parse),
H44-DIRECT owed-never-counted. NOTE: R45 "sanitizer-r3? none" was true in-window;
R3 has since FILED — fold owed R46 (see F4).

A48-DIRECT fold UPHELD. Q15 SOUND + PUBLISH-R6 SOUND + R44 SOUND in-window + 0 faults
+ F1–F6 INFO — matches #76 A48 rows leg-for-leg (F1 remainder, F2 JSON-verify→R31/parse,
F3 pre-GREEN preferred-not-required no-violation, F4 R45-carry, F5 publish-carry
next-folds-#73+Q15+R44 stays-NO, F6 R44-rerun-8 wording nit). F4 PARTIAL-HERE credible:
H44-reconcile FRAMING adopted at R45 (H44-owns, H41-extends retired-as-current, history
kept), A47-fold + F3/F6-split + g4/g5-fix still OWED, H44-DIRECT still OWED out-of-wall.
Framing-from-second-hand is posture not proof; never-cites (H44-direct-folded/H45-filed)
present in OPEN-FIXES — SOUND as scoped. F6 fix-HERE is triage-side wording-only — OK.
A48 scope Q15/R6/R44-window closed, NEXT-audit owns next — matches #76.

PUBLISH-R6-DIRECT fold UPHELD. NO 10/11 zero-flips + G8 EMISSION-LIVE lane-grade
(PRE-R5 → LIVE on pack7-5/7-IDENT + 14/14-battery + #72-record, verdict-grade owed R31)
+ B-rows (B1-HOLD/B2-CLOSE/B3-CLOSE/B4-HOLD-narrowed/B5-HOLD/B6-B7-DROP/B8-B9-HOLD/
B10-B11-HOLD/B-NEW-P0-HOLD) + 13 blockers + THREE-hard-blockers-two-narrowed +
M38-note (549d27ab staged-uncommitted not-git, H4+49/-0, single-freeze, post-freeze
voids) — headlines match #76 H46 PUBLISH-R6-ROW + A48 (NO-right, G8-move-sound,
text-moves-accurate spot-checked, M38-note-accurate, sequencing-no-fault). G21
45/18-in-R6 → 47/18-in-#74 sequencing correct (R6 predates #74). B-row detail is
single-source (R45) + A48 spot-check; full B-row verify rides R31/next-publish — carry,
not fault. Net-0 (publish grade never rows) — SOUND.

#74-intake UPHELD. R6-rows VERIFIED-vs-direct MATCH + H44 STAGED second-hand
DIRECT-owed + G21-47/18 + H45-note + no fork — matches #76 H46 #74-INTAKE on all
four points. R44-owns adjudication (R2-SATISFIED-at-R44 + R6-SATISFIED-HERE +
A47/H44-DIRECT/F3-F6/g4-g5 OWED) consistent with R44 record + F4-partial.

Counts UPHELD. 3 substance (Q15+A48+PUBLISH-R6 DIRECT) + 1 intake (#74) + 0 notes;
split 3+1+0 with never-bare discipline stated in both files. Open 30 HOLDS
(R44 30 +0−0, every fold net-0). P0 1→1 TAIL-SUBSTANTIAL regrind-gated; P1 1→1
ZA-415 (REV-8 8/8). N5-phrase + post-GREEN-split carries uncontradicted.
Rerun closes (r3-Q11 ADVANCED / r5-Q15 PARTIAL / r6-NEXT-AUDIT PARTIAL / r8-publish
ADVANCED with F6-fix; 1/2/4/7/9 roll) coherent; r8 ADVANCED-not-CLOSED correct
(PUBLISH-R5 DIRECT still owed). #53/#58 STANDS correct (Q15 adds emission legs only —
verified, no wrap probes; A48/R6/#74 add audit/publish/intake only; credit ONLY
M23 T6 7/7). L0-COMP hygiene holds: R37-ERRATUM governs, addendum owed, e00 43B
golden LANE-OUT / e00 RAW n+6, r43 explicitly NOT-e00 (43B-INPUT defined vs 43B-BODY
corpus) with zero L0 contact — verified from Q15 IN_HEX pattern. H44-owns framing
converges with H45-reconcile independently (see F5 wording note).

## T2 — sanitizer-R3 as CLEAN-M38 basis: UPHELD (counts verified, gaps honest)

M38-scope VERIFIED. dec 1928 lines / 70901B sha 549d27ab…e2dec2cc3 cmp-IDENTICAL;
1928 = 1879 + H4-49; lib delta (+9440B vs R2 M36) attributed to H4; 34/34 ASan +
34/34 plain bins, 0 warnings/errors. Pins (933/0, smoke 1232 e05) match M38 freeze
record. R3 closes the "HEAD needs own round" gap for its legs.

H4-focus fuzz CREDIBLE. W1 full gate sweep 4096 calls → 4080 OK / 16 FAIL with
FAILs exactly the keyed cell + b8==02 fall-through pattern, spec_bad=0, every
(N,t11) cell flips across b8 (full discrimination, no crash). W2 2048×6=12288
near-miss, flips=2048, fail00_only=1 (gate discriminates). W3 edges sane
(fail-open on NULL/empty/guards/non-sig). W4 200K random 0-FAIL with honest
"sig triple rare at random" (random doesn't hit keyed cell; W1/W2 cover it
deterministically). W-TOTAL 216402 = 4096+12288+200000+18 edges — reconciles.
Black-box 16384 (2 frames×32×256) + 50000 low-offset generated; scored 63824
(2913 acc + 60911 ref — sums EXACT) — see F1 for the 2560 generated-vs-scored
delta. Plain twin under leaks identical counts, zero leaks. 0 sanitizer hits
throughout. "Shape as H4 comment specifies" is lane-asserted single-source
(no .c in allow) — accepted as stated; R3 claims sanitizer-clean + specified-shape,
NOT behavioral correctness — no overclaim.

Counts VERIFIED. Unit 933/0/21/6, 34/34 exit 0, 0 hits, EXACT vs M38 baseline.
Leaks: 33/34 bins absolute zero; test_roundtrip 20/60128B in 20 harness-main
stacks, 0 lib frames, byte-count IDENTICAL to R2 M36 (strong no-drift signal);
smoke leg 1232/4928/10318/4928 zero-leak + ASan twin identical; CLI leg 6+4 paths
zero-leak incl refusal exits (R2 inspection-only gap CLOSED in-process, exits
sane: enc 0/0/0, dec good 0, trunc/empty 10). Totals 20 raw / 0 library.
Soak arithmetic EXACT: iters sum 90,548,224; roundtrips sum 1,414,816; acc/ref
M-figures consistent; 0 crash/hang/hits/RT-mismatch; legs-3/4 dip disclosed as
host load, not input-driven. Combined R1+R2+R3 207.2M/3.24M reconciles against
in-allow R1 (40.1M/626K) + R2 (76.5M/1.19M) restatements. F1-NOTE vacuous mapping
(NO-NEW-EVIDENCE, gapf1 not re-read per wall) honest.

Gaps HONEST (all 7 explicit, none hidden): R7R1-29 byte-exact NOT fed (out-of-wall;
gate-sweep + near-miss + low-offset substitute — credible substitute, NOT equivalent;
see F2); grammar-spot NOT re-run at M38 (brief-scoped H4 instead); oracle-smoke NOT
re-run at M38 (R2 closed M36; DUT drift M36→M38 on that leg); battery-tier NOT run;
per-invocation CLI-battery NOT run (partial close credited accurately); LSan/Darwin
blind spot carried with low-risk rationale (lane-asserted); time-bounded fuzz
(200+600+600s). Verdict CLEAN (M38) scoped to covered legs — SOUND.

## Findings (6 INFO, 0 faults, 0 refutes)

- F1 (minor, arithmetic): R3 black-box generated 16384+50000=66384 vs scored 63824
  (2913+60911). 2560 delta unexplained (dedupe? skip rule? typo?). Owed one line at
  R46 fold. Verdict-immune (0 hits either way). INFO.
- F2 (carry, top sanitizer residual): R7R1-29 byte-exact vectors never executed under
  sanitizers (merge/impldec lanes out-of-wall). Gate input-space covered (W1 full
  b8×N×t11); byte-parse path to the gate NOT covered on the exact 29 rows. Owed:
  wall-lift redrive or merge-lane execution. INFO/carry.
- F3 (carry): R3 has no Linux leg; M9 cite-or-re-verify (A46-F4/A48-carry, R45-rerun-7)
  still owed; LSan/Linux gap carried. INFO.
- F4 (carry): R45 "sanitizer-r3? none" now STALE — R3 FILED post-R45-window. R46 must
  fold R3 DIRECT (counts verified HERE). R3 CLOSES the A46-F5/A48-carry M38 re-round
  for ASan/UBSan + leaks + soak + H4 legs. REMAINS: F2 + grammar-spot-M38 +
  oracle-smoke-M38 + battery-tier + CLI-battery + F3. INFO.
- F5 (wording, minor): H46 conflict-check "H-reconcile folded R44" (via #76
  restatement) reads as R44-scope reconcile, but triage record is explicit: R44 did
  NOT adopt; framing adopted at R45; DIRECT owed. Never cite H46's line as triage
  adoption before R45. Confirm wording at H47/R45-derivation fold. Out-of-window
  observation (H46 direct not in allow); no grade impact. INFO.
- F6 (verify): R45 "R44-rerun-3/5/6/8" vs H46 "r3/r6/r7" are DIFFERENT lists (R45's
  closes of R44's reruns vs R44's closes of R43's reruns). No contradiction; cite
  with round prefix always. INFO.

## Carry-overs (restated, none new)

TAIL-REGRIND TOP (sole P0 gate, parent long-run only); R31 owns post-GREEN close-grade
(P0-close + Q11-grade incl pack6f/pack7/Q15 + R2-verdict + R6-fold + F2-verify);
Q11-CONSUME parse remainder (T5-shape COMP biggest lever + HUF payload + H3 + ib1-trunc
+ U3/PAD1 + estimator revision + per-vector C + nSym + overflow); Q15-ROUND remainder
(gap-i/F4/F3/Q13-1B/tc14, AFTER REGRIND-GREEN preferred); NEXT-audit FRESH (A48 closed
Q15/R6/R44-window, never re-open); A47-DIRECT + H44-DIRECT + #73 + R41-fold +
PUBLISH-R5-direct + A44-DIRECT + #68 owed; M38-commit parent-owed (549d27ab staged,
not git); #53/#58 STANDS (ONLY M23 T6 7/7); L0-COMP addendum owed (HUF-mass 32.9% +
B-run-list + C-criteria + Q6-cite); e00 LANE-OUT / RAW n+6; R8? fold-if-filed;
T5-EXTENDED + T5-full + R22-direct + COMP-R10; post-R11 confirmatory; S5.5 (k,g) +
P3-fallback BEFORE P3; solver + P2→P4 → VERDICT (PACK1-COUNT-REPLAY weakest 8+1+1);
pins batch (TC1/TC2/trailing/R10/R11); Q7; budget-cap per-round; Q11-F1/F2 + d17;
perf/docs/license; cleanup HELD (0 freed); iOS DUT-day (161 FULL-verified, M38
re-green owed).

## Verdict

R45 SOUND: Q15/A48/PUBLISH-R6 folds faithful to direct sources, #74 intake verified,
3+1+0 counts exact, open 30 holds, 43B correctly not-a-row, L0 hygiene intact.
R3 SOUND as CLEAN-M38 basis for covered legs: M38 scope verified, H4 fuzz credible,
all counts reconcile, gaps explicit. 6 INFO findings (F1 arithmetic one-liner;
F2 R7R1-29-exact residual; F3 Linux/M9; F4 R3-fold-owed-R46; F5/F6 wording).
No faults, no refutes, no re-opens. NEXT: R46 folds R3 DIRECT + F1 one-liner;
R31 owns verdict-grade folds; regrind still gates everything.
