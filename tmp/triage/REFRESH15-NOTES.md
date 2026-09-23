# REFRESH15-NOTES.md — OPEN-FIXES refresh15 (M32-MERGED + R17-TRAIL-PROVEN + R9-null + Q3-legs + u30/u6w-Final + audit-R15)

Date: 2026-09-17. Folds: DECISIONS.md M32 (u29 TRAIL
MERGED 202/202 21/21 ident R1/R2-accepted, unit 888/0,
u30-excluded non-final, u6w-held) + M33 T1-T2 checkpoint
(u6w B1-narrow dec-only, baseline 933/0, c19 racer swept
+ reverted, T3-T6 PENDING) + COMPVERIFY-R17.md (M32 DUT,
TRAIL 96/96 ident PROVEN + R12CD HOLDS 0-flip frozen +
933/0 green + primes BLOCKED) + FUZZDEC-R9.md (M31 DUT,
null-delta 423->423, revert-integrity leg) + Q3-ANSWERS
(QA N-regime table + P1-UNSAFE refutes, QB untested, QC
s313 boundary, QD oracle-confirm, QE R1-accept/R2-refuse)
+ GAPLOG-u30 VERDICT Final (TC1 4025/0, merge-pending) +
GAPLOG-u31 Task-1 (HUF-frontier in-progress) + GAPLOG-u6w
FLUSH4 Final (B1-narrow mechanism-proof, merge-pending
M33) + GAPLOG-c19b FLUSH3 (B2-accept leg, Task-3 owed,
M33-excluded) + CLAIMS-AUDIT-R15 (UPHELDs + DOWNGRADEs,
M32-pending at audit time — resolved HERE) + verdict
REFRESH13-NOTES (9/21 green, ~96%, context only) +
MAILBOX tail #15 (superseded HERE) + prior OPEN-FIXES +
REFRESH14-NOTES. Fullbattery-R6: no file in allow (still
owed). COMP-R10 NOT folded (not in allow; R17 adds no R10
restatement — fold still owed). No .c read. No commits.

## Source-by-source delta

- M32 Round-20 (enc-u29 TRAIL MERGED, dec held): T1 u29
  VERDICT Final read (11:03, 7/7 pins + 219/219 sweep
  lane-decoded black-box, 5439/0, C11 clean, ident NOT
  claimed S5.9.a); dec held (lane holds REFUTED u6v hunks,
  u6w pending); pre-diff EXACTLY 8 u29 hunk headers,
  u27/u28 intact, 0 u29 refs in port; syntax-gated clean.
  T2 wholesale (cp cmp-identical 4649 lines, 14 u29 refs,
  zero merge edits). T3 build zero-warning. T4 unit 888/0
  (31 binaries = M31 869/0 +19 test-lane m31-b1-len 19/0
  u29-neutral; comp-roundtrip unchanged; NO pin covers
  trailing-short shapes = blind spot, M28-n39 class,
  test-lane follow-up; zero FAIL = no REFUSE trigger).
  T4b selftest OK. T5 202/202 ALL-PASS: 7/7 goldens x3 at
  lane-EXACT sizes (T1 n31 25B R1 / T2 n42 28B R2 / T3
  n33 28B R3 / T4 n41 27B R1 / T5 n301 29B 5B-len-esc /
  T0 n28 28B lenC0 / T9 n39 34B R9, tag 01) + determinism
  + SELF 21/21 + oracle-dec-port 21/21 + oracle-enc IDENT
  21/21 + port-dec-oracle 21/21 + e00 RAW n+6 x7 +
  V-TIER1 veto RAW19 x3 + freeze (run22 23B, u28n39 32B).
  R1/R2 legs ALL byte-ident: U29-R1ABS (separate 0x40) +
  U29-CLASS (formula-wins) merge-ACCEPTED oracle-identical.
  T6 racers: enc 11:18:21 u30 TC1 +509 lines Tasks 1/2a-c/
  5, NO Task-3/4/VERDICT -> EXCLUDED (port 0 u30 refs,
  M29-precedent selective); dec 11:06:20 u6w FLUSH4 Final
  claimed -> HELD enc-only round, next trigger with o79
  re-gate. Smoke PASS 1232/0. Close: enc == u29-final
  verbatim, dec M30 state 0 u6v, zero files kept.
- M33 Round-21 T1-T2 checkpoint (dec-u6w B1-narrow, DEC-
  ONLY, enc held u30-non-final): T1 u6w FLUSH4 Final read
  (11:09:55: narrow Task-2, real-decoder verify Task-3
  8/8 + 12/12 with V1-misfire reproduced pre / fixed
  post, no-regress delta ONLY V1 0->200, compile clean;
  SKIP-widening later-blocks-only, first-block logic-
  identical, Q1/fetch/replay untouched). Pre-diff EXACTLY
  u6v 6 add-hunks + u6w 2-hunk narrow + 1 port-newer M23
  comment. Baseline 933/0 over 34 binaries (M32-T4 888/0
  + 45 from 3 test-lane files landed 11:07-11:08 after
  M32-T4: m31-q1-skip 17/0 + m31-q1-gate 20/0 + m31-b3-
  index 8/0 + comp-roundtrip L0cap PASS). T2 RACER: lane
  dec 11:23:17 c19 B2-accept code +16 lines (GAPLOG-c19b
  outside merge allow, no FINAL known) swept by timed
  wholesale, then SURGICALLY reverted both c19 hunks
  (884B delete + 1-line restore, M26/M29 precedent):
  port dec 1767->1751 = T1 lane size, 0 lowercase-c19
  refs (2 uppercase C19 spec pins kept), residual EXACTLY
  2 c19 hunks + M23 line (re-applied post-cp, comment-
  close byte-fix verified). u6v/u6w refs 14. Enc
  untouched M32 u29 state (lane 5158 = +509 u30, Tasks
  3/4 + VERDICT still missing -> EXCLUDED). T3-T6
  PENDING (build / full-unit / selftest / proofs / smoke
  + verdict). QA P1-UNSAFE (folded HERE) challenges the
  carried Q1-as-is -> Q1-gating owed at/before T5 (see
  new).
- COMPVERIFY-R17 (M32 DUT, u29 merged; oracle 5bd4fef5
  R3-R14-identical; R14-scripts logic-verbatim 5-line
  pin-only delta, 1 sed mis-pin caught pre-verdict +
  rerun; frozen bin, ALL probes vs freeze; port_cli
  4724fc9c 92776B DIFFERS from R14 frozen 92616B = u29
  landed; no source, no commits): TRAIL-R1R2-CONFIRMED
  + R12CD-REPROVEN. Corpus 1574 (R12CD-R17 1210 + TRAIL
  grid 192 + TRAILPROOF 172 + 288 enc-only discovery).
  Build+unit gate 933/0 over 34 binaries (M31 869/0
  baseline; new green m30-shaper12cd 21/0 + veto 18/0,
  m31-b1/b3/q1 suites, m26-veto 24/0 G3-repin per R14
  ask; XFAIL 25 / XPASS 6 gate-neutral). R12CD HOLDS
  (PRE=R14-frozen M30 vs POST=R17-frozen M32): pins 15
  flips 0 + pinok/frameok/4-legs/ident 15/15 + PINSEL
  5/5 + pin BYTES 15/15 equal R14-post full-hex; vetoes
  18 flips 0 rawok/legs 18/18 (TRAIL1/TRAIL2 still port-
  RAW); e00 5 RAW n+6; sweep 1172 flips 0 + taglen frozen
  1172/1172 + legs x4 + ident 995/1172 (= R14 count) +
  nondet 0. NOT REFUTED, byte-frozen. TRAIL PROVEN:
  discovery 288 (u29 fires ONLY trailing R1/R2 on
  gapless all-long prefixes, 24/24; gap/lead/xyz silent);
  proof 172: LIVE 126 -> flips 96 RAW->COMP ident 96/96
  + fliplegs 96/96 + alllegs 126/126 + nondet 0 +
  REFUTES 0; NONFLIP 30 oracle-agrees-RAW 30/30; FREEZE
  6 flips 0 ident 6/6; BOUND R3 6 pre-COMP (u28 land)
  ident 6/6; VETO short-prefix 18 flips 0 oracle-RAW
  18/18; SPOT gap/lead+R1/R2 12 port-RAW vs oracle-COMP
  fail-safe gap legs-exact; E00 4 RAW n+6 ident (L0 out
  holds); first grid 192 flips 0 + 42 FAILSAFE (B35+
  R1..9 oracle-COMP/port-RAW = wider R3-R9 trail gap on
  wide prefixes; n24/run22+R both-RAW). Ledger: 514
  POST-COMP cells ALL dual-decode byte-exact (port-dec +
  oracle-dec), every oracle-COMP cell port-decodes exact,
  0 failures. Primes BLOCKED: r0l/r3c/x8vo + "R12EF+R13
  legs per c19" ZERO hits in READ-ALLOW (proxy only: 0
  oracle-refused POST-COMP, 0 port-undecodable oracle-
  COMP, 0 crash/nondet, R14 vetoes hold RAW; coordinator
  must supply definitions/claim-sets). Residual: trail
  R3-R9 wide/gap/lead + U25-HUF + U23-TOKREPEAT + rem<9
  + U10-CNT + Huffman + seq/text + U18-PMAX p33+ + G8;
  dec none; tests none; battery re-baseline (96 new
  trail idents). DUT=M32 frozen. NOTE: R17 ran gates as
  "M32 T3/T4 first run" (started pre-M32-close like
  audit-R15); DECISIONS M32-T3/T4/T5/T6 since closed —
  both agree green (888/0 -> 933/0 = +45 test-lane).
  Numbering: R17 IS the TRAIL census (R15/R16 numbers
  skipped/absent); next COMP = R18.
- FUZZDEC-R9 (M31 DUT = M31-reverted dec, M30 dec bytes +
  M23 comment; oracle pinned R2-R9 bit-identical; same
  pools + decfuzz_r9.py md5-identical R2-R8, stable
  seeds): PASS-WITH-KNOWN-REMAINDER null-delta. 107,520
  mutants + 2,240 valid = 109,760 pairs (~221k execs).
  Findings 423->423 IDENTICAL SET (R8-only 0, R9-only 0;
  ZA->ZA 415 e00 288/e01 49/e05 44/e09 34; REV->REV 8
  all carried e00 plen==raw; both-ok 27,787 + both-
  refused 81,550 exact standstill; DIFF 0 every shard;
  0 crash/timeout/nondet/valid/ORACLE_BAD/plen>olen).
  Repros R9R1==R8R1 + R9R2==R8R2 byte-identical. Q1/Q2
  UNTESTABLE (0 bytes in tree). Positive value = revert-
  integrity leg (423/423 byte-stable + agree cells frozen
  + 0 new = revert restored M30 dec exactly, M25-M30 enc
  churn leaks nothing into dec). Exclusion chain now
  cap+wrap-lit/decode_len+wrap-match+overlong-5B+u6v-
  refused-NULL, ALL move zero carried REV rows. Rerun
  after next dec merge (queued R10).
- Q3-ANSWERS (oracle-harness ONLY, 4975 decodes + ~35
  encodes, 0 crash/nondet): QA N-rule OPEN (p100 N=7)
  ANSWERED as content-keyed regime table (NOT fixed-N):
  per-shape (form,N,class,bit1) over 9 shapes (R8R1/s01
  low2 N=1 {01,10}; runs100/ab100 bit0 N=2 bit1-FREE;
  sparse128 bit0 N=1; period4 bit0 N=4; abc100/mix128
  bit0 N=3 pinned L1-3; p100/128/150/200 low2 N=7
  {01,10}; period16 low2 N=7 {11}-ALL; period12
  STRUCTURED non-count). Key bytes 51B-09 transplant-
  proven both directions: regime JOINTLY by L0[8]
  (dominant) + L0[4,5,6]; runs100-context L0[8]-low3
  COMPLETE (N=2 iff {0,1,4}; N=1 iff {2,3,5,6}; DEAD
  iff 7); same L0[8]=00 => N=2 (runs100-ctx) vs N=1
  (R8R1-ctx) = NO clean factorization, 2x2 joint table,
  full key OPEN. P1-UNSAFE (must fix impl guidance):
  P1 (i) tag-11 universal REFUTED (runs100 11-tags ok;
  p16 REQUIRES 11; abc/mix 11 native); P1 (ii) shape-
  gated N=1 REFUTED (runs100/ab100 match the gate but
  are bit0/N=2 — port would refuse VALID Apple blobs);
  P1 A2/A3/A4-A6 s01-context-only; fail-closed: do NOT
  apply P1 (i)/(ii) outside s01-exact L0; same caveat
  59B/75B N=2; idx parse MUST use 8B for ib>=5 (35
  bits; 4B corrupts L6/L7). Still OPEN: full L0-key
  (4D+), mechanism, abc-pin basis, p12 rule, non-51B
  multi-context. QB narrow skip-iff-unused UNTESTED
  (capped, LOW-VALUE stands; closed as untestable-in-
  budget). QC s313-maxlen ANSWERED: exact s313 refused
  all 4 algs (R5 CONFIRMED); boundary u32 > 0xFFFFFFF6
  (knife-edge F6-ok/F7-ref; gate = u32+9 wraps); below
  edge ACCEPT + full-ds clamp 16777216B; extra!=FF /
  tok!=07 / small-u32 refused; ds=64 wrap refused;
  accepted-giant == port over-accept shape => over-
  accept is exactly top slice (0xFFFFFFF6,0xFFFFFFFF];
  REFINES S3.10 (FD/FB refuse without +2 wrap). QD
  u6p-suspect + M23 CONFIRMED oracle-side (refuse top-
  slice, clamp below; u6p direction correct; M23 = u32
  gate this shape outpos=1; outpos-shift followup;
  port-close owed R6). QE E2b-R1/R2 ANSWERED: R1 modes-
  0x40 ACCEPTS SAME-output on F5/LR/R=1/R=2; R2 modes-
  0x80 REFUSES everywhere (also 0xC0); LR->00 refused
  (40-native strict); 0x40 LENIENT (skips off20 len-hi:
  F5 off20 {00,01,03,04,05} SAME-ok under 40 vs {04,05}
  under 00); trailing-len structural maps (F5 off18/LR
  off17 any-change ref; F5 off19 only 15-ok modes00
  DIFF ret=39; LR off15 cf-ok; LR off18 {00,04}-ok);
  oracle EMITS modes-00 never 40/80 for (32,3,R) R=1..4
  (tok 07 c0 16 0R, hex per R); guidance: emit 0x40
  freely (oracle-identical), NEVER 0x80, port decoding
  0x40-input must skip len-hi check. QF NONE in-wall.
  NO-CONTRADICTION note (recorded, not a finding): QE
  "R2 0x80 REFUSES" = modes-FIELD value 0x80, while M32
  T2 "R2 IDENT" = trailing-R==2 emission with TOKEN
  byte 0x80 (modes 0x00/0x40) — different fields; M32
  T5 21/21 IDENT + R17 96/96 IDENT stand. QE "oracle
  emits 00" vs "emit 40 freely" = accepted-style (SAME-
  output), not byte-claim.
- GAPLOG-u30 VERDICT Final (SHAPE-R-TC1 LIVE, merge-
  pending): u21-live (run0 r in {1,2} + interior r==1
  non-adjacent, >=1 live short) + trailing R[1,9] +
  u29-verbatim small-R term (0x40/0x80/ZERO-len + u28
  0xC0+[R-3]) at 1/5/9. 6/6 golden pins (C1-C6 x3 sels,
  full-golden memcmp, layout/want/priors/emit/seam/tag/
  framing/C2-C6/TIER/walk/lane-decode/determinism/cap
  pins, e00 RAW) + 123/123 sweep flips (180 cells: 123
  flips / 39 TIER-vetoes / 18 shape-vetoes = litc11 HUF
  exact-count; every flip priors==0 + tag01 + seam==emit
  + walk==n + lane-decode exact; every veto want==TIER
  relation) + 8 veto pins (V-exact/V-u29/V-R10/V-
  interior2/V-adj/V-blocked/V-tier2/V-allshort) =
  4025/0 lane checks (round-2; round-1 9 fails = probe-
  side L0-golden level bug, zero code touched). C11
  -Wall -Wextra clean; scratch deleted; ident NOT
  claimed S5.9.a (U29-R1ABS/U29-CLASS inherit — now
  PROVEN via M32/R17, see closes). Freeze: all priors
  byte-EXACT (u29 T0-T9 + u27A1/B + u21/u23 cells +
  u19n24 + u28n39 + run22 + altAB + aaba100 + p9n100 +
  o53/o79/sliver e00 + enc0/enc1/bare+e02) + u30_want==0
  on EVERY prior cell. Gaps: interior-r2/adjacent-live +
  term combos; blocked-live + trailing (rem<9); R>=10/
  HUF trailing; k>10/lit-HUF + e00-E1; seq/text; U23-
  TOKREPEAT + rem<9 analogs (sibling); U19-REP1/U19-L9S/
  U12-L1VIS/R-002; p33+ U18-PMAX. Sub-bucket counts
  UNMEASURED (R5 absent in-wall, 18189 M22-stale; R6
  owed).
- GAPLOG-u31 Task-1 IN-PROGRESS (HUF-R1 frontier probe,
  first flush): R5 18189 M22-stale, DIVERGENCE absent in-
  wall (u30 precedent); triage14 residual adopted; in-
  wall lit-HUF FAILSAFE counts (vetoes LITHUF/TRAIL2 x3,
  sweep failsafe 48/987, E-e00 COMP87 gap); u30 R8 litc11
  veto = minimal lit-HUF boundary. NEXT: SPEC HUF + Q18
  + trivial-HUF + P1/Q3 + h + DECISIONS, then SMALLEST
  decoder-provable HUF shape or HONEST negative.
- GAPLOG-u6w FLUSH4 Final (B1-narrow rework, merge-pending
  M33): FLUSH1 intake (M31 T5 + u6v hunks + P1-ANSWERS;
  misfire = later-block no-pre-emit D-B5 layout outside
  P1 single-block evidence; narrow = B1 first-block-only
  via is_first_block param). FLUSH2 narrow applied (gate
  param + SKIP when 0 + call threads pos==0; syntax
  green). FLUSH3 real-decoder verify ALL-OK (transient
  harness rm after; black-box POST 8/8: V1 o79-analog
  2-block 200 zeros exact = M31 regression FIXED, V8
  later-control 200 exact, V2/V7 single-L0 exact, V3
  ZA-out refuse 0 = reject leg FIRES, V4 ZA-in refuse 0
  replay C18, V5/V6 Huffman/Q1 stage; black-box PRE: V1
  rc=0 MISFIRE REPRODUCED, V2-V8 identical; gate-level
  12/12). FLUSH4 FINAL (no-regress delta ONLY V1 0->200;
  first-block path inert; Q1/fetch/replay untouched
  2-hunk diff; compile zero warnings). Gaps unchanged:
  accept-leg oracle-GAP, multi-block-first coverage
  unprobed, true o79 never run (small-analog mechanism
  proof only). QA (folded HERE) adds: Q1-as-is UNSAFE
  outside s01 (tag-11 REFUTED, N=1-gate REFUTED) — Q1
  family-gating owed before/at M33 T5.
- GAPLOG-c19b FLUSH1-3 (B2-accept leg, IN-PROGRESS, M33-
  excluded): FLUSH1 intake (19b rows + B2 ranges/all-
  accept + audit-R15 respect + R14 via triage + u6w
  freeze; rework rule ACCEPT-more-never-refuse; Q1 NOT
  my lane). FLUSH2 leg implemented: exhaustive dec.c
  audit (1751 lines) finds EXACTLY ONE data-value
  refusal (u6q 5B-overlong u<=254 FAIL; Q1/B1 frozen);
  spec arbitration S3.10 decode-through (no over-long
  refusal clause; lane inference, S3.9/Q17 precedent =
  MUST-accept grammar-legal); 2 c19 hunks (NEW accept
  predicate region + 1-line wire `&& accept==0`, u6q
  lines lexically intact; accept-only by construction;
  u6v/u6w untouched). FLUSH3 resume (storm retry, 100%
  reuse, persist-check 1767 = 1751+16 all intact) + Task-
  1 close + R17 respect (dec-side accept-only touches
  none of R17 surface). NEXT: Task-3 harness (white-box
  decode_len sweep PRE vs POST + 4 black-box vectors
  c19-flip / o79-multi / zaout-refuse / normal; PRE =
  scripted 1-line reverse; scratch rm after) + Task-4/5
  + VERDICT. NOTE: R14 file path guessed MISSED (ENOENT;
  facts via OPEN-FIXES/REFRESH14 allowed) — no action.
- CLAIMS-AUDIT-R15 FOLDED (adversarial rigor, M32 T3-T6
  PENDING at audit time — storm checkpoint): Task-1
  E2b/E2c-untouched-by-u29 UPHELD (structural: want-arm
  LAST + seam else-route + terminator untouched +
  disjointness both directions lane-proven; comp_keep
  TIER-1+2+Q18 + trivial HUF->0; R1/R2 accept ASSUMED
  correctly unclaimed — no Q3 covers terminator, spec-Q3
  is decoder layout, RSW2 R2 = R3..R9 not R==2, U21-LIT2
  no-transfer; R2 weak assumption, R1 double-labeled).
  Task-2 u29 7/7+219/219 UPHELD as scoped lane-final
  (M31 lesson half-(a) REAL-decoder MET 240 emissions
  exact + spec-pinned legs; half-(b) oracle-cross NOT
  MET by wall design — sibling shares S1.4/S4.4/S5.3.a
  reading, proves self-consistency; scoping honest;
  refutation ladder ordered 1-6; M32 T5 = arena).
  Task-3 refresh14 7 closes: (1)(3)(4)(5) UPHELD; (6)
  UPHELD-with-staleness (M32 unmeasured — RESOLVED HERE:
  M32 T4 888/0 + R17 933/0); (7) UPHELD-but-stale-
  understated (u29 Final+merged — RESOLVED HERE); (2)
  DOWNGRADED close->VERDICT-RECORDED (Q1-evidence STANDS
  oracle-grade / Q1-code UNPROVEN never-executed + B1-
  shaped tag-11/multi-block exposure + u6w keeps-Q1-as-
  is carries it — CARRIED + STRENGTHENED HERE by QA
  P1-UNSAFE refutations). B1-refuted leg SOLID
  (DECISIONS-text-only per M17/M28 precedent; o79-guard
  re-checks). Task-4 R12CD-durability UPHELD as
  reasoning (dec untouched + enc additive-last + u27-
  intact + stricter-decoder implication) with grade
  PROVEN->ARGUMENT until T4/R15 — RESOLVED HERE (M32 T4
  + R17 0-flip re-census = re-PROVEN on HEAD). Task-5
  weakest claim = P1 SAFE (i) tag-11 universal (broadest
  scope, narrowest evidence, Q1 shape-UNGATED, u6w keeps
  as-is) + refutation experiment (pass-0 scan + pass-1
  forge <100 decodes) — SUPERSEDED HERE by QA (broader:
  tag-11 REFUTED + N=1-gate REFUTED + s01-scoping rule;
  verdict rule FIRES: Q1 (i) family-gated to s01-exact
  or dropped; u6w must gate Q1 before merge). Gaps list
  adopted into reruns (M32 T3-T6 now CLOSED; tag-11
  probe now ANSWERED; R1/R2 legs now MEASURED).
- Verdict REFRESH13-NOTES (context, verdict lane owns):
  9/21 hard-GREEN (G2 GO 888/0), ~96% (dec ~98 / enc
  ~90-91 / verif ~93 / publ ~52-54); blockers ranked
  (u6w merge + R15 + R6 + pins + s313 + wrap + u30 +
  models + two-build + batch); cheapest closes (pins >
  s313 > u6w-merge > R15 > R6 > wrap > R10); reds 12;
  in-flight u6w/u30/c19/Q3/R17/R6. §2/§3/§4 stale
  (refresh12-basis, rewrite owed). Triage does NOT re-
  derive percent.
- MAILBOX tail #15: M31-refused + M32 T1-T2 checkpoint
  (T3-T6 PENDING) + COMP-R14 §1-§2 + P1-ANSWERS + R5/R8
  fold — all SUPERSEDED HERE (M32 closed, R17/R9/Q3/
  audit folded, u6w Final, u30 Final).

## Counts

- Closed this refresh15: 11 (M32 CLOSED-MERGED u29 TRAIL
  202/202 21/21 ident R1/R2-accepted; u29 UPGRADED
  compverify-grade PROVEN R1/R2-scoped; COMP-R17 leg
  TRAIL-R1R2-CONFIRMED + R12CD-REPROVEN 96/96 + 0-flip
  freeze + 933/0; R12CD durability RESTORED PROVEN-on-
  HEAD; FUZZDEC-R9 leg null-delta 423->423 + revert-
  integrity; Q3 legs FOLDED QA-regime + P1-UNSAFE +
  QC-s313 + QD-confirm + QE-modes; u6w B1-narrow LANDED
  Final merge-pending M33 (Q1-gating owed); u30 TC1
  LANDED Final merge-pending 4025/0; audit-R15 FOLDED
  UPHELDs + DOWNGRADE-resolutions; G2 gate GREEN 888/0
  -> 933/0; test-lane suites LANDED m31-b1-len 19/0 +
  m30-shaper12cd 21/0+18/0 + m31-q1/b3 17/0+20/0+8/0
  with q1-gate REVIEW owed) + R17 drift-confined (1574
  cells, 514/514 legs, 0 refutes, DUT=M32 frozen) +
  MAILBOX-#15 SUPERSEDED.
- New/updated this refresh15: u6w-Q1-gating row (dec lane,
  QA REFUTES tag-11 universal + N=1-gate; Q1 (i)/(ii)
  s01-scope-or-drop before/at M33 T5; tag-11 legs
  mandatory; q1-gate pin review) + u30 TC1 merge-pending
  row (enc lane FINAL, next merge; R1/R2 inherit now
  PROVEN) + u31 HUF-frontier row (enc lane Task-1,
  smallest-shape-or-negative) + c19b B2-accept row (dec
  lane FLUSH3, Task-3 + VERDICT owed; M33-excluded) +
  wider-trail gap row (R3-R9/gap/lead fail-safe OPEN,
  R17 SPOT-12 + FAILSAFE-42) + N-regime-table row (QA
  ANSWERED-as-table; full key + mechanism + p12 + abc-
  pin + multi-context OPEN; idx-8B rule) + s313 oracle-
  answered row (QC boundary + QD confirm; port-close
  owed R6; outpos-shift followup) + QE modes-leg row
  (R1-0x40 lenient ACCEPT / R2-0x80 REFUSE / emit-00;
  0x40-decode skip-leniency dec followup; M32-no-
  contradiction recorded) + primes-BLOCKED row (need
  coordinator definitions) + R15-bundle rollover (R6
  post-M32 + COMP-R18 + R10-fold still owed + R10-fuzz
  + wrap-probe + M12 + o79-guard + pins + C-NEW1) +
  #53/#58 tension STANDS (R17 also no wrap rerun).
- Open: 18 (was 16: +2 merge-pending u30-enc + u6w-dec;
  u29-wiring inside E1 now PROVEN-scoped; R14->R15): 3
  P1 (REV-e00-8 + ZA-mut-415, R9 byte-stable, u6w Final
  merge-pending BUT Q1 QA-challenged + c19b in-progress;
  s313 oracle-answered port-close-owed); encoder docket
  4 (E1-remainder + E2c-veto-live held + E-B2-general +
  ENC-PARITY; E2a out, u21/u23/u24/u26/u27/u28/u29 out,
  TOKREPEAT out, u25-35B out, E2b out, F5/bandext-moves
  out, R1/R2 out); 0 test-pins red (933/0; q1-gate
  review owed, not red); 2 merge-pending (u30 TC1 Final
  + u6w B1-narrow M33 T3-T6 pending); 1 rerun bundle
  (R15); models lump (R-002/R-100/Q26/U9-beyond/U15-
  G4LONG/G8/R-015-mech/R-116/dup-slot/S4.4-C-NEW1/
  U25-HUF/j==0/U27-REM9-live/g2b-reverse/rem<9-analogs/
  U23-TOKREPEAT-watch/wider-trail/N-regime-key/tag-11-
  REFUTED/QE-modes/U30-gaps/U31-HUF-frontier; R12C/D
  closed, F5-moves reclassified, OVH/LENORD refuted,
  TOKREPEAT done, E2c-floor live, U29-R1ABS/CLASS
  CLOSED-out, u6v-B1 refuted out, QB-closed-untestable
  out); batch-7.

## Ranking rationale (hunt TOP Q1-gated round; encoder E1-remainder u30-pending; R17 done; gate green)
Decoder holds TOP, upgraded from code-refused to Q1-
gated: M32/R17/R9 prove the ENC-side round clean (u29
PROVEN-scoped, R12CD frozen, revert byte-stable), but QA
REFUTES the tag-11 universal + shape-gated N=1 that u6v-
Q1 (carried as-is into u6w) depends on — the audit-R15
weakest-claim verdict rule FIRES. u6w B1-narrow itself is
mechanism-PROVEN (PRE misfire reproduced, POST fixed,
delta-only-V1) and M33 T1-T2 is checkpointed, but Q1 (i)/
(ii) must be family-gated to s01-exact L0 (or dropped)
before/at M33 T5, with tag-11-shape legs (runs100/p16/
abc-shape analogs) + true-o79 79B/62880B self+cross legs
(u6w lane ran small-analog only). No dec merge M26-M33-
pending (seven rounds + checkpoint; e00/ZA re-frozen row-
ident R11+R12+R13+R14, R9 byte-stable R8->R9). REV-8 +
ZA-415 persist R9; exclusions cap+wrap+overlong+u6v-NULL
silent, slack 2/417 closed. c19b B2-accept leg is the
second dec lane (FLUSH3, accept-only, Task-3 + VERDICT
owed; M33-excluded, next-dec candidate). s313 moves to
cheapest dec close (QC boundary + QD confirm oracle-side;
port-close owed R6, standalone or folded). #53/#58 forged-
vector stays merge-proof-only (R17 also no wrap rerun —
tension STANDS).
Encoder second, docket = E1-remainder + E2c-live: u29
TRAIL compverify-PROVEN R1/R2-scoped (M32 202/202 21/21
ident + R17 96/96 ident 96/96 legs 0 refutes + R12CD-
holds 0-flip + QE R1-lenient leg; U29-R1ABS/CLASS
CLOSED-out; discovery proves narrow fire: ONLY R1/R2 on
gapless all-long prefixes). E2b stays CLOSED (audit-R15
structural untouched UPHELD + R17 freeze legs); E2c veto
live HELD (R14 row-ident + audit structural; R17 adds no
E2c sweep — re-census owed R6). u30 SHAPE-R-TC1 Final
merge-pending (4025/0, 6/6 pins + 123/123 flips lane-
decoded, freeze holds; R1/R2 inherit now PROVEN) — next
enc merge. u31 HUF-R1 frontier Task-1 (smallest-shape-or-
negative). Wider trail (R3-R9/gap/lead, R17 SPOT-12 +
FAILSAFE-42, fail-safe OPEN) is the measured remainder
after pure + TC1 lanes. E1 net unmeasured until R6 post-
M32 (shrinks u23+u27+u29, grows g2b only). E-B2 seq/text
(Huffman packer + scheduler) stays structural remainder.
Proof bundle third (R6 re-baseline + COMP-R18 + R10-fold
+ R10-fuzz + wrap-probe + M12 + o79-guard + pins + C-NEW1
+ primes-defs; unit 933/0 GREEN, 0 pin rows red, q1-gate
review owed). Models fourth (C11 closed; +N-regime-key/
tag-11-REFUTED/QE-modes/U30-gaps/U31-frontier, U29-labels
closed out, QB closed-untestable out). Perf/docs batch
last.
Re-rank u29/u30/u6w/c19b: u29 = CLOSED-PROVEN
compverify-grade R1/R2-scoped (merge + independent R17 +
QE legs; strongest encoder close alongside E2b/u27);
u30 = LANDED-FINAL merge-pending (TC1 4025/0; next enc
merge with R1/R2 already proven beneath it); u6w =
LANDED-FINAL merge-pending Q1-gated (B1 PROVEN-narrow,
Q1 QA-challenged — TOP priority gate before T5); c19b =
IN-PROGRESS FLUSH3 (B2-accept leg, Task-3 + VERDICT owed;
next-dec candidate after u6w).

## Reruns owed (verify lanes, not triage)

1. Fullbattery-R6 post-M32, re-baselined (E1 drop incl
   u23+u27+u29 + 96 trail idents + E2b-459 ident count +
   E2c-120 ident count + R12CD counts + g2b E1 growth +
   s313 port-close confirm (QC boundary + QD confirm) +
   E2a ceiling hold; decode-0 must hold; R5 DUT=M22
   8x-stale).
2. COMP-R18 next census on post-u30/u6w DUT (TC1 flips
   byte-ident vs LIVE oracle? R-class legs? Q1-gated
   dec legs? 0 other rows move vs R17 DUT=M32 frozen?).
   NOTE: R17 IS the TRAIL census (R15/R16 numbers
   skipped/absent); R18 is next.
3. COMP-R10 fold (implied ran; u23 census compverify-
   grade; cite nothing beyond R11/R12/R13/R14/R17
   restatements until folded; verdict10 graded R10
   direct — triage still owes fold for the label).
4. FUZZDEC-R10 post-next-dec-merge (no dec merge
   M26-M33-pending; Q1/Q2 flips? zero new rows? same
   pools + frozen pair + pinned oracle; R9R1/R9R2
   regression; R9 DUT=M31-reverted null-delta baseline).
5. Adv-s313 port-close confirm on post-M23 binary (QC
   u32>0xFFFFFFF6 boundary + QD oracle-confirm; cheapest
   Adv close; standalone or folded into R6; outpos-shift
   followup flagged).
6. Wrap-probe rerun with updated offsets (79B 3-block
   frames) + oracle cross-legs (closes #53 forged-vector
   + #58 u6r legs beyond merge-proof).
7. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
8. R-R15 discriminating cell (§G-2) + R-116 dual-fault
   battery (NO wrap-adjacent shapes until C-NEW1 ruled).
9. D-B7 positive boundary probe (audit #14) + Huffman-emit
   cell + oracle cross-decode (audit #28) + Q26 collision
   cell + F §2 MTF vector + A2 quiet-rig rerun + Linux
   LSan/ASan (all still owed).
10. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP
    non-ident, R12+R13+R14+R17 add zero; R17 discovery
    gap/lead/xyz families silent) + u21/u23 rem<9
    analogs (sibling-owned; u23 n29 golden needs re-proof
    if gated; u27 carries its own U27-REM9 live).
11. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery) + D-G1..D-G4 coordinator
    application to SPECFINAL-v2 + Q1 family-gating rule
    (QA P1-UNSAFE: (i)/(ii) s01-scoped or dropped;
    coordinator-owned).
12. o79-leg guard (M31 lesson): multi-block L0 legs
    (self + oracle-cross on TRUE o79 79B/62880B — u6w
    lane ran small-analog only) mandatory for every dec
    merge; M31 T5 pin = regression gate; M33 T5 must run
    it + tag-11-shape legs (QA).
13. Primes definitions (coordinator): r0l/r3c/x8vo shape
    bytes or claim-set pointer (+ "R12EF+R13 legs per
    c19" pointer); R17 re-check BLOCKED without them.
14. Tag-11/idx followups: m31-q1-gate 20/0 pin review
    (test lane: s01-scope pins, must not bake the
    REFUTED universal) + idx-8B rule check for N-rule
    consumers (ib>=5 needs 8B; lane-owned).
15. Lane finals: c19b Task-3 + Task-4/5 + VERDICT (dec
    lane; merge after u6w) + u31 smallest-HUF-shape-or-
    negative (enc lane; SPEC HUF + Q18 + P1/Q3 read).
16. Trailing-short unit/battery pins (test lane): pin-able
    NOW vs M32 202/202 + R17 96/96 (closes M32-T4 blind
    gate; cheapest close overall).

## Staleness traps avoided

- R5 counts (E1 18189 / E2b 459 / E2c 120) are M22-DUT:
  HEAD has u21+u22+u6q+u23+u24+u26+u28+u27+u29. E2b-459 is
  RESOLVED (R13 + R14 + R17-freeze holds); never cite E2b
  as open. E1/E2c counts unmeasured (R6 owed).
- R12CD 129/185 ident is M30-DUT (COMP-R14): 56 non-
  ident are both-valid style deltas (legs exact), never
  defects. R17 HOLDS (0 flips, pin bytes frozen, ident
  995/1172 = R14 count). 48/987 failsafe = known-gate
  vetoes.
- "n39 35B oracle pin" stays REFUTED (live oracle 32B;
  R13+R14 port==oracle full-hex ident; R17 freeze holds).
- F5/bandext "moves" are IDENTITIES post-M29 (F5 x3
  COMP32 ident + bandext kept 64/64 ident leg-closed;
  R14 + R17-freeze hold); never cite as E2b->E1 growth.
  Only g2b reverse remains a both-valid move.
- "badkept=40" is a stale E2c-model label (oracle agrees
  byte-exact all 40). Kept-COMP leg closure 64/64 (R14
  holds, R17 freeze holds).
- E2c veto live on HEAD (R14 sweep/bandext row-ident,
  VETOEXACT holds; audit-R15 structural untouched
  UPHELD); R17 ran NO E2c sweep — the 120-cell battery
  ident count is NOT yet measured (R6 owed).
- u27 R12CD is compverify-PROVEN on HEAD (R14 15/15 +
  185/185 + 987/987 + R17 0-flip re-census); cite as
  compverify-grade, not merge-grade.
- u29 TRAIL is compverify-PROVEN R1/R2-scoped (M32 21/21
  ident + R17 96/96 ident + QE R1-lenient leg); wider
  trail (R3-R9/gap/lead) is fail-safe OPEN, never cite
  as proven. U29-R1ABS/U29-CLASS are CLOSED-out (merge-
  ACCEPTED + R17 IDENT), never cite as open labels.
- QE "R2 0x80 REFUSES" (modes FIELD) does NOT contradict
  M32 "T2 R2 IDENT" (trailing-R==2, TOKEN byte 0x80,
  modes 0x00/0x40) — different fields. Never cite QE as
  refuting u29-R2.
- u23 Task-3 "u21 n25 26B EXACT" golden stays stale
  (25B post-u24 by design); R14 + R17-freeze hold row-
  ident.
- COMP-R10 numbers must NOT be cited beyond R11/R12/
  R13/R14/R17 restatements until the R10 fold lands.
- Unit gate: M31 869/0 -> M32 888/0 (31 binaries) ->
  933/0 (34 binaries, R17 + M33-baseline). No open pin
  row. Gate is green, not green-pending-flip. Trailing-
  short shapes have NO pin (blind spot, now pin-able).
  m31-q1-gate pins need s01-scope REVIEW (QA refuted the
  universal they may assert) — green, not red.
- u6v as-landed is REFUSED (B1 o79-misfire dec-side);
  never cite landed B1 as live. u6w B1-narrow is Final
  merge-pending (M33 T1-T2, T3-T6 pending). Q1 e00-8 map
  is code-level-only (never ran on binary) AND now QA-
  challenged outside s01 (tag-11 + N=1-gate REFUTED) —
  never cite Q1-as-is as safe beyond s01-exact L0.
  ZA-415 accept leg is oracle-GAP on the B1 side (c19b
  B2-accept leg in progress, Task-3 owed). Rework +
  o79-true legs + tag-11 legs owed.
- Adv-s313 is oracle-ANSWERED (QC boundary + QD confirm),
  port-close OWED (R6). Do not cite as closed-on-HEAD or
  open-on-oracle.
- #53/#58 tension STANDS (R17 covers R12CD-R17 + TRAIL
  grid + TRAILPROOF + discovery only — wrap probes NOT
  rerun). Merge-proof T6 7/7 only.
- Dec: no dec merge M26-M33-pending (e00/ZA re-frozen row-
  ident R11+R12+R13+R14, R9 byte-stable R8->R9); u6t/u6u
  zero-code Finals per merge T1; u6v Final REFUSED+
  reverted (zero u6v bytes in tree); u6w Final checkpoint
  M33 T1-T2 (T3-T6 pending); c19b swept + reverted at M33
  T2 (zero c19 bytes in tree). P1-ANSWERS unfolded by
  triage (not in allow; cite via u6v/u6w/Q3 only).
- u30 is LANDED Final (4025/0, merge-pending). Never cite
  TC1 as live/proven until merge + COMP-R18. u31 is Task-
  1 in-progress (no shape picked). c19b is FLUSH3 in-
  progress (no VERDICT).
- R17 IS the TRAIL census (R15/R16 numbers skipped).
  Never cite "COMP-R15" as ran; next COMP = R18. R17 DUT
  = M32 frozen.
- QB narrow skip-iff-unused is CLOSED-UNTESTABLE (capped,
  LOW-VALUE); never cite as open research.
- Primes (r0l/r3c/x8vo, R12EF/R13-legs-per-c19) are
  UNDEFINED in-wall (R17 BLOCKED); never cite proxy as
  confirmation.
