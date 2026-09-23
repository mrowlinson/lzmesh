# REFRESH19-NOTES.md — OPEN-FIXES refresh19 (Q5-FOLD: mechanism PROBED + P0 re-scope + M35 re-scope u32+c19 + u6x-FLUSH6 + SPECAPPEND-R7 + MAILBOX-#21)

Date: 2026-09-17. Folds: Q5-ANSWERS (3652 oracle decodes:
(a) Q1 SUB-LEG x10 shapes ANSWERED + A5 REFUTED, (b) B1
edges bisected + misfire mechanism, (c) B2/B3 exclusion
NO/NO, (d) N-regime confirm + 4 corrections, (e) REV-8-vs-
valids keyed discriminant + impossibility proof) +
GAPLOG-u6x FLUSH6 (R10R1/R10R3 repro heads mechanism-
probed from manifest head-hex, narrow plan drafted, ZERO
hunks yet) + DECISIONS M35 T1-T2 CHECKPOINT (RE-SCOPED:
enc-u32 TC2 + dec-c19 B2; u6x ZERO code cut, separable;
T3-T6 owed) + SPECAPPEND-R7 direct (normative NONE; 9
entries incl perf-R4 MUSTs first fold) + MAILBOX #21
(SUPERSEDED) + AUDIT-R19 ABSENT (ENOENT, no round) +
mailqueue-r22 ABSENT (tail = #21) + prior OPEN-FIXES +
REFRESH18-NOTES. No .c read. No commits.

## Source-by-source delta

- Q5-ANSWERS FOLDED (ran, ORACLE-ONLY, 3652/6000 decodes,
  0 crash/nondet): (a) Q1 SUB-LEG x10 shapes: A1 dual-
  class (counts C01/C11 per regime; S7 positional; tag-11
  refused ONLY 09/low2/N=1 ctx); A2 key (led,L0[6],T)
  sets (P1 REFUTED at (09,00,T=1) -> popcount==2-even);
  A3 lo-sets per ctx (lo=0 ACCEPTS outside s01, P1
  REFUTED there); A4/A6 hold (L0[0]=09 pair-ctx, L0[1]=
  00 EXACT, L0[9] FREE); A5 REFUTED (L0[6] FULL n=255 =
  NONZERO, not one-hot-8, in s01ctx-n100). (b) B1 edges:
  single-tok floor = exact-native knife-edge ([23,0xFE]
  n=33 / [55,0xFE] n=65, NO u8 cap, 0xFF REF u32-chain);
  MISFIRE MECHANISM = fixed-offset L-read parses a DATA
  byte as L on multi-token RAW -> bogus out-of-range ->
  refuse; PREDICTS R10's 21 are multitok (tc>1); u6x
  rule: arm B1 ONLY on tc==1 + tok-pattern + L-form.
  (c) EXCLUSION: B2-refuse NO (data decodes through
  everywhere probed); B3-refuse NO on B1-side (bo==fo
  parse-proof) / live-but-passing Q1-side (P1 B3 re-
  confirmed). (d) N-REGIME: CONFIRM 09/low2/N=1 cell +
  0214-structured class; CORRECT 4 rows (41-led bit0/N=3,
  91-led dual C01/C11, 02-led count-type, 09-led L0[6]-
  split); led NEVER keys N alone; R10's 26 span MANY
  cells incl (led,N) absent from Q3-QA. (e) REV-8-vs-
  valids: keyed YES, universal NO (impossibility proof:
  s02 passes N/fails L0[8], N-kills pass L0/fail N);
  MINIMAL = keyed conjunction REFUSE iff [L0 matches a
  KNOWN-regime key] AND [that regime's rule FAILS];
  unknown ctx => SKIP (fail-closed accept); s01-ctx
  bytes ~13 pinned (L0[9] EXCLUDED: FREE). Still-OPEN
  1-6: T=0 outside (09,one-hot); S7 L0[8] FULL; 09-led
  59B; 01-led N=7; true-R10-bytes parse-audit (Pass0);
  L0[6] one-hot-vs-nonzero ctx boundary. Verdict: u6x
  UNBLOCKED (narrow Q1 by (a)+(d), re-gate B1 by (b),
  gate predicate (e)). NOTE: Q5 does NOT close Q4b+
  followups (higher-u/texture/L4/H1-H2/outpos/abc-pin/
  59B-75B still owed, queryprobe lane).
- GAPLOG-u6x FLUSH6 FOLDED (P0 remedy, reads DONE, ZERO
  hunks): R10R1 e05 26B head (ds=31 bo=fo=15, tok=0xca
  ARM, L=blk[11]=0 vs [27,28]) -> B1 OVER-FIRE
  CONFIRMED from head bytes; R10R3 e00 51B head (L0[0]=
  09, L0[4]=00 vs even-nonzero, L0[5]=0x80 vs 00) ->
  Q1 OVER-FIRE CONFIRMED, runs100-class. Narrow plan:
  Q1-51B arm iff L0[4,5,6] s01-signature else SKIP
  (keeps 5 N-mutants + s02-A3); 59/75 L0-ctx OPEN ->
  HOLD as-is + flag (Q5(a) tables now FILL this — plan
  predates Q5-consumption, update owed); B1 arm iff
  modes match P1-evidence (Q5(b) SUPERSEDES: tc==1 +
  tok-pattern + L-form). NEXT: footer_parse/modes
  layout, then HUNK1. Pass0 urgency still HIGH (run
  BEFORE first hunk; now confirmatory: tc>1 prediction
  + 26-ctx census).
- M35 CHECKPOINT FOLDED (T1-T2 only, NOT closed; RE-
  SCOPED vs r18): M35 = enc-u32 TC2 + dec-c19 B2 (NOT
  dec-u6x-first). T1: u32 VERDICT + c19 VERDICT read;
  enc diff EXACTLY 8 u32 hunks (want u30->u32 LAST +
  566-line section, 0 u31/u33, E2b header intact); dec
  diff EXACTLY c19 region (16 lines + 1-line wire, u6q
  intact, M23 comment kept); RACER CHECK: u6x log
  FLUSH5 reads-only, ZERO code cut, 0 u6x refs in lane
  dec -> dec-c19 SEPARABLE. T2: wholesale cp both lanes
  (enc cmp identical); M23 re-apply + gates next. u6x
  -> NEXT dec merge (M36 re-scoped, see counts). R19
  census now post-M35 (u32); R11 post-M36(u6x); R7
  waits clean dec (M36).
- SPECAPPEND-R7 FOLDED direct (was second-hand-owed for
  R6; R7 new): 9 entries, normative NONE (proof-record
  + correction-record; Q1-narrow + B1-re-gate ride u6x
  docket); tables APPENDIX-H §§H17-H23; v2.md unedited.
  Entries: audit-R17 + audit-R18 + R18 + u32-TC2 Final
  + c19-B2 Final + perf-R4 + refresh17-fold + verdict-
  r15 + M35-checkpoint intake (T2 only). perf-R4 FIRST
  FOLD here (DUT=M33 enc-u29/dec-u6w): determinism
  96/96 PASS + self-roundtrip PASS + A1-ENC-NOINV PASS
  + A2-DEC-LEVELBLIND PASS + enc-2x may-grow PASS
  (worst systematic 1.65x runs-reject-path, zeros/e00
  FLAT, NO >=2x) + dec-no-growth ~1.0x + ceiling-no-
  cliff PASS; oracle MUSTs (a)(b) UNVERIFIED (wall);
  HUF-bearing dec rate GAP; A5 carried INFO. NOTE:
  audit-R18 downgrade of 2/9 refresh17 closes recorded
  in-line (IOS-intake + R16-reopen).
- MAILBOX #21 SUPERSEDED (M35-absent + u32/c19b VERDICTs
  + u6x-FLUSH5 + R18-port-side + AUDIT-R18-labels +
  PUBLISH-R1 + Q5-absent — all closed/superseded HERE
  by M35-checkpoint + Q5-fold + R7-fold + u6x-FLUSH6;
  #21's "NO M35" now stale: M35 T1-T2 EXISTS re-
  scoped).
- AUDIT-R19 CONFIRMED ABSENT (no round): ENOENT direct.
  No new audit; audit-R18 T1-label + T4-gap + T2-flag
  stand unmodified.
- mailqueue-r22 ABSENT: MAILBOX tail = #21 (no #22).
  Next mailbox intake owed on file.

## P0 re-scope (mechanism PROBED; u6x-code + R11 remain)

- P0-Q1 sub-question (26 e00 over-fire): MECHANISM
  CLOSED by Q5(a)+(d). Per-ctx sub-leg tables x10
  shapes (A1 counts/positional, A2 (led,L0[6],T) sets,
  A3 lo-sets, A4/A6 hold, A5 REFUTED nonzero) + N-
  regime corrections (41/3, 91/2, 0222/count outside
  Q3-QA; same-cell outside P1 L0 sets) explain ALL 26
  as port-s01-gate over-fire. REMAINS: u6x-code ctx-
  keyed narrow per tables (59/75 HOLD-as-is plan now
  FILLABLE from (a)) + R11 26/26 re-accept proof.
- P0-B1 sub-question (21 e05/e09/e01): MECHANISM CLOSED
  by Q5(b) + u6x-FLUSH6. Fixed-offset L-read misfire
  on multi-token RAW (bisected edges, floor knife-
  edge, no u8 cap) predicts 21 = multitok tc>1;
  R10R1 head CONFIRMS B1 FAIL vs oracle-ok. REMAINS:
  u6x re-gate (arm ONLY tc==1 + tok-pattern + L-form)
  + Pass0 confirmatory (tc>1 census) + R11 21/21.
- P0-exclusion sub-question: CLOSED by Q5(c). B2 NO +
  B3 NO on B1-side (parse-proof); Q1-side B3 live-but-
  passing. No u6x work (documented, not gated).
- P0-REV8 sub-question (8/8 re-close): PREDICATE
  ANSWERED by Q5(e). Keyed conjunction (known-regime
  key AND regime-rule-fails); universal separator
  IMPOSSIBLE; unknown ctx SKIP. REMAINS: u6x implement
  + R11 8/8 re-close (binary proof still owed).
- Split <=26/>=21: UPGRADED mechanism-unprobed ->
  mechanism-PROBED (Q5 tables + FLUSH6 heads). Pass0
  DOWNGRADED to confirmatory (tc>1 prediction + 26-ctx
  census on true R10 bytes; still BEFORE first hunk).
  R16-probe NARROWED but OWED (misfire-existence now
  proven on R10 heads + oracle-native equivalents;
  R16 still decides QA-frozen-blob legs on M33 port
  decoder + round-2 multi-block/Huffman).
- Q5 still-open 1-6 -> u6x docket (T=0-outside, S7-
  L0[8]-FULL iff 0214-gated, 09-led-59B, 01-led-N7,
  L0[6]-boundary) + Pass0 (true-R10-bytes). Bake
  warning STANDS (merge un-narrowed gates = bake 47
  refuses; A5-refutation adds: never bake L0[6]
  one-hot).

## Counts

- Closed this refresh19: 6 (Q5-batch FOLDED 3652 (a)-
  (e) ANSWERED; u6x-FLUSH6 FOLDED repro-heads + narrow
  plan; M35-checkpoint FOLDED T1-T2 re-scoped u32+c19;
  SPECAPPEND-R7 FOLDED direct + perf-R4 first fold;
  AUDIT-R19 absent-CONFIRMED no-round; mailqueue-r22
  absent tail-#21) + MAILBOX-#21 SUPERSEDED + R18-
  bundle ROLLED to R19-bundle.
- New/updated this refresh19: P0 row RE-SCOPED
  (mechanism PROBED per (a)-(e); u6x-code + R11 remain;
  Pass0 confirmatory; R16 narrowed-but-owed; bake
  warning + A5-trap) + M35 row RE-SCOPED (enc-u32 +
  dec-c19, T1-T2 checkpoint, T3-T6 owed; u6x-first
  order VACATED — u6x separable zero-code) + M36 row
  RE-SCOPED (dec-u6x merge-pending post-VERDICT; was
  enc-u32) + R19 UPDATED (u32 TC2 census post-M35, was
  post-M36) + R11 UPDATED (post-M36(u6x); DUT currency:
  R10 DUT=M33, M35 lands u32+c19 first) + R7 STAGED
  (waits clean dec M36) + TC1-label trap carries +
  Q4b+ still owed (Q5 answers P0-mech, NOT Q4b+) +
  perf-R4 folded (enc-2x PASS 1.65x, oracle MUSTs
  unverified, HUF-dec-rate GAP) + R19-bundle rollover.
- Open: 24 (unchanged count, re-scoped internals): 1
  P0 (mechanism-probed / u6x-code / R11-owed) + 1 P1
  (ZA-415 remainder; REV-8 predicate-answered re-close-
  owed-post-narrow); split-deciders 2 (Pass0
  confirmatory + R16-probe narrowed complementary);
  intake 1 (IOS-R2 PENDING-direct); audit-owed 2
  (S5.2-gap/T5-replay + G4-stale); encoder docket 4
  (E1-remainder + E2c-floor + E-B2-general + ENC-
  PARITY; TC2 out-to-M35); 0 test-pins red (933/0
  green-but-proven-blind; TC1/trailing/R10-shape pins
  + q1-gate review owed, not red); merges-pending 2
  (M35 u32+c19 checkpoint T3-T6-owed + M36 dec-u6x
  post-VERDICT); rerun bundle R19; models lump
  (R-002/R-100/Q26/U9-beyond/U15-G4LONG/G8/R-015-mech/
  R-116/dup-slot/S4.4-C-NEW1/U25-HUF/j==0/U27-REM9-
  live/g2b-reverse/rem<9-analogs/U23-TOKREPEAT-watch/
  wider-trail+NARROWED/QE-modes+wording-fixed/tag-11-
  REFUTED/N-regime-Q5-corrected+L4-basis/Q4b+-
  followups/S5.7c-L1-DENIED-M34/U32-TC2-M35-checkpoint/
  c19-VERDICTED/u6x-FLUSH6/Q5-ANSWERED-abcdef/R-081-
  partial/audit-R17-split-PROBED/Pass0-confirmatory/
  R10-books/R18-books/audit-R18-split+label/S5.2-gap/
  T5-replay/publish-B1-B10/R19-owed/perf-R4-MUSTs/
  Q5-open-1-6; R12C/D closed, F5-moves reclassified,
  OVH/LENORD refuted, TOKREPEAT done, E2c-floor live,
  U29-labels CLOSED-out, U30-TC1 CLOSED-out, u6v-B1
  refuted out, QB-closed-untestable out, Cand-A-DEAD
  out, k11-REFUTED out, s313-CLOSED out, REV-8-closed-
  leg out, R16-probe narrowed-IN, IOS-R2-GO out-to-
  intake, A5-one-hot REFUTED out); batch-7 (+publish-
  R2 feeder).

## Ranking rationale (P0 mechanism-probed, u6x-code TOP; M35-close next; R11 critical path; R7 staged)
Decoder is P0: Q5 PROBES the mechanism audit-R17 left
unprobed — 26 e00 explained by per-ctx sub-leg tables
+ N-regime corrections, 21 predicted multitok tc>1 by
the fixed-offset-L misfire, B2/B3 excluded, REV-8
predicate keyed. u6x reads are DONE (FLUSH2-6: gate
text + call sites + APP-H + AMENDLOG + repro heads);
FIRST HUNK is next — Pass0 confirmatory + R16-probe
(narrowed) should still run BEFORE the hunk bakes ctx
assumptions. M35 (u32+c19, T1-T2 done) closes WITHOUT
u6x (separable, zero code cut); u6x rides M36 post-
VERDICT. R11 re-fuzz post-M36 (0-new-rows gate +
R10R1/R10R3 regression + REV-8 re-close) decides the
P0. REV-8 8/8 closure stays binary-proven-but-UNSAFE
(re-close owed AFTER narrowing). ZA-415 persists P1.
#53/#58 forged-vector stays merge-proof-only. G2 933/0
+ G4 1232/0 GREEN but PROVEN-BLIND (G4 GO-STALE
qualifier owed).
Encoder second, TC2 in-merge: M35 T3-T6 close the u32
TC2 merge (T5: interior-r2+trail flips ident-or-style-
delta? self + cross legs decide); R19 census owed
post-M35; packer-core re-owed after TC2 per census
order. E1 net unmeasured until R7 post-clean-dec.
Proof bundle third (M35 T3-T6 + M36 + R11 critical-
path + R19 post-M35 + R7 staged + COMP-R10 fold +
Pass0 + R16-probe + T5-replay + wrap + M12 + o79-guard
+ pins + C-NEW1 + primes-defs; unit 933/0 GREEN-but-
blind). Models fourth. Perf/docs batch last
(+publish-R2 feeder: promote only after B1-license +
B5-GO-verdict; perf-R4 enc-2x PASS filed).
Re-rank u6x/u30/u32/c19b/Q1: u6x = P0-REMEDY coding
(FLUSH2-6 reads done, Q5 consumed, HUNK1 next; M36
depends on its VERDICT); u30 = CLOSED-PROVEN merge-
grade + R18 port-side re-proven (label per audit-R18
T1); u32 = IN-MERGE M35 T1-T2 (TC2 VERDICT live, T3-
T6 owed); c19b = IN-MERGE M35 T1-T2 (B2-leg LIVE);
Q1 = MECHANISM-PROBED (ctx tables live, code narrow
owed, bake bakes 47 refuses).

## Reruns owed (verify lanes, not triage)

1. M35 T3-T6 close (merger, IN FLIGHT): build zero-
   warning + unit re-gate (933-baseline + TC2-shape
   blindness note) + selftest + T5 (u32 TC2 3-leg:
   interior-r2+trail flips ident-or-style-delta? +
   c19 B2-leg o79-guard TRUE-o79 self+cross + tag-11-
   shape legs) + T6 smoke. DUT-becomes M35.
2. COMP-R19 u32 TC2 census post-M35 — RE-SCOPED (was
   post-M36): TC1-style flips? R-class legs? 0 other
   rows move vs R18 DUT=M34 baseline? R18 132-flip +
   TRAIL/R12CD pins are the frozen compare.
3. M36 dec-u6x merge (after u6x VERDICT; RE-SCOPED,
   was enc-u32): Q1 ctx-narrow + B1 tc==1 re-gate;
   o79-guard + tag-11 + REV-8 re-close MANDATORY at
   T5 (M31 lesson); q1-gate pin review.
4. FUZZDEC-R11 post-M36(u6x) — CRITICAL PATH (0-new-
   rows gate + R10R1/R10R3 regression + REV-8 8/8 re-
   close; same pools/seeds/pinned oracle; R10 DUT=M33;
   M35 lands u32+c19 first; doubles as P0-close
   proof).
5. Fullbattery-R7 post-clean-dec, re-baselined —
   STAGED for M36 (E1 drop incl u27+u29+u30+u32 + TC1/
   TC2 flips + E2b-640/E2c-108 HEAD counts + TRAIL 96
   + g2b E1 growth + E2a ceiling hold; decode-0 MUST
   hold = Q1/B1 safety re-gate; s313 already closed
   Adv-0; R6 DUT=M28c stale enc + pre-u6w dec).
6. Audit-R17 Pass0 parse-audit, now CONFIRMATORY
   (verify lane, no build): parse 259 e00 added rows
   + 21-valid tc census (multitok tc>1? 26-ctx census
   vs Q5 tables?). Q5 prediction CONFIRMED-or-
   refined. Runs BEFORE u6x first hunk (HIGH: narrow
   plan drafted, hunk not cut). Pass1 (1 build, only
   if Pass0 inconclusive): B1-SKIP-only redrive
   259+21.
7. Audit-R16 Q1-misfire probe, NARROWED complementary
   (run with Pass0): QA frozen oracle-accept tag-11
   blobs + R8R1/s01 control to M33 port decoder (<50
   decodes, no oracle). Misfire-existence already
   proven on R10 heads + Q5 equivalents; R16 still
   decides QA-blob legs + round-2 multi-block/
   Huffman heads.
8. COMP-R10 fold (implied ran; u23 census compverify-
   grade; cite nothing beyond R11/R12/R13/R14/R17/R18
   restatements until folded; verdict10 graded R10
   direct — triage still owes fold).
9. T5-REPLAY at wall-lift (audit-R18 experiment):
   rebuild 6 TC1 golden inputs, port-enc + oracle-enc
   + o-dec-p + p-dec-o (~72 execs + freeze). ANY
   nonident/refuse REFUTES the load-bearing M34-T5
   leg. Extension: 12-cell sweep-flip oracle-accepts
   sample.
10. S5.2 battery at wall-lift: sweep-132 oracle-
    confirm (E1 re-baseline) + TRAIL/R12CD oracle re-
    compare on M34+ DUT + R12CD lane-exact inputs
    (GAPLOG-u27 out-of-wall). Nothing in R18 citable
    as S5.2 until then.
11. Wrap-probe rerun with updated offsets (79B 3-block
    frames) + oracle cross-legs (closes #53 forged-
    vector + #58 u6r legs beyond merge-proof; R18
    also no wrap coverage).
12. M12-62879/80 re-probe vs 3-block frames (CLI rc
    vs byte-exactness; enc/fuzz lanes).
13. R-R15 discriminating cell (§G-2) + R-116 dual-
    fault battery (NO wrap-adjacent shapes until
    C-NEW1 ruled).
14. D-B7 positive boundary probe (audit #14) +
    Huffman-emit cell + oracle cross-decode (audit
    #28) + Q26 collision cell + F §2 MTF vector + A2
    quiet-rig rerun + Linux LSan/ASan + HUF-bearing
    dec rate (perf-R4 GAP) (all still owed).
15. U23-TOKREPEAT watch (unobserved; R12B zero COMP/
    COMP non-ident, R12+R13+R14+R17+R18 add zero; R17
    discovery gap/lead/xyz families silent) + u21/u23
    rem<9 analogs (sibling-owned; u23 n29 golden needs
    re-proof if gated; u27 carries its own U27-REM9
    live).
16. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/
    M6/M7 controls as CR battery) + D-G1..D-G4
    coordinator application to SPECFINAL-v2 + Q1
    family-gating rule (QA P1-UNSAFE: (i)/(ii) s01-
    scoped or dropped; coordinator-owned; now P0-
    urgent, Q5 tables are the evidence base) + S5.7c
    L1-ticket (e01 take-point lane ticket; DENIED for
    M34 per R18, stays lane-owned, oracle-side
    arbitration) + S5.2 conformance-battery spec
    (audit-R18 T4).
17. o79-leg guard (M31 lesson): multi-block L0 legs
    (self + oracle-cross on TRUE o79 79B/62880B) +
    tag-11-shape legs (QA) mandatory for every dec
    merge; M35 must run both at T5 (c19 leg); M36
    must run both + REV-8 re-close legs.
18. Test lane: trailing-short + TC1 unit/battery pins
    (pin-able NOW vs M32 202/202 + R17 96/96 + M34
    279/279 — cheapest close overall) + R10-shape
    pins (469 shapes unit-blind; pin vs R10R1/R10R3
    + added_r10.log valid list) + TC2-shape pins
    post-M35 (pin-able vs u32 1721-probe record) +
    m31-q1-gate 20/0 REVIEW (s01-scope, must not bake
    the refuted universal; A5 adds: must not bake
    L0[6] one-hot) + idx-8B rule check for N-rule
    consumers + n39-shape pins (M28 green-but-blind
    note carried).
19. Primes definitions (coordinator): r0l/r3c/x8vo
    shape bytes or claim-set pointer + "R12EF+R13
    legs per c19" definitions (R18 re-check BLOCKED;
    proxy is NOT confirmation).
20. Q4b+ followups (queryprobe lane; Q5 answers P0-
    mech, NOT these): higher-u onset formula (u>26) +
    C2-vs-C4 HUF texture mechanism (S5.5 bits>=8n
    per-substream) + Q4d L4-vs-context basis + H1/H2
    confound split (dc=0 vs dc=1) + outpos-shift +
    abc-pin + 59B/75B multi-context + R-081 bisection
    + tag-11 round-2 + Q5-open-1-6 (T=0-outside, S7-
    L0[8]-FULL, 09-led-59B, 01-led-N7, L0[6]-
    boundary).
21. IOS-R2 direct fold (when file lands in read-allow;
    intake-only until then; agree-cells-only blind
    spot needs absolute pins next round).
22. G4 GO-STALE qualifier (verdict lane, with next re-
    grade; audit-R18 T2 flag: smoke corpus PROVEN
    blind like G2).
23. Publish-R2 (after B1-license + B5-GO-verdict;
    refresh on R11+R18+R7 verdicts + M35 tail; feeds
    B8/B9).

## Traps (do NOT regress)

- R18 DUT=M34 (enc-u30 + dec-M33-u6w); R18 says NOTHING
  re u32/c19/u6x (all lane-side, unmerged at R18 time).
- M35 RE-SCOPED: enc-u32 TC2 + dec-c19 B2 (T1-T2
  checkpoint, T3-T6 owed); u6x is NOT in M35
  (separable, zero code cut). Never cite r18 "M35
  dec-u6x-first" (vacated) or "M36 enc-u32" (now M35).
  M36 = dec-u6x post-VERDICT.
- R11 DUT currency: R10 DUT=M33; M35 (u32+c19) lands
  FIRST; R11 runs post-M36(u6x) same pools/seeds/
  pinned oracle. Never cite R11 as post-M35.
- R19 = u32 TC2 census post-M35 (re-scoped from post-
  M36). R7 staged post-clean-dec (M36), not post-M35.
- Split is mechanism-PROBED (Q5 tables + FLUSH6 heads);
  NEVER cite "mechanism-unprobed" (stale) or bare
  "26 Q1 / 21 B1" without the Q5-table basis. Pass0
  confirmatory + R16-probe narrowed; both still owed
  pre-hunk.
- Q5 answers P0-mechanism ONLY; never cite Q5 for Q4b+
  (higher-u/texture/L4/H1-H2/outpos/abc-pin still
  owed) or for true-R10-bytes (oracle-native
  equivalents, every base RT-verified; true bytes
  need Pass0 lane).
- Never bake L0[6] one-hot (A5 REFUTED: NONZERO in
  s01ctx); never bake Q1-as-is or B1-as-is (bakes 47
  valid-refusals). Q1-59/75 HOLD-as-is plan is now
  FILLABLE from Q5(a) — never cite "59/75 OPEN" as
  blocking u6x.
- REV-8 8/8 closure is binary-proven but UNSAFE; re-
  close owed AFTER narrowing or the proof voids. Never
  cite closure as safety. Keyed predicate (e) is the
  gate spec, not a proof.
- Never cite R18 "TC1-CONFIRMED" unqualified; use
  audit-R18 T1 label (TC1-PROVEN port-side, goldens
  oracle-recorded, sweep oracle-owed).
- Never cite "0 refutes" without port-side-only
  qualifier.
- Never cite M34-T5 oracle legs beyond record-only
  (zero files kept; systemic M32-T5 same practice,
  load-bearing for the label, not M34-specific
  fault).
- Never cite R18 as S5.2 conformance (gap CONFIRMED
  T4).
- Never cite IOS-R2 GO as direct-measured (intake-
  only until direct fold).
- u32 TC2 byte-identity NOT claimed (S5.9.a); oracle-
  accepts DERIVED via S1.4 shared decoder (141 COMP
  lane-decoded exact); merge battery decides ident.
- c19 PRE-side is FLUSH4-carried, not re-measured at
  FLUSH6 (white-box + V-zaout carried); FLUSH6 adds
  G_OVL flip leg + 1721/0 no-regress corpus. Never
  cite FLUSH6 as full PRE/POST re-proof.
- G2 933/0 + G4 1232/0 GREEN but PROVEN-BLIND to R10
  shapes (469/469 unpinned); never cite unit/smoke-
  green as over-fire evidence. G4 needs GO-STALE tag.
- R6 DUT=M28c (M27-green + u24/u26): enc ceilings
  only, dec says nothing re merged Q1/B1; never cite
  R6 counts as HEAD state.
- E2b +181 RESOLVED as style-delta exhaust (audit-
  R16); never cite as defect or regression (S5.7c
  ticket is arbitration, not a bug; DENIED for M34
  per R18).
- 129/185 R14 style deltas + 56 both-valid: S5.9.a
  both-valid, count-neutral; never cite as defects.
- 35B u25 pin BANNED (oracle-refuted; oracle emits
  32B); cite M28 T5b 32B pin only.
- F5/bandext moves = IDENTITIES post-R13 (never cite
  as E2b->E1 growth); only g2b reverse remains a
  both-valid move.
- R10-numbers ban: COMP-R10 fold owed; cite nothing
  beyond R11-R14/R17/R18 restatements until fold runs
  (FUZZDEC-R10 IS folded; COMP-R10 is a different
  round).
- u6v-B1 REFUTED (M31 o79 misfire); B1-narrow HOLDS
  o79 (M33 20/20) but its single-shape safety
  generalization is FALSIFIED (R10 51 fams); Q1-carry
  REALIZED-HAZARD (R10 over-fire measured).
- Q1 s01-only scoping rule (QA P1-UNSAFE); tag-11
  universal + N=1-gate REFUTED outside s01.
- s313 CLOSED on battery (R6 Adv-0 via M23 u6r); no
  spot re-probe owed; QC boundary + QD confirm stand
  oracle-side.
- R17 IS the TRAIL census (R15/R16 numbers skipped/
  absent); R18 is the TC1 port-side census; R6/R7 are
  fullbattery rounds (R7 staged post-clean-dec); R19
  is the TC2 census (owed post-M35).
- QB closed-untestable (capped, LOW-VALUE); Cand-A
  DEAD (spec-illegal + measurement-dead); k=11
  REFUTED as minimal (true minima Q4a).
- QE "emit-0x40-freely" ALWAYS carries ACCEPTED-not-
  byte qualifier.
- Primes + R12EF/R13-legs UNDEFINED in-wall (BLOCKED;
  proxy clean is NOT confirmation; R18 re-confirms).
- #53/#58 STANDS through R6/R17/R10/R18 (merge-proof-
  only credit; compverify-grade + cross-legs owed).
- M34-T5 279/279 + R18 336/336 are DIFFERENT proofs
  (merge oracle-recorded vs compverify port-side);
  never conflate counts across them.
- SPECAPPEND-R6 is second-hand via MAILBOX-#20 (no
  file in allow); direct fold owed when the file
  lands. SPECAPPEND-R7 folded DIRECT here.
