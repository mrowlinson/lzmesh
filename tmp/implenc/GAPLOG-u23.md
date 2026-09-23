# GAPLOG-u23 — encoder E1-next COMP shape (R4 remainder after u19/u21/u22)

Owner: enc-u23. Scope: `lzmesh_enc.c` mode-select/COMP-decision region ONLY
(want_comp arms + appended u23 section) + this log. No commits.
Sources allowed: SPECFINAL-v2.md + AMENDLOG + appendices (S5),
portrepo/include/lzmesh.h + DECISIONS.md (M24),
implenc/lzmesh_enc.c + GAPLOG-u9..u22, DIVERGENCE-R4.md (E1),
PARITY-BRIDGE.md + REFRESH8-NOTES.md. No search. No port src.
No evidence. No oracle. Prior u23 attempt died pre-flush, NO u23
file — fresh start. u9-u22 landed work kept byte-frozen.

## Task 1 — reads (IN PROGRESS, first flush)

- R4 read: E1 20372 port-RAW vs Apple-COMP (pure enc gap, zero
  DEC/CROSS). E2a 234 e00 split (u20/u22 CLOSED lane-side, merged
  M24). E2b 1 packing (n37 mixed e01, bo/fo 21 vs 19).
- Bridge read: periodic DONE (u12/u15/u18, 0/288). E1 remainder =
  runs/general/split. u19 SHAPE-R owns small-k runs; u20 E2a split.
  Non-goals: no p33+, no short-G4 relax, no HUF emission, no L0.
- Refresh8 read: M24 merged (dec-u6q + enc-u22). u21 wiring
  hunks1-3 landed lane-side, hunk4 OWED at refresh time (now
  FLUSHED per GAPLOG-u21 VERDICT: SHAPE-R12 LIVE 83/83).
- u19 read: SHAPE-R k-run k>=2 r>=3 L1/5/9, n24 25B pin. Open:
  U19-R12 (r<3), k>10 HUF, e00 HUF-lit, seq/text, U19-OVL.
- u21 read: SHAPE-R12 lead r0 in {1,2} + isolated singletons,
  last>=3, disjoint from u19. Open: U21-R12B (interior r2,
  adjacent/trailing shorts), U21-LIT2 (non-first lit2, oracle
  decides), k>10/lit-HUF, e00, seq/text general.
- u22 read: E2a remainder CLOSED (TEST2-only + RAW tiny-tail,
  8 sliver windows, 1787/1787). Split region frozen, do NOT touch.
- Next: read v2 S5 mode-select + current enc.c arms, pick u23 shape.

## Task 1 — reads done (FLUSHED)

- v2 S5 read: S5.3 gates (TIER-1 D>fo, TIER-2 outpos<=n, no size
  compare); S5.5 modes (0->RAW, all-eq->REPEAT, n<=10->RAW, HUF+
  rollback; tok step (13,14]); S5.7c (L0 no finding, L1 rep0-2B/
  single-hash/VIS/step chain, floors E05 fresh3/rep2, E01
  nominal-6 in (3,7]); S5.8 (backext-to-mismatch, long-take
  observed 38->39 R-026, cost strict >, +1/+2 rep rules, F5
  interim none R-002, h1-last-win guess Q26); S5.9.a (one parse,
  label, oracle decides).
- v2 S3/S4 read: token=(lit<<6)|(sel<<3)|len; rep 0..6/7-esc, new
  0..30/31-esc; decode_len(short,esc): short!=esc->short else
  esc+extra (255->u32 chain); lit esc3; lit_run=lit field value;
  total=1+sum lit_run+sum ml==ds; lit-first replay (S3.6/S4.1).
  S4.3 intra-token order: lit-len-decode BEFORE match-len-
  decode -> len-lane per-token order = [lit-extra?]+[len-
  extra?] SPEC-PINNED (matches u12 layout "[lit?]+[len?]").
- u12 read: SHAPE-P single-token new-dist; first-token lit esc3
  +p-4 byte PROVEN (p4..8); M16 oracle-ident at p=2 (altAB35)
  + p=7 (n100, HAS lit-extra + len-extra -> order oracle-
  confirmed). Non-first lit3 = 1-step past U21-LIT2.
- SHAPE PICKED: SHAPE-R12B = U21-R12B partial close — k-run
  chain with >=1 interior short-gap of total G==2 bytes ([r2]
  or [r1,r1]) between long runs; other shorts u21-style (lead
  total L<=2 incl adjacent [1,1] via PROVEN first-token lit2
  alphabet, isolated interior singletons); last run long.
  Non-first lit3+extra0 per S3.10/S4.3 (order pinned, no
  extrapolation). Disjoint from u19 (zero shorts) + u21
  (rejects G==2 + adjacent shorts) by construction.
- Open after u23: U23-R12C (interior G>=3), U23-R12D (lead
  L>=3, first-token esc u12-pattern), trailing shorts
  (unrepresentable in rep-chain: last match must end at ds),
  k>10/lit-HUF, e00, seq/text (Huffman lane).

## Task 2a — u23 shape plan SHAPE-R12B (FLUSHED)

- Shape: k>=2 runs, last r>=3, >=1 u23-feature (interior G==2
  gap or adjacent-lead-shorts); lead total L<=2 (L==0 direct
  lit0, L 1..2 direct litL — u12 p=2/p=3 alphabet EXACT);
  interior gaps G==1 (lit2, U21-LIT2 inherit) or G==2 (lit3 +
  len-lane extra 0, NEW); G>=3 -> 0; trailing short -> 0.
  Levels 1/5/9, L0 out.
- Parse (S5.9.a): take at 2nd byte of each LONG run (rep0 d1,
  ml=r-1); gap bytes = literals of following token. First
  token lit=L; non-first lit = G+1 (1, 2, or 3-esc). tokc =
  #long runs; litc = short bytes + tokc; len lane per token
  [lit-extra?]+[len-extra?] (S4.3 order; mc=r-3 esc7 iff >6,
  1B or 5B); dist c0 (all rep). No suffix (d=1 sb0).
- Pins: total = litc + sum ml = n exact; C18 consumed = litc;
  modes via trivial (tokc/litc/lenC each, HUF->0); bo =
  9+litc+tokc+lenb, fo=bo; comp_keep(D=n,fo,fo+10,n,n,bo,
  litc,1). Floors rep2 on min long take. G4/+1 same as u19
  (U19-REP1 inherit); L1 VIS inherit (U12-L1VIS); F5 none
  (R-002); L9-short valid-COMP note (U19-L9S inherit).
- Byte-freeze: u9-u22 funcs untouched; want arm appends u23
  LAST (u21->1 else u23); seam else routes u21? u21_emit :
  u23_emit (disjoint shapes, prior bytes verbatim).
- Next: CODE hunk-by-hunk (decls, want arm, seam route, u23
  section), flush per hunk.

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u23_want/u23_emit fwd decls after u21 decls. No other lines.
- Hunk2: want_comp !is_run arm now u12 -> u15 -> u18 -> u19 -> u21
  -> u23 (was ... -> u21-or-0). Prior arms verbatim, order frozen.
- Hunk3: encode else route: ... u19 ? u19_emit : u21 ? u21_emit :
  u23_emit (was blanket u21_emit). Prior inputs route identically
  (frozen bytes); only u21==0 reach u23_emit. Doc comments
  re-pinned (want LIVE + seam note u23).
- Compile pending (u23_want/u23_emit undefined until hunk4).
- Next: hunk4 append u23 section.

## Task 2c — hunk4 u23 section (FLUSHED)

- Appended u23 SHAPE-R12B section (~300 lines): layout (gap
  accumulation pend/pend_runs + feat gate + per-token [lit-
  extra?]+[len-extra?] S4.3 order + all-eq + 3x trivial HUF->0
  + u64 bo guard + minLong), want (L1/5/9 + rep floor on min
  long + comp_keep litc), emit (header + lit gaps+heads + tok
  rep0 first-L/rest-G+1/3-esc + len REPEAT-first/RAW-ordered +
  footer tokc/lenC/litc/0 + END, invariant-checked).
- Reuse (untouched): u3 floors/gates, u4 modes/gates/pack, u7
  token_rep/esc_write/keep/header. No new grammar (S3.10 esc3
  + S4.3 order, both spec-pinned).
- Next: Task 5 compile-check, Task 3 freeze, Task 4 flips.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only`
  PASS + `-c -o /dev/null` PASS, zero warnings. No scratch left.
- Next: Task 4 flip probe, Task 3 byte-freeze probe.

## Task 4 — flips + vetoes (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after; probe build zero warnings. 88 checks, 0 fails
  (round 2; round-1 4 fails were probe-side golden arithmetic:
  Pin-E ds 0x21 vs true 0x1f, V10 w 32 vs true 28 — code
  correct both, goldens fixed, no code touched between runs).
- E1-trigger flips (were RAW n+6, now COMP): [A14,X2,B14] n30
  29B golden (bo18 fo18, lit 41 585842, tok 07 C7, len 04 00
  04, modes 0x0000); [X1,Y1,A13,B13] n28 27B golden (lead
  [1,1], len-REPEAT 03, modes 0x40); [A9,X2,B9,C9] n29 29B
  golden (len-REPEAT 00 via lit-extra branch, modes 0x40);
  [A13,X1,Y1,B13] n28 29B golden (G==2 via [1,1], TIER-2
  equality 28<=28); [X1,A14,Y2,B14] n31 30B golden (lead +
  G==2 mixed); [A300,X2,B12] n314 33B golden (5B len esc).
  All e01/e05/e09 identical; e00 stays RAW n+6 (L0 out).
  Every COMP verified: header/C2-C6/TIER-1+2, modes/counts,
  lane sizes, S3.10/S4.3 len-walk, coverage w==n, C18
  consumed==litc, replay memcmp.
- Vetoes hold (fail-safe RAW): trailing short; interior G==3
  ([1,2] + [1,1,1]); lead L==3; n20 TIER-2; n8 C6/TIER-1;
  lit-HUF (litc25). All want==0, RAW n+6 + payload memcmp.
- Disjointness PROVEN: u23 cells u23==1/u21==0/u19==0;
  u19/u21 cells u23==0; mixed u21 cell u21==1/u23==0 + valid
  COMP. Determinism + cap(need-1)->0 + cap(need)->need +
  NULL==explicit PASS.
- C7 caveat stands: probe = same-reading E1 coherence, not
  oracle identity. Merge COMP-VERIFY decides byte-identity +
  oracle-accepts (expect RAW->COMP flips on G==2-gap E1
  cells; non-first lit3 leg is the risk point, order pinned
  S4.3 + M16 p=7 precedent).

## Task 3 — byte-freeze check (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after; probe build zero warnings. 52 checks, 0 fails,
  first run green.
- Code: u9/u10/u11/u12/u14/u15/u16/u17/u18/u19/u20/u21/u22
  funcs untouched (5 u23 edits: decls + want arm + seam route
  + 2 doc re-pins + appended section).
- Bytes: u19 n24 25B EXACT memcmp e05+e01 + e00 RAW30;
  u21 n25 26B EXACT memcmp + e00 RAW31; u9 run22 23B e05+e00,
  run300 27B e05+e00, run21 RAW, run64 23B all 4; u12
  altAB23 24B x3 + altAB22 RAW + N35 25B 7f00 pin; u15
  AABA100 28B (u15==1/u12==0) + AABA40 RAW; u18 p9n100
  u18==1 fo==bo+5 + e00 RAW; L0 zeros 62880/62881 79B +
  22027 53B + 16394 41B; enc0 ff; enc1 7B memcmp; bare5/e02
  reject 0. u23_want==0 on every prior cell.
- VERDICT: all prior paths byte-frozen (code untouched +
  bytes ident; u23 disjoint by construction + proven).

## VERDICT

- SHAPE-R12B LIVE: G==2-gap k-run rep-chain COMP at 1/5/9
  (interior [r2]/[r1,r1] via non-first lit3+extra0, lead
  L<=2 incl adjacent [1,1], u21-style singletons alongside,
  last long). 88/88 flip + 52/52 freeze; C11 -Wall -Wextra
  clean; no commits.
- Expects merge compverify: G==2-gap E1 cells flip ENC_DIFF
  -> byte-ident (lead-[1,1], proven alphabet) or ident/
  style-delta (lit3 cells); self + oracle-accepts + p_dec_o
  legs decide non-first-lit3 validity.
- Gaps: U23-R12C (interior G>=3); U23-R12D (lead L>=3,
  first-token esc u12-pattern); trailing shorts (rep-chain
  unrepresentable: last match must end at ds); U21-LIT2
  inherit (non-first lit2 shared leg); k>10/lit-HUF +
  e00-E1 (Huffman lane); seq/text general (scheduler +
  Huffman + R-100/R-002); U19-REP1/U19-L9S/U12-L1VIS/R-002
  inherited; p33+ (U18-PMAX); short-G4 stays RAW by design.
- Byte-identity NOT claimed (S5.9.a; gaps above).
