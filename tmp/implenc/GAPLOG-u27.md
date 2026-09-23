# GAPLOG-u27 — encoder E1-next COMP shape SHAPE-R12CD (U23-R12C + U23-R12D)

Owner: enc-u27. Scope: `lzmesh_enc.c` mode-select/COMP-decision region ONLY
(want_comp arm + encode seam + appended u27 section) + this log. No commits.
TERMINATOR REGION EXCLUDED: u25-term code (u19 want/emit term branches +
SHAPE-R-TERM section) is REFUTED (M28) and sibling-u28-owned — zero edits
there; read-only for disjointness. No search outside lane (in-lane
navigation only). No port src. No evidence. No oracle (merge decides
ident; lane-decode black-box, zero source reads — M28 lesson).
u9-u26 landed work kept byte-frozen (u24/u26 in-file, verified below).

## Task 1 — reads + v2 rules + shape pick (FLUSHED)

- R5 E1: 18189 port-RAW (n+6) vs Apple-COMP, zero DEC rows (pure enc
  match-finding gap, M22 DUT — STALE per R11: HEAD adds u21/u22/u23/
  u24/u26; never cite as HEAD state). Smallest e01/5/9: s14-n24-runs-v1.
- Triage11: encoder docket E1 + E2b-term-pending + E2c-live + E-B2-general
  + ENC-PARITY; u25 REFUTED at M28 (35B self-refused + oracle-refused,
  oracle 32B pin for u28 rework); g2b-reverse + F5-moves are both-valid
  style deltas, not defects; u21/u23 rem<9 analogs sibling-owned.
- Bridge: periodic DONE (u12/u15/u18, E-B2-periodic closed); E1 remainder
  runs/general; non-goals: no p33+, no short-G4 relax, no HUF emission,
  no L0 finding. u19 posture (fail-safe RAW, measure-then-gate) inherits.
- v2 S5: S5.3 TIER-1 D>fo strict (D==fo RAW) + TIER-2 outpos<=n (equality
  keeps) + NO size compare (Q37); S5.4 9B look-ahead gate (rem<9 takes
  never happen, Q30 PROBABLE) + budget/caps; S5.5 mode order (0->RAW,
  all-eq->REPEAT incl tc==1, n<=10->RAW, HUF+rollback; tok step);
  S5.7c L0-no-find / L1 rep0-2B+single-hash / floors E05 fresh3+rep2,
  E01 (3,7] nominal-6 (Q34) / rep0>=2; S5.8 backext-to-mismatch, cost
  strict >, +1/+2 rep, F5-none interim (R-002), h1-last-win guess (Q26);
  S5.9.a one-parse + label, oracle decides; S5.9 non-parity rules.
- v2 S3/S4: token=(lit<<6)|(sel<<3)|len, lit 2-bit esc3 (S3.9/Q17);
  decode_len esc+extra, 255->u32 chain (S3.10/Q5: rest<=254 1B, else
  ff+u32 = `len_escape_write`, reuse for lit rest); rep mc=r-3 esc7
  (Q6); intra-token order lit-len-decode BEFORE match-len (S4.3 =>
  len lane per-token [lit-extra?]+[len-extra?]); first-byte pre-emit
  + Q18 litc>=1 (S4.1); C18 consumed==litc + total==ds (S4.3/Q14).
- Precedents: u12 first-token lit esc3+(p-4) PROVEN p4..8, oracle-ident
  (M16); u23 non-first lit3+extra0 NEW but oracle-verified (M26: every
  lit3 cell byte-identical, 18/21 ident); u24 tok all-eq->REPEAT incl
  tc==1 solo-0x48 pin (M27 21/21 + R11 S2 21/21); u26 rlast<10 veto +
  R11 knife-edge 9/10 zero-violations on 2248 cells; u23 far-take e01
  ident ([A300,X2,B12]) => rep takes need no VIS beyond inherit.
- SHAPE PICKED: SHAPE-R12CD = U23-R12C (interior G>=3) + U23-R12D (lead
  L>=3) close, one mechanism (lit esc3 + 255-chain rest). k-run chain,
  last long, >=1 wide gap, narrow gaps u23-style alongside, trailing
  short -> 0 (terminator, u28's), levels 1/5/9, L0 out. After u27 the
  exact-end rep-chain is fully closed except trailing-shorts (u28),
  k>10/lit-HUF + e00 (Huffman lane), seq/text general (scheduler+HUF).

## Task 2a — u27 shape plan SHAPE-R12CD (FLUSHED)

- Parse (S5.9.a): takes at 2nd byte of each LONG run only (rep0 d1,
  ml=r-1, mc=r-3); gap bytes = literals of following token. No takes
  inside gaps; trailing short -> 0 (exact end, no terminator).
- Lit runs: first token lit_run = lead L (direct L<=2, else esc3 +
  rest L-3 = u12-pattern); non-first lit_run = G+1 (direct 1..2, else
  esc3 + rest G-2; G==2 rest 0 = u23-verbatim). Rest via
  `len_escape_write` (S3.10 chain shared by all escapes). Len lane per
  token [lit-extra?]+[len-extra?] (S4.3; u23 precedent).
- Identities (arbitrary L,G): total = 1+L+sum(G_i+1)+sum(r_j-1) = n;
  C18 consumed = 1+L+sum(G_i+1) = litc (shorts + heads). Exact.
- Modes (S5.5): tok all-eq fold over recomputed token bytes (u24
  pattern, incl tc==1 -> REPEAT); len all-eq fold over full extra
  stream (multi-byte rests); lit always RAW (varied-proof: every
  adjacent pair across gap/head boundaries differs; litc==1
  impossible under feat gate); dist c0, 0 bytes. Any HUF -> 0.
- Gates: bo = 9+litc+tokb+lenb, fo=bo; comp_keep TIER-1+2+Q18 (same
  call shape as u23); rep floor take_floor_ok(level,1,mnL-1);
  U27-REM9 native: last-long r<10 -> 0 (S5.4 Q30 + u26/R11 precedent;
  last-only exact, rem decreases along takes; u21/u23 analogs stay
  sibling-owned — this gate lives inside u27_layout only).
- Disjointness: feat = >=1 wide gap (lead L>=3 or interior G>=3).
  u19: 0 on any shorts (early-0). u21: 0 on wide (adjacent veto).
  u23: 0 on wide (pend>2 veto). u25-term: never fires on shorts
  (u19_want early-0 line 2607 + term-branch mn gate 2617). Wide
  shapes: u19/u21/u23 all 0 by construction. Want arm appends u27
  LAST (u23->1 else u27); seam else routes u23? u23_emit : u27_emit.
- Inherits (S5.9.a labels): U19-REP1 (+1-true-rep0 order), U19-L9S
  (L9-short valid COMP), U12-L1VIS (+ u23 far-take e01 precedent),
  R-002 (F5 none), rep takes table-free, no G4 (rep-chain posture).
- Freeze plan: goldens u19n24 25B / u21n25 25B post-u24 0x48 / u23 n30
  29B + n28 27B pair / u9 run22 23B / u10+L0 splits o53/o79/sliver /
  u12 altAB23 24B + N35 7f00 / u15 AABA100 28B / u18 p9n100 fo==bo+5 /
  enc0 ff / enc1 7B / bare+e02 reject 0. (u23 Task-3 "u21 n25 26B"
  golden is stale post-u24 by design — 25B re-pinned at M27.)
- Verify plan (M28 lesson): MANDATORY real-decoder verification —
  probe links enc lane + sibling dec-lane object BLACK-BOX
  (compile-only contact, ZERO source reads, wall intact); every u27
  COMP byte lane-decoded exact (ret==n + memcmp) + framing/C-gates/
  TIER/footer/bo-identity pins. Hand-replay secondary only.
  Oracle-accepts DERIVED (canonical COMP + S1.4 shared decoder,
  Class D zero) — merge battery decides ident, no oracle contact.

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u27_want/u27_emit fwd decls after u23 decls. No other lines.
- Hunk2: want_comp !is_run arm now u12 -> u15 -> u18 -> u19 -> u21
  -> u23 -> u27 (was ... -> u23-or-0). Prior arms verbatim, order frozen.
- Hunk3: encode else route: ... u21 ? u21_emit : u23 ? u23_emit :
  u27_emit (was blanket u23_emit). Prior inputs route identically
  (frozen bytes); only u23==0 reach u27_emit. Doc comments re-pinned
  (want SHAPE list + seam header/body note u27).
- Terminator region untouched (u25 branches + SHAPE-R-TERM section).
- Compile pending (u27_want/u27_emit undefined until hunk4).
## Task 2c — hunk4 u27 section (FLUSHED)

- Appended u27 SHAPE-R12CD section (~360 lines) between u23_emit
  and the u25 header (terminator region untouched; sibling u28
  active there — header now reads "rework u28"): layout (wide-gap
  feat gate + per-token lit_run + esc3 rest via 255-chain + tok
  all-eq fold + 3x trivial HUF->0 + u64 bo guard + minLong/lastR),
  want (L1/5/9 + rep floor + comp_keep), emit (header + lit gaps+
  heads + tok rep0 with REPEAT-once guard + len per-token
  [lit-extra?]+[len-extra?] REPEAT/RAW + footer + END,
  invariant-checked).
- Reuse (untouched): u3 floors, u4 modes/gates/pack/footer, u7
  token_rep/escape_write/keep/header. No new grammar (S3.10 esc3 +
  S4.3 order + S5.5 REPEAT, all spec-pinned).
## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only`
  PASS + `-c -o /dev/null` PASS, zero warnings (hunk4 complete).
## Task 3 — flips + legs + lane-decode (FLUSHED)

- Throwaway probe (probe.c + binary in tmp/u27probe/, deleted
  after). Probe build zero warnings. Links enc lane + sibling
  dec-lane object BLACK-BOX (compile-only contact, ZERO source
  reads — wall intact). Total run: 7946 checks, 0 fails (round 2;
  round-1 158 fails were a probe-side assertion bug: asserted
  layout==0 wherever want==0, but TIER vetoes are layout-valid +
  want-refused by design — fixed to assert the TIER relation;
  zero code touched between runs).
- Flip pins (full-golden memcmp, hand-derived): A1 [X1,Y1,Z1,A30]
  n33 27B tc1-REPEAT modes 0x08; B [A20,X1,Y1,Z1,B12] n35 30B
  R12C modes 0x00; C [X1,A20,Y1,Z1,W1,B12] n36 31B mixed;
  LR [X1,Y1,Z1,A10,B10,C10] n33 30B len-REPEAT modes 0x40
  (rlast-10 boundary); E [A300,X1,Y1,Z1,B12] n315 34B 5B-len-esc.
  All x e01/e05/e09 identical: layout outs EXACT, want==1,
  u19/u21/u23/u12/u15/u18==0, emit==golden, seam==emit, framing/
  C4-C6/C8-C11/TIER-1+2/footer/bo-identity/walk pins, coverage +
  C18 identities, lane-decode exact (ret==n + memcmp),
  determinism, cap(need-1)->0 + cap(need)->need; e00 RAW n+6.
- Veto pins (want==0 + seam RAW n+6 x3 + e00): TIER [X1,Y1,Z1,
  A12] (layout VALID, TIER-1 15>16 fails); lit-HUF lead-12 + A30
  (litc 13); REM9 [A20,X1,Y1,Z1,B8] rlast 8 (TIER would keep:
  bo18, 28<=31) + LR-9 variant rlast 9 (TIER would keep: bo19,
  29<=32) vs LR rlast 10 keeps — knife-edge 9/10 exact;
  trailing short [A12,X1,Y1,Z1] + trailing r2 [...,A30,B2].
- Sweep 1172 cells (2-long L0..6 x G0..5 x r0{3,10,12,20} x
  last{8,9,10,12} + 3-long L/G1/G2 0..4 x last 8/9/10/12):
  flips 185, vetoes 987 (157 TIER-vetoes layout-valid, 830
  shape/mode vetoes). EVERY flip: has_wide && rlast>=10,
  u19/u21/u23==0, full framing pins + lane-decode exact +
  seam==emit. Every veto: feat gate (!wide -> want 0) + REM9
  (rlast<10 -> want 0) hold; seam RAW n+6 or another want fires.
- Oracle-accepts DERIVED (no oracle contact per wall): canonical
  COMP (C2-C6/TIER/Q18/modes/counts/bo/walk) + S1.4 shared
  decoder + Class D zero. All 200 u27 COMP emissions (15 pin +
  185 sweep) lane-decoded exact black-box (M28 lesson). Merge
  battery decides ident.

## Task 4 — byte-freeze check (FLUSHED)

- Code: only u27 decls + want arm + seam route + 3 doc re-pins +
  appended section touched (8 edits, all additive or routing-last);
  u9-u26 funcs verbatim; terminator region untouched (sibling-u28
  active, zero bytes there by me).
- Bytes (same 7946/0 run): u19n24 25B / u21n25 25B 0x48 / u23n30
  29B / u23n28 27B EXACT memcmp x3 + own-want==1 + legs; u19 e00
  RAW30; run22 23B e05+e00, run21 RAW27, run300 27B e05+e00;
  altAB23 24B + altAB22 RAW28; AABA100 28B + AABA40 RAW46; p9n100
  fo==bo+5 + legs + e00 RAW106; o53 53B + o79 79B x2 + sliver
  16394 41B + 16393 27B (walk==n + legs); enc0 ff; enc1 7B;
  bare5/e02 reject 0; scratch pins; NULL==explicit on pin B.
  u27_want==0 on EVERY prior cell.
- VERDICT: all prior paths byte-frozen except the intended E1
  flips. Terminator-region cells excluded from freeze pins
  (sibling-owned, racer-active; disjointness structural both
  directions: shorts -> u19 early-0 incl term branch; no-shorts
  -> u27 feat 0).

## VERDICT

- SHAPE-R12CD LIVE: wide-gap k-run rep-chain COMP at 1/5/9 (lead
  L>=3 via first-token esc3 u12-pattern + interior G>=3 via
  non-first esc3 rest, tok all-eq->REPEAT incl tc==1, U27-REM9
  rlast>=10 native). 5/5 golden pins + 185/185 sweep flips
  lane-decoded exact black-box; 7946/0 lane checks; C11 -Wall
  -Wextra clean; no commits; scratch deleted.
- Expects merge compverify: wide-gap E1 cells flip ENC_DIFF ->
  byte-ident or style-delta (first-token-esc + non-first-esc
  legs); self + oracle-accepts + p_dec_o legs decide esc validity.
- Gaps: trailing shorts (u28 terminator); k>10/lit-HUF + e00-E1
  (Huffman lane); seq/text general (scheduler + HUF + R-100/
  R-002); U23-TOKREPEAT + u21/u23 rem<9 analogs (sibling-owned);
  U19-REP1/U19-L9S/U12-L1VIS/R-002 inherited; p33+ (U18-PMAX).
  Byte-identity NOT claimed (S5.9.a).
