# AUDIT-R50 — R46 + pack8 + R3 audit (SOUND; 0 faults, 5 INFO)

Date: 2026-09-17. Wall: audit-lane. Reads (4): REFRESH46-NOTES.md +
OPEN-FIXES.md (R46) + GAPLOG-pack8.md + SANITIZER-R3.md + MAILBOX.md tail
(#77 filed, #78 present). FORBID honored: no main LZMESH, no evidence, no .c.
No commits.

Verdict: R46 SOUND (2+1+0 exact, open-30 HOLD, folds faithful) + pack8
SOUND-as-scoped (11/13 credible, T5 closed, gaps honest, 0-encodes) + R3
SOUND M38-CLEAN (basis verified cell-for-cell). 0 faults. 5 INFO (1 sequencing,
1 directness-qualifier, 1 taxonomy-nit, 1 new Q-item, 1 carry-list).

## 1. triage-R46 — UPHELD

- R3 fold UPHELD first-hand (R46 claim vs SANITIZER-R3 evidence, all EXACT):
  BUILD dec 70901B sha-549d27ab cmp-IDENTICAL + lib 650264B (+H4-49-lines vs
  R2) + 34/34 ASan + 34/34 plain + 0 warnings; UNIT ASan+UBSan 933/0/21/6
  EXACT 34/34 exit-0 0 hits; LEAKS 20-raw/0-lib (test_roundtrip 20/60128B
  harness-main-only byte-IDENTICAL-R2, 0 lib frames; smoke 1232/4928/10318/
  4928 absolute-zero; CLI 10 paths incl DECODE_SIZE=65536 + refusal-exit-10
  covered-in-process, CLOSES R2-inspection-gap); H4 216402 gate (W1 4080/16
  keyed-cell-EXACT spec_bad-0 + W2 2048-flips/1-fail00_only + edges + 200K
  random 0-FAIL) + 63824 mutants (2913-acc/60911-ref) 0-anom; SOAK 90,548,224
  + 1,414,816 RT 0-anom; R1+R2+R3 207.2M/3.24M all-clean; F1 EMPTY
  NO-NEW-EVIDENCE. M38-re-round gap CLOSED-direct HERE (A46-F5/A48-carry
  SATISFIED) — correct: R2 was M36-scoped, R3 is HEAD's-own M38 round.
  Verdict-grade fold rides R31 (never cite R3-verdict-graded). Net-0 correct
  (sanitizer grade, never rows).
- Residuals UPHELD 7 = R3 gaps 1:1 (R7R1-29-byte-exact-substituted +
  grammar-spot-M38 + oracle-smoke-M38 + full-tier + CLI-battery-partial-close
  + LSan-Darwin-blind + time-bound). Ride post-R11/R31, never rows. Correct.
- DUT fold CORROBORATED-MAILBOX-GRADE (DUT-CHECK-R1 out-of-wall HERE, no
  direct claim): every R46 DUT row converges #77 (which read DUT-CHECK-R1
  full) + #78 — R3-UDID 7AF381E4 booted + BE1547E8 spare + staged runners
  TODAY (sim 125632B/host 109720B) + recipe (161-file + 18 encode-legs) + 2
  pre-flights (merge-state-FIRST + sel-spelling) + plan-only NO-RUN, RUN rides
  DUT-day. No contradiction anywhere. Direct-verify rides R31/DUT-day
  (R50-F2). IOS-rerun-WATCH-never-a-row: correct discipline.
- A48 re-read UPHELD: already FOLDED-DIRECT R45 (OPEN-FIXES R45 + R46 agree),
  direct-confirm zero-correction, NOT re-folded, never re-counted. Grade
  split 2+1+0 correctly excludes A48 (never cite bare "2"/"3", never cite
  A48-re-folded). F4-partial stands (H44-framing DONE-R45; A47/F3-F6/g4-g5
  OWED). NEXT-audit owns next. Correct.
- #76 intake UPHELD: A48-rows VERIFIED MATCH + H46 packet-9 STAGED
  second-hand DIRECT-owed + G21-49/18 + R45-owns adjudicated (Q15/R6/
  H44-framing/F6-nit/#74/H45-framing SATISFIED-at-R45; A47/F3-F6/g4-g5/
  #73/#75 OWED). #76-predates-R45 no-fault CONFIRMED (#76 header: R45 ENOENT
  -> R44 fallback). Mailbox #76 confirms G21-49/18 + A48 + H46; #77 confirms
  R45 did Q15/A48/R6 DIRECT + #74 with F4-PARTIAL. Converges, no fork.
  H46-NEXT-A48-CONVERGENT + H47-owns (R45/A48/Q15-note + #75/#76 + R31-if-filed)
  converges #76/#77/#78.
- Counts UPHELD: closed 2 substance + 1 intake + 0 notes; open 30 HOLDS (R45
  30 +0 -0, every fold net-0); P0 1 (TAIL-SUBSTANTIAL regrind-gated, R3
  sanitizer-leg added, CLOSE needs TAIL-REGRIND GREEN only — never cite
  R3-closes-P0) + P1 1 (ZA-415 REV-8 8/8). Q11 line, verify legs, coordinator
  L0 all carried verbatim.
- Posture UPHELD: R37-ERRATUM refuse-side cites clean; N5-phrase
  ("demonstrated, acceptance-owed") stands; POST-GREEN-SPLIT stands (R31 owns
  close-grade); L0-COMP unchanged + Q15-r43 clarifier SOUND (C[0:43]
  defined-input COMP-30B is NOT e00 — distinct vector, zero L0 contact);
  #53/#58 STANDS (no wrap probes at R3/DUT/#76 — sanitizer/readiness/intake
  only; credit ONLY M23 T6 7/7; compverify 7/7 + cross-legs owed).
- Rerun closes SOUND: M38-re-round DONE-direct + IOS DUT-day READY-plan +
  NEXT-audit scope +R3 +DUT + R31-grants +SANITIZER-R3 +DUT-CHECK-R1 (mailbox
  #78 confirms extended grant list). R45-reruns 1/3/4/5/8 roll correctly.

## 2. pack8 — SOUND-as-scoped

- 11/13 arithmetic VERIFIED: FLUSH1 4/7 new IDENT first-try (r43 30B + d8 36B
  + d9 42B + t5a 57B RAW) + 5 carryovers IDENT (d06/f1-f4) = 9/13; FLUSH2 T5
  fix adds h6 + t5b = 11/13; FLUSH3 table 11 IDENT (d06/f1/f2/f3/f4 +
  r43/d8/d9/t5a/t5b/h6) + 2 DIF (e5/h1) = 13. 11/13 = 84.6% EXACT (> 71%
  target). Pack7 5/7 -> pack8 11/13 consistent.
- T5-CLOSED CREDIBLE: root cause SHAPE-ROUTING not cost-rule (pack6f h6
  lit-C=416>=408 rollback-TAKEN already exact golden substream mode).
  Two-layer block both in u18 SHAPE-P-SUF: PMAX-32 excluded p=51 + u18_want/
  u18_emit hardcoded p<9||p>32 SHADOWING PMAX (probe: floor/long/slots/
  layout/keep all 1 yet want=0 — define-bump-alone-still-RAW observed).
  Throwaway-first honored: enc_pack8_proto (PMAX-56 + guard fix) -> h6+t5b
  IDENT, 11/13 zero-regress; landed IDENTICAL edit (PMAX 56u keeps sb<=2,
  guards use PMIN/PMAX casts, 6 comments 9..32->9..56); `cc -std=c11 -Wall
  -Wextra -O2` zero warnings; landed resweep 11/13. Hand-verified bytes
  pre-edit (d=51 sb2/low2/suf3 dsym-0x12 lane0-0x07 index tok len bo68 fo73
  modes-0x0208). Scope qualifier honest: shape class closed p<=56 no-H
  single-token periodic.
- e5/h1 DIFs HONEST (coverage, not byte bugs): e5 2-token parse (tc=2 litc=44
  lc=8 dc=2 m=0100; layout was exact in pack7 — confound CLOSED, DIF purely
  coverage; needs scheduler/parse pack6f-gap-4) + h1 HUF-payload (m1=2
  litc=510; payload path open, compare now UNBLOCKED). Both u18_period=0
  non-single-period-routable. First-dif-0 (tag) both. d9 sb-boundary
  structurally CONFIRMED in own emit (+5B region). t5b confirms h6 shape
  class pre-fix.
- Battery 14/14 re-green CLAIMED (pack7 runner rebuilt vs new object, ALL-OK,
  enc warning-free, 2 pre-existing throwaway-only warnings unchanged).
  INFO-nit R50-F3: cell taxonomy ("selftest + 5 counts + S3.3 + empty-region
  + dist 7/7 + h6 x5") sums ambiguously vs 14 — enumerate the 14 cells at
  R47/parse fold (same ambiguity carried from pack7 text; no refute signal,
  runner exit-0 + zero-regress corroborate).
- 0-encodes UPHELD: no oracle runs, Q15 filed bytes ONLY, runners extract
  filed hex from res_q15_{p,q,r,s,t}.json, selftest_pack1=0 all runs.
- Gaps 1-4 HONEST + complete: (1) multi-token parse + payload emission = only
  remaining DIF class (pack6f-gap-4 still open); (2) NEW u18-generalization
  risk p33..56 lit-HUF-vs-RAW unobserved (hardcoded lit-RAW correct on
  h6/t5b rollback-confirmed; skewed-freq p33..56 could flip oracle m1=2 —
  cheap skewed-T5 probe closes; R50-F4 Q-item); (3) pack2 43B-body source
  parent-owed (defined-43B unblocks compare); (4) Q11 BODY -1B erratum
  restated. u34-ready PARTIAL+ honest (no-H single-token to p=56 byte-ident
  + battery-green; multi-token/HUF held). Q16? NO sound (inputs filed; next
  pack is implementation, not query).
- Wall clean: sibling-only reads (Q15 + pack7 + pack6f + SPECFINAL + enc
  emission-allowed throwaway-first); no LZMESH/evidence/other-lane contact;
  enc edit minimal (PMAX + 2 guards + comments). No commits.

## 3. sanitizer-R3 basis — SOUND M38-CLEAN

- BUILD/M38-scope UPHELD: r3work mirrors portrepo, M38 bytes cmp-IDENTICAL
  (dec 70901B sha-549d27ab…e2dec2cc3; enc/cli/header + 34 tests + vectors
  cmp-clean); lib 650264B (R2-M36 640864; +H4-49-lines explains delta); cli
  309200B (= R2); 34/34 ASan + 34/34 plain; 0 warnings all 4 logs; portrepo
  pristine. HEAD's-own round: R2 "HEAD needs own round" gap CLOSED.
- UNIT UPHELD: ASan+UBSan 933/0/21/6 EXACT vs M38 baseline, 34/34 exit-0,
  0 hits. UBSan print_stacktrace + halt_on_error; ASan abort_on_error.
- LEAKS UPHELD: unit 33/34 absolute-zero + test_roundtrip 20/60128B
  harness-main-only (20 distinct main stacks, 0 lib frames, byte-IDENTICAL
  R2-M36); smoke 1232/4928/10318/4928 absolute-zero + ASan-twin exit-0
  0-hits; CLI 10 paths (6 + 4 DECODE_SIZE=65536) absolute-zero, refusal
  exit-10 frees covered IN-PROCESS (R2 inspection-only gap CLOSED-direct;
  leaks-exit-does-not-propagate-target-code disclosure honest). Totals
  20-raw/0-lib. LSan-Darwin-absent carried honestly (ASan-detect_leaks=1 not
  re-probed, platform fact from R2).
- H4-FOCUS UPHELD (white-box + black-box, ASan+plain twins, 0 warnings):
  W1 b8-sweep 4096 calls 4080-OK/16-FAIL keyed-cell-EXACT (keyed N=1/t11=0/
  b8=00 + b8==02 fall-through except (1,0); spec_bad=0; every (N,t11) cell
  flips verdict across b8 — full discrimination, no crash); W2 near-miss
  12288 calls flips=2048 fail00_only=1 (gate discriminates); W3 edges-guards
  sane (len-7/8 OK early-return, NULL/empty fail-open OK, non-sig OK, keyed
  09-run N=1 OK); W4 200K-random 0-FAIL (sig rare at random, disclosed);
  W-TOTAL 216402 exit-0 0-hits; B black-box 63824 mutants (16384 offset-sweep
  + 50000 low-offset) 2913-acc/60911-ref 0-hits; plain twin counts-identical
  leaks-zero. R7R1-29 byte-exact NOT fed (merge/u7 lanes out-of-wall) with
  in-wall substitute (direct gate all-b8/N/t11 + near-miss + low-offset fuzz)
  — disclosed, no sanitizer signal anywhere. No finding filed: correct.
- SOAK UPHELD: 5x120s=600s fresh seeds, 90,548,224 iters + 1,414,816 RT,
  0 crash/hang/hit/RT-mismatch (grep RT-MISMATCH|Sanitizer|runtime-error = 0).
  RT rate EXACTLY 1/64 on all 5 legs (iters/RT-ok = 64.0 each) — throughput
  dip legs 3-4 is host-load iters-only (overlapped H4 build/run, disclosed),
  rates identical. R1+R2+R3 207.2M/3.24M all-clean.
- F1-NOTE: finding set EMPTY -> NO-NEW-EVIDENCE stands; gapf1 record NOT
  re-read (wall) — disclosed, vacuous mapping same as R1/R2. Correct.
- 7 gaps disclosed complete (see §1 residuals). Verdict CLEAN-M38 justified
  AS SCOPED (triage-grade; verdict-grade rides R31; never cite
  sanitizer-r3-absent / M38-dirty / M38-round-owed / R3-verdict-graded /
  R3-closes-P0).

## 4. findings — 0 faults, 5 INFO + carry-overs

- R50-F1 INFO (sequencing, no fault): R46 "pack8? no such vehicle — rides
  Q11-CONSUME" SUPERSEDED by GAPLOG-pack8 FILED (mailbox #78 reads pack8 +
  R46 together). R46 correct in-window; pack8-fold OWED R47 triage +
  R31 verdict-grade (pack8-grade joins Q11-GRADE). Never cite pack8-none /
  pack8-absent as current.
- R50-F2 INFO (directness qualifier, no fault): R46 DUT "FOLDED-DIRECT FIRST"
  corroborated mailbox-grade HERE only (#77 full-read convergence, zero
  contradiction). Direct-verify rides R31 grant + DUT-day run. Never cite
  DUT-day-DONE / IOS-green (2 pre-flights + RUN owed).
- R50-F3 INFO-nit (taxonomy, no grade impact): pack8 battery-14 cell list —
  enumerate the 14 cells at R47/parse fold (composition shifted vs pack7:
  43B/d8/d9 now IDENT, h6 x5). Runner ALL-OK exit-0 + zero-regress stand.
- R50-F4 NEW Q-item (cheap, parent decides): u18 p33..56 skewed-T5 probe
  (skewed-freq single-period vec: lit-HUF m1=2 vs lit-RAW m1=0?) closes
  pack8 gap-2. Oracle-light 1-probe class. Rides Q15-ROUND probe half or
  standalone.
- R50-F5 carry-overs (no lane action HERE): TAIL-REGRIND TOP sole-P0
  (59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 + N4/N5/N8/F2 +
  fresh unit/twobuild under 549d27ab); R31 (P0-close + Q11-GRADE incl
  pack6d-H1/pack6e-H2/pack6f-solver/pack7-identity/pack8-T5/Q15/Q14-grade +
  R7-DIRECT + 77-pin + F3/F4 + R1/R2/R3/PINSET-DIRECT + INFO-2 + R39-F5 +
  R42..R46/A48 folds + F2-direct-verify); Q11-CONSUME narrowed (pack8
  SATISFIES T5-shape + 11/13 + battery; owed: multi-token parse + HUF
  payload + H3 + 43B-source + u18-skew + ib1-trunc + U3/PAD1 + estimator +
  per-vector-C + nSym + overflow); Q15-ROUND probe half AFTER
  REGRIND-GREEN-preferred (gap-i + F4 + F3 + Q13-1B + tc14 + R50-F4 skew
  candidate); NEXT-AUDIT (R45/R46/R31/R44 + Q15/R6/R3/DUT + exhibits +
  pack6e/6f/7/8 + ENC + estimator + A47/H44/H46 + #67..#77); A47/H44/H46
  DIRECT + #73/#75 intake + F3/F6-split + g4/g5-fix (H47 owns R45/A48/
  Q15-note + R3/pack8 + #75/#76 + R31-if-filed; merger H38..H47); publish-NO
  (P0 + emission-partial-lane-LIVE + H2/H3; B1+B5 gate); M38-commit
  parent-owed; G21 STALER-51/18 mailbox / -18 verdict-count (R30 owns;
  never cite -47/18); cleanup HELD 0-freed.
- Mailbox convergence: #77 (R45 3+1+0 + R3 + DUT) + #78 (pack8 + R46 2+1+0)
  both converge every audited row (counts, splits, P0/P1, residuals, gaps,
  G21 chain 49->50->51/18, H47-owns). #77-item-4 partially SATISFIED by R46
  (R3-fold + DUT-intake DONE); rest rides R47. No fork anywhere.

## Grade

R46 SOUND (folds faithful, 2+1+0 exact, open-30 HOLD, zero-new-rows sound,
posture correct) + pack8 SOUND-as-scoped (11/13 credible, T5 closed,
e5/h1/u18-gaps honest, 0-encodes, wall clean) + R3 SOUND M38-CLEAN (basis
verified, 7 gaps complete). 0 faults. R50-F1..F5 INFO as above. R47 + R31
own next.
