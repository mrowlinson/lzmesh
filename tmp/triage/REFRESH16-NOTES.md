# REFRESH16-NOTES.md — OPEN-FIXES refresh16 (M33+M34 MERGED + R6 + Q4 + u31/c19b + audit-R16 + census)

Date: 2026-09-17. Folds: DECISIONS.md M33-CLOSED (dec-u6w
B1-narrow MERGED T3-T6: 933/0 + 20/20 o79-ident + smoke)
+ M34-CLOSED (enc-u30 TC1 MERGED T1-T6: 933/0 + 279/279
18/18 ident, c19 HELD-no-verdict) + Q4-ANSWERS (Q4a
minimal-HUF + Q4b boundary + Q4c trailingxHUF + Q4d p12
+ Q4e seq/text) + DIVERGENCE-R6 (M28c DUT, 17731 =
16983+0+640+108, decode-0, Adv-0) + GAPLOG-u32 Tasks
1/2a-c/5 (TC2 wired, compile green) + GAPLOG-u31 VERDICT
(clean NEGATIVE) + GAPLOG-c19b FLUSH4-5 (B2-leg DONE,
no VERDICT) + CLAIMS-AUDIT-R16 (E2b style-delta + close
challenges + census-durable + Q3-fold + Q1 experiment)
+ HUF-CENSUS-R1 (E1-HUF 78.5% + attack order) + verdict
REFRESH14-NOTES (9/21 HOLD ~96%, context only) +
MAILBOX tail #16/#17 (superseded HERE) + prior
OPEN-FIXES + REFRESH15-NOTES. Fresh write (no R16 file
present; no prior-attempt flush to resume). No .c read.
No commits.

## Source-by-source delta

- M33 Round-21 CLOSED (dec-u6w B1-narrow, DEC-ONLY, enc
  held): T3 build zero-warning. T4 unit 933/0 over 34 =
  EXACT pre-merge baseline (M32 888/0/31 + 45 test-lane
  q1-skip 17 + q1-gate 20 + b3-index 8); comp-roundtrip
  L0cap PASS = M31-refutation shape FIXED; zero FAIL =
  no REFUSE. T4b selftest OK. T5 20/20 o79-ident (port==
  oracle 79B BYTE-IDENT; leg1 ACCEPTS 62880B exact was
  rc10; leg2/leg3 exact; ZA-B1 single-L0 base-accept +
  lo-1/hi+1 both-refuse both sides; Q1 s01-context forges
  forge_51 + s02 both-refuse both sides; 1 probe-harness
  expectation fix n=100 23B-not-27B, code untouched).
  T6 smoke PASS 1232/0. Close: dec 1751/62622B (= T1
  u6w-lane size + M23 comment line), enc M32 4649/
  170371B 0 u30. FIRST dec merge in 7 rounds M26-M33.
  NOTE: T5 did NOT Q1-family-gate (diff = u6v-6 + u6w-2
  only) — QA verdict-rule FIRES post-merge (Q1-gating
  stays TOP; audit-R16 experiment decides cheapest).
- M34 Round-22 CLOSED (enc-u30 SHAPE-R-TC1, ENC-ONLY,
  dec-c19 HELD): T1 u30 VERDICT Final read (4025/0, 6/6
  + 123/123, C11 clean, ident NOT claimed S5.9.a); u31
  ZERO code bytes (grep-0 + lane-mtime-predates-log,
  separation trivial); pre-diff EXACTLY 8 u30 headers
  (+509 = 4649->5158, 13 u30 refs, 0 u31, term intact).
  c19 HELD per brief: NO ## VERDICT line (log ends
  FLUSH5 "C19-CONT B2-leg DONE", only VERDICT hit =
  audit-cite L23; verdict conjunct fails, M31
  merge-only-if-final precedent). T2 wholesale cmp-
  identical 5158/186981B, zero merge edits; dec untouched
  M33. T3 zero-warning. T4 unit 933/0 = per-binary
  EXACTLY M33 baseline (no pin covers short-live+trail
  shapes, M28/M32-class blind spot, test-lane follow-up).
  T4b selftest OK. T5 279/279 ALL-PASS: 6/6 goldens x3
  lane-EXACT (C1 n32 26B R1 / C2 n43 29B R2 / C3 n35
  30B R3 / C4 n42 28B R1 / C5 n302 30B 5B-len-esc / C6
  n39 34B R8-litc10, tag 01, modes/tokc/litc pins EXACT)
  + SELF 18/18 + oracle-dec-port 18/18 + oracle-enc
  IDENT 18/18 + port-dec-oracle 18/18 + e00 RAW x6 +
  determinism x6 + freeze (run22/u19n24/u28n39/o79+self)
  + vetoes (V-tier2 + V-R10 x3 + self). R1/R2 legs ALL
  byte-ident: U29-R1ABS + U29-CLASS inherit merge-
  ACCEPTED as oracle-identical (M32 legs hold for the
  combo) — audit-R16 transfer-flag RESOLVED HERE (legs
  RE-MEASURED on u30 shapes at T5, not inherited by
  citation). T6 smoke PASS 1232/0. Close: enc == u30-
  final verbatim (0 u31 bytes in lane at close), dec M33
  u6w (c19 excluded non-final). Zero files kept.
- Q4-ANSWERS (oracle-harness ONLY, 508 decodes, 0 crash/
  nondet): Q4a minimal-HUF ANSWERED: e00-L0 RAW->HUF
  onset SHARP 1-step per u (table u=1..26: last-RAW /
  first-HUF / bo/fo/len); MINIMAL HUF = u=2/litc=42
  43B (bo11 fo32); single-symbol lit-HUF emission-DEAD
  (all-eq NEVER HUF n=8..51, REPEAT>=22) -> u31 Cand-A
  confirmed dead BY MEASUREMENT (was spec-illegal only);
  k=11 REFUTED as minimal (NO lit-HUF at k~11 small-n;
  true minima (u=2,n=42) e00 / (litc=14) e05); 235/235
  ACCEPT + RT-OK. Q4b boundary ANSWERED: e05 core29+k
  trail-R RAW->COMP(non-HUF) flips sharp at R=k+1
  (k11..k14 pinned, litc=k+1, m=0001, bo==fo); C1-k11-
  R0 n=29 RAW35 oracle-AGREES-RAW in u28-veto nbhd; k=3
  core29 ALL COMP non-HUF; small-core B1 n<=26 65/65
  RAW veto-consistent; D2 u8n60+R: R5/litc13 m1=0 ->
  R6/litc14 m1=2 HUF SHARP (47B) = litc14 HUF onset
  (texture-dependent: C4-lead reaches litc18 m1=0);
  C3 low-u periodic ALL COMP NON-HUF (litc<=12, match
  eats); C4/D3 lead12+body30+R COMP non-HUF litc12..18
  then match-absorbs litc10 fixed-37B, no HUF thru R20,
  k14-R20 len-mode flip; B3 run22+R R1..R9 ALL RAW
  (R17 both-RAW confirmed oracle-side); B4-gap+R1/R2
  RAW; B2/B4-lead+R1/R2 oracle COMP m=0001 non-HUF
  winning-never-HUF. Q4c trailingxHUF ANSWERED:
  trailing-R drives lit-substream mode via litc (D2
  R5->R6 m1 0->2; D3 long-R match-absorbs); decode maps:
  H1 litc42/dc0 payload 16/16 REFUSE + index 4 ACCEPT-
  DIFF + ib ACCEPT-SAME + footer 11/11 REFUSE + litc
  EXACT-gate 14/14 incl 41/43 + tc 0/2 REFUSE; H2
  litc14/dc1/R6 [15,35) 20/20 REFUSE (ZERO tolerant
  bytes vs H1's 5) + ib ACCEPT-SAME + footer 10/10
  REFUSE; rule: HUF+trailing/match (dc=1) STRICTER
  than pure-HUF (confound noted: dc differs beyond
  trailing); HUF payload bit-strict both. Q4d p12 edge
  ANSWERED (17 decodes): minted Q3-p12 class; L1/L2/L3
  pin-10 CONFIRMED; L4: 00 ref / 01 ACCEPT-DIFF / 11
  ref -> Q3 "L1-4 pin-10" REFUTED for L4 (accepts
  {10,01}); L5 {01,10} CONFIRMED. Still OPEN: full
  L0-key, L4-vs-context basis, abc-pin, 59B/75B multi-
  context, u32 outpos-shift. Q4e seq/text ANSWERED:
  text240 e00 lit-HUF (m2110 litc240 190B) / e01 HUF
  lit+tok (m2101 litc86 103B) / e05==e09 IDENTICAL
  class+len (m2000 litc69 112B, L5==L9); seq256
  ascending RAW all 4 levels (262B). Still-OPEN:
  higher-u onset formula (u>26), C2-vs-C4 texture
  mechanism (S5.5 bits>=8n per-substream), L4 basis,
  Q3 carryovers.
- DIVERGENCE-R6 (M28c DUT = M27-green + u24/u26, PREDATES
  u27/u28/u29/u30/u6w; VALID campaign, 59752/59752, 0
  skipped, 4065.1s sliced; cache audit 112/112 +
  17731/17731 + per-cell sha): FAIL-ENC-only. ENC 17731
  = E1 16983 + E2a 0 + E2b 640 + E2c 108 (sum-exact);
  ALL other buckets 0. Per-sel e00 4515 (+-0 frozen) /
  e01 4704 (-67) / e05 4248 (-485) / e09 4264 (-485).
  E1 -1206 (u21/u23/u24 conversions; floors UNCHANGED
  s01-n43 e00 + s14-n24; zeros-43 now IDENT COMP 23B).
  E2a 0 HOLDS CLOSED. E2b 459->640 +181 (e01 155->450
  70% L1-parse-row packing skew; big-n runs converted;
  firstdiff@5 613/640; NEW 27 p==o same-size cells; 4
  p>o cells; all legs exact both sides 744/744). E2c
  120->108 -12 (runs->zeros TEXTURE FLIP: u26 veto
  killed runs-E2c F1-n29 IDENT RAW35, u23 zeros-COMP
  emits below TIER keep gates; n=25..35; legs exact).
  Decode ZERO holds R4->R5->R6 (DEC_A 59752 agree,
  DEC_P 0, ROUNDTRIP 0, NONDET 0). Adv 4->0 CLEARED
  (s313-maxlen port-refuses like oracle via M23 u6r
  arm — port-close PROVEN on battery, spot re-probe
  CANCELLED). COMP 12809/30432 = 42.1% (was 38.7%).
  DUT-currency: enc ceilings only (5x-stale enc + pre-
  u6w dec); re-baseline owed R7 post-M34 (ALSO a Q1/B1
  safety re-gate — new refuse gates unmeasured).
- GAPLOG-u32 Tasks 1/2a-c/5 FLUSHED (E1-NONHUF-R1 TC2,
  IN-PROGRESS): Task-1 pick SHAPE-R-TC2 = u30-TC1-live
  + EXACTLY ONE interior r==2 (u23-esc3 live) +
  trailing R[1,9] + u29-verbatim term, L1/5/9, rem>=9,
  litc<=10 (census-gated non-HUF: R16-durable upper
  bounds; Q4 ABSENT ENOENT at lane read; R16 transfer-
  flag respected: must re-measure term legs on u32
  shapes). Task-2a plan (parse/live-legality/len-lane/
  term-class/identities/gates/disjointness both-
  directions/freeze plan; MANDATORY real-decoder
  verify). Task-2b hunks 1-3 seam wiring (decls + want
  u30->u32 LAST + encode else-route; priors route
  identically). Task-2c hunk4 ~440-line section (layout
  + want + emit, terminator untouched, reuse u3/u4/u7/
  u19, no new grammar). Task-5 compile PASS zero
  warnings (fsyntax-only + -c). NEXT: Tasks 3/4 +
  VERDICT owed (flips + legs + lane-decode + freeze).
  NOTE: u32 picked TC2 (first u30-gap item) NOT the
  census packer-core sequence (u32-packer -> u33-shape);
  packer-core round re-owed after TC2 (attack order
  stands, lane chose adjacent non-HUF first).
- GAPLOG-u31 VERDICT (HUF-R1 CLEAN NEGATIVE, zero enc.c
  edits): Cand-A spec-illegal (S5.5 all-eq->REPEAT
  MUST) + NOW measurement-dead (Q4a all-eq NEVER HUF)
  -> DEAD, row re-scoped out. Cand-B k=11 triple-
  blocked + minimal-REFUTED (Q4a true minima) -> row
  re-scoped to Q4a pins (u2/litc42/43B e00, litc14
  e05). Sequence stands: R-081 bisection (Q4a PARTIAL:
  e00 onset table thru u=26; higher-u + texture-mech
  owed) -> tag-11 probe -> packer-core -> first shape.
- GAPLOG-c19b FLUSH4-5 (B2-accept leg DONE, VERDICT
  owed): FLUSH4 Task-3 ALL-OK (white-box POST 6757 /
  PRE 4461 checks 0 fails; flips 255x3 FAIL->OK out-
  exact; black-box V-c19 flip / V-normal / V-o79-multi
  / V-zaout-refuse all correct; no-new-refuse gate
  holds; scratch rm). FLUSH5 freeze (u6v/u6w bytes
  intact, line numbers unshifted) + compile clean +
  C19-CONT B2-leg DONE — but NO ## VERDICT line (HELD
  at M34 T1). Gaps: (floor,cap) sweeps = oracle
  followup; ZA-415 remainder oracle-GAP; Q1 binary run
  owed; true-o79-bytes never run. Cheapest dec close =
  VERDICT line -> M35 merge.
- CLAIMS-AUDIT-R16 FOLDED (DUT note load-bearing: R6 =
  M28c, says NOTHING about HEAD E2b/E2c; post-M28
  closes rest on R13/R14/R17 row-ident + structural):
  Task-1 E2b 459->640 = style-delta NOT defect UPHELD
  (firstdiff loci + 744/744 legs + bidirectional p>o +
  composition; PRIMARY u23/M26 S5.7c L1-row, SECONDARY
  u21/M25, u24/u26/u22/u6r/u6q EXCLUDED; COMP-expansion
  exhaust ~15% funnel; lane ticket owed e01 take-
  point, not a defect). Task-2 refresh15 closes
  challenged: (7) u6w SPLIT — B1-narrow UPHELD (M33-
  measured: 933/0 + 20/20 true-o79) / Q1-carry
  DOWNGRADED UNPROVEN (M33 T5 s01-only, tag-11 legs
  never run port-side); (8) u30 HELD-as-scoped
  (lane-final honestly bounded; transfer assumption
  FLAGGED — RESOLVED HERE by M34 T5 re-measure). Other
  9 spot-held. Task-3 census DURABLE as UPPER BOUNDS
  UPHELD (zero HUF merged thru M32; drains-only M29-
  M32; HUF fraction rises; M33 dec-only moves zero;
  R6-rerun owed). Task-4 Q3-fold CONSISTENT UPHELD (+1
  wording fix: QE "emit-0x40-freely" must carry
  ACCEPTED-not-byte qualifier — APPLIED HERE). Task-5
  weakest claim = Q1-as-is never-misfires-outside-s01
  + refutation experiment (<50 decodes, QA blobs
  frozen, verdict rule filed — ADOPTED as cheapest
  dec-risk close). Overall: UPHELDs adopted,
  DOWNGRADEs carried (Q1 UNPROVEN), gaps adopted into
  reruns (Q1-probe NEW cheapest; u30-T5 now CLOSED).
- HUF-CENSUS-R1 legs FOLDED (footer-only, 0/16983 walk
  errors): E1-HUF 13325/16983 = 78.5% (e00 97.2%);
  non-HUF 3658 (modes 0x000/0x200/0x009/0x040); combos
  lit-only 5177 / t+l+d 3165 / all-four 2916 (+10
  minors); R-081 edge (lit-HUF wins litc=12 pinned
  cells; tok-HUF min tokc=11 TENSION vs S5.5 (13,14]
  = spec question); top-3 shapes + decoder-provability
  (lit-only most provable; e00-n43 lane-out, attack
  e01/e05/e09 n=52..64); veto cross-check = NO
  collisions (shape-gate not count-gate); attack order
  u32-packer -> u33-lit-only -> u34-text511 -> big-n
  (stands; u32 chose TC2 first, re-owed). Durability
  UPHELD per audit-R16 (upper bounds, drain-only).
- Verdict REFRESH14-NOTES (context, verdict lane owns):
  9/21 hard-GREEN HOLD (G1/G2/G3/G4/G7/G9/G10/G13/G15
  + wall/iOS), ~96% HOLD (dec ~98 / enc ~91 / verif
  ~94 / publ ~54); blockers ranked (Q1-gating NEW TOP
  + c19-VERDICT + M34-T4-T6 + R10 + R18 + R7 + wrap +
  Q4/R-081 + pins + batch); cheapest closes (pins >
  c19-VERDICT > s313-CLOSED-zero-action > Q1-gating >
  M34-T4-T6 > R10 > R18 > R7 > wrap > Q4/R-081); reds
  12; in-flight M34-T4-T6 + c19 + Q1 + R10 + R18 + R7
  + u32 + Q4/R-081 + pins. §2/§3/§4 stale (refresh12-
  basis, 2 rounds stale). Triage does NOT re-derive
  percent. AUDIT-R16 ABSENT there (ENOENT) — folded
  HERE instead.
- MAILBOX tail #16/#17 SUPERSEDED HERE (#16: M32-close
  + M33-T1-T2 + R17/R9/AUDIT-R15/u30/u6w/c19 folds;
  #17: M33-CLOSED + M34-checkpoint + R6 + Q3 + census
  + SPECAPPEND-R5 + R13/R15 fold; both predate M34-
  close + Q4 + audit-R16 + u31/u32/c19b-FLUSH45).

## Counts

- Closed this refresh16: 13 (M33 CLOSED-MERGED dec-u6w
  933/0 + 20/20 o79-ident; M34 CLOSED-MERGED enc-u30
  933/0 + 279/279 18/18 ident; u30 TC1 merge-grade
  PROVEN R1/R2-RE-MEASURED (audit transfer-flag
  resolved); R6 leg FOLDED 17731 decode-0 Adv-0; Q4
  legs FOLDED Q4a-e; u31 VERDICT folded + Huffman re-
  scope (Cand-A DEAD, k=11 REFUTED); c19b FLUSH4-5
  evidence folded (B2-leg DONE, VERDICT owed); audit-
  R16 FOLDED (E2b style-delta + challenges + census-
  durable + Q3-consistent + Q1-experiment); census
  legs FOLDED (78.5% + attack order + no-collision);
  u32 Tasks 1/2a-c/5 folded (TC2 wired, compile
  green); s313 CLOSED-on-battery (Adv-0, spot re-
  probe CANCELLED); G2 gate HOLDS 933/0 M33+M34
  exact-baseline; QE wording fix APPLIED) +
  MAILBOX-#16/#17 SUPERSEDED.
- New/updated this refresh16: Q4b+ followups row (higher-
  u formula + texture mechanism + L4-basis + H1/H2
  confound + carryovers) + u32-TC2 pending row (Tasks
  3/4 + VERDICT owed; packer-core re-owed after) +
  S5.7c L1-ticket row (e01 take-point, audit-R16) +
  Q1-misfire probe row (audit-R16 experiment, cheapest
  dec-risk close, verify lane) + c19b row UPDATED to
  VERDICT-pending (M35-owed) + Q1-gating row
  STRENGTHENED (M33 merged as-is = live hazard; T5
  s01-only per audit) + N-regime row UPDATED (L4
  {10,01} REFUTES Q3 L1-4 pin-10) + E2b row UPDATED
  (style-delta verdict, e01-skew, ticket) + E2c row
  UPDATED (zeros-texture flip, u23 floor open) + wider-
  trail UPDATED (Q4b classes narrow: B3-RAW/R17-agree,
  B2/B4-lead winning-never-HUF, C3/C4 non-HUF) + E-B2
  UPDATED (Q4e text-HUF L5==L9 / seq-RAW-x4 scoping) +
  Huffman rows RE-SCOPED (Cand-A DEAD out, k=11
  REFUTED out, Q4a pins in, u33 shape n=52..64 stands)
  + R16-bundle rollover (R7 post-M34 + R18 + R10-fold
  + R10-fuzz + Q1-probe + wrap + M12 + o79-guard +
  pins + C-NEW1 + primes + M35-owed) + #53/#58 tension
  STANDS (R6 also no wrap rerun).
- Open: 19 (was 18: -2 merge-pending M33/M34 merged, -1
  s313 closed-on-battery, +4 new Q4b+/u32/S5.7c-L1/Q1-
  probe): 2 P1 (Q1-gating TOP live-hazard + REV-e00-8/
  ZA-415 pair R9-stable R10-owed); encoder docket 4
  (E1-remainder + E2c-floor + E-B2-general + ENC-
  PARITY; E2a out, u21/u23/u24/u26/u27/u28/u29/u30
  out, TOKREPEAT out, u25-35B out, E2b out, F5/bandext
  out, R1/R2 out, TC1 out); 0 test-pins red (933/0
  M33+M34 exact-baseline; TC1/trailing pins + q1-gate
  review owed, not red); 1 merge-pending (c19 VERDICT-
  owed -> M35); 1 rerun bundle (R16); models lump
  (R-002/R-100/Q26/U9-beyond/U15-G4LONG/G8/R-015-mech/
  R-116/dup-slot/S4.4-C-NEW1/U25-HUF/j==0/U27-REM9-
  live/g2b-reverse/rem<9-analogs/U23-TOKREPEAT-watch/
  wider-trail+NARROWED/QE-modes+wording-fixed/tag-11-
  REFUTED/N-regime-key+L4-basis/Q4b+-followups/S5.7c-
  L1/U32-TC2-gaps/Q4e-classes/R-081-partial; R12C/D
  closed, F5-moves reclassified, OVH/LENORD refuted,
  TOKREPEAT done, E2c-floor live, U29-labels CLOSED-
  out, U30-TC1 CLOSED-out, u6v-B1 refuted out, QB-
  closed-untestable out, Cand-A-DEAD out, k11-REFUTED
  out, s313-CLOSED out); batch-7.

## Ranking rationale (hunt TOP Q1-live-hazard; encoder TC2-pending + packer-queued; R7/R18/R10 owed; gate green)
Decoder holds TOP, upgraded from Q1-gated to Q1-LIVE-
HAZARD: M33 merged Q1-as-is into HEAD (933/0 + 20/20
o79-ident proves B1-narrow, but QA REFUTES the tag-11
universal + shape-gated N=1 the merged Q1 depends on,
and audit-R16 shows M33 T5 legs are s01-context-only).
Cheapest close = audit-R16 Q1-misfire probe (<50
decodes, QA blobs frozen, verdict rule filed) BEFORE
any Q1-family-gating rework; R10 post-M33 doubles as
Q1-hazard check + P1-pair re-test. c19 B2-leg is DONE
(FLUSH4-5 ALL-OK, no-new-refuse gate holds) — VERDICT
line only, then M35 (second dec merge exercises the
o79-guard a second time + tag-11 legs). REV-8 + ZA-415
persist R9 byte-stable (exclusions cap+wrap+overlong+
u6v-NULL silent, slack 2/417 closed); s313 CLOSED on
battery (Adv-0 via M23 u6r — ZERO action, spot re-
probe CANCELLED). #53/#58 forged-vector stays merge-
proof-only (R6 also no wrap rerun — tension STANDS).
Encoder second, docket = E1-remainder + E2c-floor: u30
TC1 merge-PROVEN (M34 279/279 18/18 ident, R1/R2 RE-
MEASURED on u30 shapes — audit transfer-flag closed;
U30-TC1 CLOSED-out alongside E2b/u27/u29). E2b stays
CLOSED (audit-R16 style-delta: +181 = COMP-expansion
exhaust, e01-L1-row arbitration, S5.7c ticket filed,
no defect); E2c floor HELD-OPEN on zeros-texture (u26
veto killed runs-E2c, u23 zeros-COMP below TIER keep
gates — re-census owed R7). u32 TC2 interior-r2 Tasks
1/2/5 wired + compile green (Tasks 3/4 + VERDICT owed;
M36 candidate; packer-core re-owed after per census
attack order). Huffman re-scoped by Q4a (Cand-A DEAD
spec+measurement, k=11 REFUTED, minima pinned u2/
litc42/43B + litc14, u33 shape n=52..64 e01/e05/e09
stands; R-081 PARTIAL: e00 onset thru u=26, higher-u
+ texture-mech owed). Wider trail NARROWED by Q4b
(B3-RAW agrees R17, B2/B4-lead winning-never-HUF, C3/
C4 non-HUF, D2 litc14 flip). E1 net unmeasured until
R7 post-M34 (drains u27+u29+u30, grows g2b only).
E-B2 seq/text (Q4e: text-HUF L5==L9, seq-RAW-x4) stays
structural remainder. Proof bundle third (R7 re-
baseline + R18 + R10-fold + R10-fuzz + Q1-probe +
wrap + M12 + o79-guard + pins + C-NEW1 + primes-defs;
unit 933/0 GREEN, 0 pin rows red, TC1 pins pin-able
NOW vs M34 279/279). Models fourth (C11 closed; +L4-
basis/Q4b+/S5.7c-L1/U32-gaps/Q4e-classes/R-081-
partial, Cand-A/k11/s313 closed out). Perf/docs batch
last.
Re-rank u30/u32/c19b/Q1: u30 = CLOSED-PROVEN merge-
grade (T5 279/279 18/18 ident + R1/R2 re-measured;
strongest TC1 close); u32 = IN-PROGRESS Tasks-1/2/5
(TC2 wired, Tasks-3/4 + VERDICT owed; next enc
merge candidate M36); c19b = DONE-BUT-UNVERDICTED
(B2-leg ALL-OK, VERDICT line owed; next dec merge
M35); Q1 = LIVE-HAZARD (merged as-is, QA-refuted,
probe-before-rework).

## Reruns owed (verify lanes, not triage)

1. Fullbattery-R7 post-M34, re-baselined (E1 drop incl
   u27+u29+u30 + TC1 flips + E2b-640 ident count + E2c-
   108 ident count + TRAIL 96 counts + g2b E1 growth +
   E2a ceiling hold; decode-0 MUST hold = Q1/B1 safety
   re-gate; s313 already closed Adv-0; R6 DUT=M28c
   6x-stale enc + pre-u6w dec).
2. COMP-R18 u30 census on M34 DUT (TC1 flips byte-ident
   vs LIVE oracle? R-class legs? Q1-gated dec legs? 0
   other rows move vs R17 DUT=M32 frozen?).
3. COMP-R10 fold (implied ran; u23 census compverify-
   grade; cite nothing beyond R11/R12/R13/R14/R17
   restatements until folded; verdict10 graded R10
   direct — triage still owes fold for the label).
4. FUZZDEC-R10 post-M33 (Q1/Q2 flips? Q1-hazard? zero
   new rows? same pools + frozen pair + pinned oracle;
   R9R1/R9R2 regression; R9 DUT=M31-reverted 423->423
   baseline; doubles as Q1-hazard check).
5. Q1-misfire probe (audit-R16 experiment, verify lane,
   <50 decodes, QA blobs frozen, no oracle contact
   needed): ANY port-refuse on oracle-accepted tag-11
   blob -> Q1-MISFIRE PROVEN -> family-gate-or-drop;
   ALL accept -> Q1 SURVIVES probed shapes (round-2
   multi-block/Huffman heads owed). Cheapest dec-risk
   close; runs BEFORE Q1-gating rework.
6. Q4b+ followups (queryprobe lane): higher-u onset
   formula (u>26) + C2-vs-C4 HUF texture mechanism
   (S5.5 bits>=8n per-substream) + Q4d L4-vs-context
   basis + H1/H2 confound split (dc=0 vs dc=1) +
   outpos-shift + abc-pin + 59B/75B multi-context.
7. Wrap-probe rerun with updated offsets (79B 3-block
   frames) + oracle cross-legs (closes #53 forged-vector
   + #58 u6r legs beyond merge-proof).
8. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
9. R-R15 discriminating cell (§G-2) + R-116 dual-fault
   battery (NO wrap-adjacent shapes until C-NEW1 ruled).
10. D-B7 positive boundary probe (audit #14) + Huffman-emit
    cell + oracle cross-decode (audit #28) + Q26 collision
    cell + F §2 MTF vector + A2 quiet-rig rerun + Linux
    LSan/ASan (all still owed).
11. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP
    non-ident, R12+R13+R14+R17 add zero; R17 discovery
    gap/lead/xyz families silent) + u21/u23 rem<9
    analogs (sibling-owned; u23 n29 golden needs re-proof
    if gated; u27 carries its own U27-REM9 live).
12. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery) + D-G1..D-G4 coordinator
    application to SPECFINAL-v2 + Q1 family-gating rule
    (QA P1-UNSAFE: (i)/(ii) s01-scoped or dropped;
    coordinator-owned) + S5.7c L1-ticket (e01 take-point
    lane ticket, audit-R16).
13. o79-leg guard (M31 lesson): multi-block L0 legs
    (self + oracle-cross on TRUE o79 79B/62880B) +
    tag-11-shape legs (QA) mandatory for every dec
    merge; M35 must run both.
14. Test lane: trailing-short + TC1 unit/battery pins
    (pin-able NOW vs M32 202/202 + R17 96/96 + M34
    279/279 — cheapest close overall) + m31-q1-gate
    20/0 REVIEW (s01-scope, must not bake the refuted
    universal) + idx-8B rule check for N-rule consumers.
15. Primes definitions (coordinator): r0l/r3c/x8vo shape
    bytes or claim-set pointer + "R12EF+R13 legs per
    c19" definitions (R17 re-check BLOCKED; proxy is
    NOT confirmation).
16. Merges owed: M35 dec-c19 (after VERDICT line; B2-leg
    DONE, Task-3 ALL-OK, no-new-refuse holds) + M36
    enc-u32 (after Tasks 3/4 + VERDICT; TC2 wired,
    compile green).

## Traps (do NOT regress)

- R6 DUT=M28c (M27-green + u24/u26): enc ceilings only,
  dec says nothing re merged Q1/B1; never cite R6
  counts as HEAD state (E2b 640 / E2c 108 / E1 16983
  all pre-u27/u28/u29/u30).
- E2b +181 RESOLVED as style-delta exhaust (audit-R16);
  never cite as defect or regression (legs 744/744
  exact both sides; S5.7c ticket is arbitration work,
  not a bug).
- 129/185 R14 style deltas + 56 both-valid: S5.9.a
  both-valid, count-neutral; never cite as defects.
- 35B u25 pin BANNED (oracle-refuted; oracle emits
  32B); cite M28 T5b 32B pin only.
- F5/bandext moves = IDENTITIES post-R13 (never cite
  as E2b->E1 growth); only g2b reverse remains a
  both-valid move; "badkept=40" is a stale E2c-model
  label.
- R10-numbers ban: cite nothing beyond R11-R14/R17
  restatements until COMP-R10 fold runs.
- G2 933/0 GREEN (M33 T4 + M34 T4 exact-baseline, 34
  binaries); blind spot = short-live+trail shapes
  (now pin-able vs M34 279/279).
- u6v-B1 REFUTED (M31 o79 misfire); B1-narrow PROVEN
  (M33 20/20); Q1-carry UNPROVEN (merged as-is, QA-
  refuted, s01-only legs) — SPLIT grades, never one.
- Q1 s01-only scoping rule (QA P1-UNSAFE); tag-11
  universal + N=1-gate REFUTED outside s01.
- s313 CLOSED on battery (R6 Adv-0 via M23 u6r); no
  spot re-probe owed; QC boundary + QD confirm stand
  oracle-side.
- R17 IS the TRAIL census (R15/R16 numbers skipped/
  absent); R18 is next; R6/R7 are fullbattery rounds
  (R7 owed post-M34).
- QB closed-untestable (capped, LOW-VALUE); Cand-A
  DEAD (spec-illegal + measurement-dead); k=11
  REFUTED as minimal (true minima Q4a-pinned).
- QE "emit-0x40-freely" ALWAYS carries ACCEPTED-not-
  byte qualifier (oracle emits modes-00; R16 wording
  fix applied).
- No-dec-merge M26-M33-pending SUPERSEDED (M33 closed
  first dec merge; next M35).
- Primes + R12EF/R13-legs UNDEFINED in-wall (BLOCKED;
  proxy clean is NOT confirmation).
- #53/#58 STANDS through R6/R17 (merge-proof-only
  credit; compverify-grade + cross-legs owed).
