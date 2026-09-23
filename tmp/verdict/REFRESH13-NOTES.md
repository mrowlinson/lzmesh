# REFRESH13-NOTES.md — verdict refresh13 checkpoint log (M32-MERGED + M31-standing + R9 + R14 + u6w-Final)

Task: refresh VERDICT-DRAFT.md gates section on M32 MERGED + M31 refusal
standing + FUZZDEC-R9 null-delta + AUDIT-R15 + TRIAGE-REFRESH14 + u6w Final
+ u30/c19/Q3/R17/R6 in flight; re-grade all 21 gates + wall/iOS;
re-derive percent-complete; name cheapest next closes.
Wall: read_file ONLY on allowed lanes. NEVER base search. NO main LZMESH,
NO evidence, NO .c files. Writes: ONLY this file +
tmp/verdict/VERDICT-DRAFT.md gates section (header + OVERALL + §1 table).
§2/§3/§4 left refresh12-basis (stale vs M31/M32/R14/R9/u6w — full rewrite
owed next round). No commits.

## Flush 1 (reads — task 1)

- DECISIONS.md tail read direct: M31 REFUSED+reverted (dec-u6v P1 Q1+Q2:
  wholesale 1741 lines -> unit FAILED comp-roundtrip L0cap n=62880
  decode=0 -> exact 6-hunk reverse, 1515 lines = M30 size, 0 u6v refs,
  M23 comment intact; T5 B1-misfire proof: merged zeros-62880 e00 port
  enc 79B rc=0, port-dec-port79 rc=10 REFUSED 0B, SAME 79B via oracle
  rc=0 62880B EXACT — dec-side defect, multi-block-L0 later-block shape,
  controls pass single-L0 + run22; enc HELD non-final u29 Task-2c; T6
  re-gate unit 869/0 FULLY GREEN 30 binaries — test lane repinned
  m26-shaper12b-veto 24/0 + m21-wrap-split 8/0 post-M30, M30 3 FAILs
  gone; selftest OK; smoke PASS; e00/ZA binary proof NOT RUN blocked
  by refusal). M32 MERGED enc-u29 SHAPE-R-TRAIL (wholesale cp
  cmp-identical 4649 lines, 14 u29 refs, 0 u30, zero merge edits;
  pre-diff EXACTLY 8 u29 hunk headers, u27/u28 intact; T3 build zero
  warnings; T4 unit direct all 31 binaries 888/0 — M31 869/0 +19 =
  test-lane m31-b1-len 19/0 landed 11:05 u29-neutral, comp-roundtrip
  unchanged, NO unit pin covers trailing-short shapes = blind spot
  same class as M28 n39 note, test-lane follow-up suggested, zero
  FAIL = no REFUSE trigger; T4b selftest OK; T5 202/202 ALL-PASS: 7/7
  goldens x e01/e05/e09 lane-EXACT sizes (T1 n31 25B R1 / T2 n42 28B
  R2 / T3 n33 28B R3 / T4 n41 27B R1 / T5 n301 29B 5B-len-esc / T0 n28
  28B lenC0 / T9 n39 34B R9, tag 01) + determinism + SELF 21/21 +
  oracle-dec-port 21/21 + oracle-enc byte-IDENT 21/21 + port-dec-oracle
  21/21 + e00 RAW n+6 x7 + V-TIER1 veto RAW19 x3 + freeze spots run22
  23B + u28n39 32B, oracle live; R1/R2 legs all byte-ident:
  U29-R1ABS + U29-CLASS merge-ACCEPTED oracle-identical; T6 racers:
  lane enc 11:18:21 u30 SHAPE-R-TC1 +509 lines Tasks 1/2a-c/5, NO
  Task 3/4/VERDICT -> non-final EXCLUDED, port 0 u30 refs; lane dec
  11:06:20 u6w B1-narrow FLUSH4 Final claimed -> HELD enc-only round,
  next-round trigger with M31-mandated o79 re-gate; smoke PASS 1232/0;
  close enc == u29-final verbatim, dec M30 state 0 u6v, zero files
  kept, no commits).
- FUZZDEC-R9.md read direct: PASS-WITH-KNOWN-REMAINDER null-delta.
  DUT round9/bin/port_cli.frozen 58081187 (M31-reverted; differs from
  R8 beef761f by M25-M30 enc landings, dec-immaterial); oracle
  5bd4fef5 BIT-IDENTICAL R2-R9. Campaign: 107,520 mutants + 2,240
  valid = 109,760 pairs, ~221k execs, 967.5s wall. Findings 423->423
  IDENTICAL SET (R8-only 0, R9-only 0; ZA->ZA 415 with e00 288 / e01
  49 / e05 44 / e09 34; REV->REV 8 all carried e00 plen==raw;
  both-ok-equal 27,787 + both-refused 81,550 exact standstill; DIFF 0
  every shard; 0 crash/timeout/nondet/valid-row/ORACLE_BAD/plen>olen).
  Repros R9R1==R8R1 + R9R2==R8R2 byte-identical. Q1/Q2 gates UNTESTABLE
  (0 bytes in tree); revert-integrity leg = positive value (423/423
  byte-stable + agree cells frozen + 0 new rows = revert restored M30
  dec exactly, M25-M30 enc churn leaks nothing into dec). Exclusion
  chain: cap + wrap-lit/decode_len + wrap-match + overlong-5B +
  u6v-refused-NULL, ALL move zero carried REV rows. Lane action: P1
  pair (REV-C21-gap + ZA non-slack bulk, u6v-rework per M31 T5/T6) +
  rerun-after-next-dec-merge.
- Triage REFRESH14-NOTES.md read direct: folds M31 + COMP-R14 + u6v
  FINAL + u29 Tasks-1-2c + u27/u28 headers + CLAIMS-R4. Closed 7 (M31
  CLOSED-REFUSED o79-misfire 1741->1515; u6v SPLIT-VERDICT B1-refuted/
  Q1-unrefuted/B2-B3-stand; COMP-R14 leg R12CD-CONFIRMED; u27 UPGRADED
  compverify-grade PROVEN; m26-3pin CLOSED-FIXED 24/0 + m21-wrap 8/0;
  G2 GREEN 869/0 fully; u29 PROGRESSED wiring) + CLAIMS-R4 FOLDED
  (44/18/12, #62/#64-#67 graded, #68/#69 LANE-ONLY) + R14
  drift-confined (29/29 row-ident, 185 flips + 987 frozen, 0 regress,
  DUT=M30). COMP-R14 detail second-hand (M30 DUT, oracle R3-R13
  identical, PRE=R13-frozen: pins 15/15 flips+pinok+frameok+legs+ident
  + PHEX + PINSEL 5/5; vetoes 18 flips 0 rawok/legs 18/18, oracle RAW
  12/18 + oracle COMP LITHUF/TRAIL2 x3 legs-exact fail-safe; E00 5/5;
  sweep e05 1172 flips EXACTLY 185 ALL RAW->COMP wide&&rlast>=10
  185/185 BADFLIP 0 legs 185/185 ident 129/185 with 56 both-valid
  19+37 legs-exact; NONFLIP 987 PREBYTES 987/987 + 121 pre-existing
  style nonident; FAILSAFE 48/987; 0 crash/nondet; 29/29 row-identical
  COMP 130 self 130/130 ident 166 legs 175/175; E2b CLOSED holds, E2c
  fully live; unit 827/3 at runtime = pre-M31-repin). New: u6v-rework
  row + u29 TRAIL-wiring row (SUPERSEDED HERE by M32 merge) + R12CD
  style census 56/185 + R14-bundle rollover + #53/#58 STANDS. Open 16
  (was 17): 3 P1 code-refused-round (REV-e00-8 + ZA-415 + s313) +
  encoder docket 4 + 0 pins + 0 merge-pending + rerun bundle R14 +
  models lump (+U29-R1ABS/CLASS, u6v-B1-refuted out) + batch-7. Reruns
  1-12 adopted (R6 post-M30/M31 + COMP-R15 + R10-fold + R9 + s313 +
  wrap + M12 + R-R15/R-116 + finals + watch + C-NEW1 + o79-guard).
  Traps held (R5 M22-DUT +u27/u29; E2b RESOLVED never-open; 129/185
  style deltas never-defects; 35B banned; F5/bandext identities;
  badkept=40 stale; E2c-120 unmeasured; u27 compverify-grade;
  R10-numbers ban; G2 869/0 GREEN not green-pending; u6v-landed
  REFUSED never-live; Q1 code-level-only; ZA accept-leg oracle-GAP;
  Adv-4 neither-way; #53/#58 STANDS; no dec merge M26-M31; u29
  wiring-only — SUPERSEDED HERE).
- MAILBOX.md refresh #15 read direct (tail): M31-refused + M32
  T1-T2 checkpoint (T3-T6 PENDING at mailbox time — CLOSED HERE by
  M32 T3-T6) + COMP-R14 §1-§2 + P1-ANSWERS full 223 lines (Q1 A1-A6 +
  Q2 B1/B2/B3) + DIVERGENCE-R5 full (18768 = 18189+0+459+120,
  decode-0) + R8 second-hand + verdict-R12 + triage-R13 + FINDINGS
  tail. u6w FLUSH1 narrow design (first-block-only, zero code at
  mailbox time — code LANDED FLUSH2-4 per gaplog read HERE). c19 =
  claim-19b ZA-bulk LANE-ONLY (1058/1475 flipped, 415 carried; Q2
  bulk answered, u6w/B2 followup pending). G2 869/0 pending M32
  re-gate at mailbox time — re-gated GREEN 888/0 HERE.
- GAPLOG-u6w read direct (FLUSH1-4): FLUSH1 intake (M31 T5 + u6v
  hunks + P1-ANSWERS; misfire = later-block no-pre-emit D-B5 layout
  outside P1 single-block evidence; narrow = B1 first-block-only).
  FLUSH2 narrow applied (is_first_block param + SKIP when 0, call
  threads pos==0; syntax green zero warnings). FLUSH3 real-decoder
  verify ALL-OK (scratch harness transient rm after; black-box POST
  8/8: V1 o79-analog 2-block 200 zeros exact = M31 regression FIXED,
  V8 later-control 200 exact, V2/V7 single-L0 exact, V3 ZA-out refuse
  0 = reject leg FIRES, V4 ZA-in refuse 0 replay C18, V5/V6 Huffman
  stage/Q1; black-box PRE: V1 rc=0 MISFIRE REPRODUCED, V2-V8
  identical; gate-level 12/12). FLUSH4 FINAL (no-regress delta ONLY
  V1 0->200; first-block path inert; Q1/fetch/replay untouched 2-hunk
  diff; compile zero warnings; gaps unchanged: accept-leg oracle-GAP,
  multi-block-first coverage unprobed, true o79 never run
  small-analog-only). Merge-pending next round.
- GAPLOG-u30 read direct (Tasks 1/2a-c/5 FLUSHED, NO Task 3/4/
  VERDICT -> non-final): SHAPE-R-TC1 = u21-live + u29-term glue
  (ONE-interior-short live + trailing R[1,9] + u29-verbatim term,
  L1/5/9, rem>=9, litc<=10); Huffman-excluded pick; seams wired
  (...->u27->u29->u30); hunk4 ~400-line section; compile green. In
  flight; next merge candidate with u6w.
- P1-ANSWERS.md head read direct (80 lines): Q1 A1 lane-head
  active-tag exactly-N (THE 4th gate; N=1 51B proven, N=2 59B/75B
  observed; tag-11 NEVER accepted ~40 sweeps) + A2 L0[4] bit2-gated
  one-hot/even + A3 L0[8] lo-nibble sets; Q2 bulk = decode-through +
  port-overstrict (B1 ds-4<=L<=ALIGN32-4 10/10+8/8 HIT; B2 ranges/
  all-accept; B3 validated; S3.3.d-skip-as-BULK FALSIFIED; narrow
  skip-iff-unused UNTESTED + LOW-VALUE); 0 crash/nondet ~15k decodes.
- NOT re-read (carried): COMP-R10/R11/R12, DIVERGENCE-R5, CLAIMS-R3
  (verdict12/10/9 direct grades carried); COMP-R14 second-hand via
  triage14 (no-numbers-beyond-restatement — triage's numbers restated
  as triage's claims, flagged); AUDIT-R15 per tasking brief-given
  (E2b/E2c UPHELD, R1/R2 assumed-then-measured; audit file NOT located
  at tmp/triage/AUDIT-R15.md nor tmp/verdict/AUDIT-R15.md nor
  tmp/compverify/COMP-VERIFY-R15.md — all ENOENT, flagged, NOT
  asserted as direct read); Q3/R17/R6 in flight per tasking (no files
  in allow); u30/Q3/R17/c19 recorded per tasking + gaplog/mailbox
  where directly read.

## Flush 2 (gate table — task 2)

Count moves 8/21 -> 9/21 hard-GREEN: G2 RED-ON-PINS -> GO (M32 T4
888/0 on 31 binaries, ~933 tree per tasking; M31-close 869/0 via
test-lane m26 24/0 + m21-wrap 8/0 repins; zero FAIL = no REFUSE
trigger). Coverage note: trailing-short blind spot (no unit pin
covers u29 shapes; test-lane follow-up, pin-able NOW vs M32 202/202).
G1/G3/G4 hold via M32 (wholesale 4649 cmp-identical; smoke
corpus-identical M10-M32; gaps += TRAIL shapes merged-not-smoke; M32
trailing-pin gap OPEN). G7 holds (no dec merge M26-M32 seven rounds;
u6t/u6u zero-code + u6v REFUSED 0 bytes + u6w FLUSH4 Final
merge-pending; R14 e00/ZA re-frozen second-hand; R9 proves revert
byte-stability). G9/G10/G13/G15 hold (M32 T5 freeze; mtf green 888/0;
m12proof R10/R11/R13 + R14 second-hand, M32 re-proof rides R15; o79-leg
guard now MANDATORY every dec merge, u6w first gated merge). Partials:
G5 (R4+R5 FAIL-ENC single, R5 7-8x stale +u29, baseline must re-freeze;
R6 owed post-M32 re-baselined); G6 ~93-94% (R9 null-delta 423->423 +
R14 29/29 second-hand + M32 T5 freeze + Q1/Q2 ANSWERED 0-bytes + u6w
Final unmerged; open: u6w merge + R10 + s313 + #53/#58 row-level
STANDS through R14 + killers + M12 + R-R15/R-116); G8 (u29 MERGED
merge-grade 202/202 21/21 ident R1/R2-closed + u27 UPGRADED
compverify-grade second-hand 15/15 + 185/185 + 987/987 #69-PROVEN-ready
+ E2b/E2c UPHELD per tasking; open: R15 census + U25-HUF/j==0 #68 +
R>=10/HUF trailing + combos u30-in-flight + k>10/e00-E1 + seq/text +
E1/g2b + U10-CNT; (a) still M21-DUT); G16 ~96% HOLD (R9 SPLIT-equivalent
null-delta + u6v SPLIT-VERDICT + u6w FLUSH4 Final merge-pending + R14
decode-frozen second-hand; u6w merge + R10 + answers-applied + s313 +
row-level + reruns owed; no binary proof yet = no upgrade); G17 RED
R3 STALER vs M32 (R4 owed post-M32; may-grow +u29); G18 (A1 x3); G11
MAJOR (F5-none gap in tree for R12CD + TRAIL shapes); G12 OPEN-guess
(U29-R1ABS/CLASS CLOSED-OUT 202/202 assumed-then-measured per tasking;
#69 PROVEN-ready pending R15; +U30-TC1/combos/R>=10 gaps; #60 open;
R-015 PROBABLE; R-116 executable; c19 LANE-ONLY); G14/G19 (+u29 4649 +
u6v-refusal + u6w-at-merge + m31-b1-len, R9/R14 0-crash)/G20/G21 RED;
wall + iOS GO.

## Flush 3 (percent + blockers — task 3)

**~96% to publishable byte-identity port (decoder ~98% HOLD,
encoder ~90-91%, verification ~93%, publish ~52-54%).** Basis: G2
GREEN 888/0 (~933 tree) with M32 202/202 + 21/21 ident + freeze (9/21
hard-green + wall/iOS = 11/23 lower bound); R9 null-delta proves
revert byte-stability + enc/dec surface isolation (423->423 byte-frozen,
R9R1==R8R1 R9R2==R8R2); R14 second-hand R12CD-PROVEN (15/15 + 185/185 +
987/987 + 29/29 zero drift); u6w FLUSH4 Final mechanism-proof (8/8 +
12/12, PRE misfire reproduced, delta-only-V1); Q1/Q2 ANSWERED (A1 8/8
mapped, B1 10/10+8/8, bulk FALSIFIED-skip); E2b/E2c UPHELD per tasking;
R1/R2 closed 202/202; triage 16-open (0 P0, 3 P1 code-refused-round, 0
pins, encoder docket 4, rerun bundle, models, batch-7). Decoder holds
~98% (Q1/Q2 0 binary bytes, u6w unmerged, R10 + s313 + row-level owed —
no upgrade until binary proof). NOT 97%+: R15/R6/R10 unrun, u6w
unmerged, true-o79 never run, s313 re-probe, two-build battery, and
license all ~0%.
Blockers (ranked): 1. u6w merge (FLUSH4 Final; o79 self+cross legs on
true 79B/62880B at merge) + R10 re-sweep; 2. COMP-R15 u29 census (M32
DUT); 3. fullbattery-R6 post-M32 re-baselined; 4. trailing-short pins
(test lane); 5. s313 re-probe; 6. #53/#58 wrap-probe rerun + cross-legs;
7. u30 to Final; 8. models (R-002/R-100/Q26/U25-HUF/c19/Q3); 9. two-build
battery + XBLD5; 10. perf/docs/license/audit batch.

## Flush 4 (cheapest closes + reds + in-flight — task 4)

Cheapest closes (cost order): 1. trailing-short unit/battery pins
(test lane ONLY, pin-able NOW vs M32 202/202, closes M32-T4 blind gate
— cheapest close overall); 2. Adv-s313 spot re-probe on post-M23 binary
(standalone or in R6 — cheapest dec close); 3. u6w re-merge (code Final,
merge + o79 legs); 4. COMP-R15 u29 census on M32 DUT (R>=3 ident? R1/R2
legs? 0 other rows move vs 29/29? -> TRAIL compverify-grade); 5.
fullbattery-R6 post-M32 re-baselined (E1 drop u23+u27+u29 + E2b/E2c/R12CD
counts + g2b growth + s313 confirm + E2a hold; decode-0 must hold); 6.
wrap-probe rerun 79B offsets + oracle cross-legs (#53/#58 forged-vector,
tension STANDS through R14); 7. FUZZDEC-R10 post-u6w-merge (same pools +
frozen pair + pinned oracle; Q1/Q2 flips? 0 new rows?).
Reds (12): G5, G6 (partial ~93-94%), G8 (partial), G11 (MAJOR), G12,
G14, G16 (narrow ~96%), G17, G18, G19, G20, G21. Greens (9): G1, G2
(NEW), G3, G4, G7, G9, G10, G13, G15 + wall + iOS.
In flight: u6w (FLUSH4 Final, merge-pending, o79 re-gate) + u30
(Tasks 1/2a-c/5, 3/4/VERDICT owed) + c19 (LANE-ONLY, u6w/B2 followup) +
Q3 (per tasking) + R17 (per tasking) + R6 (owed post-M32).
Draft update: header + OVERALL + §1 table rewritten (G8 via
state-cell + delta-prepend — full row unrecoverable single-line
truncation; prior detail carried flagged). §2/§3/§4 untouched
(refresh12-basis, rewrite owed next round).
