# VERDICT-DRAFT.md — byte-identity verdict report skeleton (DRAFT)

Date: 2026-09-17 (REFRESHED x20). Lane: STAGE-6 verdict refresher round20 (docs only).
Reads (this refresh): FUZZDEC-R11.md direct FULL (P0-CLOSED: 884->415, +0 new, removed==R10-added set-exact, 47/47 + 2240/2240 + 8/8, sanity 109760 exact, DUT=M36 sha-cross-pinned R7, oracle pinned, harness identical, SIB retired by rule) + RUN-R7.md direct (RUNNING slices 0-6/11: build clean + 933/0 EXACT + freeze == R11 DUT + ENC_DIFF 1586 == dry-run + DEC_ZERO_ASYM 6 REMAIN R7R1 P0-WATCH untriaged) + triage REFRESH27-NOTES.md direct (5+1+1: AUDIT-R26-FULL + VERDICT-R19 + SPECAPPEND-R12 + pack1-TASK4 + R2-audit-grade + #37/#38-intake; open 30; T5-FROZEN NEW) + CLAIMS-AUDIT-R27.md direct FULL FINAL (5+1+1 UPHELD + publish-R2-spot-4/4 + R19-FAITHFUL-7/7 + Task5-correct-absence + PACK1-COUNT-REPLAY NEW) + GAPLOG-pack1 Task4+Task5 direct (S3.5-R1 53 residue-DONE + S3.3-R1 94 index-DONE + ROLLBACK-HELD + re-scope owed; enc 6130; compile clean) + MAILBOX.md #40/#41 tail direct (#40 R27 + R19-carry + Task5 + PUBLISH-R2-FILED + R11-UNRUN-HOLDS; #41 audit-R27-DRAFT1-prelim + R20-scope; 9/21 HOLDS formally) + prior VERDICT-DRAFT + REFRESH19-NOTES.md (9/21 + ~96% basis). Prior-refresh reads: DECISIONS.md M36-close tail direct (Round-24 CLOSED T1-T6: 118-line diff + wholesale + build clean + unit 933/0 EXACT + selftest + T5 LOAD-BEARING port-redrive 47/47+8/8+o79-6/6+43/43 + smoke PASS + pack1-only racer re-check) + CLAIMS-AUDIT-R25.md direct FULL (T1 u6x MERGE-GRADE process-conditional no-FLAG + T2 Q7-UPHELD + T3 M36-FAITHFUL + weakest-1 + T4 native-11-x-key experiment) + Q7-ANSWERS.md direct (890/6000, (a)-(e) ANSWERED: higher-u + dense-island-142/142 + T3-4pt-8/8 + (k,g)-joint-gate + H1/H2-instance-rule + lit-edge-CLOSED + tok/len/dist + 27+u + tag-11-r2 + Still-OPEN-6) + SANITIZER-R2.md direct (GO-M35: ASan/UBSan 933/0 both platforms + 2698-op corpus 0-hits + c19/u32 exercised + F1/F2 carried + ENV-1 + STALE-1) + triage REFRESH26-NOTES.md direct (5+1+1: AUDIT-R25-FULL + SPECAPPEND-R11 + M36-CLOSE-T3T6 + Q7-fold + pack1-TASK3 + #35/#36-intake + R2-absent-note NOW-STALE; open 29) + GAPLOG-pack1 Task3 direct (S3.8-R1 111 lines + smoke-1 OK + compile clean, header-DONE solver-HELD) + MAILBOX.md #37 tail direct (M36-MERGED P0-closed-in-tree + audit-R25 Q7-UPHELD + pack1-Task3 + R11-next; 9/21 HOLDS formally) + prior VERDICT-DRAFT + REFRESH18-NOTES.md (9/21 + ~95% basis). Prior-refresh reads: triage REFRESH23-NOTES.md direct (4 closes + 2 notes: audit-R22-FULL + FLUSH9a-recon + R5-second-hand-intake + mailbox; S5.5-experiment-NEW + P3-flag-NEW; L0-COMP-holds + addendum-gaps; open 28; IOS-R3-note NOW-STALE) + CLAIMS-AUDIT-R22.md direct FULL (T1 G2-flip-back-UPHELD 2-leg+corroboration + T5-replay-caveat + 1-downgrade; T2 R21-4+2+2-split + L0-COMP-sufficient + 3-addendum-gaps; T3 R5-MUST-complete + enc-quantified; T4 pack1-SOUND + P3-flag; T5 S5.5-experiment) + CLAIMS-AUDIT-R23.md direct (FLUSH9a-recon-SOUND + thin-tail-flag + reopen-CORRECT-triple-agree + R11-falsifiable-YES + 2-label-downgrades; ios-R3-GO-scoped + CONDITIONAL-delta + qualifier-carry; specappend-R10-HONEST-zero-unmarked; refresh23-weakest-2 R5-intake + F9a-stale-by-F9b/c; SIB-DIVERSITY-fence-experiment) + AMENDLOG SPECAPPEND-R10 tail direct (normative-NONE, H38-H44: Q6 + R19 + audit-R21-FULL + refresh21 + perf-R5-DIRECT + pack1-Task1 + mailbox-#27) + IOS-R3.md direct (FIRST direct-M35: GO all floors, 558/558 sim+host zero-drift byte-identical, u32/c19-fire-nowhere, floors-unchanged, zero-warnings) + GAPLOG-u6x FLUSH9a-b-c direct (F9a recon-47/47 + 2/2-xcheck + 59/75-defect + reopen-structural-3/6; F9b baseline-17/47 + 5/8 + F7-regression-PROVEN-binary + B1-L=0-17; F9c Q1-only-fix + post-30/47 + 5/8 + mut-spot-27/43-monotonic + freeze + HONEST-PARTIAL-NOT-LIVE, blockers B1-17 + R8-3) + GAPLOG-pack1 direct (Task-1-ONLY code-zero RUNNING P3-gated) + MAILBOX.md #30/#31 tail direct (#30 audit-R22 + R22-fold + FLUSH9a + R17-carry; #31 ios-R3-GO + specappend-R10 + R23-fold + FLUSH9bc-partial; 9/21 HOLDS formally) + Q7-ANSWERS ENOENT-confirmed + prior VERDICT-DRAFT + REFRESH17-NOTES.md (9/21 + ~95% basis). Prior-refresh reads: Q6-ANSWERS.md direct (2374 decodes, (a)-(e) ANSWERED: R-081 e01=e05=e09 identity + RAW->COMP edges + first-HUF-none-<=4000-grid + text-76B-min + u14-island-correction + k-gate-PROBED + disjoint-zones + 43B/63B-goldens, u33-B1-resolved-next-round) + COMPVERIFY-R19.md direct (M35 DUT oracle-less: TC2 18/18 + 126/216 exact-boundary + 21/21 vetoes 0-refutes + B2 6/6 + 13/13 twins + P0-non-growth port-side + durability 0-flip + unit LIVE re-green 933/0 first-hand) + GAPLOG-u33 direct (CLEAN NEGATIVE zero-edits, B1-dominates, sequence R19->packer-core->Q6->first-shape) + triage REFRESH21-NOTES.md direct (L0-COMP-ticket NEW coordinator-OPEN + audit-R20-cut + FLUSH7-fold + R16-fold + Q6/R19-absent-notes NOW-STALE + RED-ON-PINS NOW-STALE) + CLAIMS-AUDIT-R20.md direct (P0-label-downgrades + r20-cut-5+2 + GO-M34-STALE-pre-M36 + GAP-1/GAP-2 + L0[6]-probe) + CLAIMS-AUDIT-R21.md PARTIAL direct (ends L152, Task-1/2 only: budget-honest + 5-downgrades + 2-PROBED-not-PROVEN + Q6-corroborates-u33; §§3-5 absent-from-file flagged) + AMENDLOG SPECAPPEND-R9 tail direct (normative-NONE, H31-H37: u33 + FLUSH7-4-flags + audit-R20 + refresh20 + verdict-r16 + mailbox-#26) + GAPLOG-u6x FLUSH7-8 direct (2-hunks-cut + compile-clean + smoke-PASS + a6-HONEST-PARTIAL minted-26/26 real-0/47-BLOCKED + residues + a7-owed) + MAILBOX.md #26 tail direct (u33/FLUSH7/audit-R20/L0-COMP-ticket; Q6-3rd-miss + R19-runnable NOW-STALE) + prior VERDICT-DRAFT + REFRESH16-NOTES.md (8/21 + ~95% basis). Prior-refresh reads: DECISIONS.md M35-close tail direct (Round-23 CLOSED both sides: enc-u32 5735/206343 + dec-c19 1767, T4 925/8 intended-flips oracle-CONFIRMED, T5 178/178 15/15 ident, P0-non-growth, T6 smoke PASS; M35 = u32+c19 NO u6x) + Q5-ANSWERS.md direct (3652 decodes, (a)-(e) ANSWERED: sub-legs/B1-mechanism/B2-B3-exclusion/N-corrects/keyed-discriminant, u6x design-UNBLOCKED) + COMPVERIFY-R18.md direct (M34 DUT oracle-less: TC1 18/18 + 132 flips port-side, TRAIL/R12CD 0-flip, L1-DENIED, primes BLOCKED, 933/0, 0 port-side refutes) + CLAIMS-AUDIT-R18.md direct (TC1 label DOWNGRADED, verdict-r15 HOLD UPHELD + G4-flag, 7/9 + IOS-intake + R16-reopen, S5.2 GAP, T5-replay) + PUBLISH-R1.md direct (README/BUILD/API drafts + B1-B10 register, B7 CLOSED) + PERFMUST-R4.md direct (M33 DUT u30-out: determ/self/A1/A2 PASS, enc-2x PASS 1.65x worst zeros-flat, dec flat, T-cap PASS, (a)(b) UNVERIFIED, HUF-dec GAP) + SANITIZER-R1.md direct (GO: ASan/UBSan 933/0 + strict 34/34 + 2082 corpus 0 hits + Linux green + LSan 33/34 test-nit-only, F1/F2 lane-owned) + triage REFRESH18-NOTES.md direct (9 closes incl u32-Final/c19b-VERDICT/R18/audit-R18/verdict-r15-FULL/u6x-FLUSH25/publish-R1, open 24; NO-M35/u32->M36/Q5-absent rows STALE-superseded-HERE) + GAPLOG-u6x FLUSH1-6 direct (ZERO hunks pre-code; FLUSH6 repros mechanism-CONFIRM both over-fires; plan PARTIALLY SUPERSEDED by Q5, reconcile-before-HUNK1) + MAILBOX.md #21/#22 tail direct (#21 NO-M35-checkpoint + #22 M35-T1T2-checkpoint + SPECAPPEND-R7-9-entries + reconcile-warning, both SUPERSEDED by M35-close HERE except percent re-derived HERE) + prior VERDICT-DRAFT + REFRESH15-NOTES.md (9/21 + ~95% basis). Prior-refresh reads: FUZZDEC-R10.md + FLUSH4-triage.md direct (M33 DUT FAIL-REGRESSION P0: REV-8 8/8 closed, +469 NEW = 422 MUT + 47 VALID first in R2-R10, oracle pinned, books exact, repros R10R1-R3) + CLAIMS-AUDIT-R17.md direct (P0 CONFIRMED, REV-8 UPHELD triple-agree, split <=26 Q1 / >=21 B1, Q3 LOOSE-but-compatible, M33-T5 CONSISTENT, refutation experiment) + DECISIONS.md M34-close tail direct (M34 CLOSED enc-u30: T1 VERDICT Final + u31-zero + pre-diff 8 headers, T2 wholesale cmp-identical, T3 zero-warn, T4 933/0 exact-baseline, T5 279/279 18/18 ident R1/R2-measured, T6 smoke PASS) + Q4-ANSWERS.md direct (Q4a minimal-HUF onset + u2/litc42/43B + single-symbol-dead + k11-refuted; Q4b R=k+1 + litc14-flip + texture-dependence; Q4c H2-stricter + litc-EXACT-gate; Q4d L4-{10,01}; Q4e L5==L9/seq-RAW; 508 decodes 0 nondet) + IOS-R2.md direct (GO 558/558 sim+host zero-drift on M34 DUT, floors unchanged, zero warnings) + triage REFRESH16-NOTES.md direct (13 closes: M33/M34 + u30-PROVEN + R6 + Q4 + u31 + c19b + audit-R16 + census + u32 + s313 + G2; open 19; Q1-LIVE-HAZARD TOP) + GAPLOG-u6x direct (IN PROGRESS turn-1: Q1-narrow + B1-re-gate plan, zero evidence yet) + MAILBOX.md #17/#18 tail direct (#18 M34/Q4/R16/u32/R14/R15 fold ADOPTED as cross-check except percent re-derived HERE; #17 SUPERSEDED) + prior VERDICT-DRAFT + REFRESH14-NOTES.md (M33/R6/Q3/census/R15/u31/c19b/SPECAPPEND-R5 carried; 9/21 + ~96% basis). Prior-refresh reads: DECISIONS.md tail direct (M33 CLOSED dec-u6w B1-narrow: T1 u6w-Final pre-diff u6v-6+u6w-2+M23-comment, T2 c19-racer +16 swept+reverted 1767->1751, T3 zero warnings, T4 933/0 over 34 = exact baseline + L0cap PASS, T5 20/20 o79-ident + ZA-B1 legs + s01-Q1 replays, T6 smoke PASS, first dec merge in 7 rounds; M34 T1-T3 checkpoint enc-u30: u30 VERDICT 4025/0, u31 zero bytes, pre-diff exactly 8 u30 headers 4649->5158, c19 HELD no-VERDICT, T2 wholesale cmp-identical, T3 zero warnings, T4-T6 PENDING) + DIVERGENCE-R6.md direct (M28c DUT VALID: ENC 17731 = E1 16983 + E2a 0 + E2b 640 + E2c 108, decode-0 R4->R5->R6, Adv 4->0 s313 port-closed, COMP 42.1%, cache-audited) + Q3-ANSWERS.md direct (QA content-keyed N-regime table 9 shapes + P1-UNSAFE tag-11/N=1-gate REFUTED s01-only + idx-8B; QB untestable; QC s313 knife-edge u32>0xFFFFFFF6; QD M23 confirm; QE R1-0x40-lenient/R2-0x80-refuse emit-00; 4975 decodes 0 nondet) + HUF-CENSUS-R1.md direct (footer-only 0/16983 errors: E1-HUF 13325/16983 78.5%, non-HUF 3658, lit-only 5177 / t+l+d 3165 / all-four 2916, R-081 litc-12 pins, tokc-11 tension, u32->u33->u34 attack order, NO veto collisions) + triage REFRESH15-NOTES.md direct (11 closes: M32 + u29-PROVEN + R17 + R9 + Q3 + u6w/u30-Final + audit-R15 + G2-933/0; open 18: Q1-gated TOP + encoder docket 4 + 0 pins-red + 2 merge-pending resolving-here + R15-bundle reruns 1-16 + models + batch-7; #53/#58 STANDS) + GAPLOG-u31 direct (VERDICT CLEAN NEGATIVE zero edits: A spec-illegal, B triple-blocked + tag-11 confounder; R-081 -> tag-11-probe -> u32 -> u33 sequence) + GAPLOG-c19b FLUSH4-5 direct (Task-3 ALL-OK 6757/4461 + 4 black-box + no-new-refuse gate; FLUSH5 freeze + compile clean + B2-leg DONE, NO ## VERDICT -> HELD) + AMENDLOG.md tail direct (SPECAPPEND-R5 +16 entries M23..M32+P1+Q3+R14/R17+R8/R9+audit-R15, normative NONE) + APPENDIX-H-PROOFS.md head direct (H1 Q1-gates + P1-UNSAFE corrections, grades PROVEN/ORACLE-GRADE/LANE-FINAL/CODE-ONLY/REFUTED/OPEN, H9 ledger, append-only) + MAILBOX.md #16/#17 direct (#16 M32/M33-checkpoint/R17/R9/audit/u30/u6w/c19 SUPERSEDED HERE; #17 M33-close/M34-checkpoint/R6/Q3/census/R5/R13/R15 fold ADOPTED as cross-check, ~96% HELD) + prior VERDICT-DRAFT + REFRESH13-NOTES.md (M31/M32/R9/R14/u6w-Final/u30-wiring carried; 9/21 + ~96% basis).
NOT read (forbidden): all .c files, portrepo/src contents, evidence dirs. COMP-R10/R11/R12/R14, DIVERGENCE-R5, CLAIMS-R3/R4, P1-ANSWERS carried from verdict13/verdict12/verdict10/verdict9 direct reads; DIVERGENCE-R6, Q3-ANSWERS, HUF-CENSUS-R1, AMENDLOG/App-H carried from refresh14 direct reads (not re-read); R8 second-hand via R9/R15; H2-H9 via mailbox-17 restatement (flagged); AUDIT-R16 carried second-hand (refresh15 basis, flagged); AUDIT-R17 + FUZZDEC-R10 + Q4 + IOS-R2 carried from refresh15 direct reads (not re-read); R18 + AUDIT-R18 + Q5 + PUBLISH-R1 + PERFMUST-R4 + SANITIZER-R1 + refresh18 + u6x-FLUSH6 READ direct this round. SPECAPPEND-R6/R7 second-hand via mailbox-#20/#22 restatement (flagged, no file in allow). THIS round (refresh19): M36-close + AUDIT-R25-FULL + Q7-ANSWERS + SANITIZER-R2 + refresh26 + pack1-Task3 + mailbox-#37 direct; R18-basis carried (not re-read); SPECAPPEND-R11 via refresh26 direct-fold (intake-grade, normative-NONE H45-H54); PERFMUST-R5 still audit-grade + spec-record (never direct). LAST round (refresh18): refresh23 + audit-R22-FULL + audit-R23 + SPECAPPEND-R10 + IOS-R3 + u6x-FLUSH9a/b/c + pack1-Task1 + mailbox-#30/#31 direct; R17-basis files carried from refresh17 direct reads (not re-read); Q7-ANSWERS ENOENT-confirmed; PERFMUST-R5 folded at audit-grade + spec-record (audit-R22 T3 + specappend-R10 R5-line both direct-read; full direct fold owed when file lands in verdict allow); R22-notes via mailbox-#30 restatement (flagged, no file in allow).
Absent at read time: R7-slices-7-10 + R7R1-triage (RUNNING, partial), packer P2-pads/P3/P4 + solver, iOS-absolute-pins, q1-gate-review, T4, T5-FROZEN, pre-gates, sanitizer-M36-rerun (all unrun/owed). (Now FILED-and-read: FUZZDEC-R11 P0-CLOSED, RUN-R7-partial, AUDIT-R26 (via R27-fold) + AUDIT-R27-FINAL, triage-refresh27, pack1-Task4/Task5, mailbox-#38/#39/#40/#41, PUBLISH-R2 (via audit-spot + mailbox rows); next COMP = T5-replay-at-wall-lift; next battery = R7 completion + triage; next fuzzdec = post-next-dec-merge; next merge = packer-P2-P4+proof or u31-Final.)
No commits. No edits outside this file + tmp/verdict/REFRESH20-NOTES.md.

OVERALL: **NO-GO for publish / NO-GO for byte-identity claim (general).**

REFRESH20-OVERALL (~97% UP-1; 10/21 + wall/iOS): ONE flip — G16 NO-GO -> GO (narrow, qualified: fuzzdec-pool P0-verified). R11 met the designed campaign bar EXACTLY (884->415, +0 new, removed==R10-added set-exact both directions, 47/47 + 2240/2240 + REV-8 8/8, sanity 109760 exact, preview==campaign, oracle pinned R2-R11, harness md5-identical, DUT=M36 sha-cross-pinned with R7 freeze, split-prediction 26+21 confirmed, monotonicity 469/0/0/0, SIB retired by its own zero-mismatch rule). G16 carries P1-415 as P1 + qualified follow-ups (T4/T5-FROZEN/q1-gate/pre-gates + sanitizer-M36 + quiet-rig/LSan; tag11-branch untested caveat); R11 ran WITHOUT pre-gate freezes (triple-arm window MISSED moot-or-redesign, SIB retired anyway — breach recorded, not a result defect). G6 HOLDS (R7R1-gated): P0-VERIFIED on fuzzdec pools BUT R7 partial (slices 0-6/11, same binary) shows 6 e00 valid-refusals untriaged — triage decides P0-tail vs artifact; flip waits that reading. G5 waits R7 completion (decode-0 currently 6-remain; single-build). Enc axis HOLDS 94 (Task4 residue-DONE + Task5 index-DONE + rollback-HELD honest, zero merged bytes; audit-R27 FINAL UPHELD + PACK1-COUNT-REPLAY queued P4). Decoder ~97% UP-1 to 98 (verified-close achieved, R7R1-watch caps); verification ~95% UP-1 to 96 (R11 proof + cross-pin + audit-FINAL vs pre-gate/sanitizer/R7-owed); publish ~55% HOLD (B1 undecided; docs 8-refreshes-stale). NOT 98%: R7-complete + R7R1-triage + emission bytes all still owed.
SUPERSEDED-R19-OVERALL (~96% UP-1; 9/21 + wall/iOS): NO state flips — R11/R7 gate the real closes (P0-verified needs R11; G5 needs R7-two-build; no gate flips on merge alone). Decoder ~96% UP-1 to 97: P0 CLOSED IN TREE (M36 T1-T6 ALL green; T5 47/47+8/8+o79-6/6+43/43 vs PORT-built decoder = FIRST decoder-differential tree-proof; verdict-r18 bar MET ON MERGED BINARY; audit-R25 MERGE-GRADE no-FLAG; F7-regression repaired/re-closed; ZERO reverse) BUT NOT verified (R11 still the campaign proof; pre-R11 gate ENTIRELY unrun: T4 + q1-gate + B1-legs + pre-gates + fences; T4 cross-point could still force rework). Encoder ~94% HOLD: pack1 Task3 header-DONE solver-HELD (111 lines + smoke-1 OK, zero behavior change) + Q7 packer-gating data SERVED+UPHELD ((k,g) gate + (k,g,n) surface + edges + 27+u + D5 repro); STILL PRE-EMISSION (solver BLOCKS, P2-P4 + proof owed, zero merged emission bytes). Verification ~95% HOLD: sanitizer-R2 GO-M35 (933/0 under sanitizers both platforms + 2698-op clean + c19/u32 exercised) + Q7-UPHELD + audit-R25 vs pre-T3-breach + M36-u6x-unsanitized + R11/R7-owed + S5.2-owed (4th oracle-less round). Publish ~55% HOLD (B1-license undecided; docs 7-rounds-stale). NOT 97%: verified-close + campaign + emission bytes all still owed.
SUPERSEDED-R18-OVERALL (~95% HOLD; 9/21 + wall/iOS): NO state flips. Decoder ~96% HOLD P0-capped: FIRST real-byte decoder-differential proof (u6x F9b baseline 17/47 + F9c post-fix 30/47, delta EXACTLY 13 59/75 0->raw ret==raw + mut-spot 27/43 monotonic ZERO wrong-direction + EXACTLY-1-hunk freeze + REV-8 59/75 HELD where N-alone MEASURED-dead; audit-R23: recon SOUND, reopen CORRECT triple-agree F8->F9a->F9b, R11-falsifiable YES) BUT P0 STILL OPEN in tree (ZERO merged bytes; LIVE blockers B1-17 L=0-all-RAW + R8-3 reopened-51B; pre-gates CRITICAL+ UNRUN; exact-triple overfit watch; 62880B gap) — P0 still caps decoder-differential, a7-round-2-pending; F7 REGRESSION PROVEN-binary (3 rows; M36 T5 re-close now LOAD-BEARING). G2 GO HOLDS labels-NARROWED (audit-R22 T1 UPHELD: two-leg + corroboration, oracle-recorded + port-side value-confirmed; T5-replay caveat carries). Encoder ~94% HOLD: pack1-plan SOUND + P3-fallback-flag + S5.5-experiment GATES P3 (zero decodes; systematic mispredict -> pinned-only) + SIB-DIVERSITY fence queued PRE-R11 + L0-COMP sufficient-as-open (+v2 addendum scoped) + specappend-R10 H38-H44 (normative NONE, marks HONEST); packer STILL PRE-CODE. Verification ~94% UP-1 to 95: R5 FRESH BASIS (MUST COMPLETE + enc QUANTIFIED 1.70x/0.76x/<2x at audit-grade + spec-record; (a)(b)+GAPs still gate) + IOS-R3 DIRECT M35 (558/558 zero-drift + floors + zero warnings; intake PARTIALLY relieved; qualifier-carry mandatory: new-shape coverage blind) + 2 audits + R10 record vs S5.2-owed (THIRD oracle-less round) + R11/R7-owed + sanitizer-STALE. Publish ~55% HOLD (B1-license undecided; docs 6-rounds-stale). NOT 96%: capped axis is tree state, not lane proof.
SUPERSEDED-R17-OVERALL (~95% HOLD; 9/21 + wall/iOS): G2 FLIPPED BACK GO (R19 live re-green 933/0 per-binary-identical first-hand in-wall + coordinator LIVE post-re-pin verification; RED-ON-PINS STALE, no cause found to hold RED). Decoder ~96% HOLD P0-capped: u6x code-cut (HUNK1 Q1-51B + HUNK2 B1-modes, compile clean, smoke PASS) + a6 HONEST PARTIAL (minted 26/26 mechanism-proven both directions, monotonic widen-only) BUT real 0/47 + 0/8 + 0/40 BLOCKED by wall, residues (59/75-N!=2, all-RAW-B1, REV-8-reopen-risk) + pre-gates (Pass0/R16/L0[6]-boundary) unrun — P0 still caps decoder-differential, a7-pending. Encoder ~94% UP-1: R19 TC2-PROVEN-live port-side (18/18 goldens + 126/216 exact-boundary split + 21/21 vetoes, 0 refutes; goldens oracle-recorded via M35-T5, sweep oracle-owed) + B2-LIVE (6/6 replicas + 13/13 twins + trio + P0-non-growth port-side) + durability 0-flip + Q6 FILED 2374 decodes (R-081 e01=e05=e09 identity, text-76B minima, u14-island Q4a-correction, k-gate PROBED, disjoint-zones attested, 43B/63B goldens; audit-R21: 5 label-downgrades + 2 PROBED-not-PROVEN, Q6-corroborates-u33, litc-14-shorthand RETIRED) + u33-negative clearing queue to packer-core (R19 DONE + Q6 DONE, packer-core next; 63B golden resolves B1-next-round) + L0-COMP ticket OPEN coordinator-side (e00-E1 ~4.5k decision-gated). Sanitizer GO-M34-STALE (re-run PRE-M36 owed per audit-R20; c19 accept-path + u32 566 lines zero sanitizer executions). S5.2 still OPEN (second oracle-less round; T5-replay + sweep + re-compare owed at wall-lift). §2/§3/§4 now 5-rounds-stale. NOT 96%: binary proof of the capped axis is still zero.

SUPERSEDED-R16-OVERALL (~95% HOLD; 8/21 + wall/iOS): Decoder ~96% HOLD P0-capped: M35 merges c19 (accept-only, 12/12 both-sides, P0-non-growth zero accept->refuse) but u6x still pre-code ZERO hunks (FLUSH6 repros mechanism-CONFIRMED both over-fires; plan PARTIALLY SUPERSEDED by Q5, reconcile owed; Pass0/R16 unrun, HUNK1 imminent) — 47 valids + 422 muts still in tree; R11 waits u6x-merge (M36), NOT M35. Q5 FILED (3652 decodes): (a)-(e) ANSWERED — sub-leg tables x10, B1 misfire mechanism (fixed-offset L-read on multitok tc>1), B2/B3 exclusion, N-regime confirm+4-corrects, keyed discriminant predicate — u6x design-UNBLOCKED, zero binary proof yet. Encoder ~93% UP-1: M35 CLOSED u32 TC2 (T5 178/178: 5/5 goldens x3 lane-EXACT + 15/15 x4 legs + R1/R2 IDENT stronger-than-lane + n31-flip ident + freeze + vetoes) + R18 TC1 port-side census (18/18 + 132 flips, audit-T1 label: goldens oracle-recorded, sweep oracle-owed) + TRAIL/R12CD 0-flip + L1-DENIED-M34. Unit gate RED-ON-PINS (M35 T4 925/8: 5 c19 + 3 u32 intended flips, oracle-CONFIRMED, test-lane flips owed — cheapest close). Sanitizer-R1 GO (ASan/UBSan 933/0 zero hits + strict 34/34 + 2082 corpus 0 hits + Linux green + LSan 33/34 test-nit-only) + PERFMUST-R4 growth-bounded (enc worst 1.65x zeros-flat, dec flat, T-cap PASS; DUT=M33 u30-out; (a)(b) UNVERIFIED, HUF-dec GAP, PM STATIC) + PUBLISH-R1 drafts (README/BUILD/API + B1-B10 register; B7 CLOSED in M35; B1/B5 block promote). S5.2 GAP CONFIRMED (R18 port-side != conformance; T5-replay + sweep-sample + re-compare owed at wall-lift). G4 GO-STALE qualifier applied; IOS-R2 intake-only until direct fold; §2/§3/§4 now 4-rounds-stale.
SUPERSEDED-R15-OVERALL (~95%; 9/21 + wall/iOS): Decoder ~96% DOWN-2 P0-round: R10 FAIL-REGRESSION on M33 DUT (107,520 mutants + 2,240 valids, oracle pinned R2-R10): REV-8 8/8 CLOSED -> both-refused (first Q1-gate binary proof, audit-R17 UPHELD triple-agree) BUT +469 NEW ZA rows (422 MUT family-header-driven + 47 VALID oracle-accepted newly refused, FIRST in R2-R10, audit-CONFIRMED P0); split <=26 Q1-shape-gate / >=21 B1-reject-leg (audit-DOWNGRADED shape-consistent mechanism-unprobed; Q3-match LOOSE-but-compatible); M33-T5 single-shape B1 pin falsified in generalization (no contradiction, different shapes); 0-new-rows gate FAILS; 0 crash/nondet + DIFF 0 hold; repros R10R1/R10R2/R10R3 live. R9 null-delta void as HEAD proof; R6 decode-0 (pre-u6w DUT) says nothing about merged gates. Re-green = u6x narrow (Q1 per Q3-QA regime table s01-exact + B1 L/ds re-gate; lane turn-1, zero evidence yet) + R11 (47/47 re-accept + REV-8 re-close + 0 new rows) + Q1-misfire probe pre-merge gate; full-G16 also c19 VERDICT->M35 + quiet-rig + LSan. #53/#58 STANDS (R10 no wrap probes). Encoder ~92% UP-1: M34 CLOSED u30 SHAPE-R-TC1 (T4 933/0 exact-baseline, T5 279/279 6/6 goldens x3 lane-EXACT + 18/18 x4 legs + freeze + vetoes, R1/R2 RE-MEASURED transfer-flag resolved, T6 smoke PASS) + Q4 Huffman minima (u2/litc42/43B MINIMAL, litc14 e05 flip, single-symbol DEAD, k=11 REFUTED, L5==L9 text, seq-RAW-x4) + u32 TC2 wired compile-green + census durable upper-bounds; remainder R18 + R7 + wider-trail + packer-core + U25-HUF + TOKREPEAT-watch + rem<9 + U10-CNT + seq/text + E1/g2b. Unit gate GREEN (M34 T4 933/0; R10 PROVES unit blind to 47 valid-refusals — fuzzdec caught it; TC1 pins pin-able NOW). iOS-R2 GO 558/558 zero-drift on M34 DUT.
SUPERSEDED-R14-OVERALL (~96% HOLD; 9/21 + wall/iOS): Decoder ~98% HOLD Q1-gated-round: M33 CLOSED first dec merge in 7 rounds M26-M33 (dec-u6w B1-narrow: T4 933/0 exact-baseline + L0cap PASS = M31-refutation shape FIXED, T5 20/20 o79-ident port==oracle 79B BYTE-IDENT + ZA-B1 legs base-accept/lo-1/hi+1 both-refuse both sides + s01-Q1 replays both-refuse both sides, T6 smoke PASS; c19-racer swept+reverted) — Q1/B1 now LIVE bytes, Q1/Q2 legs TESTABLE first time + R9 null-delta baseline 423->423 (revert-integrity PROVEN) + R6 full-tier decode-0 (R4->R5->R6) + Adv-s313-4 CLOSED on battery (R6 adv 4->0 via M23 u6r arm, spot re-probe CANCELLED) + P1-ANSWERS Q1/Q2 ANSWERED + Q3 ANSWERED (N-regime content-keyed table; QC s313 knife-edge u32>0xFFFFFFF6; QD M23 confirm; QE R1-0x40-lenient/R2-0x80-refuse/emit-00) + APIFUZZ-R4 contract-GREEN + APPENDIX-H proof-record filed — BUT Q3 P1-UNSAFE REFUTES merged Q1-as-is (tag-11-universal + shape-gated-N=1 REFUTED, s01-context-only; merged Q1 would refuse VALID Apple blobs outside s01) = NEW TOP dec item (s01-scope-or-drop + tag-11-shape legs + idx-8B + q1-gate pin review owed, gates R10 reading) + #53/#58 forged-vector tension STANDS (COMP-R10..R14 AND R17 AND R6 all no wrap rerun; CLAIMS-R4 holds #53 open, #58 LANE-ONLY). Encoder ~91% merging: u21 SHAPE-R12 + TOKREPEAT compverify-PROVEN (#62) + u23 SHAPE-R12B compverify-PROVEN (LIT3 15/15, LEAD11 6/6, g2b reverse) + E2c veto mechanism-PROVEN + re-proof-CLOSED (173/173 VETOEXACT + 0/2248; AUDIT-R15 UPHELD) + E2b SHAPE-R-TERM CLOSED compverify-grade (u28-32B T5 145/145 + R13 3-leg; #64 resolved + #65/#66/#67 PROVEN; AUDIT-R15 UPHELD) + F5/bandext moves -> IDENTITIES (40 kept-COMP ident; 3 ODDFLIP; g2b carried) + u27 SHAPE-R12CD compverify-PROVEN (M30 T5 163/163 + R14 15/15 + 185/185 + 987/987 + 29/29 + R17 1210-row 0-flip HOLDS; #69 PROVEN) + u29 SHAPE-R-TRAIL compverify-PROVEN R1/R2-scoped (M32 T5 202/202 21/21 ident + R17 96/96 ident 96/96 legs 514/514 ledger 0 refutes + QE R1-lenient leg; U29-R1ABS/CLASS CLOSED-OUT) + u30 SHAPE-R-TC1 MERGING M34 (T1-T3 done: VERDICT 4025/0, u31 zero bytes, wholesale 5158 cmp-identical, T3 zero warnings; T4-T6 PENDING, T5 decides) + E2a DOUBLE-CLOSED + R6 re-baseline (M28c-DUT: ENC 17731 = E1 16983 + E2a 0 + E2b 640 e01-L1-skew + E2c 108 zeros-texture, COMP 42.1%) + HUF census scopes packer (E1-HUF 13325/16983 78.5%: lit-only 5177 / t+l+d 3165 / all-four 2916; non-HUF 3658; R-081 litc-12 pins; tokc-11 tension; u32->u33->u34 order; NO veto collisions) + u31 CLEAN NEGATIVE (zero edits, triple-blocked + confounder, sequence filed); remainder M34-T5 + R18 + wider-trail (R3-R9/gap/lead) + U25-HUF + packer-core + TOKREPEAT-watch + rem<9 + U10-CNT + seq/text 0% + E1/g2b. Unit gate GREEN (M33 T4 933/0 over 34 = exact baseline; M34 T4 re-gate pending; TC1/trailing blind spots noted, pins follow-up test-lane).
SUPERSEDED-R13-OVERALL (kept for history; current = REFRESH14-OVERALL above + §1): Decoder ~98% HOLD code-refused-round: R9 null-delta leg RAN on M31-reverted (423->423 IDENTICAL SET, REV-8 + ZA-415 carried byte-frozen, 27,787/81,550 standstill, 0 crash/nondet/valid, R9R1==R8R1 R9R2==R8R2 — revert-integrity PROVEN, M25-M30 enc churn leaks nothing into dec; exclusion chain now cap+wrap+overlong+u6v-refused-null) + R5 full-tier decode-0 holds + M26-M32 seven rounds no-dec-merge (e00/ZA row-identical re-frozen R11/R12/R13 + R14 second-hand; u6t/u6u zero-code Finals; u6v REFUSED 0 bytes B1 o79-misfire; u6w FLUSH4 Final B1-narrow mechanism-proof 8/8 + 12/12 merge-pending with o79 re-gate) + P1-ANSWERS Q1/Q2 ANSWERED (A1 exactly-N 4th gate + T-gated L0 bytes; B1 unified-length + bulk decode-through, S3.3.d-skip-as-bulk FALSIFIED) + APIFUZZ-R4 contract-GREEN — BUT Q1/Q2 gates still 0 binary bytes (R9 untestable legs) + Adv-s313-4 REGRESSION pending-reprobe (M22 DUT predates M23 u6r fix; likely closed, NOT proven; no battery rerun in R11/R12/R13/R14) + #53/#58 forged-vector tension STANDS (COMP-R10 AND COMP-R11 AND COMP-R12 AND COMP-R13 AND COMP-R14 also no wrap rerun; CLAIMS-R4 holds #53 open, #58 LANE-ONLY). Encoder ~90-91% at-merge: u21 SHAPE-R12 MERGED+PROVEN compverify-grade + TOKREPEAT compverify-PROVEN (#62 R4; E-long generalization; R12/R13/R14 reruns row-identical) + u23 SHAPE-R12B MERGED+PROVEN compverify-grade (LIT3 15/15 VERIFIED, LEAD11 6/6 pins-refuted, g2b reverse S5.9.a, R11/R12/R13/R14 reruns row-identical) + E2c veto mechanism-PROVEN + re-proof-CLOSED (173/173 VETOEXACT + knife-edge 0/2248; veto-removal SAFE R13; M30/M32-region disjoint, veto intact; AUDIT-R15 UPHELD per tasking) + E2b SHAPE-R-TERM CLOSED compverify-grade (M28 35B REFUTED 111/9 + 32B pin; M29 u28-32B T5 145/145 + R13 exactly-3-flips + pin 11/11 x3; E2b-459 resolved; #64 resolved + #65/#66/#67 PROVEN R4; AUDIT-R15 UPHELD per tasking) + F5/bandext moves -> IDENTITIES (40 flip->kept-COMP oracle-identical; 3 ODDFLIP HUF-boundary fail-safe; g2b reverse carried; never cite as E2b->E1 growth) + u27 SHAPE-R12CD UPGRADED compverify-grade PROVEN (M30 T5 163/163 + R14 second-hand 15/15 pins + 185/185 flips + 987/987 frozen + 29/29 row-identical; U23-R12C/D closed; U27-REM9 rlast>=10 native live; #69 PROVEN-ready) + u29 SHAPE-R-TRAIL MERGED merge-grade (M32 T5 202/202: 7/7 goldens lane-EXACT + 21/21 legs + 21/21 byte-ident + freeze; R1/R2 byte-ident, U29-R1ABS/CLASS closed; compverify pending R15) + E2a DOUBLE-CLOSED + R5 re-measures remainder (M22-DUT ceilings now 7-8x stale for u21/u22/u23/u24/u26/u28/u27/u29 narrowings unmeasured, E2b/bandext/R12CD ident counts moved at R13/R14 — battery baseline must re-freeze); remainder combos (u30 in flight) + R>=10/HUF trailing + U25-HUF/j==0 (#68) + E2c/E2b/R12CD census + U23-TOKREPEAT + rem<9 analogs (U27-REM9 native) + E1-remainder/g2b-growth + U10-CNT + seq/text general 0% + split-schedule style. Unit gate GREEN (M32 T4 888/0 on 31 binaries, ~933 tree per tasking; M31-close 869/0 via test-lane repins; trailing-short blind spot noted, pins follow-up test-lane).
Open: R7R1-TRIAGE (TOP: 6 same-binary e00 valid-refusals decide P0-tail vs artifact — gates G6) + R7-slices-7-10 + full-triage (decode-0 = Q1/B1 re-gate; gates G5-decode-leg) + POST-R11-FOLLOW-UPS (T4-native-11-x-key + T5-FROZEN-replay + q1-gate-review THREE-arms + pre-gates-L0[6]-URGENT/Pass0/R16 + M33-B1-lo-1/hi+1 + sanitizer-re-run-M36; triple-arm moot-or-redesign via q1-gate; SIB RETIRED by R11 zero-mismatch rule) + S5.5-predicate-(k,g)-informed + P3-fallback-line BEFORE P3 + packer solver + P2-pads->P4 (+ PACK1-COUNT-REPLAY at P4) -> VERDICT-at-merge-battery -> first-shape (63B golden) + T5-replay-extended (closes G2-single-source-caveat; DISTINCT from T5-FROZEN) + L0-COMP decision + v2-addendum + #53/#58 row-level + iOS-absolute-pins (u32-golden + over-long-5B) + M36-re-green + island-micro + tokc-11 + dist-texture + s01-input + sub-43B + coordinator re-scope S3.3-rollback-label vs S5.5/S3.12 + R-116/R-R15 cells + killers, models (+C-NEW1 docket, #68, N-regime-Q5-corrected+L4-basis, QE-modes, tag-11-ctx-table, primes-defs, (k,g)-gate), two-build battery, license, §2/§3/§4 rewrite (8-refreshes-stale).

## 1. Per-gate GO / NO-GO (gates = PROMOTE-CHECKLIST G1-G21)

| Gate | State | Evidence |
|---|---|---|
| G1 make all zero warnings | GO | REFRESH19: holds; M36 T3 exit-0 zero-warning = M36-tree build witness (4th M35/M36 witness); R2 ASan-build + pedantic rebuild zero warnings corroborate. Prior REFRESH18: holds; R5 (`make clean && make all` exit 0 zero warnings, M35 DUT md5 859b2255) + R3 (exit 0 zero warnings all 3 slices + host, 12th round) = second + third M35 build witnesses. F1 gcc-only caveat carries. Prior REFRESH17: R19 `make all` exit 0 zero warnings on M35 (freshens M35 T3). Prior REFRESH16: M35 T3 exit 0 zero warnings (re-greened every round M9-M35); sanitizer ASan-build + -pedantic rebuild zero warnings; caveat F1 2 gcc-only -Wmaybe-uninit (enc-lane triage, clang silent, zero runtime evidence — cc-gate holds). Prior REFRESH15: M34 T3 exit 0 zero warnings (re-greened every round M9-M34). Prior REFRESH14: M33 T3 + M34 T3 exit 0 zero warnings (re-greened every round M9-M34). Prior: M32: exit 0, -O2 -std=c11 -Wall -Wextra, zero warnings (M32 wholesale 4649 lines cmp-identical u29-only, u27/u28 intact, zero logic edits; M31 zero-warning both merged + reverted states; re-greened every round M9-M32) |
| G2 make unit exit 0 | GO (labels-NARROWED-per-audit-R22-hold) | REFRESH20: HOLDS; R7 Task1 933/0 EXACT = 6th corroboration leg (R19 live + coordinator LIVE + R5 + R2-sanitized-both + M36 T4 + R7 Task1); single-source caveat + T5-replay-EXTENDED still owed (T5-FROZEN distinct per R27/audit-R27, still owed). Prior REFRESH19: HOLDS; M36 T4 933/0 EXACT reproduces testlane-green baseline on the merged tree = 5th corroboration leg (R19 live + coordinator LIVE + R5 933/0 + R2 933/0-under-sanitizers-both-platforms + M36 T4); single-source caveat + T5-replay still owed. Prior REFRESH18: HOLDS, labels NARROWED per audit-R22 T1 UPHELD — "two-leg + corroboration" NOT triangulation (coordinator LIVE = second witness to SAME re-pin event); "oracle-recorded (M35-T5) + port-side value-confirmed, zero reverse" NOT oracle-CONFIRMED (CONFIRMED belongs to unrun T5-replay); R19 timeline STRONGEST + arithmetic closes (m24 14+5=19, m26 21+3=24) + no-self-grade; NO vicious circularity (record->re-pin->observe->grade); chain bottoms M35-T5 single-source — inherited caveat SUFFICIENT for G2's narrow scope, T5-replay still owed (now load-bearing for the caveat); R5 933/0 4th corroboration (same DUT md5 859b2255, not independence); blind-spot caveat correctly follow-up. Prior REFRESH17: FLIPPED BACK GO — R19 observed LIVE full re-green 933/0 per-binary EXACTLY M33/M34 baseline (M35-T4 925/8 -> m24 already 19/0 -> m26 re-pinned mid-round 12:20:03 + rebuilt 12:20:13 -> direct 34/34 loop + `make unit` exit 0; value-match vs M35 record black-box §2/§3) + coordinator verified testlane-green 933/0 LIVE post-re-pin. RED-ON-PINS STALE (R16/audit-R20/refresh21 all predate re-pin record); no cause found to hold RED (flips oracle-CONFIRMED intended, zero reverse). Blind-spot caveat carries (no TC1/TC2/trailing-short pins yet — test-lane follow-up). Prior REFRESH16: M35 T4 925/8 = 5 m24-u6q-dec over-long-5B refuse-pins (c19 target) + 3 m26-shaper12b-veto trailing-short pins (u32 D1-family) — BOTH lanes' INTENDED flips (refuse->accept / RAW->COMP, zero reverse), adjudicated oracle-CONFIRMED at T5 (M23 + M30 precedents) -> MERGED, test-lane pin flips owed (cheapest open close overall, zero code risk). Other 32 binaries green incl mtf/boundary/comp-roundtrip-L0cap/q1-suites/wrap. R10-blindness caveat carries (469 shapes unpinned). Prior REFRESH15: M34 T4 933/0 over 34 = per-binary EXACTLY M33 baseline; zero FAIL = no REFUSE trigger; R10 PROVES unit blind to 47 valid-refusals (fuzzdec-caught, M17/M28/M31-precedent class); TC1/trailing + Q1/B1-shape pins owed test-lane, pin-able NOW vs M34 279/279. Prior REFRESH14: M33 T4 933/0 over 34 = EXACT pre-merge baseline (M32 888/0/31 + 45 test-lane q1-skip 17 + q1-gate 20 + b3-index 8); comp-roundtrip L0cap PASS = M31-refutation shape FIXED; zero FAIL = no REFUSE trigger; M34 T4 re-gate pending; TC1 blind spot same class M28/M32 (test-lane pins follow-up, pin-able after M34 T5). Prior M32 T4: 888 PASS / 0 FAIL direct over 31 binaries (M31-close 869/0 +19 = test-lane m31-b1-len 19/0 landed 11:05 mid-round, u29-neutral; ~933 tree with 3 late tests per tasking). FIRST green-with-u29: zero FAIL = no REFUSE trigger (M17/M28/M31 precedent not triggered). Pin history: M30 827/3 m26-pins -> test-lane repin m26-shaper12b-veto 24/0 + m21-wrap-split 8/0 (M31 T6) -> 869/0 FULLY GREEN (30 binaries) -> M32 888/0. Prior: M28 810/0 GREEN, M29 807/3 F5-pins FIXED test-lane-side (m27-e2c-veto 21/0 repinned 32B + NEW m29-e2b-term 20/0 — independent u28 corroboration, M28-T4 blind gate CLOSED). Coverage note (not a pin failure): no unit pin covers trailing-short shapes (comp-roundtrip unchanged) — blind spot same class as M28 n39 note; trailing-short unit/battery pins follow-up test-lane, now pin-able against M32 202/202 behavior. COMP-R14 DUT=M30 predates u29 (827/3 at runtime second-hand = M30 T4, pre-M31-repin). |
| G3 make selftest OK | GO | REFRESH16: M35 T4b OK (green every round M9-M35). Prior REFRESH15: M34 T4b OK (green every round M9-M34). Prior: M33 green (green every round M9-M33, incl M28 + M31 merged + reverted states; M34 T4b pending) |
| G4 smoke clean per merge | GO-STALE | REFRESH16: M35 T6 PASS e05 oracle-live (corpus-identical M10-M35); audit-R18 T2 qualifier APPLIED: GO-STALE (corpus PROVEN blind to TC1/TC2 + Q1/B1 shapes — PASS without STALE misleads; re-baseline owed R7). Prior REFRESH15: M34 T6 PASS 1232/0 e05 oracle-live (corpus-identical M10-M34); gaps += TC1 merged-not-smoke + Q1/B1-refusal shapes (R10 pools = pin source). Prior REFRESH14: M33 T6 `make smoke` PASS 1232/0 e05 oracle-live (corpus-identical M10-M33); gaps += TC1 shapes merged-not-smoke (M34 T6 pending). Prior M32: `make smoke` PASS e05 (M10/M11/M13-M32 corpus-identical, incl M28 + M31 merged + reverted states). Corpus gaps: lacks periodic non-run flippers (SHAPE-P/SUF proven by oracle probes + COMP-R6-R10, not smoke) + lacks 62881 cells (M12 proven by merge legs + COMP-R5-R10, E2a schedule by COMP-R7-R10, not smoke) + lacks k-run/sliver/R12/R12B/TOKREPEAT/E2c/E2b shapes (proven by merge legs + COMP-R7-R13, not smoke) + lacks R12CD shapes (u27 merged M30, proven by merge T5 163/163 + COMP-R14 second-hand, not smoke) + lacks trailing-short shapes (u29 merged M32, proven by merge T5 202/202, not smoke) + E1/E2 textures (quantified BAT-R4/R5). M28-T4 blind-gate CLOSED (m29-e2b-term 20/0); M32-T4 trailing-pin gap OPEN (test-lane follow-up suggested). Follow-ups live under G5/G6. |
| G5 FULL battery PASS on TWO builds | NO-GO | REFRESH20: holds; R7 RUNNING slices 0-6/11 on M36 (re-stage clean: build + 933/0 + freeze sha == R11 DUT + probe + dry-run hygiene) — decode-0 currently 6-remain (R7R1 P0-WATCH untriaged, Task3 pending); ENC_DIFF 1586 == dry-run (enc identical); still single-build, two-build absent; slices 7-10 + triage owed. Prior REFRESH16: still single-build FAIL-ENC-only; R6 DUT=M28c now 7x-stale enc + pre-u6w dec (HEAD adds u27/u28/u29/u30/u32 + u6w + c19); R7 waits CLEAN-DEC (u6x/M36), NOT M35 — R7-on-M35 = enc-census-only (dec still P0); decode-0 = Q1/B1 safety re-gate; adv-0 s313 CLOSED holds. Prior REFRESH15: still single-build FAIL-ENC-only; DUT=M28c now 6x-stale enc + pre-u6w dec; R6 decode-0 says NOTHING about merged Q1/B1 (R10 proves new refuse gates unmeasured); R7 post-M34 owed re-baselined = Q1/B1 safety re-gate; adv-0 s313 CLOSED holds. Prior REFRESH14: THREE battery files now (R6 FILED) but still FAIL-ENC-only on single builds; R6 DUT=M28c (5x-stale enc + pre-u6w dec): ENC 17731 = E1 16983 + E2a 0 + E2b 640 + E2c 108, decode-0, adv-0, COMP 42.1%, cache-audited VALID; R7 post-M34 owed re-baselined (decode-0 doubles as Q1/B1 safety re-gate). Prior: TWO battery files, both FAIL-ENC-only on single builds: R4 (M16 DUT, ENC 20,607) + R5 (M22 DUT, 59752/59752 cells, skipped 0, valid campaign, cache-audited 112/112 + 18768/18768 re-encode + per-cell sha; ENC 18,768 = E1 18,189 + E2b 459 + E2c 120, E2a 0; decode buckets ALL 0 + adv 4; mailbox-15 direct fold). Still RED: not PASS, no second Apple build, R5 DUT now 7-8x stale for u21/u22/u23/u24/u26/u28/u27/u29 (all unmeasured on battery; R5 counts are M22 ceilings not HEAD state). Fullbattery-R6 post-M32 owed re-baselined (E1 drop incl u23+u27+u29 + E2b-459/E2c-120/R12CD-129-185 ident counts + g2b-only E1 growth + s313 confirm + E2a ceiling hold; R13/R14 move E2b/bandext/R12CD counts, battery baseline must re-freeze). COMP byte-match 32.3%->38.7% (M22-DUT). |
| G6 killer vectors byte-exact (P-H3) | NO-GO (partial, valid-axis-P0-VERIFIED-on-fuzzdec-pools-47/47+2240/2240-R11, c19-CLOSED-M35-12/12-P0-non-growth, REV-8-held-merged-binary, F7-regression-repaired, R7R1-6-remain-gates-flip; s313-CLOSED) | REFRESH20-DELTA: HOLD NO-GO, UP-in-red to P0-VERIFIED-on-fuzzdec-pools (R11: 47/47 accept + 2240/2240 valid agree + 8/8 refused + 0-new + split-prediction confirmed on M36 DUT). Flip BLOCKED by R7R1: 6 same-binary e00 valid-refusals (slices 0-6/11, untriaged, Task3 pending) — triage decides P0-tail vs artifact; G6 moves on that reading. HOLDS: c19-CLOSED; P0-non-growth (R11 0 refuse-direction flips binary-wide); s313 CLOSED; #53/#58 STANDS (R11 no wrap probes); 62880B + hi-leg + n-small gaps. Prior REFRESH19-DELTA: FIRST decoder-differential TREE-proof (M36 T5 47/47 ACCEPT ret==raw EXACT + REV-8 8/8 incl six-51B ARM cover + o79-shape 6/6 + MUT-SPOT 43/43 zero wrong-direction vs PORT-built decoder; verdict-r18 bar MET ON MERGED BINARY; audit-R25 MERGE-GRADE no-FLAG; F7-regression REPAIRED/re-closed STRONG self-correction; discriminants zero-loss STAND). P0 CLOSED in-tree — NOT verified: R11 still the campaign proof; pre-R11 gate UNRUN (T4 + q1-gate + B1-lo/hi + pre-gates + fences); T4 cross-point (Q7-ACCEPT-11 x HUNK-A tag11-refuse, branch ZERO R10 traversal) could force distinguisher-or-removal rework; gaps carry (62880B + hi-leg + n-small). HOLDS: c19-CLOSED; P0-non-growth (M36 T4 zero FAILs); s313 CLOSED; #53/#58 STANDS (M36 T5 no wrap probes). Prior REFRESH18-DELTA: FIRST real-byte decoder-differential proof (F9b 17/47 baseline: 51B 13/13 ACCEPT ret==raw; F9c 30/47 post-fix: delta EXACTLY 13 59/75 0->raw ret==raw; mut-spot 27/43 monotonic ZERO wrong-direction; EXACTLY-1-hunk freeze + c19 byte-identical; REV-8 59/75 HELD on ARM where N-alone MEASURED-dead; audit-R23 recon-SOUND + reopen-CORRECT + R11-falsifiable-YES w/ 2 label downgrades + thin-tail flag) + F7-REGRESSION PROVEN-binary (3 reopened; lane-binary, tree unaffected; M36 T5 re-close LOAD-BEARING). P0 STILL OPEN in tree (ZERO merged bytes; blockers B1-17 + R8-3; pre-gates CRITICAL+; overfit watch; 62880B gap). HOLDS: c19-CLOSED; P0-non-growth; s313 CLOSED; #53/#58 STANDS (R19 AND R3 no wrap probes). Prior REFRESH17-DELTA: B2-leg LIVE strengthened (R19 6/6 replicas byte-exact + 13/13 twins identical + trio + P0-non-growth port-side, twin both-refuse = no fail-open) + u6x a5/a6 minted-proof (26/26 mechanism-proven both directions, monotonic widen-only) + Q6(d) disjoint-zones attested (audit-R21: on-tested-families). P0 STILL OPEN (a6 real 0/47 + 0/8 BLOCKED; residues + pre-gates unrun); R11 waits M36; #53/#58 STANDS (R19 no wrap probes either). Prior REFRESH16-DELTA: c19 B2-leg CLOSED at M35 (12/12 port+oracle ACCEPT byte-exact, pins M23-class stale; R6R1 row-close stays battery-owned) + P0-NON-GROWTH PROVEN at M35 T5 (zero accept->refuse anywhere; all B1/Q1/C21/wrap/underlong refuse-pins still green; c19 accept-only holds) + Q5 mechanism pack (B1 tc>1-misfire predicts R10-21 multitok; keyed discriminant = u6x predicate; B2/B3 excluded) sharpens rework, zero binary proof. P0 STILL OPEN: 47 valids + 422 muts in tree; u6x pre-code (reconcile Q5 BEFORE HUNK1); R11 waits u6x-merge. HOLDS: REV-8 8/8 closed (re-close owed post-narrow); R6 decode-0 pre-u6w; Adv-s313 CLOSED; R17 514/514; #53/#58 STANDS (M35 T5 runs no wrap probes either). Prior REFRESH15-DELTA: R10 valid-differential RED (2193/2240 valid-agree, 47 oracle-accepted newly refused FIRST R2-R10 audit-CONFIRMED; +422 mut family-header-driven; split <=26 Q1 / >=21 B1 shape-consistent mechanism-unprobed; M33-T5 B1 pin falsified in generalization across 51 fams) + REV-8 8/8 CLOSED binary-proven triple-agree (first Q1 binary proof); HOLDS: R6 decode-0 R4->R5->R6 (pre-u6w DUT) + Adv-s313 CLOSED + R17 514/514; #53/#58 STANDS (R10 no wrap probes). Re-green: u6x narrow + R11 2240/2240 + R7 decode-0 post-narrow + wrap + killers + P1 pair + primes + R-R15/R-116. Prior REFRESH14-DELTA: R6 full-tier decode-0 (R4->R5->R6) + Adv-CLOSED s313 via M23 u6r arm (spot re-probe CANCELLED) + M33 T5 o79-ident 20/20 + ZA-B1 legs (base-accept, lo-1/hi+1 both-refuse both sides) + s01-Q1 replays (both-refuse both sides) + R17 514/514 legs; NEW: Q1-hazard re-gate (QA refutes merged Q1-as-is); #53/#58 STANDS through R6/R17 (R6 runs no wrap probes). Prior valid-cell decode PROVEN at battery scale: R5 DEC_A all 59752 agree (decode-0 holds R4->R5), DEC_P 0, ROUNDTRIP 0, NONDET 0 (S5.1 holds) + R8/R9 2240/2240 valid agree + PORT-DEC green (COMP-R10 16/16 + COMP-R11 16/18 + COMP-R13 20/24 row-identical, R12 second-hand, zero regressions; COMP-R14 M30 DUT 29/29 row-identical second-hand via triage14: COMP 130 self 130/130 ident 166 legs 175/175, 0 crash/nondet; M31-revert moves nothing — R9 PROVES 423->423 byte-identical; M32 moves no valid-shape cell outside TRAIL corpus per T5 freeze run22/u28n39 + e00 RAW, R15 census owed) + R9 null-delta (R9R1==R8R1 R9R2==R8R2 — revert-integrity PROVEN, M25-M30 enc churn leaks nothing into dec) + U21-LIT2 6/6 CONFIRMED + u23-LIT3 15/15 VERIFIED + M12 roundtrip CLOSED + schedule byte-ident (m12proof identical R10/R11/R13, R14 second-hand) + u6p lit-FAIL leg PROVEN + u28 E2b-closure #66/#67 PROVEN R4 + #53 match-FAIL LANDED M23 (7/7, HEAD-vs-freeze zero valid-shape effect, R7 no-regress leg) + u6q SPLIT-verdict (slack 2/417 PROVEN narrowly byte-exact; overlong SILENT/falsified #60; no-op 37/37 + 246/246) + P1-ANSWERS Q1/Q2 ANSWERED (A1 exactly-N 4th gate maps 8/8 REV rows code-level; B1 unified-length 10/10+8/8 HIT + bulk decode-through, S3.3.d-skip-as-bulk FALSIFIED — still 0 binary bytes, u6w merge decides) + u6w FLUSH4 Final (B1-narrow mechanism-proof 8/8 + 12/12, V1 o79-analog FIXED, PRE misfire reproduced, accept-leg still oracle-GAP, true-o79 never run small-analog-only) + APIFUZZ-R4 contract-GREEN (M25 DUT: 1526+400 zero-delta, M17 reach preserved, caps still cap, END-cut port==spec, 0 crash/hang/OOM/chatter — API/CLI-axis support, not killer-cell proof) + APPENDIX-G (R-C11-CLOSE binds C11; R-R15-EDGE pins ds-only-cap512 PROBABLE interim; R-Q13-CELL makes R-116 executable; C-NEW1 interim FAIL-both matches u6r). Adv-s313-4 re-probe owed (R5 M22 DUT predates M23 u6r match-FAIL — likely closed, NOT proven; re-probe on post-M23 binary, standalone or in R6; do NOT cite as open-on-HEAD or closed). u6t FINAL negative + SQ-u6t-1/SQ-u6t-2 filed (zero code, compile OK) + u6u FINAL zero-code (R5 Class A closed by landed u6r arm) + u6v SPLIT-VERDICT (B1 REFUTED o79 / Q1 UNREFUTED code-level-only / B2-B3 STAND; no dec merge M26-M32). Owed: u6w merge + FUZZDEC-R10 + spec-answers-applied + s313 re-probe + #53/#58 row-level (wrap-probe rerun 79B offsets + oracle cross-legs; tension STANDS — COMP-R10 AND COMP-R11 AND COMP-R12 AND COMP-R13 AND COMP-R14 also no wrap rerun, credit ONLY M23 T6 7/7, #58 u6r likewise LANE-ONLY, R4 holds #53 open) + killer cells pads/wrap-pair/K28/C14-vs-C16 + M12-62879/80 re-probe vs 3-block frames + R-R15 §G-2 cell + R-116 battery. |
| G7 decoder COMP (D-B1/B2/B3/B4/B5) | GO | REFRESH16: c19 B2-accept leg LANDED M35 (dec 1767; SECOND gated dec merge — o79-guard ran 79B IDENT + 3 legs; tag-11 legs + q1-gate review ride u6x/M36, not this merge). Landing only — Q1/B1 LIVE-hazard still rides G6/G16. Next dec merge M36 (u6x-first). Prior REFRESH15: holds (dec untouched M34, u6w landing stands; landing only — Q1/B1 LIVE-hazard rides G6/G16; c19 HELD no-verdict; next M35). Prior REFRESH14: u6w B1-narrow MERGED M33 — FIRST dec merge in 7 rounds M26-M33 (dec 1751 lines; Q1 merged as-is QA-challenged rides G6/G16; c19 HELD no-verdict; landing only). Prior: All five landed M9/M11/M13. Strengthened: M15 MTF/D-B7 + M16 ZA-fetch + M17 u6k EXP/REV guards + M20 CLI-cap + M21 u6p wrap-split + M23 u6r match-FAIL completion + M24 u6q P1-mech (2 surgical hunks) merged; M25/M26/M27/M28/M29/M30/M31/M32 no-dec-merge — seven rounds (lane == port + 1 port-newer M23 comment; u6s planning-only, u6q already M24; u6t/u6u FINAL zero-code; u6v REFUSED M31 0 bytes B1 o79-misfire; u6w FLUSH4 Final B1-narrow merge-pending next round with o79 re-gate; R11 + R13 + R14-second-hand e00/ZA row-identical re-frozen, R12 second-hand; R9 proves revert byte-stability); u6m NO-OP verdict (decoder correct, zero bytes touched); u6o never landed (racer-O no-show). Landing only — MTF is G13's, T-cap G15's, match row-level + P1-mech + s313 + 4th-mech ride G6/G16. Merge-pending next round: u6w (Final). |
| G8 encoder COMP (E-B2 general) | NO-GO (partial: runs + periodic + LONG + SUF + SHAPE-R + SHAPE-R12 live+proven; TOKREPEAT compverify-PROVEN #62; E2c mechanism-PROVEN + re-proof-CLOSED + AUDIT-R15-UPHELD; SHAPE-R12B live+proven; E2b-TERM CLOSED compverify-grade #66/#67 + AUDIT-R15-UPHELD; F5/bandext moves -> identities; SHAPE-R12CD compverify-PROVEN #69-PROVEN-ready; SHAPE-R-TRAIL MERGED merge-grade U29-R1ABS/CLASS-CLOSED; E2a DOUBLE-CLOSED; E1/E2b/E2c R5-measured; u29-PROVEN-via-R17; u30-CLOSED-M34-T5-279/279-R1/R2-re-measured; Q4-HUF-minima-pinned; u32-TC2-inflight; E1-HUF-census-78.5%-durable; u31-negative; R6-rebaselined; u32-CLOSED-M35-T5-178/178-R1/R2-ident; R18-TC1-port-side-18/18+132; L1-DENIED-M34; R19-TC2-port-side-18/18+126; packer-Task5-index-DONE-rollback-HELD-P3-gated + Q7-gating-UPHELD; remainder quantified) | REFRESH20 DELTA: small progress — Task4 S3.5-R1 CUT (residue counts-DONE, 53 lines, enc 6036, compile clean) + Task5 S3.3-R1 CUT (index-DONE: ib/size/pack + c_code200k-ib5 pins, 94 lines, enc 6130, compile clean, zero behavior change) + ROLLBACK HELD honest (S3.3 text holds no rollback rule; pins in S5.5/S3.12 outside allow; coordinator re-scope owed R28) + audit-R27 FINAL (Task4 verbatim + 395 arithmetic EXACT + PACK1-COUNT-REPLAY queued at P4). STILL PRE-EMISSION (solver-HELD, P3-gated on S5.5-experiment + fallback FIRST, P2-pads/P3/P4 + VERDICT owed, zero merged bytes). Prior REFRESH19 DELTA: pack1 Task3 S3.8-R1 CUT (header-DONE solver-HELD, 111 lines + smoke-1 OK + compile clean + zero behavior change; P1-build = tables-DONE + header-DONE) + Q7 packer-gating data SERVED+UPHELD ((k,g) JOINT gate — P3 MUST-cost-(k,g)-header; (k,g,n) surface; tok/len/dist edges; 27+u law; D5 63B-shape repro; (family,k,g)+margin for u34) + audit-R25 T3 timing note SATISFIED (M36 T6 correctly EXCLUDED pack1 enc movement, port enc stays 5735/206343B). STILL PRE-EMISSION (solver CR-owned BLOCKS non-degenerate meta + degenerate-symbol headers; P2 + P3 + P4 + VERDICT-at-merge-battery owed; P3 still gated on S5.5-experiment (k,g)-informed + fallback FIRST). L0-COMP HOLDS coordinator-owed. Prior REFRESH18 DELTA: audit-R22 T4 pack1-plan SOUND UPHELD-AS-PLAN (reads/order/pins/proof-bar honest; sequencing IMPROVED vs u33 floor, R19+Q6 both DONE) + P3-fallback-flag + S5.5-experiment GATES P3 (frozen predicate, zero decodes; systematic mispredict -> pinned-only + battery-decided + probe-queued; clean pass retires Q6-#3-half + hardens u34) + L0-COMP SUFFICIENT-AS-OPEN (+v2 addendum: 32.9% mass-gated + B-run-list + C-criteria/deadline + Q6-cite; e00-E1 never citable) + specappend-R10 H38-H44 (normative NONE). Packer STILL PRE-CODE (Task-1 only; P1-P4 + experiment + fallback owed). Open: packer-core + first-shape + T5-replay/sweep + S5.2 + R7 + wider-trail + U25-HUF + TOKREPEAT-watch + rem<9 + U10-CNT + seq/text + E1/g2b; (a) still M21-DUT. Prior REFRESH17 DELTA: R19 TC2 PROVEN-live port-side (18/18 goldens EXACT + 126/216 sweep exact lane 126/90 split at litc<=10 + 21/21 vetoes + PINSEL/determ, 0 refutes; goldens oracle-recorded via M35-T5, sweep oracle-owed) + B2 merged + R19-live + durability 0-flip + Q6 UNBLOCKS next shape (63B golden constructible, (family,k)+margin rule, litc-14 RETIRED) + u33-negative -> packer-core-queue (R19+Q6 done, packer-core next) + L0-COMP ticket OPEN (e00-E1 decision-gated). Open: packer-core + first-shape + T5-replay/sweep + S5.2 + R7 + wider-trail + U25-HUF + TOKREPEAT-watch + rem<9 + U10-CNT + seq/text + E1/g2b; (a) still M21-DUT. Prior REFRESH16 DELTA: M35 CLOSED u32 SHAPE-R-TC2 T5 178/178 (5/5 goldens x3 lane-EXACT D1-D5 + SELF/o-dec-p/oracle-ident/p-dec-o 15/15 x4 + R1/R2 IDENT stronger-than-lane + FLIP n31 x3 ident + c19 12/12 + o79-guard + freeze + vetoes + P0-non-growth) + R18 TC1 port-side census on M34 (18/18 goldens EXACT + 132 flips / 84 RAW exact-boundary vetoes + 24/24 vetoes + PINSEL 44/44; audit-T1 label: PROVEN port-side, goldens oracle-recorded, sweep oracle-owed; T5-replay ~72 execs queued at wall-lift) + TRAIL 0-flip (T 7/7 x3 + grid fire-matrix R1-9/R10+/TIER) + R12CD family-HOLDS (lane-exact BLOCKED inputs-out-of-wall; 75 proxy legs clean) + L1-ticket DENIED for M34 (e01 frozen incl p31-60B; skew = oracle-side arbitration, stays lane-owned); open: R19 u32 census + T5-replay/sweep-sample + TRAIL/R12CD re-compare (S5.2) + R7 + wider-trail + packer-core + U25-HUF + TOKREPEAT-watch + rem<9 + U10-CNT + seq/text + E1/g2b; (a) still M21-DUT (R4 UNVERIFIED wall). Prior REFRESH15 DELTA: M34 CLOSED u30 SHAPE-R-TC1 T5 279/279 (6/6 goldens x3 lane-EXACT + 18/18 x4 legs + freeze + vetoes; R1/R2 RE-MEASURED on u30 shapes, audit-R16 transfer-flag RESOLVED) + Q4 Huffman minima scope packer attack (u2/litc42/43B MINIMAL / litc14 e05 flip / single-symbol DEAD / k=11 REFUTED / L5==L9 text / seq-RAW-x4) + u32 TC2 Tasks 1/2a-c/5 wired compile-green (packer-core re-owed after) + census DURABLE upper-bounds; open: R18 + R7 + wider-trail + packer-core + U25-HUF + TOKREPEAT-watch + rem<9 + U10-CNT + seq/text + E1/g2b; (a) still M21-DUT. Prior REFRESH14 DELTA: u30 SHAPE-R-TC1 MERGING M34 T1-T3 (VERDICT 4025/0, u31 zero bytes, wholesale 5158 cmp-identical, T3 zero warnings; T4-T6 PENDING, T5 decides TC1 census) + u29 UPGRADED compverify-PROVEN R1/R2-scoped (R17 96/96 ident 96/96 legs 514/514 ledger 0 refutes + QE R1-lenient leg; U29-R1ABS/CLASS CLOSED-OUT) + u27 #69 PROVEN (COMP-R14 + R17 1210-row 0-flip HOLDS) + R6 re-baseline (M28c-DUT: E1 16983 / E2b 640 e01-L1-row-skew / E2c 108 zeros-texture, COMP 42.1%) + HUF census 78.5% = packer scope MEASURED (lit-only 5177 / t+l+d 3165 / all-four 2916; non-HUF 3658; R-081 litc-12 pins; tokc-11 vs S5.5 tension; u32->u33->u34 order; NO veto collisions) + u31 CLEAN NEGATIVE (zero edits triple-blocked + tag-11 confounder, R-081 -> tag-11-probe -> u32 -> u33 sequence filed); open: M34-T5 + R18 + wider-trail (R3-R9/gap/lead) + U25-HUF + packer-core + TOKREPEAT-watch + rem<9 + U10-CNT + seq/text + E1/g2b; (a) still M21-DUT. Prior REFRESH13 DELTA: u29 SHAPE-R-TRAIL MERGED merge-grade (M32 wholesale 4649 cmp-identical; T5 202/202 ALL-PASS: 7/7 goldens x e01/e05/e09 lane-EXACT sizes + SELF/oracle-dec-port/port-dec-oracle 21/21 + byte-ident 21/21 + e00 RAW + V-TIER1 veto + freeze run22/u28n39; R1/R2 legs all byte-ident — U29-R1ABS + U29-CLASS merge-ACCEPTED oracle-identical, assumed-then-measured per AUDIT-R15 tasking; compverify pending R15) + u27 SHAPE-R12CD UPGRADED merge-grade -> compverify-grade PROVEN (COMP-R14 second-hand via triage14: pins 15/15 + sweep 185/185 flips legs-exact ident 129/185 with 56 both-valid + NONFLIP 987/987 frozen + 29/29 row-identical zero drift, 0 crash/nondet; #69 PROVEN-ready) + E2b/E2c UPHELD (AUDIT-R15 per tasking) + (a) still M21-DUT. Remainder: R15 census + combos (u30 SHAPE-R-TC1 in flight, Tasks 3/4/VERDICT owed) + R>=10/HUF trailing + U25-HUF/j==0 #68 + k>10/e00-E1 + seq/text 0% + E1/g2b + U10-CNT. Prior detail carried (refresh12-basis): Runs live (u9/u11 L1/L5/L9 + u10 L0). SHAPE-P MERGED+PROVEN (M16; COMP-R3 51/51 ident incl thresholds + N35 pins). SHAPE-P-LONG MERGED (M18 u15: 210-sweep 45 RAW->COMP zero reverse; AABA100 28B self-exact + oracle-accepts, oracle 29B = 1B style delta U15-G4LONG open; R3 reproduces both 1B deltas exactly; COMP-R7/R8/R9/R10 harmonic frozen). SHAPE-P-SUF MERGED+PROVEN (M21 u18: COMP-R6 144/144 COMP self+oracle-accepts, ident 143/144, single p31/e01 take-point style delta; COMP-R7/R8/R9/R10 reruns row-identical files). SHAPE-R MERGED+PROVEN (M22 u19: T5 proof 52/52; COMP-R7 42/42 COMP byte-identical ZERO style delta, sweep 96/96 ident, lane pin k2-12+12-e05 25B EXACT = Apple's own bytes, vetoes ALL agree-RAW ident, 0 crash/nondet in 124 cells; COMP-R8/R9/R10/R11/R13 reruns row-identical (R12 second-hand) — R9 = u19/u21 disjointness, R10 = u19/u21/u23, R13 = +u28 disjointness on merged bytes; E1 k-run class CLOSED; 4x8 n32 G8-superset flip now E2c-vetoed M27: oracle-RAW38 confirmed, u19 take gated by S5.4 r_last<10). E2a budget-split MERGED + schedule-PROVEN (M22 u20: o53 EXACT n=22027 53B [16385,5642]; U20-B1 CONFIRMED — 49166/49170 75B + 62880/62881/65535 79B byte-identical, middle header ds 32768 = Apple's own bytes; boundaries 16393 single / 16398 2-block / 49166 3-block ident; L1/5/9 no-split guards 6/6). U20-TAIL13 SUPERSEDED by u22 (was FALSIFIED: oracle RAW tiny-tail split 9..12; fix LANDED M24). E2a-remainder MERGED+PROVEN (M24 u22: 11 edits, post-diff EMPTY; TEST2-only absorb tail<=8 + RAW tiny-tail 9..12; lane 1787/1787; M24 proof 9/9 slivers + 16393 freeze; COMP-R8 29->34 ident — TRUE CEILING 34/36 HIT, 2 U10-CNT cells carried by design; sliver-8 forensics 8/8 ident/self/o_dec_p/p_dec_o/END-exact incl 3 out-of-corpus windows; 7-vs-8 RECONCILED; COMP-R9/R10/R11/R13 reruns row-identical, R12 second-hand). E2a DOUBLE-CLOSED (R5 battery axis 234->0 by u20 ALONE on M22 DUT — all 579 p<o are e01/e05/e09, o53/o79-vs-p27 shapes absent, S5.4/S5.4c/S2.8/P-E2 satisfied on battery — + corpus axis 34/36 ceiling by u22; only U10-CNT 2 cells carried, #39 CONTRA[open]). SHAPE-R12 MERGED+PROVEN compverify-grade (M25 u21: wholesale cp 3007 lines, delta exactly 8 u21 hunks, zero merge edits; T5 21/21 merge-7 x e01/e05/e09 pre-RAW n+6 -> post COMP at lane-predicted sizes EXACT, SELF 21/21 + ORACLE-ACCEPTS 21/21 + p_dec_o 21/21, e00 RAW 7/7, u19/run FROZEN 6/6, determinism 5/5; ident 9/21 at M25; U21-LIT2 CONFIRMED merge-side 6/6 accepts + 6/6 ident; COMP-R9/R10 independent re-proof on frozen M25/M26: 21/21 COMP legs-exact END-exact 0 crash/nondet, size pins 18/21 — 3 singleton3 misses are layout-guess vs deleted transient probe, BOTH sides 32B byte-identical, not-port — LIT2 6/6 accepts + 6/6 ident CONFIRMED independently, LEAD2 3/3 ident, vetoes 6/6 fail-safe RAW, extras legs 6/6; R10 CORRECTION: R9 V-intr2/V-adj do NOT flip — TIER-2 gate n26-fails vs n28-g11-passes, flipped pin is LEAD-[1,1] vetoadj different cell). U21-TOKREPEAT compverify-PROVEN (M27 u24: 6 hunks mtok/tokb/tok_eq region; T5a 21/21 SELF+ACCEPTS+p_dec_o, ident 21/21 was 9/21, flips 12/12 lane-predicted EXACT — lead1 26->25, solo modes-only 24, len 27->26, esc 31->30 — frozen 9/9 byte-identical to pre-merge capture, e00 RAW 7/7, modes pins lead1/solo 0x48 + len/esc 0x08 tok-lane-REPEAT, determinism, siblings run22/u19n24/u23g2a FROZEN; COMP-R11 independent re-proof on frozen M27: 21/21 COMP SIZE-pins 21/21 zero-miss + MODES 12/12 + legs 21/21 + END-exact 0 crash/nondet, E-long extra FLIPPED ident 25B unprompted generalization, vetoes fail-safe RAW, all 24 R10 HEX lines deleted — zero non-ident COMP/COMP remain; #62 LANE-ONLY -> PROVEN R4; COMP-R13 TOKREPEAT-40 rerun ROW-IDENTICAL, R12 second-hand). SHAPE-R12B MERGED+PROVEN compverify-grade (M26 u23: surgical 8 edits, u24-nonfinal excluded, zero logic edits; T5 21/21 merge-7 x e01/e05/e09 pre-RAW n+6 -> post COMP 29/27/29/29/30/33/27 EXACT, SELF 21/21 + ORACLE-ACCEPTS 21/21 + p_dec_o 21/21, e00 RAW 7/7, freeze pins hold incl u21lead1/u19n24/run22, determinism; ident 18/21; COMP-R10 independent re-proof on frozen M26: 21/21 COMP pins 21/21 zero-miss + legs 21/21 + END-exact 0 crash/nondet; LIT3 15/15 accepts 12/15 ident VERIFIED — non-first lit3+extra0 oracle-verified, identical wherever oracle frames COMP, 3 non-ident = g2b rev-delta with oracle-accepts; LEAD11 6/6 accepts+ident — 3 red unit pins proven oracle-REFUTED; vetoes 7/7 RAW + extras 6/6 legs (4 COMP ident incl 202B long + 2 both-RAW agree incl shared-gate E-g11lead) + freeze 4/4; g2b x3 reverse style delta CONFIRMED S5.9.a both-valid; COMP-R11/R13 reruns ROW-IDENTICAL, R12 second-hand — u23 disjoint from u19/u21/u24/u26/u28 fixes). E2c S5.4 take-gate mechanism-PROVEN + re-proof-CLOSED (M27 u26: 2 E2c hunks veto+r_last<10 doc; T5b 18/18 pins at oracle sizes — F1 n29 RAW35, F2 4x8 RAW38, F3 n24 RAW30, F4 n33 RAW39, F6 n33 KEPT COMP27, F5 n39 RAW45 — SELF 18/18 + ORACLE-ACCEPTS 18/18 + p_dec_o 18/18, ident 15/18; COMP-R11 independent proof on frozen M27 (PRE=R10-frozen): witnesses 21/21 pins + flips 18/21 (F6 x3 kept = last-run gating proof) + legs 21/21 + identmatch 21/21; sweep 2132: 316->143 flips 173/173 ident+legs = lane EXACT, VETOEXACT 173/173, kept min-rlast 10 badkept 0; bandext 116 at R11: flips 82 (39 ident thru n37 + 43 F5-class moves legs-exact) + kept 24/24; knife-edge rlast 9/10 on 2248 cells 0 violations; M28 revert restored veto (R12 24/24 row-identical second-hand); M29 u28 KEEPS veto-removal direction and R13 re-proves it: E2c sweep 2132 UNTOUCHED VETOEXACT 173/173 + witnesses diffrows EXACTLY 3 = F5 fix rows + merge-side E2c coherence x3 HELD — veto-removal SAFE, re-proof CLOSED; bandext at R13: flips 82->42 (39 ident + 3 HUF-boundary fail-safe), 40 flip->kept-COMP oracle-identical, kept 64/64 + kept-legs 64/64; M30 R12CD-region disjoint, veto intact; R6 battery census owed: E2c-120 + E2b-459 ident counts + g2b growth). E2b SHAPE-R-TERM CLOSED compverify-grade (M28: u25 35B merged 3834 -> T5 111/9 REFUTED — COMP35 lane-layout-EXACT but SELF-refused x3 + ORACLE-REFUSED x3 + NONIDENT x3, live oracle 32B; U25-OVH + U25-LENORD REFUTED S5.9.a; T5b oracle-32B pin tag01 ds39 bo21 fo21 lit-R8-zero-overhang tok-07C0 len-ONE-0x04 modes-0 tokc2 lenc2 litc8 full-hex; reverted 3407/127544 M27-green, unit 810/0; 35B text BANNED, never cite as oracle; #64 CONTRA[resolved] R4. M29: u28 rework 32B MERGED selective 3826 lines u27-excluded zero logic edits — lit ZERO overhang litc=j+R + tok 0xC0 + len ONE term extra R-3 lenC=live+1; T5 145/145 ALL-PASS x3 runs: 32B-hex-ident to T5b pin + n39 ABC x3 layout-EXACT + sweep n39/n107 32B + n307 36B IDENT + E2c coherence + freeze; U25-OVH/LENORD closed per pin (#65 PROVEN R4: 9B-gating survives + tok-0xC0 matches + veto-removal safe); COMP-R13 independent confirmation on frozen M29 (PRE=R12-frozen): merge-21 exactly-3-flips F5-RAW45->COMP32 flipmatch 21/21 + pins/self/legs/ident 21/21 + P32 pin 11/11 x3 selectors full-hex-ident + sweep 5/5 oracle-sizes-EXACT + RSWEEP (32,3,R) 6/7 ident (R9 trailing-12 fail-safe at U25-HUF litc13>10) + R2 (32,R) 7/7 ident legs 7/7 — u28's all-7 claim confirmed with live-oracle byte-identity; E2b-459 ENC_DIFF resolved; #66/#67 PROVEN R4). SHAPE-R12CD MERGED merge-grade (M30 u27: wholesale cp lane->port cmp-identical 4219 lines, 15 u27 refs, u28 intact; pre-diff EXACTLY 9 u27 hunk headers, zero term-region changes; zero merge edits; U23-R12C interior-G>=3 + U23-R12D lead-L>=3 one mechanism lit-esc3 + 255-chain rest, tok all-eq->REPEAT incl tc==1, U27-REM9 rlast>=10 native; lane VERDICT 7946/0 incl 5/5 golden pins + 185/185 sweep lane-decoded-exact black-box + byte-freeze all priors EXACT; T5 163/163 ALL-PASS on port binary: pre baseline exact 7-block reverse (3826 lines, 0 u27 refs); 6 flip cells pre-RAW n+6 -> post COMP lane-EXACT (A1 n33 27B / B n35 30B / C n36 31B / LR n33 30B / E n315 34B / VETO n31 30B, tag 01 x e01/e05/e09); SELF/oracle-dec-port/port-dec-oracle 18/18; byte-ident vs oracle enc 18/18 incl veto cell (M26-precedent pin-flip justification); e00 RAW n+6 all 6; freeze pre/post byte-identical (u19n24 / run22 / u28n39 x3 + self legs); determinism; T6 SHAPE-R12CD LIVE as oracle-identical roundtrip — exact-end rep-chain fully closed except trailing-shorts/u28-owned and lit-HUF shapes; compverify-grade pending COMP-R14, #69 LANE-ONLY R4). R5 REMAINDER MEASURED (M22 DUT, staler for u21/u22/u23/u24/u26/u28/u27 — verdict10 re-read carried): E1 18,189 port-RAW-vs-Apple-COMP (pure match-finding gap, zero DEC rows; R4 floor s03-n24 now PASSES via SHAPE-R, new floor s14-n24-runs-v1; e00 floor UNCHANGED s01-n43-zeros; g2b-shape rows flip both-RAW-agree -> ENC_DIFF post-M26, S5.9.a both-valid) + E2b 459 CLOSED at R13 (was take-point pack; port now emits oracle-identical 32B-class COMP — M29 T5 145/145 + R13 21-cell exactly-3-flips + pin 11/11 x3 + sweep 5/5 + RSW2 13/14; E2b-459 ENC_DIFF resolved; battery census owed R6) + E2c 120 superset (port COMP below TIER-1/TIER-2 keep gates, firstdiff@0, both legs exact; M22-T5-predicted G8-class; veto live+proven M27/R11 + re-proof CLOSED M29/R13; battery census owed R6) + E2a 0 (CLOSED by u20 alone). Counts STALE post-M22: u22 slivers + u21 R12 + u23 R12B + u24 TOKREPEAT + u26 E2c + u28 E2b-term + u27 R12CD proven narrowings all unmeasured on battery. (a) still M21-DUT 90/288 (R3; PERFMUST-R4 owed post-M30; PARITY-BRIDGE: periodic line DONE, E1 remainder is runs/general/split classes; do NOT extend p-range). |
| G9 cheap fixes (E-B3/E-B7/E-B5/E-B4) | GO | REFRESH16: holds through M35 (enc-wholesale T3/T5/T6 green, T4 pins-by-design red code-green; u32_want==0 every prior cell per lane + M35 freeze spots; R19 decides TC2 census; R18 0-drift outside TC1 rows on M34 DUT). Prior REFRESH15: holds through M34 (enc-wholesale T4-T6 CLOSED green; R17 0-drift + R6 744/744 hold; R18 decides TC1 census). Prior REFRESH14: holds through M33 (dec-only, enc untouched M32; R17 0-drift + R6 744/744 legs hold; M34 enc-wholesale T4-T6 pending). Prior holds through M32 (u14 hunk intact; M26/M27/M29/M30/M32 zero logic edits, M28/M31 reverts exact; byte-freeze holds — COMP-R10 16/16 + COMP-R11 16/18 (movers = TOKREPEAT rows only) + COMP-R13 20/24 (4 diffs = E2b-closure improvements only) + COMP-R14 29/29 second-hand, R12 24/24 second-hand + M32 T5 freeze byte-identical (run22/u28n39). E-B3/E-B7 CLOSED; E-B4 CLOSED (M15); E-B5 DOC-CLOSED interim (Q36 + U15-G4LONG + TOKREPEAT-closed/R11-confirm + E2b-closed/R13-confirm + U25-HUF/j==0 + u27-R12CD-compverify + u29-TRAIL-merged + R1/R2-closed + #68-HUF-open + #69-PROVEN-ready carried). C3 grep-at-merge still advised. |
| G10 API-shape O3/O4 (MERGE-M1 conflict) | GO | REFRESH16: holds (boundary untouched M35; header sha c5f46459 M21-M34 per publish-R1, API frozen; boundary suite green among M35 32 green). Prior REFRESH15: holds (boundary untouched M34). Prior: R-E-B1 SPEC-WINS full-only (PROVEN); M14 revert + header/CLI/unit re-pin holds through M34 (boundary untouched M33/M34) (M28/M29/M30/M31/M32 boundary untouched); PERFMUST-R3 full-form selectors confirm (scratch table port==Apple exact); APIFUZZ-R4 1526+400 zero-delta re-confirms boundary (bare-reject + apple-UB + known-func roots unchanged). CLI probe: full-form exit 0, bare/wide/neg exit 10. |
| G11 R-002 F5 finder-skip model | NO-GO (MAJOR) | REFRESH16: holds MAJOR (F5-none gap now in tree for R12CD + TRAIL + TC1 + TC2; u32 inherits; NO byte-identity claim on skip-affected cells). Prior REFRESH15: holds MAJOR (F5-none gap now in tree for R12CD + TRAIL + TC1; u32 inherits). Prior: Interim stands; u12/u15/u18/u19/u21/u23/u27 assume F5 none (gap carried + inherited, u19 labels S5.9.a per PARITY-BRIDGE; u21 inherits at shape pick per plan; u23 inherits F5-none per plan; u27 inherits R-002 per plan, MERGED M30 — gap now in tree for R12CD shapes; u29 TRAIL shapes likewise outside F5-predictive coverage, no finder-skip modeling claimed at M32; u30 TC1 likewise inherits F5-none per plan MERGING M34 — gap now in tree for R12CD + TRAIL + TC1) + u22 split-only + u24 tok-only + u26 veto-only + u28 term-gate (no finder assumption; F5-none inherited; u25-35B REFUTED out). NO byte-identity claim on skip-affected cells until F5 delays predicted byte-exact. |
| G12 Q26 h1/h2 collision winner | NO-GO (OPEN-guess) | REFRESH20: UP-HOLD (Q7 UPHELD stands; T4 unrun; Still-OPEN-6 carry; SIB-retire recorded under G16; audit-R27 Final corroborates Q7/R19 folds). Prior REFRESH19: +Q7 UPHELD direct-read + audit-R25 T2 (dense-island CLOSED 142/142 + T3-4pt EXTENDED 8/8 + lit-edge CLOSED both sides K(n)->Q4a EXACT + tok/len/dist edges NEW + 27+u joins Q6a EXACT + D5 independent-PRNG 63B SAME-n + (k,g) REFINES Q6 k-gate + H1/H2 instance rule Q4c-H2-REFUTED-as-class + tag-11-r2 ACCEPT EXISTS + p12-ctx never-11 MEASURED extends Q4d + honest negatives) + +T4-native-11-x-key experiment NEW (F1/F2 falsifiers, zero decodes, q1-gate-owned pre-R11, PASS pins R11 prediction) + refresh26 TRIAGE REFINEMENT (stay-OPEN widened to Q7 Still-OPEN-6: island-micro + tokc-11 + dist-texture + s01-input + sub-43B + packer-build). S5.5-accounting + followups still gate general emission. Prior REFRESH18: +S5.5-predicate experiment NEW (frozen-predicate vs Q6-corpus; mispredict-class REFUTES MUST-exact-from-text; clean pass retires Q6-#3-half + hardens u34 w/ 2nd derivation) + +SIB-DIVERSITY fence NEW (frozen THIN/FAT pre-R11; FAT-mismatch REFUTES recon method; M31-class tuning fence) + +R23 folds (mass-LOCATED + non-transfer-UPGRADED + litc14-RETIRED + L0-COMP-sufficient + intake-hygiene) + +specappend-R10 H38-H44 + (thin-tail FLAG: >=2-sib op-diversity UNSTATED, per-row table owed — feeds fence). S5.5-accounting + tag-11-round-2 + bisection + higher-u-formula still gate general emission. Prior REFRESH17: +Q6 (per-u e01=e05=e09 edges + text minima + litc-curve/u14-island-correction + k-gate-PROBED + disjoint-attested + 43B/63B goldens) + audit-R21 (5 downgrades + 2 PROBED-not-PROVEN + minting-as-claimed) + u33-B1-resolved-next-round + packer-core-queue + L0-COMP-ticket + R19-F1/F2-lane-gaps; RETIRE litc-14-shorthand. Prior REFRESH16: +Q5 sub-leg tables (A1 counts/positional x10 shapes; A2 keyed (led,L0[6],T) P1-T CONFIRMED + S1-popcount2 REFUTES P1; A3 lo-sets, 59B lo=0 ACCEPTS REFUTES P1; L0[6] NONZERO n=255 REFUTES one-hot-8; L0[1]=00 EXACT; L0[9] FREE) + B1-misfire mechanism (arm ONLY tc==1 + tok-pattern + L-form) + N-regime 4 corrections (41/N=3, 91-dual, 02-count, 09-L0-split; R10-26 span cells OUTSIDE Q3-QA) + keyed discriminant (REFUSE iff known-regime-key AND regime-rule-FAILS; s01 ~13 bytes; unknown->SKIP) + tag-11 ctx-table (refused ONLY 09/low2/N=1; native elsewhere) + u32-TC2 gaps (multi-r2/adjacent, blocked-live) + Q5-OPEN-6 + S5.7c-L1 DENIED-M34 + audit-R18 labels; c19 VERDICTED+merged (sub-item OUT); #69 PROVEN held; #60/#53 open; R-015 PROBABLE; R-116 executable. Prior REFRESH15: +Q4-minima (litc14-flip / L4-{10,01}-refutes-Q3-L1-4-pin / texture-mech-open) + u32-TC2 gaps + S5.7c-L1 ticket + N-regime L4-basis + QE wording-fixed; #69 PROVEN held; c19 DONE-but-UNVERDICTED; #60/#53 open; R-015 PROBABLE; R-116 executable; tag-11 REFUTED s01-scope-or-drop. Prior REFRESH14: +U30-TC1 merging (R1/R2-inherit) + N-regime-key OPEN (content-keyed table; full key/mechanism/p12/abc-pin/multi-context OPEN) + tag-11 REFUTED (s01-scope-or-drop rule) + QE-modes (R1-0x40-lenient / R2-0x80-refuse / emit-00; 0x40-decode-leniency dec followup) + tokc-11 vs S5.5 tension (spec question, not refutation) + idx-8B rule + Q3 corrections evidence-grade (rule change rides later docket); #69 PROVEN R12CD; c19 B2-leg DONE-but-UNVERDICTED; #60/#53 open; R-015 PROBABLE; R-116 executable. Prior REFRESH13: U29-R1ABS + U29-CLASS CLOSED-OUT (M32 T5 202/202 byte-ident, assumed-then-measured per AUDIT-R15 tasking); #69 PROVEN-ready pending R15; +U30-TC1/combos/R>=10-trailing gaps (u30 in flight non-final); c19 ZA-bulk LANE-ONLY (Q2 bulk answered, u6w/B2 followup pending); E2b/E2c UPHELD per tasking. Prior detail carried: h1-last-write stands interim; u12 per-table slot check + dual-hb exact but unproven vs oracle (U12-HB gap, inherited by u15/u18/u19/u21/u23/u27 slots_clean); collision cell unrun; flip to h2 on mismatch. Sub-gaps: U15-G4LONG long-vs-+1rep0 order (Q36) + U18-HUF/PADHI/PMAX/HARM/COST + p31/e01 take-point + U19-REP1/L1VIS/L9S/R12 + U23-TOKREPEAT watch + trailing-shorts (u28-owned) + E2b-term S5.3.a residuals (U25-HUF litc>10 term OPEN fail-safe #68 LANE-ONLY — RSWEEP-R9 + 3 ODDFLIP; j==0 blocked-first fallback; R-3 5B unreachable) + U27-R12CD MERGED (R12C/D closed, U27-REM9 native live inside u27 only #69 LANE-ONLY, compverify pending R14) + E2c TIER-floor S5.3 (veto live+proven on 2248 + re-proof CLOSED M29/R13, battery census owed) + F5/bandext E2b->E1 moves -> IDENTITIES at R13 (F5 x3 + 40 bandext closed, never cite as growth; g2b reverse carried) + u21/u23 rem<9 analogs (sibling-owned; u23 n29 golden re-proof if gated) + G8-superset-8x4 order (4x8 now veto-gated). CLOSED-OUT: U21-TOKREPEAT #62->PROVEN R4 (was compverify-CLOSED), u23-LIT3-CONFIRMED, U21-LIT2-CONFIRMED, U25-OVH + U25-LENORD (REFUTED M28 S5.9.a, #65 PROVEN per 32B pin at M29), u25-35B design #64 CONTRA[resolved], E2b-TERM n39-class #66/#67 PROVEN (M29 T5 145/145 + COMP-R13 3-leg; E2b-459 resolved), E2c re-proof (veto-removal SAFE M29/R13), U23-R12C/D (merged M30), n39-pin-gap (m29-e2b-term 20/0 LANDED). NEW CONTRA[open] carried: #60 u6q-overlong carried-REV (R8 8/8 still REV, hypothesis falsified). Carried: R-015/R-016 behavior PINNED PROBABLE interim per R-R15-EDGE (cap-prefix per D-G2, mechanism lldb PC-order stays OPEN, §G-2 discriminating cell owed, over-accept forbidden); R-116 now EXECUTABLE per R-Q13-CELL (Q13 interim stands, dual-fault battery design normative guidance, wrap shapes excluded until C-NEW1). |
| G13 E-B8 MTF dedup-vs-shift | GO | REFRESH16: mtf green at M35 T4 (5/0 among 32 green) + R18 + sanitizer (unit green under ASan/UBSan both platforms). Prior REFRESH15: mtf green at M34 T4 933/0 + R17. Prior: R-E-B8 DEDUP fix LANDED (u6i) + MERGED (M15) + PROVEN (R3 61/61 + 615/615, DIFF61 5/5, zero new classes); V1/V2 forges byte-exact, re-verified M16-M32; REFRESH14: mtf green at M33 T4 933/0 (34 binaries) + R17; mtf suite green at M32 + R13/R14 (888/0 all-green, 31 binaries; M31 869/0 interim; M29 807/3 + R13 807/3 = merge T4 EXACT). Live bug GONE. Minor carried: new-dist == existing slot (gate per-cell). |
| G14 R-130 XBLD breadth | NO-GO | REFRESH16: holds (no movement; all single-host27 clauses provisional; XBLD5 replay + two-build owed). Prior REFRESH15: holds (no movement; all single-host27 clauses provisional). Prior: All single-host27 clauses provisional until replayed. |
| G15 D-B7 T62912 quantity | GO | REFRESH19: holds; M36 T5 o79-shape 6/6 identical to lane a8 (all refuse 0/0) ON THE MERGED BINARY; 62880B TRUE-vector gap persists — TRUE-79B self+cross owed at R11 (needs vector); o79-guard MANDATORY every dec merge + R11 TRUE-79B legs. Prior REFRESH18: holds; F9c O79-SHAPE 6/6 multi-block IDENTICAL pre/post (first-block-only path unchanged); 62880B TRUE-vector gap persists (pools lack multi-block-L0 per 0/422 scan; NO 62880B vector in rig) — TRUE-79B self+cross owed at M36 T5. Guard MANDATORY every dec merge (M36 next + tag-11 legs). Prior REFRESH16: holds (M35 T5 = SECOND gated merge: o79 zeros-62880 79B IDENT + 3 legs; guard PROVEN-useful M33+M35). Prior REFRESH15: holds (guard stays MANDATORY every dec merge; second gated merge owed M35 + tag-11-shape legs). Prior: R-D-B7 T-PIN spec + u6j scratch_ok IMPL merged M15 (general rule Σ(0-if-0-else-round32)+2576≤65536 + tables-LAST; T/R math exact; zero regress on R3 109760 pairs). Final-binary T/R re-proof rides G5/G6 battery. M12 split-schedule ident CLOSED (COMP-R10/R11/R13 m12proof identical, R12/R14 second-hand; M32 enc-region TRAIL-disjoint, re-proof rides R15); C-NEW2 WATCH (new-schedule re-probe rides G6). o79-leg guard now MANDATORY every dec merge (M31 lesson: multi-block L0 self + oracle-cross legs; M31 T5 pin = regression gate; u6w re-merge first gated merge — REFRESH14: RAN at M33 T5 20/20 o79-ident, M31 pin PASSED as regression gate; guard PROVEN-useful, stays MANDATORY). Positive boundary probe still owed (audit #14). Pal ceiling FORBIDDEN (absent). |
| G16 port fuzz clean | GO (narrow-qualified: R11-P0-VERIFIED-fuzzdec-pools-47/47+8/8+0-new+lineage-M36-DUT, P1-415-carried, follow-ups-owed-T4/T5-FROZEN/q1-gate/pre-gates/sanitizer-M36/quiet-rig/LSan) | REFRESH20: FLIPPED GO (narrow, qualified) — R11 met the designed campaign bar EXACTLY (DUT=M36 sha-cross-pinned R7 + oracle pinned R2-R11 + harness identical + 47/47 + 2240/2240 + 8/8 regen + added-0 + removed==R10-added set-exact BOTH ways + 422 census + R10R1/R10R2/R10R3 equal + sanity 109760 exact + preview==campaign + split-prediction 26+21 confirmed + monotonicity 469/0/0/0). P1-415 carried as P1 (byte-stable, append/dup/valid drained). Qualified: T4/T5-FROZEN/q1-gate/pre-gates + sanitizer-M36 + quiet-rig/LSan still owed; tag11-FAIL branch untested caveat; R7R1-watch carried (G5/G6 axis). SEQUENCING: R11 ran WITHOUT freezes — triple-arm window MISSED (moot-or-redesign, q1-gate decides; post-hoc forbidden); SIB RETIRED by own zero-mismatch rule (recorded CLOSE). Breach recorded, not a result defect. Prior REFRESH19: P0 CLOSED in tree (M36 ALL green: build clean + unit 933/0 EXACT + selftest + T5 LOAD-BEARING port-redrive + smoke PASS; F7-regression repaired/re-closed; ZERO reverse lane+tree). NOT verified — R11 still the campaign proof (DUT=M36; 0-new + R10R1/R10R3 + 8/8 re-close + 422-triage + R9R1/R9R2 lineage; doubles P0-close + attribution-close per audit-R20). PRE-R11 GATE first (M36 T5 ran WITHOUT all of it — re-pointed pre-R11): T4 script-only (gates ONE untested branch) + M33 B1 lo-1/hi+1 re-run + q1-gate review (THREE baked arms + overfit + tag11-UNNAMED + c19a/c19b) + pre-gates post-merge (L0[6]-URGENT arbitrates THREE MERGED arms; Pass0; R16; "if editable" branch GONE) + fences frozen pre-results (SIB + middle-band + TRIPLE-ARM + T4-pinned). Gaps carry (62880B + hi-leg + n-small). Re-green: pre-R11 gate -> R11 -> P0-verified -> R7 decode-0. Prior REFRESH18: a6 -> a7 HONEST PARTIAL w/ REAL binary proof (F9b baseline 17/47 + 5/8; F9c post-fix 30/47 + 5/8 + mut-spot 27/43 monotonic + EXACTLY-1-hunk freeze + compile clean + GAP-1-compliant-by-construction); HONEST PARTIAL NOT LIVE — LIVE = 47/47 + 8/8; blockers EXACT (B1-17: L-field/layout re-derive for L=0 all-RAW br=7..35; R8-3: 51B context+N joint rule or downstream N-kill gate, N=0 shared w/ s14-n65 VALID so split MUST be L0-context); F7 regression PROVEN-binary (M36 T5 re-close load-bearing); pre-gates STILL UNRUN now CRITICAL+ (TWO hunks cut; exact-triple bakes 2-sample arm — overfit watch); Q5-reconcile + GAP-2 may STILL REWORK; 422 FULL spot owed (43/422); 62880B gap. Re-green: a7-round-2 authorize + pre-gates FIRST-if-editable + re-redrive + VERDICT + M36 + R11 + quiet-rig + LSan. Prior REFRESH17: pre-code -> CODE-CUT + GATE-LEVEL-PROOF (HUNK1+HUNK2 + compile clean + smoke + minted 26/26 + monotonic-widen-only); HONEST PARTIAL NOT LIVE (real 0/47 + 0/8 + 0/40 BLOCKED; residues 59/75-N!=2 + all-RAW-B1 + REV-8-reopen-risk + sketches); Pass0/R16/L0[6]-boundary STILL UNRUN (HUNK1 bakes pow2-arm the probe arbitrates); GAP-1/GAP-2 + tc==1 rework may precede a7. Re-green: a7 redrive + VERDICT + M36 + R11 + quiet-rig + LSan. Prior REFRESH16: P0 STILL OPEN, NO upgrade (u6x ZERO hunks pre-code FLUSH1-6; FLUSH6 repros mechanism-CONFIRM both over-fires BUT plan PARTIALLY SUPERSEDED by Q5 — 59/75 ctx-keyed vs HOLD-as-is, B1 tc==1-gate vs modes-first, keyed-conjunction vs s01-signature-only — reconcile BEFORE HUNK1; Pass0 parse-audit + R16-probe BOTH unrun, urgency RISING HUNK1-imminent). c19-VERDICT->M35 sub-item CLOSED (merged). LSan narrows: unit-scope DONE via sanitizer-R1 (Linux 33/34, F2 test-harness-only leak) — battery/fuzz-scope LSan still owed. Re-green criteria UNCHANGED (u6x narrow + R11 47/47 + 8/8 re-close + 0 new rows + lineage + quiet-rig). Prior REFRESH15: R10 FAIL-REGRESSION P0 SUPERSEDES R9 null-delta baseline (findings 423->884: +469 NEW = 422 MUT + 47 VALID, -8 REV closed; 0-new-rows gate FAILS; 0 crash/nondet + DIFF 0 hold; repros R10R1/R10R2/R10R3 live o=ok/p=refused; audit-R17: P0 CONFIRMED, REV-8 UPHELD triple-agree, split DOWNGRADED <=26 Q1 / >=21 B1 shape-consistent mechanism-unprobed, Q3-match LOOSE-but-compatible, M33-T5-vs-R10 CONSISTENT single-shape-pin-falsified-in-generalization). RE-GREEN: (i) u6x Q1-regime-narrow (Q3-QA L0 table s01-exact, tag-11 dropped/s01-scoped, idx-8B) + B1 re-gate (21-valid L/ds coverage) LANDED with o79-guard + tag-11 legs + q1-gate review; (ii) R11 same pools/seeds/pinned oracle: 47/47 re-accept + REV-8 re-close + 0 NEW rows + lineage; (iii) Q1-misfire probe (<50 decodes) pre-merge cheap gate. NO upgrade until u6x+R11 binary proof. Prior REFRESH14: M33 first dec merge in 7 rounds (Q1/B1 live) + R6 Adv-0 s313 closed + R9 423->423 baseline; OWED: Q1 family-gating NEW TOP (QA refutes merged Q1-as-is; s01-scope-or-drop + tag-11-shape legs + idx-8B + q1-gate pin review) + R10 post-M33 UNBLOCKED (doubles as Q1-hazard check) + c19 VERDICT->M35 + quiet-rig + LSan; NO upgrade until Q1-gated binary proof + R10. Prior REFRESH13: R9 107,520 mutants + 2,240 valid = 109,760 pairs ~221k execs: findings 423->423 IDENTICAL SET (R8-only 0, R9-only 0; ZA->ZA 415, REV->REV 8; 27,787/81,550 standstill; DIFF 0; 0 crash/timeout/nondet/valid; R9R1==R8R1 R9R2==R8R2). Exclusion chain now cap+wrap-lit+wrap-match+overlong-5B+u6v-refused-NULL, ALL move zero carried REV rows. u6v SPLIT-VERDICT (B1 REFUTED o79 dec-side / Q1 UNREFUTED code-level-only 8/8 / B2-B3 STAND; ZA accept-leg = replay oracle-GAP). u6w FLUSH4 Final (B1 first-block-only narrow; Task-3 8/8 black-box V1-o79-analog-FIXED PRE-misfire-reproduced + 12/12 gate-level; no-regress delta-only-V1; compile clean; true-o79 never run small-analog-only); merge-pending with M31-mandated o79 re-gate. P1-ANSWERS Q1/Q2 ANSWERED (A1 exactly-N 8/8; B1 10/10+8/8 HIT, bulk decode-through, S3.3.d-skip-as-bulk FALSIFIED) — 0 binary bytes. Owed: u6w merge + FUZZDEC-R10 (same pools + frozen pair + pinned oracle) + answers-applied + wrap-probe rerun + s313 + A2* + trailing-garbage + R-R15/R-116. Prior detail carried (R8-basis): R8 107,520 mutants + 2,240 valid (109,760 pairs, ~221k execs): findings 425->423 (2 ZA slack closes byte-exact both-ok, added 0 rows; both-ok 27,785->27,787 +2 flips, both-refused 81,550 exact standstill), TRUNC stays GONE, expansion stays GONE, valid-DIFF 0, 0 crash/timeout/nondet, repros byte-identical (R8R1==R7R1, R8R2==R7R2 — seed-stability proof). FALSIFICATION COMPLETE for carried REV-8: exclusion chain now cap (M20) + wrap lit/decode_len (M21) + wrap match (M23) + overlong-5B (M24), ALL silent (R8-port == R7-port behavior on all 8, plen==raw); overlong arm SILENT 0 flips either way (live per M24 T6 P1 forged REFUSE; carried-REV hypothesis FALSIFIED, #60 CONTRA[open]). Slack arm BEHAVIORALLY CONFIRMED narrowly (refuse->accept MUST be slack by arm-direction elimination; oracle ok 64B/63B constant, R7 refused, R8 ok byte-exact; 2/417 ~0.5% — bulk needs different theory, #59 PROVEN + #19b LANE-ONLY hold). ZA-415 remainder non-slack (e00 288 / e01 49 / e05 44 / e09 34; 10/10 smallest ZA-CONFIRMED). u6t FINAL: no v2 4th mechanism (SQ-u6t-1 e00 gate) + slack complete, ZA-bulk suspect S3.3.d-unused-skip (SQ-u6t-2); zero code, compile OK. u6u FINAL: R5 Class A closed by landed u6r arm (discriminator proven); zero code. u6v EXISTS FLUSH1 reads-only (P1-ANSWERS Q1+Q2 + R8 + dec.c intake, zero code, no VERDICT) — lane-less third round ENDS, reads-active fourth round, code owed (no dec merge M26/M27/M28/M29/M30). APIFUZZ-R4 (M25 DUT, API-axis): 1526 lib + 400 CLI zero-delta, 0 crash/hang/OOM/chatter — supports fail-closed posture, NOT a FUZZDEC-pool leg (different population; G16 ungraded by R4). R5 s313 adv-4 is NOT a fuzzdec-pool row (forge-only shape, no battery cell hits it; full-tier decode unaffected) — re-probe on post-M23 decides (standalone or R6). Forged-vector agree-refuse proof belongs to comp-verify (M23 T6 7/7 pre-covers on M23 binary; COMP-R7/R8/R9/R10/R11/R12/R13 did NOT rerun wrap probes — decode round; #53/#58 tension STANDS through R13, R4 holds #53 open). Owed: u6v code + spec answers (SQ-u6t-1/2) + FUZZDEC-R9 (same pools + frozen pair + pinned oracle, post-next-dec-merge) + wrap-probe rerun + oracle cross-legs + s313 re-probe + A2* quiet-rig rerun + decP trailing-garbage disposition + R-R15 §G-2 cell + R-116 battery. |
| G17 bench scope (O5) + PM-D1..D13 numbers | NO-GO | REFRESH19: R5 FRESH BASIS carries at audit-grade + spec-record (MUST COMPLETE + enc QUANTIFIED; full direct fold still owed — file never in verdict allow); next perf round owed post-M36 (u30-vs-u32 split A/B, oracle (a)(b) ctx, HUF-dec, PM-D1/D10 CLI-floor; no HUF-enc rate owed yet — no HUF-emit bytes exist; Q6+Q7 add (family,k,g)+margin gate). Still gates: (a)(b), HUF-dec, over-long-accept, PM STATIC, O5 open. Prior REFRESH18: R5 FRESH BASIS ("R5 ABSENT" STALE): MUST coverage COMPLETE per audit-R22 T3 (determ 96/96 + RT 384 + A1 0/40 + A2 levelblind + enc-2x + dec-no-growth + ceiling-no-cliff; (a)(b) UNVERIFIED wall w/ R6 ctx; HUF-dec GAP CARRIED; over-long-accept GAP NEW; A5 INFO) + enc-growth QUANTIFIED (drift-immune worst 1.70x + typical ~1.2x + zeros/e00 FLAT; pinned-worst 0.76x FASTER; edge/mix <2x bound; u30/u32 joint note; R4 CLOSED-stale) + specappend-R10 folds R5 DIRECT + DUT md5 = R19 binary. Cited at audit-grade + spec-record (full direct fold owed). Still gates: (a)(b), HUF-dec, over-long-accept, PM STATIC, O5 open. Prior REFRESH17: PERFMUST-R5 ABSENT confirmed (ENOENT); R4 2-rounds-stale. Prior REFRESH16: PERFMUST-R4 FILED (first perf since R3; M33 DUT — u30 HELD OUT, 1-stale enc): determ PASS 96/96 + self-roundtrip PASS + A1 0/40 + A2 skew 1.16-1.32 + enc-2x PASS (worst systematic 1.65x runs-reject, zeros/e00 FLAT, NO >=2x, 184/184 bytes ident) + dec-no-growth PASS (~1.0x) + ceiling-no-cliff PASS (T62913 fast-refuse, 4000blk flat) + W1 min2 247MB/s pin. Gaps: (a)(b) UNVERIFIED (wall); HUF-dec GAP; u30/u32 growth unmeasured; PM-D1/D10 CLI-floor; PM-D1..D13 still STATIC (no gate numbers); O5 still open; A5 INFO. R5 owed post-u30/u32. Prior REFRESH15: R3 REDDER/staler vs M34 (R4 owed post-M34; may-grow +u30; PM STATIC; G18 asserts owed). Prior REFRESH14: R3 now STALER by M34 (R4 owed post-M34; may-grow +u29/u30 incl TRAIL/TC1 shape analysis; PM-D1..D13 still STATIC, O5 open, D-B10 held). Prior: PERFMUST-R3 now STALER by M32 (was FRESH M21-DUT; PERFMUST-R4 owed post-M32): (a) 90/288 (by-fam identical at R3; port bytes 0/288 changed — u12/u15/u17/u18 fire on no matrix input per PARITY-BRIDGE; u19/u20/u22/u21/u23/u24/u26/u28/u27 effect unmeasured, R4 decides), (b)/(c)/determ/xAP PASS, A1 identical census (x3), A2 PASS 0 skewed (noise; quiet-rig rerun still recommended). APIFUZZ-R4 GREEN filed but covers API/CLI contract only (1526+400 zero-delta, B12 shape-equal caps 1M) — NOT perf: PM-D1..D13 still STATIC (no gate numbers), O5 still open, D-B10 held; COMP-R11/R13 green is census-axis, likewise NOT perf. §3 gaps PERSIST: port zeros-run enc ~2x slower SYSTEMATICALLY (join med 0.49 over 42 identical-27B cells, Apple med 0.98 = not rig noise; worst op-cell 0.11; suspect want_comp shape-analysis overhead — may grow with u19-u29 shape analysis incl u29 TRAIL, lane-owned watch; u19 single-pass-after-fast-path gate per PARITY-BRIDGE targets this class, unmeasured until R4) + runs-1K enc s38 sub-0.5 class (0.21-0.28x, same signature; A5 WARN 49->62/576 all enc-side); zeros-run dec 3-35x+ slower (flat, worst tail IMPROVED 0.008->0.021); raw dec 15-30% framing overhead; raw-enc ratios VACUOUS pre-parity ((a) unchanged). Extra probe 37 cells: u18 14/15 parity, u15 1B deltas + u12 pins reproduced, M12 window cells superseded by u20/u22 schedule (sliver splits now byte-identical per COMP-R8/R10). O5 still open, PM-D1..D13 still STATIC (no gate numbers), D-B10 held. |
| G18 inversion harness (E09<=E05 MUST-NOT-assert + trat bands) | NO-GO | REFRESH16: holds (no harness asserts yet; A1 PASS x4 — R1+R2+R3+R4 adds 0/40 — supports MUST-NOT). Prior REFRESH15: holds (no harness asserts yet; A1 PASS x3 supports MUST-NOT). Prior: No harness asserts yet. A1 PASS x3 (R1+R2+R3 identical 1/55/16 +1B census) supports the MUST-NOT. ENCPERF2 bands committed (CR-1045..1049). |
| G19 re-audit after COMP lands | NO-GO (GO-M35-M36-STALE) | REFRESH20: UP-HOLD (no new sanitizer; M36 re-run now MORE urgent — R11 DUT itself unsanitized; breach + STALE-1 + ENV-1 carry; never cite GO for M36). Prior REFRESH19: sanitizer-R2 GO on M35 — M35-staleness RELIEVED (ASan/UBSan 933/0 both platforms + strict 34/34 + 2698-op corpus 0-crash/0-hits/0-mismatch + c19 accept-path GENUINELY EXERCISED 540/540 byte-identical + u32 TC2 195 COMP + lenc-counts-BYTES proved + Linux green + pedantic clean; F1/F2 carried lane-owned; F2 frame re-capture blocked by ENV-1 staging-delete — carried by signature + R1 frames). BUT pre-T3 gate sequencing BREACHED (T3-T6 ran green without the run — breach recorded, not merge defect) + STALE-1: DUT=M35 one-tree-behind M36 (u6x 128 lines F7-a5/F9c/HUNK-A/B ALL unsanitized). Re-run on M36 ASAP pre-R11 (F1 re-triage, F2 rides). Never cite GO for M36. Prior REFRESH17: GO-M34-STALE stands per audit-R20 (transfer REFUSED; re-run PRE-M36 owed — c19 accept-path escape-31 full-u32 + u32 566 lines ZERO sanitizer executions; F1 re-triage at re-run); R19 adds usage evidence, not a sanitizer run. Prior REFRESH16: SANITIZER-R1 GO (first sanitizer round, M34 DUT): macOS ASan/UBSan unit 933/0 zero hits + strict 34/34 + 2082-cell corpus (R10-class + R6-E1 + valids + edges + mutants + truncations) 0 crash/0 hits/0 mismatch + Linux gcc build+unit green (spec pins hold) + Linux ASan/UBSan/LSan 33/34 (F2 test-harness-only 20 leaks, zero port frames) + pedantic clean + libSystem-only/no-Darwin-syms. Load += u32+c19-merged (DUT now 1-merge stale); F1 (gcc-only maybe-uninit, enc-lane) + F2 (test-lane) follow-up owed; full re-audit CLEAN still owed (AUDIT FINAL NOT CLEAN); R6/Q3/Q4/census/R10/Q5 0-crash. Prior REFRESH15: load += u30-merged (R10 P0 = re-audit scope proof; R6/Q3/Q4/census/R10 0-crash; LSan owed; AUDIT FINAL still NOT CLEAN). Prior: Full re-audit owed (now incl u12/u6l/u6k/u15/u16/u17/u18/u6p/u19/u20/u6r/u22/u6q/u21/u23/u24/u26/u28/u27/u29/u30/u6w-MERGED + u6m no-op note + u6t/u6u no-code notes + u6v-refusal record (B1 o79-misfire) + c19-at-merge + M20 CLI-cap + M23/M24 comment lines + M28/M31/M33-T2-c19 refusal records + m29-e2b-term + m31-b1-len + m31-q1/b3 suites; u29 MERGED M32 4649 + u30/u6w MERGING/MERGED M33/M34, join audit now). Interim: R4-R9 zero crash/timeout/nondet over ~1.36M execs + BAT-R4/R5/R6 clean + R6/Q3/census 0-crash + COMP-R10/R11/R13/R14-second-hand 0 crash/nondet (R12 second-hand) + APIFUZZ-R4 0 crash/hang/OOM + M13 ASan macOS-only; Linux LSan for u6h malloc paths still owed. AUDIT FINAL: NOT CLEAN (predates M9-M30 landings). |
| G20 license (O1) + LICENSE + NOTICE + headers | NO-GO | REFRESH16: holds (B1 LICENSE owner-decision still owed — publish-R1 correctly refuses to choose; memo only; D10 OPEN; blocks every publish claim). Prior REFRESH15: holds (memo only, no decision; D10 OPEN). Prior: LICENSE-CHOICE memo only, no decision; D10 OPEN. |
| G21 publish docs final review | NO-GO | REFRESH20: STALER-8 — new tmp/ evidence (R11 + R7-partial + audit-R26/R27 + refresh27 + pack1-Task4/5 + mailbox-#38..41 + publish-R2) all tmp/; §2/§3/§4 now 8-refreshes-stale refresh12-basis, rewrite owed. Prior REFRESH19: STALER — new tmp/ evidence (M36-close + audit-R25 + Q7 + sanitizer-R2 + refresh26 + pack1-Task3 + mailbox-#37) all tmp/; §2/§3/§4 now 7-rounds-stale refresh12-basis, rewrite owed. Prior REFRESH18: STALER — new tmp/ evidence (refresh23 + audit-R22/R23 + specappend-R10 + ios-R3 + u6x-FLUSH9a-c + mailbox-#30/#31) all tmp/; §2/§3/§4 now 6-rounds-stale refresh12-basis, rewrite owed. Prior REFRESH17: STALER — new tmp/ evidence (Q6 + R19 + audit-R20/R21 + refresh21 + specappend-R9 + u6x-FLUSH7/8 + mailbox-#26) all tmp/; 5-rounds-stale. Prior REFRESH16: STALER — new tmp/ evidence (M35-close + Q5 + R18 + audit-R18 + publish-R1 + perf-R4 + sanitizer-R1 + refresh18 + SPECAPPEND-R7 + u6x-FLUSH6 + mailbox-#21/#22) all tmp/; §2/§3/§4 now 4-rounds-stale refresh12-basis, rewrite owed; publish-R1 drafts (README/BUILD/API + B1-B10) are first publish-axis artifacts but promote-BLOCKED on B1-license + B5-GO-verdict; DERIVATION unpromoted. Prior REFRESH15: new evidence M34 + R10 + Q4 + audit-R16/R17 + iOS-R2 + u6x/u32/c19b + mailbox-#18 all tmp/; §2/§3/§4 now 3-rounds-stale refresh12-basis, rewrite owed. Prior REFRESH14: new evidence filed (M33-close + M34-checkpoint + R6 + Q3 + HUF-census + triage-R15 + u31-negative + c19b-FLUSH4-5 + SPECAPPEND-R5 16+App-H + mailbox-16/17 — all tmp/; §2/§3/§4 now 2-rounds-stale refresh12-basis, rewrite owed) + prior evidence (M31-refusal + M32 notes, FUZZDEC-R9, triage refresh14, mailbox-15, u6w-FINAL + u30-wiring notes, P1-ANSWERS Q1/Q2-answered posture, COMP-R14-second-hand + R12CD-compverify + o79-guard + trailing-pin-gap + U29-R1ABS/CLASS-closed notes — all tmp/; M28/M29/M30/R13/triage13/R4/u6v carried); README stale ("Zero codec code"); API/TESTING/PERF shells; DERIVATION unpromoted (round10 refresh done, still in tmp/, now stale vs M31/M32+R14+R9+u6w); DOCS re-pin batch grows (M30 notes, u27-R12CD-merged + U27-REM9 posture, F5-fixed + m29-e2b-term-20/0 notes, F5/bandext-identities + badkept-stale-label notes, CLAIMS-R4 grades incl #62/#64/#65/#66/#67/#68/#69, u6v-exists + reads-active notes, G2-pin-churn notes (F5 FIXED + M30 m26 3-pin), M28-refusal + M29 notes, COMP-R13 evidence, u28-term + E2b-closure notes, 35B-ban note, TOKREPEAT-compverify + E2c-proven + E2c-re-proof-closed + g2b-carried notes, M27/R11/R5 evidence carried, APIFUZZ-R4 GREEN notes, FUZZDEC-R8 SPLIT-verdict notes, R5-battery census + E2b/E2c/s313 notes, SHAPE-R12 + TOKREPEAT-closed + E2c-live notes + SHAPE-R12B/LIT3/g2b-reverse posture + ceiling-34/36 + DOUBLE-CLOSED-E2a posture, #53/#58-tension-STANDS-through-R13 notes, u6q-SPLIT + 4th-mech-hunt + u6t/u6u-queries notes, R12C/D->u27 notes, CLAIMS-R3-held grades superseded by R4, M12-tension vs 3-block frames note, 7-vs-8-reconciled note, V-intr2/V-adj TIER-2 correction note, PROVEN-vs-MERGED labels incl u19/u20/u21/u22/u23/u24/u26/u27/u28/SPLIT-ceiling/merge-closed/refused, u6b comments, F4 note, M1-M32 notes, PARITY-BRIDGE filing, D-G1..D-G4 drafts); MAILBOX folded through #15; E-B11 editorial (AM2-3 draft) unratified. Portrepo root cleanup still owed. |
| WALL integrity | GO | REFRESH20: docs-only, read_file allowed lanes only (R11 + RUN-R7-partial + refresh27 + audit-R27-FINAL + pack1-Task4/5 + mailbox-#40/#41 direct; R19-basis carried). Staleness graded direct: #40/#41 "R11-UNRUN / R7-READY" SUPERSEDED HERE (R11 RAN P0-CLOSED + R7 RUNNING slices 0-6, both read direct); audit-R27-DRAFT-1 SUPERSEDED by FINAL (read direct); R27 "Task5-absent" SUPERSEDED HERE (Task5 flushed + read direct); G21 count-note carries (mailbox-rounds vs verdict-refreshes, STALER agreed). R7/R11 same-binary cross-pin (sha 8fcc95b8 identical) noted from direct reads. No new wallaudit; prior PASS stands. Prior REFRESH19: docs-only, read_file allowed lanes only (M36-close + audit-R25-FULL + Q7 + sanitizer-R2 + refresh26 + pack1-Task3 + mailbox-#37 direct; R18-basis carried). Staleness graded direct: R26 "sanitizer-R2-absent" NOTE SUPERSEDED HERE (R2 filed + read direct; pre-T3 BREACH half STANDS); #36 "M36-hold / Task2-stands / audit-R25-ENOENT / Q7-ungraded" ALL SUPERSEDED HERE; R18 DUT=F9c premise STALE (LIVE+MERGED — re-graded HERE, never cite 30/47+5/8-owed); SPECAPPEND-R11 intake-lag carries (no falsification); R25-fold VERIFIED FAITHFUL per audit-R25 T3; Q7 folded DIRECT + UPHELD. No new wallaudit; prior PASS stands. Prior REFRESH18: docs-only, read_file allowed lanes only (refresh23 + audit-R22/R23 + SPECAPPEND-R10 + IOS-R3 + u6x-FLUSH9a-c + pack1-Task1 + mailbox-#30/#31 direct; R17-basis carried). Staleness graded direct: refresh23 "IOS-R3-absent" NOTE SUPERSEDED HERE (R3 filed + read direct); refresh23 u6x-owed list SUPERSEDED by F9b/F9c (fix cut, redrive run, partial filed; LIVE blockers now exactly B1-17 + R8-3); R23 R5-fold tagged INTAKE-grade per audit-R23 (direct owed); R10 triage-basis 2-rounds-stale (intake-lag, no falsification); #27 partial-stale-x3 corrections VERIFIED; R17 "AUDIT-R21 PARTIAL / R5 ABSENT" lines STALE (folded); Q7 ENOENT confirmed (NOTE not close); R22 via #30 restatement (flagged). No new wallaudit; prior PASS stands. Prior REFRESH17: docs-only (Q6 + R19 + u33 + refresh21 + audit-R20 + audit-R21-partial + SPECAPPEND-R9 + u6x-FLUSH7/8 + mailbox-#26 direct; R16-basis carried). Prior REFRESH16: docs-only refresh, zero forbidden reads (read_file allowed lanes only: DECISIONS-M35-tail + Q5 + R18 + audit-R18 + publish-R1 + perf-R4 + sanitizer-R1 + refresh18 + GAPLOG-u6x-FLUSH6 + mailbox-#21/#22 tail direct; R10/Q4/IOS-R2/R6/Q3/census/AMENDLOG/App-H carried from refresh15/refresh14 direct reads, not re-read; audit-R16 via prior restatement; SPECAPPEND-R6/R7 via mailbox restatement, flagged). Staleness graded direct: refresh18 "NO M35 / merger not started" SUPERSEDED by M35-close (T3-T6 read direct) + "u32->M36" SUPERSEDED (u32 merged M35) + "Q5-absent" SUPERSEDED (Q5 FILED direct); mailbox-#22 M35-checkpoint SUPERSEDED by M35-close; REFRESH19-NOTES ENOENT absent. No new wallaudit run; prior PASS stands. Prior REFRESH15: docs-only refresh, zero forbidden reads (read_file allowed lanes only: R10 + FLUSH4 + audit-R17 + DECISIONS-M34-tail + Q4 + IOS-R2 + refresh16 + GAPLOG-u6x + mailbox-#17/#18 tail direct; R10/R11/R12/R14/R5/CLAIMS-R3/R4/P1/Q3/census/AMENDLOG/App-H carried from refresh14 direct reads, not re-read; audit-R16 via refresh16/mailbox-18 restatement, flagged). Prior REFRESH14: docs-only refresh, zero forbidden reads (read_file on allowed lanes only: M33/M34 DECISIONS + R6 + Q3 + census + R15 + u31 + c19b + AMENDLOG-tail + App-H-head + mailbox-tail direct; R10/R11/R12/R14/R5/CLAIMS-R3/R4/P1 carried from verdict13/12/10/9, not re-read; R8 second-hand; H2-H9 via mailbox-17; AUDIT-R16 ENOENT flagged-not-folded; Q3/R17/R6/R15 now FILED-and-read). Prior: Docs-only refresh, zero forbidden reads (read_file on allowed lanes only; COMP-R14 folded second-hand via triage14 with no-numbers-beyond-restatement discipline; AUDIT-R15 folded per tasking brief-given, flagged; R10/R11/R12/R5/CLAIMS-R3 carried from verdict12/verdict10/verdict9 direct reads, not re-read; Q3/R17/R6 in flight per tasking, no files). Staleness graded direct: triage14 current except u29-wiring row SUPERSEDED by M32 merge (wiring->merged) + "COMP-R10 fold owed" NOT owed at verdict (R10 graded direct R9); triage14 35B-ban HELD; rest current (M31 + R14 + u6v-SPLIT + 16-open counted direct); mailbox-15 adopted (M31/R14/P1-ANSWERS/R5/u6w-FLUSH1 folded, M32-checkpoint now CLOSED by M32 T3-T6, G2 869/0-pending now GREEN 888/0). No new wallaudit run this round; prior PASS (0 fatal/breach, 5 benign) stands. |
| iOS target | GO (direct-M35-no-drift + floors; new-shape-coverage-blind; DUT-M36-stale) | REFRESH20: evidence-HOLD + DUT-staleness FLAG (no new iOS; R3 DIRECT M35 stands with qualifier-carry; absolute pins + M36 re-green owed; no physical device). Prior REFRESH19: evidence-HOLD + DUT-staleness FLAG — R3 DIRECT M35 stands (qualifier-carry mandatory: no-drift + floors ONLY, new-shape coverage blind); DUT now M36 one-tree-behind (re-green owed final tree); absolute pins (u32-golden + over-long-5B) owed next round; no physical device. Prior REFRESH18: evidence-UP — R3 DIRECT M35 (FIRST direct-measured iOS on M35: 558/558 sim + 558/558 host ZERO drift byte-identical diff-clean + all R2 pins + mutant 51/51 + CLI-cap 4/4 + floors UNCHANGED 7.0/7.0/14.0-ld + nm set-identical 11th round + libSystem-only + zero warnings 12th round; DUT frozen, no racer); intake-only PARTIALLY relieved (smoke/no-drift axis now direct); qualifier-carry MANDATORY per audit-R23 ("GO (no-drift + floors; new-shape coverage blind)" — u32/c19 fire NOWHERE, absolute pins u32-golden + over-long-5B owed next round); no physical device; re-green owed final tree. Prior REFRESH17: holds GO with intake-only caveat CARRIED (never cite direct-measured); DUT now M35; no R3 artifact. Prior REFRESH16: holds GO (static + sim smoke) with audit-R18 T3a caveat CARRIED: IOS-R2 GO folded second-hand via mailbox (intake-only until direct fold — R2 file never in verdict read-allow; never cite as direct-measured). DUT now M35 (R2 ran M34) — re-green owed final tree. Floors/code-only-growth posture carried. Prior REFRESH15: iOS-R2 GO on M34-close DUT (558/558 sim + 558/558 host ZERO drift, all R11 pins exact; zero warnings all slices; floors unchanged 7.0/7.0/14.0-ld; nm-u set-identical 10th round; growth code-only; gaps: no physical device, no absolute u29/u30/u6w sim pins, B1 agree-cells-only). Re-green owed final tree. Prior: Unchanged: floor 7.0 device/x86_64-sim, 14.0 arm64-sim; 3 slices zero warnings; verify exit 0 (libc-only, libSystem-only); sim-arm64 smoke 4/4. ios/ untouched by M14-M34. Re-green owed on final tree. |

## 2. Blockers (open fix + owner lane + impact)

CLOSED this refresh12 (M30 + CLAIMS-R4 + triage13 + mailbox-14):
M30 merge (enc-u27 SHAPE-R12CD wide-gap rep-chain wholesale 4219
lines cmp-identical u28-intact zero logic edits, pre-diff EXACTLY 9
u27 hunk headers; T5 163/163 ALL-PASS: 6 flip cells pre-RAW n+6 ->
post COMP lane-EXACT + SELF/oracle-dec-port/port-dec-oracle 18/18 +
byte-ident 18/18 incl veto cell + e00 RAW + freeze byte-identical +
determinism; T6 SHAPE-R12CD LIVE oracle-identical roundtrip, U23-R12C
+ U23-R12D closed, exact-end rep-chain closed except trailing-shorts
+ lit-HUF; gates build zero-warning + selftest OK + smoke PASS; unit
827/3 m26-pins BY DESIGN; dec untouched, u6v FLUSH1 reads-only);
u27 SHAPE-R12CD CLOSED-PROVEN merge-grade (was VERDICT lane-side;
compverify-grade pending COMP-R14, #69 LANE-ONLY); F5/n39-shape pins
CLOSED-FIXED test-lane-side (m27-e2c-veto 21/0 GREEN repinned 32B +
NEW m29-e2b-term 20/0 — independent u28 corroboration, M28-T4 blind
gate CLOSED); u6v EXISTS reads-only (was ABSENT ENOENT; FLUSH1:
P1-ANSWERS Q1+Q2 + R8 + dec.c intake, zero code, no VERDICT —
lane-less third round ENDS, reads-active fourth round, code owed);
CLAIMS-R4 leg (ran: PROVEN 44 / LANE-ONLY 18 / CONTRA 12 [8 res, 4
open: #39 #17b #53 #60] / no-claim 8; #62 TOKREPEAT -> PROVEN, #64
CONTRA[resolved] u25-35B + #65 PROVEN 9B-gating split, #66/#67 new
PROVEN u28, #68/#69 new LANE-ONLY U25-HUF/u27; audit: triage12 4
closes + 3 landings CORRECT + #53/#58 STANDS + 35B-ban correct, 5
STALE post-refresh12 all folded HERE except R10-fold-not-owed-at-
verdict); F5/bandext moves RECLASSIFIED identities (recorded: never
cite as E2b->E1 growth; "badkept=40" stale E2c-model label);
mailbox-14 folded (M30/R4/triage13, 8/21 + wall/iOS, G2 827/3).
Carried refresh11 detail (M28-refusal + M29 + COMP-R13 + E2c-re-proof
+ 40-identities + triage12):
M28 refusal (u25 35B merged 3834 -> T5 111/9 REFUTED SELF+ORACLE-
refuse + oracle-32B T5b pin full-hex -> exact reverse + veto restore
3407/127544 M27-green, unit 810/0; U25-OVH + U25-LENORD REFUTED
S5.9.a; 35B text BANNED; #64 CONTRA[resolved] R4); COMP-VERIFY-R12
leg second-hand via triage13 (M28-REFUSAL CONFIRMED: POST cmp-
identical to R11 binary, 24/24 row-identical, revert 0-flip + OPIN
11/11 + sweep 5/5, unit 810/0 = M28 T6 EXACT); m22 4-pin CLOSED-
FIXED at M28 (38/4->42/0 RAW + m27-e2c-veto 21/0 + m27-tokrepeat
25/0, unit 810/0 GREEN interim); M29 merge (enc-u28 E2b-TERM 32B
rework selective 3826 lines u27-excluded zero logic edits; T5
145/145 32B-hex-ident + sweeps + E2c-coherence; gates build zero-
warning + selftest OK + smoke PASS; unit 807/3 F5-pins BY DESIGN,
now FIXED); E2b SHAPE-R-TERM CLOSED compverify-grade (M29 T5 +
COMP-R13 21-cell exactly-3-flips + 32B pin 11/11 x3 + sweep 5/5 +
RSW2 13/14, E2b-459 resolved; #66/#67 PROVEN R4); COMP-VERIFY-R13
leg (ran: M29 E2b-CLOSURE CONFIRMED on frozen bytes, 20/24 row-
identical, 43 drift rows ALL improvements, zero regressions, unit
807/3 = merge T4 EXACT, 0 crash/nondet; re-read no-change R12);
E2c re-proof CLOSED (veto-removal SAFE: sweep 2132 untouched
VETOEXACT 173/173 + E2c coherence x3); F5/bandext moves ->
IDENTITIES (40 flip->kept-COMP oracle-identical, flips 82->42,
kept 64/64 + kept-legs 64/64; 3 ODDFLIP HUF-boundary fail-safe).
Carried refresh10 detail (COMP-R11 + R5 re-read + MAILBOX-11):
COMP-VERIFY-R11 leg (ran: M27 CONFIRMED on frozen bytes, unit 760/4
= merge T4 EXACT, 0 crash/nondet); TOKREPEAT compverify-PROVEN (R11
§2 21/21 ident pins+modes+legs END-exact + E-long generalization +
24 R10 HEX lines deleted, zero non-ident COMP/COMP remain; #62 ->
PROVEN R4); E2c veto mechanism-PROVEN (R11 §3 witnesses 21/21 +
sweep 173/173 VETOEXACT + bandext 82 + knife-edge 0 violations on
2248, F6-kept = last-run gating proof); 46 E2b->E1 moves mapped at
R11 (F5 x3 + 43 bandext, S5.9.a both-valid count-neutral —
SUPERSEDED at R13: F5/bandext now identities except g2b);
DIVERGENCE-R5 re-read direct (folded, re-census owed).
Carried refresh9 detail (M26 + COMP-R10 + M27 + APIFUZZ-R4 +
MAILBOX-10): M26 merge (enc-u23 SHAPE-R12B surgical 8 edits,
u24-nonfinal excluded residual exactly 6 edits, zero logic edits;
T5 21/21 sizes EXACT + lit3 verified + ident 18/21 g2b-reverse;
gates build zero-warning + selftest OK + smoke PASS; unit 721/3
veto-pins BY DESIGN); u23 SHAPE-R12B PROVEN compverify-grade
(COMP-R10 independent 21/21 pins+legs + LIT3 15/15 + LEAD11 6/6
pins-refuted + vetoes/extras/freeze, 16/16 zero drift); LIT3 risk
CLOSED (non-first lit3+extra0 oracle-verified); COMP-VERIFY-R10 leg
(ran: M26 CONFIRMED on frozen bytes); M27 merge (enc-u24 TOKREPEAT
+ enc-u26 E2c, racer caught+reverted+reapplied verbatim, final cmp-
identical 3407 lines, zero logic edits; T5a 21/21 IDENT flips 12/12
EXACT; T5b 18/18 pins 15/18 ident F6-kept + F5-move; gates build
zero-warning + selftest OK + smoke PASS; unit 760/4 E2c-pins BY
DESIGN); TOKREPEAT CLOSED-at-merge (R9 12/12 deltas -> 21/21 ident,
both-valid class eliminated merge-7); E2c veto LIVE-at-merge
(witnesses at oracle sizes + ident where oracle-RAW); M26 veto-pin
re-green (test lane mid-M27: m25-shaper12 15/0 + veto 18/0,
corroborates u23/u24 independently); APIFUZZ-R4 leg (ran: 1526 lib
+ 400 CLI zero-delta, M17 reach preserved, B12 80/80, END-cut
standing flag, 0 crash/hang/OOM/chatter); R9 V-intr2/V-adj
CORRECTION adopted (TIER-2 gate n26 vs n28, different cell from
vetoadj flip); R10 closures hold (16/16 files row-identical,
valid-shape frozen, C11 holds).
Carried closed: M25 merge, u21 SHAPE-R12 PROVEN, U21-LIT2
CONFIRMED, COMP-VERIFY-R9 + FUZZDEC-R8 + fullbattery-R5 legs, E2a
DOUBLE-CLOSED, CLAIMS-R3 integrated (40 PROVEN, #57 split, #58-#63
— SUPERSEDED by R4 44-PROVEN), u6t FINAL negative + 2 spec-queries,
M22/M23/M24 merges, u19 SHAPE-R PROVEN, u20 E2a-schedule PROVEN,
u22 E2a-remainder PROVEN, u6r match-FAIL MERGED + #53 fuzz leg
closed, COMP-VERIFY-R7/R8 legs, APPENDIX-G docket, u18 SHAPE-P-SUF
PROVEN, u6p lit-FAIL leg PROVEN, M12 roundtrip + schedule-ident,
TRUNC-1024 P0, REV-1968-new P0, M20 CLI-cap, C11 binding
(R-C11-CLOSE), SHAPE-P periodic proven (51/51 + N35), SHAPE-P-LONG
merged, EXP-CAP P0 merged+proven, REV-C21 non-e00 8, ZA-fetch
valid-131, DEC-MTF (R3 PROVEN), E-B4 (G9), D-B7-IMPL (G15), DIFF61
5/5, D-B1/B2/B3/B4/B5, U7-LIT0, runs, E-B3/E-B7, M1-REVERT.

1. Decoder P1 (TOP: u6v code + 4th-mech answers + s313 re-probe +
   #53/#58 row-level; G6/G16). Owner: dec lane + fuzzdec lane +
   spec-query + merge.
   Impact: (a) 4th-mech hunt reads-active fourth round: u6v EXISTS
   FLUSH1 (P1-ANSWERS Q1+Q2 + R8 + dec.c 1-100 read, zero code, no
   VERDICT) — lane-less third round ENDS, code owed; u6t FINAL
   negative — NO v2 mechanism for carried e00 REV-8 (ALL MUST-
   reject gates enforced, extra arms fuzz-neutral battery-held;
   G-u6h-DUP is Huffman-only DIFF-shaped, C21 never fires tc1) →
   SQ-u6t-1 filed (CR battery on R8R1 family: v2-unlisted
   exactness/minimality rule for L0 tc1/dc0, or misimplemented
   gate?); slack theory CLOSED for its class, ZA-bulk suspect
   S3.3.d index-check-when-unused (port validates [bo,fo) where
   Apple may skip) BUT v2 mandates the check → SQ-u6t-2 filed
   (skip-vs-validate cell + R-018/R-010/R-119 sweep); zero code,
   compile OK, never-guess rule held. u6u FINAL zero-code (R5
   Class A closed by landed u6r arm, discriminator proven).
   Exclusion chain stands: cap + wrap-lit/decode_len + wrap-match
   + overlong-5B ALL silent on carried REV (R8-port == R7-port,
   plen==raw); ZA 415 non-slack (slack 2/417 ~0.5% PROVEN #59;
   overlong falsified #60 CONTRA[open]). u6v code + spec answers
   + FUZZDEC-R9 (post-next-dec-merge; no dec merge M26-M30)
   decide. (b) Adv-s313-4 re-probe (cheapest dec close): R5 adv
   0->4 mc+2-wrap over-accept on M22 DUT; M23 u6r match-FAIL
   landed AFTER DUT, likely closes — re-probe on post-M23 binary
   decides (standalone or in R6); pending, neither open-on-HEAD
   nor closed. Forge-only shape, no battery cell hits it,
   full-tier decode unaffected. R10 + R11 + R12 + R13 + R4 add no
   s313 legs (R11/R12/R13 = census rounds, no battery rerun).
   (c) #53/#58 row-level close: fuzz leg CLOSED (R7 0 flips),
   merge-proof 7/7 stands, but COMP-R7/R8/R9/R10/R11/R12/R13 all
   did NOT rerun wrap probes — decode/compverify round must
   rerun with updated offsets (79B 3-block frames) + oracle
   cross-legs (tension STANDS, now #53/#58; #58 u6r LANE-ONLY
   until legs run; R4 holds #53 open; credit ONLY M23 T6 7/7, no
   PROVEN upgrade; decode round still owes the close). HOLDs
   carried: DUP-dummy flip, Huffman overread-consume, R-018.
2. Encoder docket (M30-measured + R13-proven; R12B PROVEN;
   TOKREPEAT compverify-PROVEN #62; E2c mechanism-PROVEN +
   re-proof-CLOSED; E2b-TERM CLOSED #66/#67; F5/bandext moves ->
   identities; R12CD MERGED merge-grade #69; G8). Owner: enc lane
   + coordinator (R-100/R-002) + battery lane (0 merge-pending).
   Impact: Fullbattery-R5 (M22 DUT, staler for u21/u22/u23/u24/
   u26/u28/u27 — verdict10 re-read carried):
   E1 18,189 port-RAW-vs-Apple-COMP (pure match-finding gap, zero
   DEC rows; R4 floor s03-n24 now PASSES via SHAPE-R, new floor
   s14-n24-runs-v1; e00 floor UNCHANGED s01-n43-zeros; g2b-shape
   rows flip both-RAW-agree -> ENC_DIFF post-M26, S5.9.a
   both-valid) + E2b 459 CLOSED at R13 (was take-point pack; port
   now emits oracle-identical 32B-class COMP — M29 T5 145/145 +
   R13 21-cell exactly-3-flips + pin 11/11 x3 + sweep 5/5 + RSW2
   13/14; E2b-459 ENC_DIFF resolved; battery census owed R6)
   + E2c 120 superset (port COMP below TIER-1/TIER-2 keep gates,
   firstdiff@0, both legs exact; M22-T5-predicted G8-class; veto
   live+proven M27/R11 (173/173 + knife-edge 0/2248, F6 n33 KEPT
   COMP27 correct) + re-proof CLOSED M29/R13 (sweep untouched,
   veto-removal SAFE; M30 R12CD-region disjoint); battery census
   owed R6) + E2a 0 (CLOSED by u20 alone: all 579 p<o e01/e05/
   e09, o53/o79-vs-p27 absent). Counts STALE post-M22: u22
   slivers PROVEN R8 (8/8 ident, 34/36 ceiling) + u21 SHAPE-R12
   PROVEN compverify-grade (COMP-R9/R10 21/21 + LIT2 6/6+6/6,
   vetoes/extras fail-safe, zero drift) + u23 SHAPE-R12B PROVEN
   compverify-grade (COMP-R10 21/21 pins+legs + LIT3 15/15 +
   LEAD11 6/6 + vetoes/extras/freeze, g2b reverse S5.9.a) + u24
   TOKREPEAT compverify-PROVEN (M27 T5a 21/21 IDENT + COMP-R11 §2
   21/21 + E-long generalization, zero non-ident COMP/COMP
   remain; R13 rerun row-identical; #62 -> PROVEN R4) + u26 E2c
   mechanism-PROVEN (M27 T5b 18/18 + COMP-R11 §3 173/173 +
   knife-edge 0 violations on 2248; R13 re-proof CLOSED) + u28
   E2b-TERM CLOSED (M29 T5 145/145 + COMP-R13 3-leg confirmation;
   40 bandext identities, kept 64/64 + legs 64/64; #66/#67 PROVEN
   R4) + u27 SHAPE-R12CD MERGED merge-grade (M30 T5 163/163 18/18
   ident, R12C/D closed, U27-REM9 live; compverify pending R14,
   #69 LANE-ONLY) all unmeasured on battery.
   Remainder: E1-remainder (trailing shorts u28-owned; k>10/
   lit-HUF + e00-E1 bit packer, seq/text general 0% — Huffman
   lane/bit packer + scheduler + R-100 + R-002) + E2b-term
   residuals (U25-HUF litc>10 OPEN fail-safe #68 LANE-ONLY + j==0
   + R-3-5B) + E2c/E2b census + rem<9 analogs (U27-REM9 native
   inside u27) + U23-TOKREPEAT watch (unobserved) + U10-CNT
   n>65535 e00 (frozen, #39) + U15-G4LONG 1B + p31 take-point +
   U18-PMAX/PADHI/HUF + G8 split-schedule ident beyond E2a +
   short-G4/L0-periodic/P9-10 by-design RAW. Fullbattery-R6
   post-M30 + COMP-R14 decide current counts (R13: E2b/bandext
   ident counts moved, battery baseline must re-freeze). (a)
   still M21-DUT 90/288 (R3; PERFMUST-R4 owed post-M30;
   PARITY-BRIDGE: periodic line DONE, E1 remainder is
   runs/general/split classes; do NOT extend p-range).
3. Proof bundle (M30 + CLAIMS-R4 + COMP-R13 done, R12/R11/R10/R4/
   M29/M27/M26 carried; G2-pins + COMP-R14 + R6 + FUZZDEC-R9
   owed; G5/G6/G8/G16/G17). Owner: test lane + verify + merge
   lanes.
   Impact: (a) G2-pin flip to m26-COMP pins (cheapest close
   overall): 3 m26-shaper12b-veto interior-G3-12 pins assert
   M26-true 37/RAW bytes; M30 T5 proves oracle-byte-identical
   COMP30 tag 01 on that exact cell; test-lane-owned flip
   re-greens 827/3->green (F5 row already FIXED + m29-e2b-term
   20/0 NEW green). (b) COMP-R14 u27 census on M30 DUT (R12CD
   flips byte-ident vs LIVE oracle? TIER/HUF legs? U27-REM9/U27-
   gaps? 0 other rows move vs 20/24+4 baseline? → #69
   compverify-grade). (c) FUZZDEC-R9 post-next-dec-merge (u6v
   code + 4th-mech flips? zero new rows? same pools + frozen
   pair + pinned oracle; decides spec-answer arms; no dec merge
   M26-M30). (d) Fullbattery-R6 post-M30 re-baselined (E1 drop
   incl u23+u27 + E2b-459 ident count + E2c-120 ident count + g2b
   E1 growth + Adv-s313 confirm + E2a ceiling hold; decides u21/
   u22/u23/u24/u26/u28/u27 narrowing; decode-0 must hold; R13:
   E2b/bandext ident counts moved, battery baseline must
   re-freeze). (e) Adv-s313 re-probe on post-M23 (standalone or
   in R6; cheapest dec close). (f) Wrap-probe rerun with updated
   offsets + oracle cross-legs (decode round; closes #53/#58
   forged-vector; resolves recorded tension through R13; R4
   holds #53 open). (g) M12-62879/80 re-probe vs 3-block frames
   (CLI rc vs byte-exactness; enc/fuzz lanes; window <=80 inputs
   either way; C-NEW2 watch). (h) PERFMUST-R4 post-M30 (u19/u20/
   u6r/u22/u6q/u21/u23/u24/u26/u28/u27 measured; enc-2x check vs
   u19 fast-path gate; may-grow watch). (i) Finals: R-R15 §G-2
   discriminating cell + R-116 dual-fault battery (both now
   executable; wrap shapes excluded until C-NEW1) + A2* quiet-rig
   rerun + decP trailing-garbage triage (spec-strict vs Apple-
   lenient) + D-B7 positive boundary probe (audit #14) +
   Huffman-emit end-to-end cell (audit #28) + Q26 collision cell
   + F §2 MTF vector + Linux LSan/ASan. (j) Next FUZZDEC after
   next decoder merge (stable seeds, frozen pair, pinned
   oracle). DONE out: M30 merge-proofs, CLAIMS-R4 leg, COMP-R13
   leg, M29 merge-proofs, M28-refusal record, COMP-R12 leg
   (second-hand), COMP-R11 leg, M27 merge-proofs, M26/R10 legs,
   APIFUZZ-R4 leg, COMP-R9 leg, FUZZDEC-R8 leg, fullbattery-R5
   leg (folded + verdict10 re-read, re-census owed).
4. Killer vectors still unproven (G6). Owner: verify + battery
   lanes.
   Impact: R4 adv CLOSED min2-ACCEPT (27B->16MiB exact) + S4.6
   flips + fresh-22 (probe.log byte-identical all selectors) —
   but pads F1/F2/F4+F3, wrap pair, K28e/f, C14-vs-C16, D==fo,
   tail D9/D13, W2Xb/W2b still unproven on any binary. (b)
   288/288 still M21-DUT (R3; R4 owed) + COMP-R13 166/179 direct
   row-identical (M29 DUT) + 20/24 files row-identical + 40-cell
   TOKREPEAT + 21-witness E2c + 2248 sweep cells + 45-cell R12B
   + 40-cell R12 + 283 spots + 36-cell E2b-R13 + 7-cell R2 +
   64-cell kept-legs + M30 T5 freeze byte-identical (no valid-
   shape move outside R12CD corpus) + APIFUZZ-R4 contract
   (1526+400 zero-delta — API-axis, not killer-cell proof);
   COMP matrices cover their cells only, not these. R8 fuzz
   pools are a different population — no substitute.
5. Model gates (G11/G12): R-002 F5 (MAJOR, subsumes Q26
   insert/order limbs) + R-100 general fo + Q26 h1/h2 collision
   cell (h1-last-write interim; u12/u15/u18/u19/u21/u23/u27
   per-table slot check + dual-hb exact but oracle-unproven;
   run cell, flip on mismatch) + U9-R2/R3 beyond run+periodic
   shape + U15-G4LONG 1B delta + U18-HUF/PADHI/PMAX/HARM/COST +
   p31/e01 L1 take-point note + U19-REP1/L1VIS/L9S/R12 +
   U27-R12CD MERGED (R12C/D closed, U27-REM9 native live inside
   u27 only, #69 LANE-ONLY, compverify pending R14) +
   U23-TOKREPEAT watch + trailing shorts + E2b-term residuals
   (U25-HUF #68 LANE-ONLY /j==0/R-3-5B; OVH/LENORD #65 PROVEN)
   + F5/bandext moves -> IDENTITIES (g2b reverse carried) +
   E2c-live-floor S5.3 (proven on 2248 + re-proof CLOSED,
   census owed) + rem<9 analogs (u23 n29 golden re-proof if
   gated; U27-REM9 native inside u27) + R-015/R-016 mechanism
   OPEN (behavior PINNED PROBABLE interim per R-R15: cap-prefix
   per D-G2, gate on §G-2 cell, never order asserts, over-accept
   forbidden) + R-116 executable (battery prescribed per R-Q13:
   fault pairs x full-cap + cap-ladder, dst-prefix observables,
   exact-fill controls CR-1099 E2 T3/T7/T8, single-fault
   controls; wrap shapes excluded) + R-011 sb0-HUFFMAN/unaligned-
   sb3 + new-dist-dup-slot minor + S4.4 C-NEW1 docket (spec-side:
   CR battery with COMP-R6 7-probe vectors + M5/M6/M7 controls,
   rule PROVEN/PROBABLE there; D-G1..D-G4 drafts coordinator-
   owned) + SQ-u6t-1/SQ-u6t-2 (spec-side: e00 REV-8 gate +
   ZA-bulk unused-skip; R8R1 family CR battery + skip-vs-
   validate cell) + C-NEW2 watch (no action). CLOSED-OUT:
   U21-TOKREPEAT #62->PROVEN R4, u23-LIT3-CONFIRMED,
   U21-LIT2-CONFIRMED, U25-OVH/LENORD (#65 PROVEN per 32B pin),
   u25-35B design (#64 CONTRA[resolved]), E2b-TERM n39-class
   (#66/#67 PROVEN), E2c re-proof (M29/R13), U23-R12C/D (merged
   M30), n39-pin-gap (m29-e2b-term 20/0).
   Carried: #60 CONTRA[open] (overlong carried-REV falsified).
   C11 binding CLOSED (R-C11-CLOSE). Owner: coordinator/
   spec-query + enc/battery lanes.
   Impact: no byte-identity encoder claims on affected cells
   until closed.
6. Full battery on two builds (G5) + R-130 breadth (G14). Owner:
   battery lane.
   Impact: publish hard-blockers; TWO files exist (R4 M16 + R5
   M22) but both read FAIL-ENC-only on single builds, R5 DUT
   staler (+u27 now; E2b/bandext ident counts moved at R13,
   baseline must re-freeze) — need PASS on TWO Apple builds;
   every single-host27 clause provisional until XBLD5 replay.
7. Perf (G17/G18): O5 bench scope + PM-D1..D13 port numbers + G18
   inversion asserts + §3 gaps + D-B10. Owner: perf/harness
   lane.
   Impact: R3 numbers now STALER by M30 (was FRESH M21-DUT, 9
   merges behind); PERFMUST-R4 owed post-M30 (u19/u20/u6r/u22/
   u6q/u21/u23/u24/u26/u28/u27 measured; enc-2x check vs u19
   single-pass-after-fast-path gate; may-grow watch with
   u19/u20/u22/u21/u23/u24/u26/u28/u27 shape analysis);
   APIFUZZ-R4 GREEN filed but API/CLI-axis only + COMP-R11/R13
   green census-axis only (not perf: PM STATIC, O5 open, enc-2x
   unmeasured); O5 still open, PM-D1..D13 still STATIC (no gate
   numbers); §3 gaps persist (zeros-run dec worst tail 0.021 but
   still 3-35x+ slower, run-fill still bytewise; zeros-run enc
   ~2x systematic slowdown — join med 0.49 over identical 27B
   cells, suspect want_comp shape-analysis overhead, lane-owned
   follow-up, bytes unchanged; runs-1K enc s38 sub-0.5 class
   same signature; A5 WARN 62/576 all enc-side); raw dec 15-30%
   framing overhead; raw-enc ratios VACUOUS until (a) moves (no
   ratio MUST committable); D-B10 dual-path held (perf-only);
   A1 PASS x3 supports MUST-NOT but no harness asserts yet; A2
   quiet-rig rerun still owed (0 skewed, noise).
8. Re-audit (G19) + minors batch: full bounds/overflow re-audit
   on merged tree (now incl u12/u6l/u6k/u15/u16/u17/u18/u6p/u19/
   u20/u6r/u22/u6q/u21/u23/u24/u26/u28/u27 + u6m no-op note +
   u6t/u6u no-code notes + u6v reads-only note + M20 CLI-cap +
   M23/M24 comment lines + M28 refusal record + m29-e2b-term
   suite; u27 MERGED M30 4219, joins audit now); D-B6 Q14
   zero-fill w/ R-014 or keep recorded deviation (R-115 ladder
   open); E-B6 dummy-index battery gate (dec DUP live, enc
   latent); E-B5 note-check (Q36). Owner: audit + lanes.
   Impact: blocks G19; none blocks battery alone.
9. License O1 + NOTICE + headers (G20) + docs final (G21) + DOCS
   re-pin batch (now incl M30 merge notes, u27-R12CD-merged +
   U27-REM9 posture, F5-fixed + m29-e2b-term-20/0 notes,
   F5/bandext-identities + badkept-stale-label notes, CLAIMS-R4
   grades incl #62/#64/#65/#66/#67/#68/#69, u6v-exists +
   reads-active notes, G2-pin-churn notes (F5 FIXED + M30 m26
   3-pin), M28-refusal + M29 merge notes, COMP-R13 evidence,
   u28-term + E2b-closure notes, 35B-ban note,
   TOKREPEAT-compverify + E2c-proven + E2c-re-proof-closed +
   g2b-carried notes, M27/R11/R5 evidence carried, APIFUZZ-R4
   GREEN notes, FUZZDEC-R8 SPLIT-verdict notes, R5-battery
   census + E2b/E2c/s313 notes, SHAPE-R12 + TOKREPEAT-closed +
   E2c-live notes + SHAPE-R12B/LIT3/g2b-reverse posture,
   DOUBLE-CLOSED-E2a + ceiling-34/36 posture, #53/#58-tension-
   STANDS-through-R13 notes, u6q-SPLIT + 4th-mech-hunt + u6t/u6u-
   queries notes, R12C/D->u27 notes, CLAIMS-R3-held grades
   superseded by R4, #53-landed + C-NEW1-docket notes,
   M12-tension vs 3-block frames note, 7-vs-8-reconciled note,
   PROVEN-vs-MERGED labels incl u19/u20/u21/u22/u23/u24/u26/u27/
   u28/SPLIT-ceiling/merge-closed/refused, u6b Huffman-pending
   comments, F4 count note, M1-M30 notes, PARITY-BRIDGE filing,
   D-G1..D-G4 drafts) + E-B11 editorial (AM2-3 draft unratified)
   + mailbox folded through #14 + portrepo/results +
   build-artifact cleanup. Owner: coordinator.
   Impact: publish hard-blockers; zero code risk.

## 3. Percent-complete estimate (with basis)

**~95% to publishable byte-identity port (decoder ~98%, encoder ~89%,
verification ~92%, publish ~50%).** Basis (all from read inputs, no sampling):

- Framing/RAW lane at parity: R5 all 29,200 RAW/empty cells byte-identical
  + R4 both-refused 81,550 + R5/R6/R7/R8 both-refused 81,550 row-stable;
  zero corruption anywhere (no CRASH/TIMEOUT/NONDET across R5 59,752 cells +
  R5/R6/R7/R8 ~221k execs each + R3 ~223k + R2 + PERFMUST-R1/R2/R3 + COMP-R10
  368 + COMP-R11 2309 + COMP-R13 2309+107 new+census cells + APIFUZZ-R4 ~5006
  procs + M10-M30; refused 35B never shipped);
  all refusals clean
  exit-10; R4/R5 valid-DIFF 0 + R5/R6/R7/R8 valid-DIFF 0 + R8 spots 0 disagree
  + R4 API 1526+400 zero-delta).
- Decoder at parity except u6v-code + 4th-mech-answers + s313-reprobe +
  row-level + killers + reruns: R5 DEC_A all 59,752 agree (decode-0 holds
  R4->R5) + DEC_P 0 + ROUNDTRIP 0 + NONDET 0 (S5.1 determinism holds) + R8
  mutant axis 425->423 (2 ZA slack closes byte-exact both-ok, added 0 rows,
  both-refused 81,550 exact standstill, exclusion chain cap+wrap+overlong
  ALL silent on carried REV-8, 2,240/2,240 valid agree) + PORT-DEC green
  (COMP-R10 179-corpus ROW-IDENTICAL 166 ident + 124/175/36/8/283/40/45
  ALL row-identical/frozen, 16/16 files identical zero drift; COMP-R11
  179 ROW-IDENTICAL 166 + 16/18 row-identical + e00/ZA 283 re-frozen;
  COMP-R13 179 ROW-IDENTICAL 166 + 20/24 row-identical + e00/ZA 283
  re-frozen, 43 drift rows ALL improvements with exact legs, zero
  regressions; R12 24/24 second-hand; M12 legs identical) + M30 T5 freeze
  byte-identical (no valid-shape move outside R12CD corpus; R14 census
  owed) + M12 roundtrip closed + schedule byte-ident at E2a sizes +
  lit-FAIL leg PROVEN oracle-aligned + match-FAIL LANDED M23 (7/7,
  no-regress leg, HEAD-vs-freeze identical) + u6q SPLIT-verdict (slack
  2/417 PROVEN narrowly, overlong SILENT/falsified on carried rows, no-op
  37/37 + 246/246) + u6t FINAL negative (no v2 mechanism; SQ-u6t-1/SQ-u6t-2
  filed; zero code, compile OK) + u6u FINAL (R5 Class A closed by u6r,
  zero code) + u6v EXISTS FLUSH1 reads-only (lane-less ENDS, reads-active
  fourth round, code owed) + APIFUZZ-R4 contract (M25 DUT: caps still cap,
  M17 reach preserved, END-cut port==spec, empty-discipline both-CLIs);
  smoke PASS 1232/0 M10-M30; unit 827/3 pins-only (M29 F5 row FIXED +
  m29-e2b-term 20/0 NEW; M28 810/0 GREEN interim).
- P0 regressions CLOSED-PROVEN + hold R8/R10 + binding: M20 one-line CLI-cap
  (env when set, else walk) + R5/R6/R7/R8 proof — TRUNC stays GONE (DIFF 0
  every R8 shard), REV-1968 stays both-refused (both-refused exact
  standstill); M17 P0 properties preserved (giant-ds three-way ident,
  1536B short-dst ident, no-env walk exact); C11 closure now BINDING
  spec per R-C11-CLOSE (caller-cap D-G1 PROBABLE + cap-stop-first
  reaffirmed PROVEN; R4R1/R4R2/R4R3 pinned regression gate).
- M12 CLOSED as roundtrip AND schedule byte-ident at E2a sizes: o53 EXACT
  + o79 IDENT (49166/49170 75B + 62880/62881/65535 79B, middle ds 32768
  = Apple's own bytes); the 53B-vs-79B split-schedule style delta is
  GONE at these sizes (port emits Apple's schedule now; COMP-R10/R11/R13
  m12proof identical, R12 second-hand). 62879/80 CLI-vs-in-process tension
  re-probe owed vs 3-block frames (window <=80, C-NEW2 watch).
- Run + periodic + SUF + SHAPE-R + SHAPE-R12 + SHAPE-R12B emission at parity;
  TOKREPEAT compverify-PROVEN #62; E2c mechanism-PROVEN + re-proof-CLOSED;
  E2b CLOSED compverify-grade #66/#67; F5/bandext moves -> identities;
  SHAPE-R12CD MERGED merge-grade #69; E2a DOUBLE-CLOSED; remainder
  R5-MEASURED:
  runs live (R2 64/64, M10/M11 sweeps, U7-LIT0/U9-R1/U10 pins); SHAPE-P
  MERGED+PROVEN (COMP-R3 51/51 incl thresholds + N35 pins; oracle accepts
  ALL port SHAPE-P bytes); SHAPE-P-LONG MERGED (M18 u15: 210-sweep 45 diffs
  ALL RAW->COMP zero reverse; AABA100 28B self-exact + oracle-accepts; 1B
  style delta open, R3 reproduces exactly, R7/R8/R9/R10 harmonic frozen);
  SHAPE-P-SUF MERGED+PROVEN (M21 T6 72 COMP ident 71/72 + COMP-R6 144/144
  COMP self + oracle-accepts, ident 143/144, only p31/e01 take-point delta;
  R7/R8/R9/R10 reruns row-identical files); SHAPE-R MERGED+PROVEN (M22 T5
  52/52 + COMP-R7 42/42 COMP byte-identical ZERO style delta, 96/96 sweep
  ident, vetoes agree-RAW; k-run class CLOSED; R8/R9/R10 reruns row-identical,
  R10 = u19/u21/u23 disjointness on merged bytes; 4x8 superset now E2c-vetoed
  M27 oracle-RAW38); E2a schedule PROVEN (o53 EXACT + U20-B1 CONFIRMED +
  boundaries ident) + E2a-remainder PROVEN (u22 TEST2-only + RAW tiny-tail;
  M24 9/9 proof; COMP-R8 29->34 ceiling HIT + sliver-8 8/8 byte-identical +
  byte-freeze; 7-vs-8 reconciled; R9/R10 reruns row-identical) + E2a
  battery-CLOSED (R5 234->0 by u20 alone); SHAPE-R12 MERGED+PROVEN
  compverify-grade (M25 21/21 sizes lane-EXACT + COMP-R9/R10 independent
  21/21 + LIT2 6/6+6/6 ident + vetoes/extras fail-safe; V-intr2/V-adj
  TIER-2 correction adopted R10); TOKREPEAT compverify-PROVEN (M27 T5a 21/21 IDENT was 9/21, 12/12 flips
  lane-EXACT, frozen 9/9, modes pins, siblings frozen + COMP-R11 §2 21/21
  pins+modes+legs + E-long generalization, zero non-ident COMP/COMP remain;
  #62 -> PROVEN R4);
  SHAPE-R12B MERGED+PROVEN
  compverify-grade (M26 21/21 sizes lane-EXACT + COMP-R10 independent
  21/21 pins+legs + LIT3 15/15 VERIFIED + LEAD11 6/6 + vetoes/extras/freeze;
  g2b reverse S5.9.a CONFIRMED; R11/R13 reruns row-identical, R12
  second-hand); E2c mechanism-PROVEN + re-proof-CLOSED (M27 T5b 18/18 pins
  at oracle sizes, 15/18 ident, F6-kept + COMP-R11 §3 173/173 + knife-edge
  0 violations on 2248 + M28 revert restored + M29/R13 re-proof: sweep
  untouched VETOEXACT 173/173, veto-removal SAFE; M30 R12CD-region disjoint;
  R6 census owed); E2b SHAPE-R-TERM CLOSED compverify-grade (M28 u25-35B
  REFUTED 111/9 + oracle-32B pin, reverted M27-green, #64 CONTRA[resolved];
  M29 u28-32B T5 145/145 32B-hex-ident + COMP-R13 exactly-3-flips + pin
  11/11 x3 + sweep 5/5 + RSW2 13/14; E2b-459 resolved; #65/#66/#67 PROVEN
  R4; 35B text BANNED); F5/bandext moves -> IDENTITIES (40
  flip->kept-COMP oracle-identical, flips 82->42, kept 64/64 + legs 64/64;
  3 ODDFLIP HUF-boundary fail-safe; never cite as growth); SHAPE-R12CD
  MERGED merge-grade (M30 wholesale 4219 cmp-identical u28-intact; T5
  163/163: 6 flip cells lane-EXACT + 18/18 legs + 18/18 byte-ident incl
  veto + freeze byte-identical; R12C/D closed; U27-REM9 live; exact-end
  rep-chain closed except trailing/lit-HUF; compverify pending R14, #69
  LANE-ONLY); R5 battery census: port byte-matches Apple COMP on
  11,784/30,432 COMP cells (38.7% M22-DUT, was 32.3%) + all RAW; remainder
  = E1 18,189 + E2b 459 + E2c 120 (M22-DUT ceilings staler, u21/u22/u23/
  u24/u26/u28/u27 narrowings unmeasured; E2b/bandext idents moved at R13,
  baseline must re-freeze). xAP 288/288; 0 NONDET.
- In flight: ZERO merges pending (triage13: 0 merge-pending; M30 landed,
  R13 ran, R4 ran). Test pins 827/3 BY DESIGN (flip 3 m26 pins to COMP
  re-greens; F5 row FIXED + m29-e2b-term 20/0 NEW; M28 810/0 GREEN
  interim).
- API-shape closed post-M14 (holds M30, confirmed by R3 full-form selectors
  + scratch table port==Apple exact + APIFUZZ-R4 1526+400 zero-delta).
- Claims audit R4 HELD: PROVEN 44 / LANE-ONLY 18 / CONTRA 12 (8 resolved;
  4 open: #39 U10-CNT, #17b, #53 forged-vector, #60 overlong-carried-REV)
  / no-claim 8. u23/u24/u26 stay triage-graded out-of-R4-allow (verdict
  grades direct: u23-PROVEN + TOKREPEAT-proven + E2c-proven from M26/M27/
  R10/R11/R13); R4 adds #62 + #65/#66/#67 PROVEN, #64 resolved, #68/#69
  LANE-ONLY.
- Decoder remainder (~2%): u6v code (reads-active fourth round, FLUSH1
  reads-only) + spec answers SQ-u6t-1/2 + FUZZDEC-R9 (the next deciding
  leg; no dec merge M26-M30) + Adv-s313 re-probe (cheapest close,
  likely-closed-by-M23) + #53/#58 row-level close (wrap-probe rerun +
  oracle cross-legs, decode round; tension STANDS through R13, R4 holds
  #53 open) + killer-cell proofs (pads/wrap/K28/C14-C16) + R-R15 §G-2
  cell + R-116 battery + M12 re-probe + A2* rerun + trailing-garbage
  triage + dup-slot minor gate.
- Encoder remainder (~11%): COMP-R14 u27 census (#69 compverify-grade) +
  E2c/E2b census + U25-HUF/j==0/R-3-5B (#68 LANE-ONLY) + F5/bandext CLOSED
  (g2b-growth carried) + trailing-shorts + U23-TOKREPEAT watch +
  rem<9 analogs (U27-REM9 native inside u27) + E1-remainder + U10-CNT frozen
  (18,768 M22-measured staler; u21/u22/u23/u24/u26/u28/u27 proven narrowings
  unmeasured; E2b/bandext idents moved at R13) + seq/text general 0%
  (Huffman lane/bit packer + scheduler) + R-002/R-100 models 0% +
  k>10/e00-Huffman bit packer + U15-G4LONG 1B + p31 take-point +
  U18-PMAX/PADHI/HUF + split-schedule style beyond E2a + L0 >=65536 RAW +
  short-G4/L0-periodic/P9-10 by-design RAW. (a) 90/288 still M21-DUT (R3;
  PARITY-BRIDGE pins periodic line DONE; R4 owed post-M30).
- Verification remainder: G5 two-build PASS 0% (TWO files exist R4+R5 but
  FAIL-ENC on single builds each, R5 staler + E2b/bandext moved;
  fullbattery-R6 post-M30 owed re-baselined); G16 ~96% HOLD reads-active
  (R8 leg done SPLIT-verdict + u6t/u6u queries filed + u6v EXISTS
  reads-only + #53 fuzz leg closed + R10/R11/R13 e00/ZA row-identical +
  R4 API-axis green; u6v code + spec answers + FUZZDEC-R9 + s313 re-probe
  + row-level + quiet-rig + trailing-garbage + R-R15/R-116 owed); G6 ~93%
  (battery decode-0 + R8 valid clean + u6q SPLIT + u6t/u6u queries + u6v
  reads-only + M12 schedule-ident + lit-FAIL proven + match-FAIL landed +
  u21/u23 proven + LIT3 verified + COMP-R10/R11/R13 direct (R12
  second-hand) + 16/16 + 16/18 + 20/24 row-identical reruns +
  TOKREPEAT/E2c/E2b legs + M30 T5 freeze + APPENDIX-G + R4 contract; s313
  re-probe + row-level + killers + spec answers + u6v code + M12-tension +
  R-R15/R-116 open); G17/G18 ~35% (R3 numbers STALER vs M30, A1 x3 PASS;
  O5 open, PM STATIC, no asserts; R4 owed; R4-GREEN is API-axis +
  R11/R13-GREEN is census-axis, not perf); G19 ~20% (R4-R8 ~1.14M clean +
  R10/R11/R13 0 crash + R4 0 crash/hang/OOM + M13 ASan macOS-only interim;
  full + Linux LSan owed).
- Publish remainder: G20 license 0% (memo); G21 docs ~70% (M30 + CLAIMS-R4
  + triage-refresh13 + mailbox-14 + u6v-FLUSH1 evidence filed in tmp/;
  M28/M29/R13/triage12 carried; README stale, API/TESTING/PERF shells,
  DERIVATION unpromoted now stale vs M30+R4+u6v, DOCS batch + D-G1..D-G4 +
  E-B11 open); wall + iOS GO (sunk).
- Gate count sanity: 8/21 hard-GREEN (G1, G3, G4, G7, G9, G10, G13, G15) +
  2 scope-GREEN (wall, iOS) = 10/23 ≈ 43% lower bound — count HOLDS 8 (G2
  RED-ON-PINS M30 827/3 test-owned, code oracle-confirmed; F5 row FIXED +
  m29-e2b-term 20/0 NEW); capability weighting lifts to ~95%
  because M30 is merged R12CD (163/163 + 18/18 ident + freeze byte-ident),
  M29 is merged+proven E2b-CLOSED (145/145 + 21-cell 3-flips + 32B
  pins + 20/24 zero-regression), M28 refusal proves the merge gate works
  (111/9 refutation + exact revert + 32B pin), M27 TOKREPEAT-proven +
  E2c-proven + re-proof-closed (21/21 + 173/173 + 16/18 + E-long + 40
  identities), exact-end rep-chain now closed except trailing/lit-HUF,
  E2a is DOUBLE-CLOSED (battery 0 + corpus ceiling), R5 re-measures the
  remainder on live bytes (18,768 with E2b/E2c classified, verdict10
  re-read carried), R8 ran the deciding fuzz leg (425->423 SPLIT-verdict),
  u6t/u6u close the v2 search space (negative + queries) with u6v reads-
  active fourth round, R13 runs the E2b-closure census (M29 CONFIRMED),
  R11 ran the TOKREPEAT/E2c census, R10 ran the R12B census, R4 greens the
  API axis (1526+400 zero-delta), and CLAIMS-R4 audits 44 PROVEN (triage
  17-open: 0 P0, 3 P1 + encoder docket + G2-pins + R14/R6/R9 rerun bundle,
  0 merge-pending). Decoder holds ~98% (u6v code + spec answers + R9 +
  s313 owed — no upgrade until then). NOT 96%+: R14/R6/R9 unrun, G2 pins
  red, s313 re-probe, two-build battery, and license are all ~0%.

## 4. Done-definition checklist (byte-identity publish)

(Current state in parens; all items re-verified on final tree before publish.)

- [ ] G1-G3 re-green on final tree (make all zero warnings, unit exit 0 with
  XFAIL sets shrunk-only — M30 baseline 827/3 pins-only (3 m26-shaper12b-
  veto interior-G3-12 pins BY DESIGN COMP30 tag 01 oracle-CONFIRMED, M30 T5
  proves oracle-byte-identical incl veto cell; F5 row FIXED test-lane-side
  + m29-e2b-term 20/0 NEW; M28 810/0 GREEN interim; flip 3 m26 pins to COMP
  re-greens; zero code risk) — selftest OK).
  (Now: G1/G3 GREEN, G2 RED-ON-PINS test-owned.)
- [ ] G4 smoke clean on final tree with corpus pin (M10/M11/M13-M30 PASS
  1232/0; buckets empty or only waived with reason; corpus gaps — periodic
  flippers + 62881 cells + k-run/sliver/R12/R12B/R12CD/TOKREPEAT/E2c/E2b
  shapes + E1/E2 textures — closed or waived; n39-shape pins LANDED via
  m29-e2b-term 20/0, blind gate CLOSED).
  (Now: GREEN.)
- [ ] G5 FULL battery PASS file exists on TWO Apple builds
  (TWO files exist: R4 FAIL-ENC-only on M16 + R5 FAIL-ENC-only on M22 staler
  for u21/u22/u23/u24/u26/u28/u27 (verdict10 re-read carried); need PASS x2;
  zero CRASH/TIMEOUT/skipped; fullbattery-R6 post-M30 owed re-baselined —
  E1 drop incl u23+u27 + E2b-459 + E2c-120 counts + g2b-only growth decide;
  E2b/bandext idents moved at R13, baseline must re-freeze).
  (Now: RED, two files exist, not PASS, single builds each.)
- [ ] G6 all P-H3 killer vectors byte-exact both directions (battery decode-0
  59,752 (R4+R5) + R8 valid clean + COMP-R10/R11/R13 166/179 direct
  row-identical + 16/16 + 16/18 + 20/24 reruns row-identical (R12
  second-hand) + TOKREPEAT/E2c/E2b legs (#62/#66/#67 PROVEN R4) +
  M30 T5 freeze byte-identical (no valid-shape move outside R12CD) +
  run/Huffman/periodic/SUF/SHAPE-R/R12/R12B/R12CD
  shapes + LIT2 6/6 + LIT3 15/15 + M12 schedule-ident + lit-FAIL leg +
  match-FAIL landed M23 + u6q SPLIT-verdict (slack 2/417 PROVEN, overlong
  SILENT/falsified, no-op 37/37 + 246/246) + u6t/u6u negative + SQ-u6t-1/2
  filed + u6v EXISTS reads-only code-owed + APIFUZZ-R4 contract-green
  green; Adv-s313 re-probe (likely-closed-by-M23, NOT proven) + #53/#58
  row-level (wrap-probe rerun + oracle cross-legs; tension STANDS through
  R13, R4 holds #53 open) + pads/wrap-pair/K28/C14-vs-C16 + ZA-415/REV-e00-8
  u6v-code + spec answers + M12-62879/80 re-probe vs 3-block + R-R15 §G-2
  cell + R-116 battery owed).
  (Now: RED PARTIAL ~93% with s313-reprobe + row-level-close caveats.)
- [ ] G7 decoder COMP complete (D-B1/B2/B3/B4/B5 landed M9/M11/M13, M15
  MTF/D-B7 + M16 ZA + M17 EXP/REV + M20 CLI-cap + M21 u6p wrap-split +
  M23 u6r match-FAIL + M24 u6q P1-mech merged; M25/M26/M27/M28/M29/M30
  no-dec-merge; R11/R13 e00/ZA 283 re-frozen (R12 second-hand); u6t/u6u
  Final zero-code (queries filed / landed-arm proof) + u6v EXISTS FLUSH1
  reads-only zero code (reads-active fourth round, code owed); u6m
  decoder-correct no-op; u6o no-show; u6s planning-only; 0 merge-pending;
  verify no fail-closed COMP stubs remain on final tree; MTF is G13, T-cap
  G15, match row-level + P1 flips + s313 + 4th-mech ride G6/G16).
  (Now: GREEN.)
- [ ] G8 encoder general COMP complete (runs + SHAPE-P proven-ident +
  SHAPE-P-LONG merged + SHAPE-P-SUF proven-ident 143/144 + SHAPE-R
  proven-ident 42/42 zero-delta + SHAPE-R12 proven compverify-grade
  (21/21 + LIT2 6/6+6/6 + vetoes/extras) + TOKREPEAT compverify-PROVEN
  (#62 R4; M27 T5a 21/21 IDENT + R11 §2 21/21 + E-long, R13 rerun
  row-identical) + SHAPE-R12B proven compverify-grade (M26 21/21 + LIT3
  15/15 + LEAD11 6/6 + vetoes/extras/freeze, g2b reverse S5.9.a, R11/R13
  row-identical) + E2c veto mechanism-PROVEN + re-proof-CLOSED (M27 T5b
  18/18 + R11 §3 173/173 + knife-edge 0/2248, F6-kept + R13 sweep
  untouched, veto-removal SAFE, M30 disjoint, R6 census owed) + E2b
  SHAPE-R-TERM CLOSED (M28 35B REFUTED #64 + 32B pin; M29 u28 T5 145/145
  + R13 3-leg confirmation #66/#67; F5/bandext -> identities, R6 census
  owed) + SHAPE-R12CD MERGED merge-grade (M30 T5 163/163 18/18 ident,
  R12C/D closed, U27-REM9 live, freeze byte-identical; compverify
  pending R14, #69 LANE-ONLY) + E2a DOUBLE-CLOSED (battery 0 by u20 +
  corpus 34/36 ceiling by u22) + M12 schedule-ident at E2a sizes;
  COMP-R14 + U25-HUF/j==0 residuals (#68 LANE-ONLY) + E1-remainder/
  g2b-growth + trailing + U10-CNT frozen + U23-TOKREPEAT watch + rem<9
  analogs (U27-REM9 native) + U15-G4LONG 1B + p31 take-point +
  U18-PMAX/PADHI/HUF + k>10/e00-Huffman bit packer + split-schedule
  ident beyond E2a + L0 >=65536 RAW + seq/text general + R-100 fo +
  R-002 F5 + Huffman lane/bit packer land; (a) 90/288 M21-DUT → 0 on
  general corpus).
  (Now: RED PARTIAL.)
- [ ] G9 cheap fixes verified (E-B3/E-B7/E-B4 closed, E-B5 doc-closed interim;
  Q36 note-check + C3 grep-at-merge). (Now: GREEN.)
- [ ] G10 O3/O4 ruled and applied (R-E-B1 SPEC-WINS; M14 revert + header/CLI/
  tests moved + unit/smoke re-greened; holds M30; R4 1526+400 zero-delta
  re-confirms; verify holds on final tree).
  (Now: GREEN.)
- [ ] G11 R-002 predicts F5 delays byte-exact, or encoder ships S5.9-labeled
  non-identical with no ident claim on affected cells (waiver logged).
  (Now: RED MAJOR.)
- [ ] G12 Q26 collision cell run; winner pinned (flip applied if h2);
  U15-G4LONG + U18-HUF/PADHI/PMAX + p31 take-point + U19-REP1/L1VIS/L9S/R12
  + U27-R12CD-merged + U23-TOKREPEAT + trailing + E2b-term residuals (#68)
  + E2c-live-floor + g2b-carried + rem<9-analogs pinned; R-015/R-016
  mechanism closed (§G-2 cell); R-116 battery predicts Apple on all pairs.
  (Now: RED OPEN-guess, narrowed: R-015/R-016 behavior pinned PROBABLE,
  R-116 executable, U21-LIT2 + u23-LIT3 + U25-OVH/LENORD (#65) + E2b-TERM
  (#66/#67) + E2c re-proof + R12C/D + n39-gap CLOSED out, TOKREPEAT #62
  PROVEN out, u25-35B #64 resolved out, #60 CONTRA[open] carried.)
- [ ] G13 E-B8 dedup fix landed + proven (R-E-B8 DEDUP; u6i merged M15; R3
  61/61 valid + 615/615 mut vs oracle; V1/V2 forges byte-exact, re-verified
  M16-M30; mtf suite green at M30 + R13); new-dist==slot minor gated per-cell.
  (Now: GREEN.)
- [ ] G14 R-130 XBLD5 replays all single-host27 clauses (leg flags lifted).
  (Now: RED.)
- [ ] G15 D-B7 impl landed (R-D-B7 T-PIN; u6j scratch_ok merged M15: general
  rule Σ(0-if-0-else-round32)+2576≤65536 + tables-LAST) + gated on T-pair +
  R-pair (62880/62881) + multiblock >64K ACCEPT on final binary; pal ceiling
  absent; positive boundary probe owed (audit #14). (Now: GREEN — final-binary
  T/R re-proof rides battery; m12proof identical R10/R11/R13; M30 re-proof
  rides R14.)
- [ ] G16 port fuzz clean on final build (bit-flip + truncation + edge sweep;
  zero crash/timeout/hang; rejects fail closed; no DEC_DIFF on accepts;
  P0s merged+proven + R6/R7/R8 confirm (TRUNC/expansion stay GONE, wrap
  family FULLY excluded + overlong excluded on carried REV, slack 2/417
  PROVEN narrowly); #53 fuzz leg closed; u6t/u6u negative + SQ-u6t-1/2 filed
  + u6v EXISTS reads-only code-owed; APIFUZZ-R4 API-axis green (not a
  fuzz-pool leg); R13 decode-frozen (e00/ZA 283 row-identical, no dec merge
  M29/M30; R12 second-hand); FUZZDEC-R9 decides post-next-dec-merge arms;
  s313 re-probe on post-M23; wrap-probe rerun + oracle cross-legs decide
  row-level; decP trailing-garbage triaged to spec or code; A2 quiet-rig
  rerun; R-R15 cell + R-116 battery run).
  (Now: RED NARROW ~96% HOLD reads-active — R8 leg done SPLIT-verdict +
  queries filed + u6v reads-only, u6v code + spec answers + R9 + s313 +
  row-level + reruns owed.)
- [ ] G17 O5 settled + PM-D1..D13 port numbers published (table-index, batched
  refill, dual-path copy, raw=memcpy, REPEAT=fill, token loop ≤6ns, 64-bit LSB
  window measured; R3 §3 gaps + enc-zeros 2x overhead (u19 fast-path gate
  check + may-grow watch incl u23/u24/u26/u28/u27) + PM-D6 suspect + raw
  overheads dispositioned; PERFMUST-R4 filed post-M30; APIFUZZ-R4 GREEN is
  API-axis + R11/R13-GREEN is census-axis, not perf). (Now: RED — R3 numbers
  STALER vs M30, O5 open, PM STATIC, no gate numbers.)
- [ ] G18 inversion asserts in harness (E09<=E05 never asserted — A1 PASS x3
  supports — trat bands sane vs ENCPERF2). (Now: RED, no asserts.)
- [ ] G19 auditor re-runs bounds/overflow review on final tree: CLEAN
  (incl u12/u6l/u6k/u15/u16/u17/u18/u6p/u19/u20/u6r/u22/u6q/u21/u23/u24/u26/
  u28/u27 + u6m no-op note + u6t/u6u no-code notes + u6v reads-only note +
  M20 CLI-cap + M23/M24 comment lines + M28 refusal record + m29-e2b-term
  suite + Linux LSan for u6h malloc paths; R4-R8 ~1.14M clean + R10/R11/R13
  0 crash + R4 0 crash/hang/OOM + M13 ASan macOS-only interim).
  (Now: RED.)
- [ ] G20 license decided; LICENSE + NOTICE + per-file headers applied.
  (Now: RED, memo only.)
- [ ] G21 docs final: README status corrected; BUILD/API/TESTING/PERF filled;
  DERIVATION.md promoted to docs/; CLEANROOM-LOG current; MAILBOX folded
  through #14; DOCS re-pin batch applied (M30 notes, u27-R12CD-merged +
  U27-REM9 posture, F5-fixed + m29-e2b-term-20/0 notes, F5/bandext-identities
  + badkept-stale-label notes, CLAIMS-R4 grades incl #62/#64/#65/#66/#67/
  #68/#69, u6v-exists + reads-active notes, G2-pin-churn notes (F5 FIXED +
  M30 m26 3-pin),
  M28-refusal + M29 notes, COMP-R13 evidence, u28-term + E2b-closure +
  35B-ban notes,
  APIFUZZ-R4 GREEN notes, FUZZDEC-R8 SPLIT-verdict notes, R5-battery census
  + E2b/E2c/s313 notes, SHAPE-P/SHAPE-P-LONG/SHAPE-P-SUF/SHAPE-R/SHAPE-R12/
  SHAPE-R12B/E2a-split/E2a-DOUBLE-CLOSED + ceiling-34/36 posture,
  TOKREPEAT-compverify + E2c-proven + E2c-re-proof-closed + g2b-carried notes,
  G2-pin-churn notes (M28 810/0 + M29 3-pin + M30 m26 3-pin), LIT3/g2b-reverse
  posture, #53/#58-tension-STANDS-through-R13 notes (R4 holds #53 open),
  u6q-SPLIT + 4th-mech-hunt + u6t/u6u-queries + u6v-reads notes, R12C/D->u27
  notes, V-intr2/V-adj correction note,
  CLAIMS-R4 grades (R3 superseded), #53-landed + C-NEW1-docket notes,
  M12-tension vs 3-block note, 7-vs-8-reconciled note, PROVEN-vs-MERGED labels
  incl u19/u20/u21/u22/u23/u24/u26/u27/u28/SPLIT-ceiling/merge-closed/refused,
  test-pin notes, u6b comments, F4 note,
  M1-M30 notes, PARITY-BRIDGE filing, D-G1..D-G4 drafts);
  E-B11 AM2-3 draft
  ratified; portrepo root free of .a/binaries/results (or .gitignore-verified).
  (Now: RED; evidence filed in tmp/.)
- [ ] Wall still PASS on final tree; iOS verify + sim smoke re-green on final
  tree (minos 7.0/14.0, libc-only, libSystem-only). (Now: both GO; no new
  audit runs this round.)
- [ ] No waiver outside the PROMOTE-CHECKLIST waiver log; every waiver names
  clause + reason + coordinator sign-off and updates the S5.9 label to match.
  (Now: log empty, no waivers.)
