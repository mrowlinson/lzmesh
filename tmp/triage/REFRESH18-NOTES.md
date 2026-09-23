# REFRESH18-NOTES.md — OPEN-FIXES refresh18 (M35-round FOLD: u32-Final + c19b-VERDICT + R18 + AUDIT-R18 + verdict-r15-full + u6x-FLUSH25 + publish-R1 + Q5-absent + MAILBOX-#20)

Date: 2026-09-17. Folds: GAPLOG-u32 Final (## VERDICT TC2-LIVE:
1721/0, 5/5 pins + 126/126 sweep, term legs RE-MEASURED, freeze;
merge-pending M36) + GAPLOG-c19b FLUSH6 (B2 re-proof black-box +
## VERDICT B2-LEG LIVE; folds into M35) + GAPLOG-u6x FLUSH2-5
(reads near-done, Q1/B1 gate text + call sites captured,
Q5-absent, first hunk next; VERDICT owed) + COMPVERIFY-R18 (M34
DUT oracle-less: TC1 18/18 pins + 132 flips port-side, TRAIL/
R12CD 0-flip, L1 DENIED, primes BLOCKED, 933/0, 0 refutes
port-side) + CLAIMS-AUDIT-R18 (TC1 label DOWNGRADED, M34-T5
UPHELD-record-only, verdict-r15 HOLD UPHELD + G4-flag, 7/9
closes UPHELD + IOS-intake-only + R16-probe-reopen, S5.2 GAP,
T5-replay experiment) + verdict REFRESH15 FLUSH2-4 (FULL: gates
+ ~95% + blockers + draft update) + PUBLISH-R1 (4 drafts + 10
blockers B1-B10) + Q5-ABSENT (ENOENT direct + via u6x; no round)
+ MAILBOX #20 (SUPERSEDED incl SPECAPPEND-R6 second-hand) +
DECISIONS tail (M34 close; NO M35 entry — merger not started) +
prior OPEN-FIXES + REFRESH17-NOTES. No .c read. No commits.
Sanitizer findings: NONE present in read-allow (B10 owed, no
findings to fold).

## Source-by-source delta

- GAPLOG-u32 Final FOLDED (lane-Final, merge-pending M36): Task-3
  1721 checks 0 fails (round-2; round-1 6 fails = probe-side
  golden bug len-escape 0x17 vs 0x14, zero code touched). 5/5
  flip pins D1-D5 (hand-derived S3.9/S3.10/S4.3/S5.3/S5.5+M28)
  x e01/e05/e09 identical: layout EXACT, want==1, emit==golden,
  seam==emit, tag01+END, framing/ds/bo==fo/footer/walk pins,
  lane-decode exact, determinism, cap pins; e00 RAW n+6 +
  want==0. Term legs RE-MEASURED on u32 shapes (R16 flag CLEARS
  for u32: R1/R2 ZERO-len + R3+ 0xC0+[R-3] + sweep R3-R6, all
  lane-decoded). Vetoes: V-multi/V-adj/V-R10/V-blocked -> RAW
  n+6 + RT; V-exact u23-owned -> COMP tag01; V-tier2 TIER-
  relation pin; V-u30zero n2=0 -> layout 0. Sweep 216 cells:
  126 flips / 90 vetoes EXACT-count; every flip TIER-keep +
  tag01 + seam==emit + walk==n + lane-decode exact + determ.
  Oracle-accepts DERIVED (canonical COMP + S1.4 shared decoder
  + Class-D zero; NO oracle contact; merge battery decides).
  Task-4 freeze: u30 C1-C6 + u29 T-goldens EXACT sizes x3 +
  legs; u19n24/g2b/u21-class/u27A1/u27B/u28n39/run22/altAB/
  AABA/p9/o53/o79/sliver/enc0/enc1/bare+e02; u32_want==0 every
  prior cell. Code additive+routing-LAST, u9-u31 verbatim,
  term untouched. ## VERDICT TC2-LIVE; byte-identity NOT
  claimed (S5.9.a). Gaps: multi-r2/adjacent, blocked-live,
  R>=10/HUF, k>10/lit-HUF+e00-E1, seq/text, TOKREPEAT+rem<9
  sibling, U19-REP1/U19-L9S/U12-L1VIS/R-002 inherited, p33+.
- GAPLOG-c19b FLUSH6+VERDICT FOLDED (lane-Final, folds into
  M35): B2 re-proof by u32-driver secondary (black-box,
  current lane dec object, compile-only contact, zero source
  reads, append-only NO dec edits): G_OVL overlong-5B vector
  (S3.10 decode-through, D1-shape n45, escape+U = 7+20 = 27 =
  mc, 35B): walk==45 + decode 45B memcmp-EXACT (POST-accepts
  = B2 flip leg LIVE; u6q u=20 refuses). D1-normal control
  exact. No-regress corpus: FULL u32 1721/0 probe run through
  same dec object (141 COMP + all-prior freeze incl o79
  zeros-62880 exact + o53 + sliver + vetoes, 0 fails).
  Builds zero warnings; scratch deleted. NOT re-run: white-
  box PRE-vs-POST sweep (source #include forbidden) + V-zaout
  B1-out pin (u6w-owned) — carried from FLUSH4 (6757/4461, 0
  fails, 255x3 flips out-exact, 4 vectors). ## VERDICT B2-LEG
  LIVE (accept-only holds; merge T5 must still run o79-guard
  + tag-11 legs; PRE-side FLUSH4-carried not re-measured).
  Gaps carried: (floor,cap) oracle-followup; ZA-415 remainder
  oracle-GAP; true-o79-bytes never run (lane-shape only).
- GAPLOG-u6x FLUSH2-5 FOLDED (P0 remedy IN-PROGRESS, reads
  near-done, ZERO hunks yet): FLUSH2 batch-1 (R10 + Q3-QA
  N-regime + AUDIT-R17 + u6v/u6w gate text); FLUSH3 dec.c
  Q1/B1 gate text captured (Q1 @490-641 huf+dc0+len-shape +
  tag11 + exactly-N + 51B-only L0 A2-A6; B1 @643-710 first-
  block-only + L=u8@11/FF+LE16, FAIL iff L outside [ds-4,
  ALIGN32(ds)-4]); FLUSH4 call sites (Q1 @1131-1134 fetch
  post-parse; B1 @1560-1565 comp_block pre-fetch; is_first
  from pos==0) + Q5-ANSWERS ENOENT (proceed without);
  FLUSH5 APP-H H1/H2/H3 + AMENDLOG (37 rulings, no Q1/B1
  normative delta) + h + DECISIONS-skipped (no-search wall).
  NEXT: round10 repros (R10R1/R10R3 bytes) then FIRST HUNK.
  CRITICAL PATH STANDS: u6x -> M35 -> R11. Pass0 urgency
  RISING (must run BEFORE first hunk bakes split).
- COMPVERIFY-R18 FOLDED (ran, M34 DUT, FIRST oracle-less
  round): port_cli cee3bfa3 DIFFERS from R17 frozen (u30
  landed, expected); frozen in bin-freeze/, all probes vs
  frozen. TC1 PROVEN-live port-side: 18/18 goldens EXACT
  sizes/modes/counts + SELF-exact + determ + PINSEL 6/6 +
  e00 RAW+SELF (harness LC2 off-by-one caught pre-verdict,
  fixed, rerun green); vetoes 24/24; sweep 216 = 132 flips
  / 84 RAW (42 HUF-veto litc>10 exact-boundary + 42 TIER-
  veto LC4-R1..7 small-n, as predicted); every flip framing
  + counts + SELF-exact; PINSEL 44/44 unanimous-COMP. TRAIL
  HOLDS 0-flip (T 7/7 x3 EXACT + 192-grid fire matrix: R1-9
  COMP ladder, R10-12 RAW HUF-veto, RUN22/N24 all-RAW TIER).
  R12CD family HOLDS, lane-exact BLOCKED (GAPLOG-u27 out of
  wall; ~2500-enc solve zero hits except A1-size-class modes-
  mismatch; scripts kept as gap record); stability first-
  hand structural (M34 diff u30-only additive-LAST; exact-
  end shapes carry no trailing short -> u30 R-gate 0; freeze
  battery ALL EXACT incl o53/o79/sliver). Ledger: 336 POST-
  COMP + 287 RAW/edge ALL SELF-exact, 0 nondet, 0 refutes
  PORT-SIDE. L1-ticket DENIED for M34 (PINSEL-uniform, e01
  frozen incl p31-60B/g2b/u23-G2/adjlead/u21-lead1; skew is
  oracle-side arbitration; ticket stays lane-owned). Primes
  BLOCKED (r0l/r3c/x8vo zero hits). Unit 933/0 per-binary
  M34-identical. 0 crashes. Oracle legs WALL-BLOCKED (M34-T5
  279/279 stands second-hand). Label as-filed "TC1-CONFIRMED
  + TRAIL/R12CD-REPROVEN (port-side)" — audit-R18 revises
  the TC1 half (see next).
- CLAIMS-AUDIT-R18 FOLDED (adversarial, R18 + verdict-r15 +
  refresh17 + SPECFINAL-v2 S1-S7): T1 TC1 label DOWNGRADED
  -> "TC1-PROVEN port-side (goldens oracle-recorded via
  M34-T5, sweep oracle-owed)" (M34-T5 legs UPHELD present-
  and-consistent BUT record-only single-source, zero files
  kept — systemic M32-T5 same practice, load-bearing HERE;
  sweep 132 port-side ONLY, "0 refutes" = port-side). TRAIL/
  R12CD "REPROVEN (port-side)" UPHELD as qualified,
  unqualified BANNED. T2 verdict-r15 9/21 HOLD UPHELD (no
  gate SHOULD flip; P0 rides G6/G16 downgraded-within-red;
  percent ~95% JUSTIFIED-lean-lenient, watch not downgrade)
  + FLAG: G4 qualifier owed (GO-STALE: smoke corpus PROVEN
  blind, same tag as G2). T3 refresh17 P0-row UPHELD; 7/9
  closes UPHELD; (a) IOS-R2 GO DOWNGRADED close->intake-only
  (PENDING-direct; GO on hearsay is softest close); (b) R16-
  probe RE-OPENED COMPLEMENTARY (unrun experiment can't
  supersede filed gate; different targets: R16 = misfire-
  existence on QA frozen tag-11 blobs, Pass0 = split-
  attribution on 259 e00 rows; run BOTH). T4 S5.2 GAP
  CONFIRMED (port-side-only meets S5.3/S2-shape, ZERO Apple
  byte-compare legs; owed at wall-lift: T5-replay + sweep
  sample + TRAIL/R12CD re-compare; NOTHING in R18 citable
  as S5.2). T5-replay experiment QUEUED at wall-lift (6
  goldens x4 legs ~72 execs + freeze; ANY nonident/refuse
  REFUTES the load-bearing leg; extension: 12-cell sweep
  oracle-accepts sample).
- Verdict REFRESH15 FLUSH2-4 FOLDED (FULL; r17 had FLUSH1
  partial only): 9/21 HOLDS (G1/G2/G3/G4/G7/G9/G10/G13/G15 +
  wall/iOS, NO state flips); G6/G16 DOWN-within-red (R10 P0,
  re-green criteria: u6x narrow + R11 47/47 + 8/8 re-close +
  Q1-probe pre-gate); G8 UP-within-partial (M34 + Q4-minima
  + u32-inflight); G2/G4 blindness caveats PROVEN; ~95%
  (dec 96/enc 92/verif 94/publ 54); blockers ranked 1-9;
  cheapest closes 1-10; reds 12/greens 9; draft updated (26
  REFRESH15 lines; §2/§3/§4 untouched, 3-rounds-stale).
  Triage does NOT re-derive (verdict lane owns grades).
- PUBLISH-R1 FOLDED (docs-only, no portrepo edits, no
  commits; 4 drafts in dir): README/BUILD/API-DRAFT + this
  register. 10 blockers -> open rows: B1 LICENSE owner/G20
  (batch); B2 R10-P0 (P0 row, gates G6/G16); B3 R11 + Q1-
  probe + Pass0 pre-gate (bundle, G16); B4 R7 + TWO-BUILD
  (bundle, G5/G14); B5 GO-verdict + §2/§3/§4 rewrite
  (verdict lane); B6 COMP-R18 (PARTIAL-CLOSE: ran port-side
  per R18; oracle legs + wrap still owed, G8/G6 row-level);
  B7 c19-VERDICT (CLOSED: FLUSH6 VERDICT landed); B8
  DERIVATION-promote (batch, G21); B9 cleanup + pins (batch
  + test lane; 933/0 + 1232/0 PROVEN-BLIND); B10 perf+audit
  (batch; PERFMUST-R4 + G18 + A2 + LSan/ASan + G19 re-audit).
  R2 plan: refresh on R11+R18+R7+M35; promote only after
  B1+B5; sanitizer section from B10; API frozen on header
  sha c5f46459 (M21-M34).
- Q5-ABSENT CONFIRMED (no round): Q5-ANSWERS.md ENOENT
  direct + ENOENT via u6x-FLUSH4 (proceed-without). Q4b+
  followups stay owed in queryprobe lane (higher-u formula,
  texture mechanism, L4 basis, H1/H2 split, outpos-shift,
  abc-pin, 59B/75B).
- MAILBOX #20 SUPERSEDED (verdict-r15 re-grade + triage-r17
  P0-fold + SPECAPPEND-R6 + u6x/u32 + R11/R18-owed — all
  closed/superseded HERE by verdict-full + r17-base + u6x/
  u32 Finals + R18-fold). SPECAPPEND-R6 (13 entries,
  normative NONE, tables H10-H16, v2.md unedited) folded
  SECOND-HAND via #20 (no file in read-allow; direct fold
  owed if file lands — same posture as IOS-R2 was).
- DECISIONS tail: M34 close stands (T1-T6 per r17 folds);
  NO M35 entry exists (brief premise "M35 in flight per
  merger" NOT borne out — merger has not started M35; M35
  still BLOCKED on u6x-verdict, c19 VERDICTED folds in).

## Counts

- Closed this refresh18: 9 (u32-TC2 LANDED-Final 1721/0
  merge-pending-M36; c19b VERDICTED-Final FLUSH6 re-proof
  folds-into-M35; COMPVERIFY-R18 FOLDED ran oracle-less
  TC1-port-side + 0-flip holds + L1-DENIED; CLAIMS-AUDIT-R18
  FOLDED label-downgrade + HOLD-upheld + 2 close-downgrades
  + S5.2-gap; verdict-r15 FULL FOLDED FLUSH2-4 gates+~95%+
  draft; u6x FLUSH2-5 FOLDED reads-near-done first-hunk-
  next; PUBLISH-R1 FOLDED 4-drafts + B1-B10; SPECAPPEND-R6
  second-hand via #20; Q5-absent CONFIRMED no-round) +
  MAILBOX-#20 SUPERSEDED + R17-bundle ROLLED to R18-bundle.
- New/updated this refresh18: P0 row UPDATED (u6x reads
  near-done, first hunk next, Pass0-urgent, R11 critical
  path, M35 still blocked — DECISIONS shows no M35 entry) +
  M35 row UPDATED (BOTH legs positioned: u6x-pending +
  c19-VERDICTED-folds-in; u6x-first order stands; o79-guard
  + tag-11 + REV-8 re-close mandatory at T5) + M36 row NEW
  (enc-u32 TC2 merge-pending; u32-pending row MOVED net-0)
  + R16-probe RE-OPENED complementary (audit-R18 T3b; run
  BOTH: R16 misfire-existence + Pass0 attribution) + IOS-R2
  intake-only PENDING-direct (audit-R18 T3a; GO-on-hearsay
  vacated) + S5.2-gap row NEW (audit-R18 T4: T5-replay +
  sweep-sample + TRAIL/R12CD re-compare at wall-lift; R18
  not S5.2-citable) + G4 GO-STALE qualifier row NEW
  (audit-R18 T2 flag; verdict lane) + L1-ticket UPDATED
  (DENIED for M34 per R18; stays lane-owned, oracle-side
  arbitration) + TC1-label trap (never unqualified
  TC1-CONFIRMED; use audit-R18 T1 label) + publish B1-B10
  folded (B7 CLOSED, B6 PARTIAL, rest into rows/batch) +
  R18-bundle rollover (R11 critical path; R7 waits M35; R19
  u32-census NEW post-M36; COMP-R10 fold still owed; wrap;
  M12; o79-guard; pins; C-NEW1; primes; Q4b+/R-081; T5-
  replay; IOS-direct; publish-R2).
- Open: 24 (was 20: +1 R16-probe re-open +1 IOS-R2 intake
  re-open +1 S5.2-gap +1 G4-stale; u32-pending -> M36-merge-
  pending net-0; c19-VERDICT inside M35 row net-0; publish
  B1-B10 into rows/batch net-0 except B7-closed/B6-partial):
  1 P0 (R10-over-fire / u6x-remedy / R11-owed / M35-blocked)
  + 1 P1 (ZA-415 remainder; REV-8 closed-binary re-close-
  owed-post-narrow); split-deciders 2 (Pass0/1 + R16-probe
  complementary); intake 1 (IOS-R2 PENDING-direct); audit-
  owed 2 (S5.2-gap/T5-replay + G4-stale); encoder docket 4
  (E1-remainder + E2c-floor + E-B2-general + ENC-PARITY;
  E2a out, u21/u23/u24/u26/u27/u28/u29/u30 out, TOKREPEAT
  out, u25-35B out, E2b out, F5/bandext out, R1/R2 out,
  TC1 out, TC2 out-to-M36); 0 test-pins red (933/0 green-
  but-proven-blind; TC1/trailing/R10-shape pins + q1-gate
  review owed, not red); merges-pending 2 (M35 dec-u6x-
  first c19-folds-in + M36 enc-u32-TC2); rerun bundle R18;
  models lump (R-002/R-100/Q26/U9-beyond/U15-G4LONG/G8/
  R-015-mech/R-116/dup-slot/S4.4-C-NEW1/U25-HUF/j==0/
  U27-REM9-live/g2b-reverse/rem<9-analogs/U23-TOKREPEAT-
  watch/wider-trail+NARROWED/QE-modes+wording-fixed/tag-11-
  REFUTED/N-regime-key+L4-basis/Q4b+-followups/S5.7c-L1-
  DENIED-M34/U32-TC2-gaps-Final/c19-VERDICTED/u6x-FLUSH25/
  R-081-partial/audit-R17-split/Pass0-1-experiment/R10-
  books/R18-books/audit-R18-split+label/S5.2-gap/T5-replay/
  publish-B1-B10/R19-owed; R12C/D closed, F5-moves
  reclassified, OVH/LENORD refuted, TOKREPEAT done, E2c-
  floor live, U29-labels CLOSED-out, U30-TC1 CLOSED-out,
  u6v-B1 refuted out, QB-closed-untestable out, Cand-A-DEAD
  out, k11-REFUTED out, s313-CLOSED out, REV-8-closed-leg
  out, R16-probe BACK-IN complementary, IOS-R2-GO out-to-
  intake); batch-7 (+publish-R2 feeder).

## Ranking rationale (P0 TOP u6x-remedy; R11 critical path; R7 waits M35; R19 waits M36; gate green-but-blind)
Decoder is P0: R10 proves M33 merged gates over-refuse 47
oracle-accepted valids + 422 muts across 51 families; audit-
R17 confirms counts/closure, downgrades split to <=26 Q1 /
>=21 B1 mechanism-unprobed; audit-R18 upholds the P0 row.
u6x reads are near-done (Q1/B1 gate text + call sites +
APP-H + AMENDLOG captured) with FIRST HUNK next — Pass0
parse-audit + R16-probe (complementary, both cheap, no
oracle) must run BEFORE the hunk bakes split assumptions.
c19 B2-leg is VERDICTED (FLUSH6 black-box re-proof + 1721/0
no-regress corpus) and folds into M35; dec merge order stays
u6x-first. M35 is still BLOCKED on u6x-verdict (DECISIONS
carries no M35 entry — merger not started). R11 re-fuzz
post-M35 (0-new-rows gate + R10R1/R10R3 regression + REV-8
re-close) decides the P0. REV-8 8/8 closure stays binary-
proven-but-UNSAFE (re-close owed AFTER narrowing). ZA-415
persists P1. #53/#58 forged-vector stays merge-proof-only
(R18 also no wrap rerun — tension STANDS). G2 933/0 + G4
1232/0 GREEN but PROVEN-BLIND (R10 shapes unpinned; G4 GO-
STALE qualifier owed).
Encoder second, TC2 merge-pending: u32 TC2 lane-Final
(1721/0, 5/5 pins + 126/126 sweep lane-decoded exact, term
legs RE-MEASURED clearing the R16 flag for u32, full freeze,
oracle-accepts DERIVED via S1.4, byte-identity NOT claimed)
-> M36 candidate AFTER M35 (dec-first order); R19 census
owed post-M36; packer-core re-owed after TC2 per census
order. R18 proves u30 TC1 live port-side (18/18 pins + 132
flips, 0 port-side refutes) with TRAIL/R12CD 0-flip holds
and L1-ticket DENIED for M34 — but audit-R18 downgrades the
label (goldens oracle-RECORDED, sweep oracle-OWED) and
confirms the S5.2 gap (T5-replay + sweep-sample + re-compare
at wall-lift). E1 net unmeasured until R7 post-clean-dec.
Proof bundle third (R11 critical-path + R7 waits-M35 + R19
waits-M36 + COMP-R10 fold + Pass0/1 + R16-probe + T5-replay
+ wrap + M12 + o79-guard + pins + C-NEW1 + primes-defs;
unit 933/0 GREEN-but-blind). Models fourth. Perf/docs batch
last (+publish-R2 feeder: promote only after B1-license +
B5-GO-verdict).
Re-rank u6x/u30/u32/c19b/Q1: u6x = P0-REMEDY in-progress
(FLUSH2-5 reads near-done, first hunk next; M35 depends on
its VERDICT); u30 = CLOSED-PROVEN merge-grade + R18 port-
side re-proven (label per audit-R18 T1); u32 = LANDED-Final
merge-pending M36 (TC2 wired+proven, VERDICT live); c19b =
VERDICTED-Final folds-into-M35 (B2-leg LIVE, PRE-side
FLUSH4-carried); Q1 = REALIZED-HAZARD (narrow-per-regime
owed, bake bakes 47 refuses).

## Reruns owed (verify lanes, not triage)

1. FUZZDEC-R11 post-M35(u6x) — CRITICAL PATH (0-new-rows
   gate + R10R1/R10R3 regression + REV-8 8/8 re-close; same
   pools/seeds/pinned oracle; R10 DUT=M33; doubles as
   P0-close proof).
2. Fullbattery-R7 post-clean-dec, re-baselined — WAITS FOR
   u6x/M35 (E1 drop incl u27+u29+u30 + TC1 flips + E2b-640/
   E2c-108 HEAD counts + TRAIL 96 + g2b E1 growth + E2a
   ceiling hold; decode-0 MUST hold = Q1/B1 safety re-gate;
   s313 already closed Adv-0; R6 DUT=M28c stale enc +
   pre-u6w dec).
3. COMP-R19 u32 TC2 census post-M36 — NEW (TC1-style flips?
   R-class legs? 0 other rows move vs R18 DUT=M34 baseline?
   R18 132-flip + TRAIL/R12CD pins are the frozen compare).
4. COMP-R10 fold (implied ran; u23 census compverify-grade;
   cite nothing beyond R11/R12/R13/R14/R17/R18 restatements
   until folded; verdict10 graded R10 direct — triage still
   owes fold).
5. Audit-R17 Pass0 parse-audit (verify lane, no build):
   parse 259 e00 added rows (Huffman? dc0? len? bo==fo?
   tok? L-range?). ANY B1-arm match -> split REFUTED, row
   reassigns to B1. Runs BEFORE u6x first hunk (URGENT:
   reads near-done). Pass1 (1 build, only if Pass0
   inconclusive): B1-SKIP-only redrive 259+21, any e00
   flip-to-accept reassigns. Cheapest split-decider.
6. Audit-R16 Q1-misfire probe RE-OPENED complementary (run
   BOTH with Pass0): QA frozen oracle-accept tag-11 blobs
   (runs100-11, p16-11, abc100-11, mix128-11) + R8R1/s01
   control to M33 port decoder (<50 decodes, no oracle).
   ANY port-refuse -> Q1-MISFIRE PROVEN; ALL accept -> Q1
   SURVIVES probed shapes (round-2 multi-block/Huffman
   heads owed). Decides misfire-existence (Pass0 decides
   split-attribution).
7. T5-REPLAY at wall-lift (audit-R18 experiment): rebuild
   6 TC1 golden inputs (GAPLOG-u30 structures, in-wall),
   port-enc + oracle-enc + o-dec-p + p-dec-o (18 cells x4
   legs ~72 execs + freeze spots). ANY nonident/refuse
   REFUTES the load-bearing M34-T5 leg (goldens drop to
   port-side-only). Extension if replay holds: 12-cell
   sweep-flip oracle-accepts sample.
8. S5.2 battery at wall-lift: sweep-132 oracle-confirm (E1
   re-baseline) + TRAIL/R12CD oracle re-compare on M34+
   DUT + R12CD lane-exact inputs (GAPLOG-u27 out-of-wall).
   Nothing in R18 citable as S5.2 until then.
9. Wrap-probe rerun with updated offsets (79B 3-block
   frames) + oracle cross-legs (closes #53 forged-vector +
   #58 u6r legs beyond merge-proof; R18 also no wrap
   coverage).
10. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
    byte-exactness; enc/fuzz lanes).
11. R-R15 discriminating cell (§G-2) + R-116 dual-fault
    battery (NO wrap-adjacent shapes until C-NEW1 ruled).
12. D-B7 positive boundary probe (audit #14) + Huffman-emit
    cell + oracle cross-decode (audit #28) + Q26 collision
    cell + F §2 MTF vector + A2 quiet-rig rerun + Linux
    LSan/ASan (all still owed).
13. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP
    non-ident, R12+R13+R14+R17+R18 add zero; R17 discovery
    gap/lead/xyz families silent) + u21/u23 rem<9 analogs
    (sibling-owned; u23 n29 golden needs re-proof if
    gated; u27 carries its own U27-REM9 live).
14. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery) + D-G1..D-G4 coordinator
    application to SPECFINAL-v2 + Q1 family-gating rule (QA
    P1-UNSAFE: (i)/(ii) s01-scoped or dropped;
    coordinator-owned; now P0-urgent) + S5.7c L1-ticket
    (e01 take-point lane ticket; DENIED for M34 per R18,
    stays lane-owned, oracle-side arbitration) + S5.2
    conformance-battery spec (audit-R18 T4).
15. o79-leg guard (M31 lesson): multi-block L0 legs (self +
    oracle-cross on TRUE o79 79B/62880B) + tag-11-shape
    legs (QA) mandatory for every dec merge; M35 must run
    both + REV-8 re-close legs.
16. Test lane: trailing-short + TC1 unit/battery pins
    (pin-able NOW vs M32 202/202 + R17 96/96 + M34 279/279
    — cheapest close overall) + R10-shape pins (469 shapes
    unit-blind; pin vs R10R1/R10R3 + added_r10.log valid
    list) + m31-q1-gate 20/0 REVIEW (s01-scope, must not
    bake the refuted universal) + idx-8B rule check for
    N-rule consumers + n39-shape pins (M28 green-but-blind
    note carried).
17. Primes definitions (coordinator): r0l/r3c/x8vo shape
    bytes or claim-set pointer + "R12EF+R13 legs per c19"
    definitions (R18 re-check BLOCKED; proxy is NOT
    confirmation).
18. Merges owed: M35 dec-u6x FIRST (after u6x VERDICT; c19
    VERDICTED folds in; B2-leg LIVE, no-new-refuse holds;
    o79-guard + tag-11 + REV-8 re-close mandatory at T5;
    DECISIONS carries no M35 entry yet) + M36 enc-u32
    (Final, TC2 wired+proven, VERDICT live; after M35).
19. Q4b+ followups (queryprobe lane; Q5 ABSENT no-round):
    higher-u onset formula (u>26) + C2-vs-C4 HUF texture
    mechanism (S5.5 bits>=8n per-substream) + Q4d L4-vs-
    context basis + H1/H2 confound split (dc=0 vs dc=1) +
    outpos-shift + abc-pin + 59B/75B multi-context + R-081
    bisection + tag-11 round-2.
20. IOS-R2 direct fold (when file lands in read-allow;
    intake-only until then; agree-cells-only blind spot
    needs absolute pins next round).
21. G4 GO-STALE qualifier (verdict lane, with next re-grade;
    audit-R18 T2 flag: smoke corpus PROVEN blind like G2).
22. Publish-R2 (after B1-license + B5-GO-verdict; refresh on
    R11+R18+R7 verdicts + M35 tail; feeds B8/B9).

## Traps (do NOT regress)

- R18 DUT=M34 (enc-u30 + dec-M33-u6w); R18 says NOTHING re
  u32/c19/u6x (all lane-side, unmerged at R18 time).
- Never cite R18 "TC1-CONFIRMED" unqualified; use audit-R18
  T1 label (TC1-PROVEN port-side, goldens oracle-recorded,
  sweep oracle-owed).
- Never cite "0 refutes" without port-side-only qualifier.
- Never cite M34-T5 oracle legs beyond record-only (zero
  files kept; systemic M32-T5 same practice, load-bearing
  for the label, not M34-specific fault).
- Never cite R18 as S5.2 conformance (gap CONFIRMED T4).
- Never cite IOS-R2 GO as direct-measured (intake-only
  until direct fold).
- Split is <=26 Q1 / >=21 B1 mechanism-unprobed (audit-R17
  T2 stands); NEVER cite "26 Q1 / 21 B1" as measured. Pass0
  + R16-probe undecided; u6x must not bake split first.
- REV-8 8/8 closure is binary-proven but UNSAFE; re-close
  owed AFTER narrowing or the proof voids. Never cite
  closure as safety.
- Baking Q1-as-is or B1-as-is bakes 47 valid-refusals
  (audit-R17 warning); M35 must NOT merge un-narrowed gates.
- u32 TC2 byte-identity NOT claimed (S5.9.a); oracle-
  accepts DERIVED via S1.4 shared decoder (141 COMP lane-
  decoded exact); merge battery decides ident.
- c19 PRE-side is FLUSH4-carried, not re-measured at FLUSH6
  (white-box + V-zaout carried); FLUSH6 adds G_OVL flip leg
  + 1721/0 no-regress corpus. Never cite FLUSH6 as full
  PRE/POST re-proof.
- G2 933/0 + G4 1232/0 GREEN but PROVEN-BLIND to R10 shapes
  (469/469 unpinned); never cite unit/smoke-green as over-
  fire evidence. G4 needs GO-STALE tag.
- R6 DUT=M28c (M27-green + u24/u26): enc ceilings only, dec
  says nothing re merged Q1/B1; never cite R6 counts as
  HEAD state.
- E2b +181 RESOLVED as style-delta exhaust (audit-R16);
  never cite as defect or regression (S5.7c ticket is
  arbitration, not a bug; DENIED for M34 per R18).
- 129/185 R14 style deltas + 56 both-valid: S5.9.a both-
  valid, count-neutral; never cite as defects.
- 35B u25 pin BANNED (oracle-refuted; oracle emits 32B);
  cite M28 T5b 32B pin only.
- F5/bandext moves = IDENTITIES post-R13 (never cite as
  E2b->E1 growth); only g2b reverse remains a both-valid
  move.
- R10-numbers ban: COMP-R10 fold owed; cite nothing beyond
  R11-R14/R17/R18 restatements until fold runs (FUZZDEC-R10
  IS folded; COMP-R10 is a different round).
- u6v-B1 REFUTED (M31 o79 misfire); B1-narrow HOLDS o79
  (M33 20/20) but its single-shape safety generalization is
  FALSIFIED (R10 51 fams); Q1-carry REALIZED-HAZARD (R10
  over-fire measured).
- Q1 s01-only scoping rule (QA P1-UNSAFE); tag-11 universal
  + N=1-gate REFUTED outside s01.
- s313 CLOSED on battery (R6 Adv-0 via M23 u6r); no spot
  re-probe owed; QC boundary + QD confirm stand oracle-side.
- R17 IS the TRAIL census (R15/R16 numbers skipped/absent);
  R18 is the TC1 port-side census; R6/R7 are fullbattery
  rounds (R7 owed post-clean-dec); R19 is the TC2 census
  (owed post-M36).
- QB closed-untestable (capped, LOW-VALUE); Cand-A DEAD
  (spec-illegal + measurement-dead); k=11 REFUTED as
  minimal (true minima Q4a).
- QE "emit-0x40-freely" ALWAYS carries ACCEPTED-not-byte
  qualifier.
- Primes + R12EF/R13-legs UNDEFINED in-wall (BLOCKED; proxy
  clean is NOT confirmation; R18 re-confirms).
- #53/#58 STANDS through R6/R17/R10/R18 (merge-proof-only
  credit; compverify-grade + cross-legs owed).
- M34-T5 279/279 + R18 336/336 are DIFFERENT proofs (merge
  oracle-recorded vs compverify port-side); never conflate
  counts across them.
- SPECAPPEND-R6 is second-hand via MAILBOX-#20 (no file in
  allow); direct fold owed when the file lands.
