# GAPLOG-u30 — encoder E1-R1 combo: ONE-interior-short + trailing-R terminator

Owner: enc-u30. Scope: `lzmesh_enc.c` NEW u30 region ONLY
(want_comp arm + encode seam + appended u30 section) + this log.
No commits. Priors frozen: u19/u21/u23/u27/u28/u29 funcs verbatim;
terminator region untouched (E2b CLOSED compverify-grade).
No search outside lane. No port src. No evidence. No oracle
(merge decides ident; lane-decode black-box, zero source reads).
C11 -Wall -Wextra clean. MANDATORY real-decoder proof per flip.

## Task 1 — reads + sub-bucket pick (FLUSHED)

- R5 E1: 18189 port-RAW vs Apple-COMP, M22 DUT — STALE
  (HEAD adds u21/u22/u6q/u23/u24/u26/u28/u27/u29; never cite
  as HEAD state). DIVERGENCE-R5.md ABSENT in lane (read
  attempted, ENOENT both absolute + relative) — sub-bucket
  counts UNMEASURED, no per-class census available in-wall.
- Triage14 residual (E1-remainder): trailing-shorts (u29-owned,
  now LIVE per u29 VERDICT 5439/0) + combos + k>10/lit-HUF +
  e00-E1 + seq/text + U23-TOKREPEAT + rem<9 analogs + g2b +
  U10-CNT + G4LONG/p31/PMAX/G8/R-002.
- u29 VERDICT gaps order: (1) short-bearing-live + term combos
  (interior/lead shorts with trailing R; blocked-live +
  trailing R>=3); (2) R>=10/HUF trailing; (3) k>10/lit-HUF +
  e00-E1; (4) seq/text; (5) sibling-owned analogs.
- Huffman exclusion: R>=10 trailing forces litc>=11 -> HUF
  veto; k>10/lit-HUF needs HUF packer. Bridge non-goals: no
  HUF emission. Both out for u30.
- PICK: largest in-wall non-HUF sub-bucket = short-bearing-live
  + trailing-R combos (u29 gap #1, first residual after u29
  closes pure trailing-shorts). Counts: unmeasured (R6 owed);
  pick by triage/u29 ordering + HUF-exclusion, not census.
- SHAPE PICKED (ONE narrow shape): SHAPE-R-TC1 = live prefix
  with EXACTLY ONE interior short run (r in {1,2}, not first,
  not last-live) + all other live runs r>=3 + trailing short
  suffix R in [1,9] + u29-verbatim small-R terminator, L1/5/9,
  rem>=9 every live take, litc<=10 (TIER/HUF vetoes else 0).
  Lead-short + multi-short + blocked-live combos stay future.

## Task 2a — u30 shape plan SHAPE-R-TC1 (FLUSHED)

- REFINEMENT vs Task 1 pick: live = u21-VERBATIM (run0 short
  r in {1,2} + interior singletons r==1 non-adjacent, >=1 live
  short) instead of exactly-one-interior r in {1,2}. Reason:
  interior r==2 needs lit-esc3 mechanism (u23 G==2, wider);
  u21-live mirror adds ZERO new token rules (pending-short
  takes + direct litf<=2 already oracle-proven at R9 merge).
  One emission shape: pending-short live takes + small-R term.
- Parse: maximal short-run tail (u29 scan) -> live runs[0..nl)
  + trailing R in [1,9]; live takes at long-run 2nd bytes
  (u21: shorts are pending lits, no takes); NO takes in
  trailing suffix; terminator covers R (u29-verbatim class).
- Term class by R (u29-verbatim): R==1 tok 0x40 / R==2 tok
  0x80 (ZERO term len bytes) / R>=3 tok 0xC0 + ONE len R-3.
- Identities: live lits = sum over long runs (pend+1); term
  lits = R; consumed = liveLits + R = litc (C18); tokc =
  nLongLive+1; lenC = liveExtras + (R>=3); distc 0; bo==fo.
- Gates: kk>=2; nl>=1 with >=1 LONG live run + >=1 live
  short (else u29/u19-owned); live shorts u21-legal (run0
  r<=2, interior r==1, non-adjacent); R in [1,9]; last live
  take rem>=9 (takes monotonic -> single check); L1/5/9.
- Disjointness: u21/u23/u27 veto trailing shorts (->0);
  u19/u28 need mn>=3 (->0); u29 needs all-long live (->0);
  periodic overlap safe by want-order LAST + seam else-route.
  New labels: none (U29-R1ABS/U29-CLASS inherit for R1/R2).
- Freeze plan: u29 T0-T9 goldens + u19n24/u21n25/u23n30+n28/
  u27A1+Bn/u28n39/run22/altAB/AABA/p9/o53/o79/sliver/enc0/
  enc1/bare+e02; u30_want==0 each. MANDATORY real-decoder
  verify (M28/M31 lesson).

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u30_want/u30_emit fwd decls after u29 decls. No other lines.
- Hunk2: want_comp !is_run arm now ... -> u27 -> u29 -> u30
  (was ... -> u27 -> u29-or-0). Prior arms verbatim.
- Hunk3: encode else route: ... u27 ? u27_emit : u29 ? u29_emit :
  u30_emit (was blanket u29_emit). Prior inputs route identically
  (frozen bytes); only u29==0 reach u30_emit. Doc comments
  re-pinned (want LIVE list + seam header u30).
- Terminator region untouched (u25/u28 frozen, E2b CLOSED).

## Task 2c — hunk4 u30 section (FLUSHED)

- Appended u30 SHAPE-R-TC1 section (~400 lines) between u29_emit
  and the u25 header (terminator region untouched): tc1_layout
  (maximal short tail + u21-live scan + R in [1,9] + last-take
  rem>=9 + term class by R + 3x trivial HUF->0 + u64 bo guard),
  want (L1/5/9 + long-live rep floor + comp_keep), emit (header
  + lit live+trailing + tok live+term with REPEAT-once guards
  + len live-extras + [R-3] iff R>=3 + footer + END,
  invariant-checked).
- Reuse (untouched): u3 floors, u4 modes/gates/pack/footer, u7
  token_rep/escape_write/keep/header, u19_runs/RMIN. No new
  grammar (u21-live + u29-term glue, all spec-pinned).

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only`
  PASS + `-c -o /dev/null` PASS, zero warnings (hunk4 complete);
  re-verified post-probe (code untouched since). Probe build
  (enc+dec+probe) also zero warnings.

## Task 3 — flips + legs + lane-decode (FLUSHED)

- Throwaway probe (probe.c + objects + binary in tmp/u30probe/,
  deleted after). Probe build zero warnings. Links enc lane +
  sibling dec-lane object BLACK-BOX (compile-only contact, ZERO
  source reads — wall intact). Total run: 4025 checks, 0 fails
  (round 2; round-1 9 fails were a probe-side level bug: L0
  goldens o53/o79/sliver asserted at e01/5/9, live at e00 only
  — zero code touched).
- Flip pins (full-golden memcmp, hand-derived): C1 [X1,A30,Y1]
  n32 26B R1 modes 0x40; C2 [A20,X1,B20,Y1,Z1] n43 29B R2
  modes 0x40; C3 [X2,A30,Y1,Z1,W1] n35 30B R3 modes 0x00;
  C4 [A20,X1,B20,Y1] n42 28B R1 modes 0x40; C5 [X1,A300,Y1]
  n302 30B 5B-len-esc modes 0x00; C6 [Y1,A30,XY*4] n39 34B
  R8-keep (litc10 boundary) modes 0x00. All x e01/e05/e09
  identical: layout outs EXACT, want==1, priors==0 (u12/u15/
  u18/u19/u21/u23/u27/u29 + u25_layout), emit==golden,
  seam==emit, tag01 + END, framing/C2-C6/TIER-1+2/walk pins,
  lane-decode exact (ret==n + memcmp), determinism,
  cap(need-1)->0 + cap(need)->need; e00 RAW n+6 + want==0.
- Veto pins (want==0 + seam round-trips x3): V-exact (u21
  shape), V-u29 (all-long live), V-R10 (R>=10), V-interior2
  (r==2), V-adj (adjacent shorts), V-blocked (last live take
  rem<9), V-tier2 ([A12,X1,B12,Y1] n26: layout VALID bo17,
  TIER-2 27>26 fails — TIER relation pin), V-allshort
  (alternation, u12 branch).
- Sweep 180 cells (4 live-prefix configs x R1..8 x 2 trail
  patterns x 3 levels): 123 flips / 39 TIER-vetoes / 18
  shape-vetoes (litc11 HUF at R8 on 3-live-lit configs,
  exact-count match). EVERY flip: priors==0 + tag01 +
  seam==emit + walk==n + lane-decode exact. Every veto:
  want==TIER(layout) relation holds; seam RAW n+6.
- Oracle-accepts DERIVED (no oracle contact per wall): canonical
  COMP (C2-C6/TIER/Q18/modes/counts/bo/walk) + S1.4 shared
  decoder + Class D zero. All 141 u30 COMP emissions (18 pin +
  123 sweep) lane-decoded exact black-box (M28/M31 lesson).
  Merge battery decides ident (U29-R1ABS/U29-CLASS inherit).

## Task 4 — byte-freeze check (FLUSHED)

- Code: only u30 decls + want arm + seam route + 2 doc re-pins +
  appended section touched (additive + routing-last); u9-u29
  funcs verbatim; terminator region untouched (E2b CLOSED).
- Bytes (same 4025/0 run): u29 T1 25B / T2 28B / T3 28B /
  T4 27B / T5 29B / T0 28B / T9 34B EXACT sizes x3 + legs;
  u27A1 n33 27B + u27B n35 30B; u21cell 24B + u23cell 29B
  (class reps); u19n24 25B; u28n39 32B; run22 23B; altAB23
  24B u12==1; aaba100 28B; p9n100 u18==1; o53 53B + o79 79B +
  sliver 41B at e00; enc0 FF / enc1 7B / bare+e02 reject 0.
  u30_want==0 on EVERY prior cell (all levels incl e00).
  NULL==explicit on C1 e05 (scratch-free).
- VERDICT: all prior paths byte-frozen except the intended E1
  flips. Disjointness structural both directions (live-shorts
  +trailing vs trailing-veto / mn>=3 / all-long-live).

## VERDICT

- SHAPE-R-TC1 LIVE: u21-live (run0 r in {1,2} + interior r==1
  non-adjacent, >=1 live short) + trailing R in [1,9] +
  u29-verbatim small-R terminator (0x40/0x80/ZERO-len +
  u28-proven 0xC0+[R-3]) at 1/5/9. 6/6 golden pins + 123/123
  sweep flips lane-decoded exact black-box; 4025/0 lane checks;
  C11 -Wall -Wextra clean; no commits; scratch deleted.
- Expects merge compverify: short-live+trail E1 cells flip
  ENC_DIFF -> byte-ident (R>=3, proven term) or ident/
  style-delta (R1/R2 legs: U29-R1ABS + U29-CLASS inherit);
  self + oracle-accepts + p_dec_o legs decide validity.
- Gaps: interior-r2/adjacent-live + term combos (lit-esc3 live,
  u23-style); blocked-live + trailing (rem<9 takes); R>=10/HUF
  trailing (Huffman lane); k>10/lit-HUF + e00-E1 (Huffman
  lane); seq/text general (scheduler + HUF + R-100/R-002);
  U23-TOKREPEAT + u21/u23 rem<9 analogs (sibling-owned);
  U19-REP1/U19-L9S/U12-L1VIS/R-002 inherited; p33+ (U18-PMAX).
- Sub-bucket counts UNMEASURED in-lane (DIVERGENCE-R5.md absent,
  R5 E1 18189 M22-DUT stale; R6 re-baseline owed). Pick by
  triage/u29-gap ordering + HUF-exclusion, not census.
- Byte-identity NOT claimed (S5.9.a).
