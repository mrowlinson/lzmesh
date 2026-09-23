# GAPLOG-u29 — encoder E1-next COMP shape SHAPE-R-TRAIL (trailing-short terminator)

Owner: enc-u29. Scope: `lzmesh_enc.c` mode-select/COMP-decision region ONLY
(want_comp arm + encode seam + appended u29 section) + this log. No commits.
TERMINATOR-REGION ADJACENT, NOT INVASIVE: u25/u28 SHAPE-R-TERM code is
frozen (E2b CLOSED compverify-grade) — zero edits there; read-only for
reuse + disjointness. No search outside lane (in-lane navigation only).
No port src. No evidence. No oracle (merge decides ident; lane-decode
black-box, zero source reads — M28 lesson). u9-u28 landed work kept
byte-frozen.

## Task 1 — reads + v2 rules + shape pick (FLUSHED)

- R5 E1: 18189 port-RAW (n+6) vs Apple-COMP, zero DEC rows (pure enc
  match-finding gap, M22 DUT — STALE per R13: HEAD adds
  u21/u22/u6q/u23/u24/u26/u28/u27; never cite as HEAD state).
- Triage13: E2b CLOSED compverify-grade (M29 145/145 + R13 3-leg);
  u27 R12CD CLOSED-PROVEN merge-grade (M30 163/163, 18/18 ident);
  exact-end rep-chain closed except trailing-shorts + lit-HUF;
  residual: U25-HUF, j==0 fallback, g2b, U23-TOKREPEAT, rem<9
  analogs, trailing shorts, U10-CNT, k>10/Huffman/e00-E1,
  seq/text, G4LONG, p31/e01, PMAX, G8, R-002.
- M30 T6: exact-end rep-chain fully closed except
  trailing-shorts/u28-owned + lit-HUF. Remaining lane-owned:
  m26-3pin flip (test), U23-TOKREPEAT, u21/u23 rem<9 analogs,
  trailing shorts, k>10/lit-HUF + e00-E1, seq/text (Huffman),
  U18-PMAX p33+.
- Bridge: periodic DONE; E1 remainder runs/general; non-goals: no
  p33+, no short-G4 relax, no HUF emission, no L0 finding. u19
  posture (fail-safe RAW, measure-then-gate) inherits.
- v2 S5: S5.3 TIER-1 D>fo strict + TIER-2 outpos<=n (equality
  keeps) + NO size compare (Q37); S5.3.a terminator rep0 len-2
  (token min(run,3)<<6|0x00), class by R (0:00, 1:lit+40, 2:80,
  >=3:escape+C0), lc +1 first block, non-final overhang-2 MUST
  emit; S5.4 9B gate (rem<9 never, Q30) + caps; S5.5 mode order
  (0->RAW, all-eq->REPEAT incl tc==1, n<=10->RAW, HUF+rollback);
  S5.7c L0-no-find / floors E05 fresh3+rep2, E01 (3,7] nominal-6
  / rep0>=2; S5.8 backext/cost/+1/+2, F5-none interim (R-002);
  S5.9.a one-parse + label, oracle decides.
- v2 S3/S4: token=(lit<<6)|(sel<<3)|len (S3.9/Q17); rep mc 0..6
  direct 7-esc, mc0 legal ml2 (S3.10/Q6/Q16); lit esc3, rest via
  255-chain (S3.10/Q5); len lane per-token [lit-extra?]+
  [len-extra?] (S4.3); first-byte pre-emit + Q18 litc>=1 (S4.1);
  C18 consumed==litc + match-over->truncate (S4.3/Q14, S4.4).
- Precedents: u28 R>=3 term (0xC0 + len R-3, ZERO overhang)
  ORACLE-PROVEN (M28 pin + M29 145/145 + R13 full-hex ident);
  u24 tok all-eq->REPEAT incl tc==1 (S5.5 exact); u21 U21-LIT2
  1-step extrapolation CONFIRMED at R9 merge (S5.9.a posture
  works); u26/u27 REM9 rlast>=10 native (S5.4 Q30).
- HOLE ANALYSIS (all-wants-0 -> RAW, Apple-plausibly-COMP):
  trailing-short inputs (last run(s) short, total trailing R)
  return 0 EVERYWHERE: u19/u28 mn<3 gate; u21/u23/u27 trailing-
  short veto. j==0 blocked-first needs NO shape (term-only fo =
  9+R+1+1 > R = D always TIER-1-vetoes -> RAW correct). R>=10
  trailing needs NO shape (litc = nl+R >= 11 varied -> HUF veto
  -> RAW correct). Interior/blocked-live-take + trailing combos
  stay future (need gap-lit + term in one layout).
- SHAPE PICKED: SHAPE-R-TRAIL = all-long live prefix (nl>=1 runs
  r>=3, every live take rem>=9) + trailing short suffix (1+
  runs r<=2, total R in [1,9]) + small-R terminator (R==1 tok
  0x40 / R==2 tok 0x80 / R>=3 tok 0xC0 + len R-3 u28-verbatim),
  levels 1/5/9, L0 out. R==2 formula+class AGREE (safest new
  token); R==1 separate-token vs absorb labeled U29-R1ABS
  (S5.9.a, merge decides — U21-LIT2 precedent).

## Task 2a — u29 shape plan SHAPE-R-TRAIL (FLUSHED)

- Parse (S5.9.a): live takes at 1 + each live s_i+1 (rep0 d1,
  ml=r-1, mc=r-3, u19-verbatim lit0-first/lit1-rest); NO takes
  in trailing suffix; terminator covers trailing R (lit_run R
  exact, ml2 truncated S4.4).
- Term class by R (S5.3.a token formula min(R,3)<<6|0x00): R==1
  tok 0x40 (lit1 direct, ZERO term len bytes); R==2 tok 0x80
  (lit2 direct, ZERO term len bytes); R>=3 tok 0xC0 + ONE len
  extra R-3 (u28-oracle-proven, ZERO overhang). mc0->ml2 legal
  (Q16); match overhang 2 (R>=2) / 1 (R==1) truncates (S4.4).
- Identities: live covers P (prefix bytes) exact (1 + (nl-1) +
  sum(r-1) = P); term lits cover R (P+R = n); consumed = 1 +
  (nl-1) + R = nl+R = litc (C18 exact).
- Counts: tokc = nl+1; litc = nl+R; lenC = live extras + (R>=3);
  distc 0, 0 bytes. Modes via trivial (any HUF -> 0); tok
  all-eq fold incl tc (u24 pattern); bo = 9+litb+tokb+lenb,
  fo=bo, u64 guard. comp_keep TIER-1+2+Q18 (u19 call shape).
  rep floor take_floor_ok(level,1,mnlive-1).
- Gates: kk>=2; nl>=1 live long; live prefix all r>=3 (else 0,
  future combo); trailing suffix all r<=2 total R in [1,9]
  (R==0 exact-end sibling-owned; R>=10 fail-safe RAW); last
  live take rem>=9 (rem decreases -> single check; blocked ->
  0, future combo); L1/5/9 only.
- Disjointness: u19/u28 mn>=3 vs u29 trailing-shorts (mn<3);
  u21/u23/u27 last-long vs u29 last-short; periodic overlap
  safe by want-order LAST + seam else-route (prior bytes
  verbatim). u29==0 on every prior golden (probe asserts).
- Inherits (S5.9.a): U19-REP1, U19-L9S, U12-L1VIS, R-002 (F5
  none), rep takes table-free, no G4. New labels: U29-R1ABS
  (R==1 separate 0x40 vs live-absorb), U29-CLASS (S5.3.a class
  wording ambiguous, token formula explicit — formula wins).
- Freeze plan: goldens u19n24 25B / u21n25 25B 0x48 / u23n30
  29B + u23n28 27B / u27 A1n33 27B + Bn35 30B / u28n39 32B x3 /
  u9 run22 23B / u12 altAB23 / u15 AABA100 / u18 p9n100 /
  o53/o79/sliver / enc0/enc1 / bare+e02. u29_want==0 each.
- Verify plan (M28 lesson): MANDATORY real-decoder verification
  — probe links enc lane + sibling dec-lane object BLACK-BOX
  (compile-only contact, ZERO source reads); every u29 COMP
  byte lane-decoded exact (ret==n + memcmp) + framing/C-gates/
  TIER/footer/bo-identity pins. Merge battery decides ident.

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u29_want/u29_emit fwd decls after u27 decls. No other lines.
- Hunk2: want_comp !is_run arm now u12 -> u15 -> u18 -> u19 -> u21
  -> u23 -> u27 -> u29 (was ... -> u27-or-0). Prior arms verbatim.
- Hunk3: encode else route: ... u23 ? u23_emit : u27 ? u27_emit :
  u29_emit (was blanket u27_emit). Prior inputs route identically
  (frozen bytes); only u27==0 reach u29_emit. Doc comments
  re-pinned (seam LIVE list + seam header/body note u29).
- Terminator region untouched (u25 branches + SHAPE-R-TERM section
  frozen, E2b CLOSED compverify-grade).

## Task 2c — hunk4 u29 section (FLUSHED)

- Appended u29 SHAPE-R-TRAIL section (~340 lines) between u27_emit
  and the u25 header (terminator region untouched): trail_layout
  (maximal short-run tail + all-long live gate + R in [1,9] +
  last-take rem>=9 + term class by R + 3x trivial HUF->0 + u64 bo
  guard), want (L1/5/9 + live rep floor + comp_keep), emit
  (header + lit heads+trailing + tok live+term_tok with
  REPEAT-once guards + len live-extras + [R-3] iff R>=3 + footer
  + END, invariant-checked).
- Reuse (untouched): u3 floors, u4 modes/gates/pack/footer, u7
  token_rep/escape_write/keep/header, u19_runs/RMIN. No new
  grammar (S5.3.a token formula + S3.10 direct/esc lits + S4.3
  order + S4.4 trunc + S5.5 REPEAT, all spec-pinned).

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only`
  PASS + `-c -o /dev/null` PASS, zero warnings (hunk4 complete);
  re-verified post-probe (code untouched since). Probe build
  (enc+dec+probe) also zero warnings.

## Task 3 — flips + legs + lane-decode (FLUSHED)

- Throwaway probe (probe.c + dump.c + binaries in tmp/u29probe/,
  deleted after). Probe build zero warnings. Links enc lane +
  sibling dec-lane object BLACK-BOX (compile-only contact, ZERO
  source reads — wall intact). Total run: 5439 checks, 0 fails
  (round 2; round-1 3 fails were a probe-side golden bug: run22
  len extra 12 decimal as 0x12 not 0x0c — zero code touched).
- Flip pins (full-golden memcmp, hand-derived): T1 [A30,X1] n31
  25B R1 modes 0x40; T2 [A20,B20,X2] n42 28B R2 modes 0x40; T3
  [A30,X1,Y1,Z1] n33 28B R3 modes 0x00; T4 [A20,B20,X1] n41 27B
  R1 modes 0x40; T5 [A300,X1] n301 29B 5B-len-esc modes 0x00;
  T0 [A9,B9,C9,X1] n28 28B lenC==0 (S2.6 count0-RAW pin); T9
  [A30,X1*9] n39 34B R9-keep (litc10 boundary). All x e01/e05/
  e09 identical: layout outs EXACT, want==1, u12/u15/u18/u19/
  u21/u23/u27==0, emit==golden, seam==emit, framing/C4-C6/
  TIER-1+2/footer/bo-identity/walk pins, lane-decode exact
  (ret==n + memcmp), determinism, cap(need-1)->0 +
  cap(need)->need; e00 RAW n+6 + want==0.
- Veto pins (want==0 + seam RAW n+6 x3 + e00): V-exact (u19
  shape), V-R10 (R>=10), V-interior (lead/interior short +
  trailing), V-blocked (last live take rem<9), V-allshort
  (alternation, u12-fires branch), V-small (tiny blocked),
  V-traillong (u21 shape, prior-COMP branch), V-TIER1 ([A12,X1]
  n13: layout VALID bo14, TIER-1 13>14 fails — TIER relation
  pin, u27-probe-bug lesson applied).
- Sweep 408 cells (8 live-prefix configs x R1..9 x 2 trail
  patterns x 3 levels): 219 flips / 51 TIER-vetoes / 138
  shape-vetoes (blocked-live small configs). EVERY flip:
  tag01 + seam==emit + walk==n + lane-decode exact. Every
  veto: want==TIER(layout) relation holds; seam RAW n+6.
  Priors==0 on all 408.
- Oracle-accepts DERIVED (no oracle contact per wall): canonical
  COMP (C2-C6/TIER/Q18/modes/counts/bo/walk) + S1.4 shared
  decoder + Class D zero. All 240 u29 COMP emissions (21 pin +
  219 sweep) lane-decoded exact black-box (M28 lesson). Merge
  battery decides ident (U29-R1ABS/U29-CLASS legs).

## Task 4 — byte-freeze check (FLUSHED)

- Code: only u29 decls + want arm + seam route + 3 doc re-pins +
  appended section touched (additive + routing-last); u9-u28
  funcs verbatim; terminator region untouched (E2b CLOSED).
- Bytes (same 5439/0 run): u19n24 25B / u21n25 25B 0x48 /
  u23n30 29B / u23n28 27B / u27A1n33 27B 0x08 / u27Bn35 30B /
  u28n39 32B pin-hex / run22 23B 0x49 EXACT memcmp x3 + legs;
  altAB23 24B u12==1 fo==bo / AABA100 28B u15==1/u12==0 /
  p9n100 u18==1 fo==bo+5; o53 53B + o79 79B + sliver 16394 41B
  (walk==n + legs); enc0 ff / enc1 7B / bare5+e02 reject 0;
  NULL==explicit on T1 e05. u29_want==0 on EVERY prior cell
  (all 4 bare levels where probed).
- VERDICT: all prior paths byte-frozen except the intended E1
  flips. Disjointness structural both directions (trailing-
  short vs mn>=3 / last-long / exact-end / periodic-order).

## VERDICT

- SHAPE-R-TRAIL LIVE: all-long live prefix + trailing short
  suffix R in [1,9] + small-R terminator (0x40/0x80/ZERO-len
  + u28-proven 0xC0+[R-3]) at 1/5/9. 7/7 golden pins + 219/219
  sweep flips lane-decoded exact black-box; 5439/0 lane checks;
  C11 -Wall -Wextra clean; no commits; scratch deleted.
- Expects merge compverify: trailing-short E1 cells flip
  ENC_DIFF -> byte-ident (R>=3, proven term) or ident/
  style-delta (R1/R2 legs: U29-R1ABS + U29-CLASS); self +
  oracle-accepts + p_dec_o legs decide small-R validity.
- Gaps: short-bearing-live + term combos (interior/lead shorts
  with trailing R; blocked-live + trailing R>=3); R>=10/HUF
  trailing (Huffman lane); k>10/lit-HUF + e00-E1 (Huffman
  lane); seq/text general (scheduler + HUF + R-100/R-002);
  U23-TOKREPEAT + u21/u23 rem<9 analogs (sibling-owned);
  U19-REP1/U19-L9S/U12-L1VIS/R-002 inherited; U29-R1ABS/
  U29-CLASS (merge decides); p33+ (U18-PMAX).
- Byte-identity NOT claimed (S5.9.a).
