# CLAIMS-AUDIT-R19 — post-M35 adversarial pass (2026-09-17)

Scope: M35 (enc-u32 5735 + dec-c19 1767) adjudication soundness; u32-TC2 + c19-B2
rigor; refresh18 weakest-2; S5.2 gap update; one refutation experiment.
Method: read DECISIONS M35 + GAPLOG-u32 + GAPLOG-c19b; oracle legs per M17/M28/M31.
Prior attempt storm-killed pre-flush; zero reuse, fresh read.

## 1. M35 adjudication (T4 925/8, T5 178/178)

### 1a. The 8 FAILs — intended flips?
- T4: 925 PASS / 8 FAIL = m24-u6q-dec 14/5 + m26-shaper12b-veto 21/3.
  Other 32 binaries green incl L0cap, B1-len, Q1-gate/skip, match-wrap, roundtrip.
- Direction claimed: refuse->accept (5 over-long-5B, c19 target) + RAW->COMP
  (3 trailing-short veto, u32 D1-family). Zero reverse claimed.
- Corroboration in-lane: u32 Task-3 sweep 126 flips/90 vetoes exact-count with
  veto relation pins; c19 FLUSH4 white-box 6757/4461 accept-only + black-box
  no-new-refuse gate; FLUSH6 1721/0 no-regress through c19 dec.
- T5 legs: u32 5/5 goldens x3 sizes EXACT + SELF 15/15 + oracle-dec-port 15/15
  + oracle-enc byte-IDENT 15/15 + port-dec-oracle 15/15; flip cell [A14,X2,B14,Y1]
  n31 x3 port 31B tag01 + 3 legs + oracle IDENT; c19 12/12 port-accept +
  12/12 oracle-accept byte-exact (5 forges + 5 1B twins + 2 u255 floors).
- Guards: o79 79B IDENT + 3 legs; freeze run22/u28n39; vetoes RAW n+6 + rt.
- VERDICT on flips: INTENDED both families. Sizes exact to lane prediction,
  legs green both directions, veto/freeze guards hold.

### 1b. Oracle legs adequate per M17/M28/M31 method?
- M17 method = 3-leg (self, oracle-dec-port, port-dec-oracle) + byte-ident
  where claimed + frozen controls. M35 runs all three on every golden (15/15
  x3 legs u32; 12/12 both-accept c19) + o79 guard + freeze + veto set.
- Adequate: YES for the merged shapes. u32 goldens 15/15 IDENT exceeds lane
  expectation (ident-or-style-delta); c19 1B twins + u255 floors bound the
  accept region, not just the flip point.
- Gap (minor): c19 twins test u8/u254/u254-short, u16/u254 lit — covers match
  + lit escapes but only 2 u255 floor points; escape=31 over-long + u=254/255
  boundary at escape 31 not listed in T5 (lane FLUSH4 swept escapes {3,7,31}
  white-box, so covered lane-side, not merge-side). Acceptable split.

### 1c. M23/M30 precedents correctly applied?
- M23 = stale accept/refuse pins refuted by oracle legs (u6r match-wrap:
  pins asserted oracle-REFUTED accept, flipped to refuse). M30 = veto RAW-pin
  refuted by oracle-identical COMP on the exact cell.
- c19 5 pins: M23-class asserted. Check: pins are u6q refuse-pins on over-long-5B;
  T5 shows oracle ACCEPTS byte-exact 12/12 -> pins assert bytes the live oracle
  refutes. Direction is mirror of M23 (there: pins said accept, oracle refused;
  here: pins said refuse, oracle accepts) but the precedent's core (pin asserts
  oracle-refuted behavior -> pin stale, code wins) holds. CORRECT application.
- u32 3 pins: M30-class asserted. Check: pins are m26 veto RAW-pins on
  [A14,X2,B14,Y1] n31; T5 shows oracle emits byte-identical COMP 31B on that
  exact cell. Same fact pattern as M30 (veto cell, oracle-identical COMP).
  CORRECT application.
- No reverse flip hidden: T4 FAIL set (5+3) matches exactly the two lane-claimed
  target families; all other 32 binaries green incl every refuse-pin suite
  (B1-len 19/0, Q1-gate 20/0, Q1-skip 17/0, match-wrap 12/0, comp-roundtrip
  L0cap PASS). P0-non-growth evidence is the green refuse-pin set, not assertion.

### 1d. P0-non-growth proven or asserted?
- PROVEN in-wall to the pin-suite extent: zero accept->refuse flips observed
  across 925 PASS; every refuse-pin binary green; c19 accept-only holds by
  construction (single guard `&& accept==0` on one FAIL arm, FLUSH4 white-box
  direction proof) + merge-side T5 guard legs.
- Boundary: pins prove non-growth only over pinned shapes; unpinned-shape
  non-growth rests on c19's single-arm construction (audit-verifiable: 16-line
  region + 1-line wire, u6q lines lexically intact) + u32 LAST-arm routing
  (fires only where u30==0). Construction argument is sound; battery rerun
  (R10-47-valid, R4/R5/R7/R8 closure) is the corpus-wide confirmation, still owed.
- Note: M35 text says "c19 accept-only holds, adds zero refuses" — accurate
  for the merged code; the battery-rerun close is explicitly left open
  (Remaining: R10-47-valid rerun, ZA/B1 row flips). No overclaim.

### Task-1 VERDICT: M35 SOUND (merge stands; 8 FAILs = intended flips, pins stale)
- Adjudication follows M17/M28/M31 leg method with adequate legs; M23/M30
  precedents applied to matching fact patterns; P0-non-growth proven over the
  pin suite + construction, corpus-wide close owed at battery (declared, not hidden).

## 2. u32-TC2 + c19-B2 Final rigor

### 2a. Merger T1 reads match lane logs? YES (verbatim)
- u32: M35-T1 "5/5 goldens + 126/126 sweep, 1721/0" = GAPLOG-u32 VERDICT
  (5/5 D1-D5 + 126/126 sweep, 1721/0 round-2). Racer check (0 u31/u33 refs,
  u31 zero code bytes) consistent with lane "planning-only" note.
- c19: M35-T1 "FLUSH5 FINAL + FLUSH6 B2 re-proof + VERDICT B2-LEG LIVE;
  accept-only FAIL->OK on over-long-5B" = GAPLOG-c19b L112-170. Sizes
  (dec 1767 = 1751+16) match FLUSH3 persist check.
- No T1 misread found.

### 2b. u32-TC2: decoder-proof per flip? YES
- 141/141 COMP emissions lane-decoded exact black-box (15 pin + 126 sweep)
  via sibling dec object, compile-only contact, zero source reads (M28/M31
  lesson applied). Round-1 6 fails were a probe-side golden bug (len escape
  0x17 vs correct 0x14), fixed probe-side, zero code touched, rerun 1721/0.
- Term legs RE-MEASURED on u32 shapes (R16 flag CLEARS for u32: R1/R2
  ZERO-len + R3+ 0xC0+[R-3] + sweep R3-R6), not inherited by citation.
- M35-T5 then measured stronger than lane expectation: 15/15 oracle-ident
  incl R1/R2 (lane expected ident-or-style-delta). No gap between lane
  proof and merge proof.

### 2c. u32-TC2: priors sound?
- u23-esc3 (non-first lit3 + len extra 0x00 FIRST): u23-proven, oracle-
  verified at M26 (lit3 cells byte-identical). u30-live + u29-term:
  merge-accepted (M32/M34 legs). Disjointness structural both directions
  + u32_want==0 on every prior cell + byte-freeze sizes EXACT x3.
- V-tier2 TIER-relation pin + V-exact u23-owned COMP + V-u30zero n2=0:
  veto/freeze matrix complete. D4 litc10-boundary is the single explicit
  boundary pin; sweep exact-count 126/90 bounds the litc<=10 veto edge
  across 216 cells. Adequate.

### 2d. u32-TC2: Q4b collision? NO
- Q4-read at Task-1R: TC2 litc<=10 stays non-HUF side (Q4a minima u2/
  litc42; Q4b litc14 HUF flip in D2 family — TC2 veto keeps clear).
- Q4b B3 run22+R1..9 ALL-RAW: not TC2-shaped (pure run + trail, no live
  shorts, n2==0 -> u32_want==0 by construction). C1-k11-R0 RAW agree +
  small-core 65/65 RAW respected as veto neighborhoods. No Q4b row
  contradicts a TC2 emission. (Q5 landed after u32 Final; Q5's B1
  tc==1 re-gate and N-regime tables are dec-side, no enc-shape impact.)

### 2e. c19-B2: decoder-proof per flip? YES (with declared carry)
- FLUSH4: white-box POST 6757 / PRE 4461, 255x3 FAIL->OK out-exact over
  escapes {3,7,31} + full 1B-extra sweep + saturation edges; black-box
  4 vectors (flip/normal/o79-multi/zaout-refuse) correct; no-new-refuse
  gate holds. Accept-only direction PROVEN.
- FLUSH6 (independent u32-driver, black-box): G_OVL flip 1/1 + control
  1/1 + full 1721/0 no-regress corpus through c19 dec incl o79-62880.
- Declared carry (honest, trapped): PRE-side white-box + V-zaout NOT
  re-measured at FLUSH6 (wall); carried from FLUSH4. Never cite FLUSH6
  as full PRE/POST re-proof. M35-T5 closes the wall-gap merge-side
  (12/12 both-accept byte-exact + o79-guard on TRUE 79B bytes).

### 2f. c19-B2: priors sound?
- u6v/u6w hunks verified intact by read (Q1 @495-641+call, B1 @654-710
  +call, pins @477/@1110); c19 sits AFTER fetch, line numbers unshifted.
  B1 reject leg re-proven (V-zaout rc=0 both halves); later-block accept
  re-proven (V-o79 small-analog both halves). Q1-code UNPROVEN caveat
  (audit-R15) carried unchanged, not my-lane. Sound.
- Gaps declared: (floor,cap) sweeps oracle-followup; ZA-415 remainder
  oracle-GAP; true-o79-bytes never run lane-side (M35-T5 ran them: o79
  79B IDENT + 3 legs — CLOSED at merge).

### 2g. c19-B2: minor flags (2, neither merge-blocking)
- FLAG-c19a: escape-31 over-long + u=254/255 boundary covered lane-side
  (FLUSH4 escapes {3,7,31} sweep) but M35-T5's 12/12 lists only match
  u8/u254/u254-short + lit u16/u254 + 2 u255 floors — merge-side legs
  don't name an escape-31 point. Coverage exists, just split across
  lane/merge. Note for the T5-replay extension, not a defect.
- FLAG-c19b: c19 VERDICT required T5 to run "o79-guard + tag-11 legs";
  M35-T5 lists o79-guard explicitly, tag-11 legs only implicitly (Q1
  path untouched — single guard on len FAIL arm; q1-gate 20/0 +
  q1-skip 17/0 green). Strictly, explicit tag-11-shape forges are not
  in the T5 record. Mitigated by construction + green Q1 pins; tag-11
  explicit legs stay owed (cheap, queue with T5-replay).

### 2h. P0-non-growth vs R10-47: CONSISTENT
- c19 is accept-only on one len FAIL arm (Q1/B1 untouched): it cannot
  add refuses, so the R10 47-valid count cannot grow via c19. R10 added
  rows are Q1/B1 family-header refuses, not over-long-5B shapes; Q1/B1
  gates still refuse them post-c19 (all refuse-pin suites green).
- M35 Remaining explicitly assigns "R10-47-valid rerun at battery (u6x
  rework owns the Q1/B1 narrow)" — no overclaim, P0 row stays open.
- Process note (not a defect): M35 proceeded without u6x despite the
  standing "u6x-first" order. Substantively safe: the order's rationale
  is "don't bake un-narrowed Q1/B1"; c19 touches neither (verified
  intact) and is accept-only. The order is more precisely "Q1/B1-
  affecting dec merges need u6x first". Recommend triage re-word the
  row rather than flag the merge.

### Task-2 VERDICT: TC2 PROVEN-grade (lane + merge legs agree, ident stronger
than expected); B2 LIVE (direction proven, priors frozen, 2 minor flags);
T1 reads match; no Q4b collision; P0-non-growth consistent with R10-47.

## 3. Refresh18 weakest-2 challenge

9 closes: u32-LANDED / c19b-VERDICTED / R18-FOLDED / AUDIT-R18-FOLDED /
verdict-r15-FULL / u6x-FLUSH2-5 / PUBLISH-R1 / SPECAPPEND-R6-second-hand /
Q5-absent (+ #20 SUPERSEDED + R17-bundle ROLLED).
Other 7 UPHELD: all direct-read folds, correctly labeled (u32/c19b/R18/
audit-R18/verdict-full/u6x/publish are folds not proofs; counts match
sources; u32 "merge-pending-M36" round label now stale — M35 merged it —
but the LANDED-Final content is accurate, label-only drift, no challenge).

- WEAKEST (a) SPECAPPEND-R6 "CLOSED" second-hand via #20: CHALLENGED.
  Same hearsay class audit-R18 just downgraded for IOS-R2 (T3a: "GO on
  hearsay is the softest close"). The note's own trap admits "direct fold
  owed when the file lands" yet counts it CLOSED — inconsistent with its
  own T3a ruling one refresh later. DOWNGRADE close -> intake-only
  (PENDING-direct), same posture as IOS-R2.
- WEAKEST (b) Q5-absent "CONFIRMED no-round": CHALLENGED (now FALSIFIED).
  Absence-of-file is not a completable item, and events have overtaken it:
  Q5-ANSWERS.md EXISTS (3652 decodes: sub-leg tables, B1 misfire mechanism,
  B2/B3 exclusion, N-regime corrections, keyed discriminant). The close was
  time-bounded true at fold; it is now stale. VACATE and re-open as
  Q5-landed-needs-fold (u6x-unblocking content: tc==1 B1 re-gate + gate
  predicate serve the P0 remedy directly).

Verdict T3: 7/9 UPHELD; 2 DOWNGRADED (SPECAPPEND-R6 -> intake-only;
Q5-absent -> vacated, Q5-fold owed).

## 4. S5.2 gap update + refutation experiment + verdict

### 4a. S5.2 scoreboard update (per-cell Apple byte-compare)
M35-T5 ran LIVE-oracle legs (178/178), which ARE S5.2-grade byte-compares
on M35 DUT — the gap NARROWS:
- TC2 goldens: 15/15 byte-compared (record-only) + flip cell 3/3 IDENT.
- B2 leg: 12/12 both-accept byte-exact (record-only).
- o79 guard: 79B IDENT + 3 legs (record-only).
Caveat (systemic, same as audit-R18 T1a for M32/M34-T5): transient probe,
zero files kept — corroboration count 1, holds-unless-refuted, not proven.
The T5-replay queue therefore EXTENDS: TC1-replay (audit-R18) + TC2/B2
replay (this audit, see 4b). Sweep flips still oracle-owed both families
(TC1 132 + TC2 126: lane/self-side only). TRAIL/R12CD re-compare on M35
DUT still owed. Nothing sweep-level may be cited as S5.2.

### 4b. ONE refutation experiment (weakest claim = record-only M35-T5
oracle-ident 15/15 + both-accept 12/12, corroboration count 1)
- TC2/B2-T5-REPLAY at wall-lift: rebuild the 5 TC2 golden inputs + flip
  cell [A14,X2,B14,Y1] n31 from GAPLOG-u32 run-structures (in-wall) and
  the 5 c19 over-long forges (match u8/u254/u254-short, lit u16/u254);
  run port-enc + oracle-enc + o-dec-p + p-dec-o per cell (~24 cells x4
  legs + freeze/o79 spots, <150 execs, no new harness).
- Prediction if claim holds: 18/18 oracle-ident at pinned sizes
  (31/32/36/37/33 + flip 31B) + 12/12 both-accept byte-exact + all
  cross-legs exact + o79/freeze spots hold.
- ANY nonident or refuse REFUTES the load-bearing M35-T5 leg (TC2 goldens
  drop to lane-proven-only; B2 leg drops to FLUSH4-white-box-only) until
  re-proven. Extension if replay holds: (i) escape-31 over-long + u=254/
  255 boundary point (FLAG-c19a); (ii) explicit tag-11-shape forges
  (FLAG-c19b); (iii) 12-cell TC2-sweep oracle-accepts sample.

### 4c. Final verdicts
- M35 adjudication: SOUND (merge stands; 8 FAILs = intended flips, pins
  stale per correctly-applied M23/M30 precedents; legs adequate per
  M17/M28/M31 method; P0-non-growth proven over pin suite + construction,
  corpus-wide close owed at battery as declared).
- u32-TC2 SHAPE-R-TC2 LIVE: UPHELD (PROVEN-grade: 1721/0 lane + 178/178
  merge, ident stronger than expected, term legs re-measured, no Q4b
  collision, T1 reads match).
- c19 B2-LEG LIVE: UPHELD with 2 minor flags (direction proven, priors
  frozen, o79 true-bytes closed at merge; FLAG-c19a escape-31 merge-side
  point unlisted; FLAG-c19b tag-11 explicit legs implicit-only).
- P0-non-growth claim: UPHELD as consistent (accept-only construction +
  green refuse-pin suites; R10-47 rerun correctly left to u6x/battery).
- Refresh18 closes: 7/9 UPHELD; SPECAPPEND-R6 DOWNGRADED to intake-only;
  Q5-absent VACATED (Q5-fold owed — Q5 file now exists).
- S5.2 standing: gap NARROWED (TC2/B2 record-only byte-compare added) but
  OPEN (replay queue extended; sweeps + TRAIL/R12CD re-compare still owed).
- Process notes (no flag): M35-without-u6x substantively safe, re-word the
  u6x-first row; u32 "M36" label drift, no content impact.

Gaps (owed, not findings): TC2/B2-T5-replay at wall-lift (+ escape-31,
tag-11, sweep-sample extensions); Q5-fold (u6x-unblocking); SPECAPPEND-R6
direct fold; u6x narrow + R11; R7 re-baseline; R19 TC2 census; #53/#58
wrap-rerun (STANDS); m24/m26 pin flips (test lane); primes defs.

