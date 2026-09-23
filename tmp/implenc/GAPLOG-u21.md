# GAPLOG-u21 — encoder E1-next COMP shape (R4 remainder after u19/u20)

Owner: enc-u21. Scope: `lzmesh_enc.c` mode-select/COMP-decision region ONLY
(want_comp arms + appended u21 section) + this log. No commits.
Sources allowed: SPECFINAL-v2.md + AMENDLOG + appendices (S5),
portrepo/include/lzmesh.h + DECISIONS.md (M23),
implenc/lzmesh_enc.c + GAPLOG-u9..u20, DIVERGENCE-R4.md (E1),
PARITY-BRIDGE.md. No search. No port src. No evidence. No oracle.
Prior u21 attempt died pre-flush, NO u21 file — fresh start.
u9-u20 landed work kept byte-frozen.

## Task 1 — reads (IN PROGRESS, first flush)

- Bridge read: periodic line DONE (u12/u15/u18 closed E-B2-periodic, 0/288
  matrix yield). E1 remainder = runs/general/split classes. u19 SHAPE-R
  owns small-k runs; u20 owns E2a split. Non-goals: no p33+, no short-G4
  relax, no HUF emission, no L0 finding.
- R4 read: E1 20372 port-RAW vs Apple-COMP (pure enc match-finding gap);
  E2a 234 e00 split (u20 owns); E2b 1 packing.
- u19 read: SHAPE-R k-run rep-chain k>=2 r>=3 L1/5/9 landed, 25B n24 pin.
  Open: U19-R12 (r<3), k>10 HUF, e00-E1 HUF-lit, seq/text general, U19-OVL.
- u20 read: E2a budget-split landed [16385,32768,tail], o53 EXACT.
- Next: read v2 S5 mode-select + current enc.c arms to pick u21 shape.

## Task 1 — reads done (FLUSHED)

- v2 S5 read: S5.3 gates (TIER-1 D>fo, TIER-2 outpos<=n, no size
  compare); S5.5 modes (0->RAW, all-eq->REPEAT, n<=10->RAW, else
  HUF+rollback; tok step (13,14]); S5.7c (L0 no finding, L1
  rep0-2B/single-hash/VIS, floors E05 fresh3/rep2, E01 nominal-6);
  S5.8 (backext-to-mismatch, long-take observed 38->39, cost
  strict >, +1/+2 rep rules, R-002 F5 interim none, Q26
  h1-last-win guess); S5.9.a (one parse, label, oracle decides).
- enc.c read: want arms (u12->u15->u18->u19 !is_run; u9/u10/u16
  run arms), seam route ((u12||u15)->u12_emit, u18->u18_emit,
  else u19_emit), u19 section (~250 lines, clone base), u12
  first-token lit rule (lit=p-1 direct p<=3, else esc3 + p-4
  len byte — PROVEN first-token lit1/lit2), helpers (trivial/
  pack/token_rep/esc_write/gates_ok/floor_ok/footer).
- M22 read (DECISIONS): u19 MERGED + oracle-verified (n24 25B
  byte-ident; 4x8 n32 G8-superset tolerated); m22-shaper 42/0
  pins freeze u19 bytes. M18: 1B style delta tolerated
  (G8-class). lzmesh.h: buffer API, full-form levels.
- SHAPE PICKED (fast): SHAPE-R12 = U19-R12 partial close —
  k-run chain with lead-short r0 in {1,2} + isolated interior
  singletons (r==1), all other runs >=3, last run >=3.
  Alphabet audit: first-token lit1/lit2 = u12 p=2/p=3 pattern
  EXACT (battery-proven); non-first lit2 (singleton absorb) =
  1-step extrapolation, formula-consistent (total==n,
  consumed==litc), labeled U21-LIT2 (S5.9.b, oracle decides).
  Interior r==2 / consecutive shorts / trailing shorts stay
  RAW (need non-first lit-esc / terminator — open U21-R12B).

## Task 2a — u21 shape plan SHAPE-R12 (FLUSHED)

- Shape: k>=2 runs, last r>=3, >=1 short (disjoint from u19);
  run0 r0 in {1,2} or >=3; interior r in {1} or >=3 (r==2,
  adjacent shorts, trailing short -> 0). Levels 1/5/9, L0 out.
- Parse (S5.9.a): take at 2nd byte of each LONG run (rep0 d1,
  ml=r-1); short bytes = literals of following token. First
  token lit = r0-short? r0 : 0 (u12 rule: literals = lit+1);
  non-first lit = singleton-before? 2 : 1. tokc = #long runs;
  litc = shorts + tokc; len = per-long-run mc=r-3 esc7 iff >6
  (shorts add NO len bytes); dist c0 (all rep). No lit esc3
  anywhere (all lit fields <=2).
- Pins: total = litc + sum ml = n exact; C18 consumed = litc;
  modes via trivial (tokc/litc/lenC each, HUF->0); bo =
  9+litc+tokc+lenb, fo=bo; comp_keep(D=n,fo,fo+10,n,n,bo,
  litc,1). Floors rep2 on min long take. G4/+1 same as u19
  (U19-REP1 inherit); L1 VIS inherit (U12-L1VIS; first take
  P=r0+1 in {1,2,3} chain-clean); F5 none (R-002); L9-short
  valid-COMP note (U19-L9S inherit).
- Byte-freeze: u9-u20 funcs untouched; want arm appends u21
  LAST (u19->1 else u21); seam else routes u19? u19_emit :
  u21_emit (disjoint shapes, u19 bytes verbatim).
- Next: CODE hunk-by-hunk (decls, want arm, seam route, u21
  section), flush per hunk.

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u21_want/u21_emit fwd decls after u19 decls. No other lines.
- Hunk2: want_comp !is_run arm now u12 -> u15 -> u18 -> u19 -> u21
  (was ... -> u19-or-0). u12/u15/u18/u19 arms verbatim, order frozen.
- Hunk3: encode else route: ... u18 ? u18_emit : u19 ? u19_emit :
  u21_emit (was blanket u19_emit). u12/u15/u18/u19 inputs route
  identically (frozen bytes); only u19==0 reach u21_emit. Doc
  comments re-pinned (want LIVE + seam note u21).
- Compile pending (u21_want/u21_emit undefined until hunk4).
- Next: hunk4 append u21 section.

## Task 2c — hunk4 u21 section (FLUSHED)

- Appended u21 SHAPE-R12 section (~250 lines): layout (run scan
  with short classification + per-long-run mc esc + all-eq +
  3x trivial HUF->0 + u64 bo guard + minLong), want (L1/5/9 +
  rep floor on min long + comp_keep litc), emit (header + lit
  shorts+heads + tok rep0 first-lit=pend/rest-lit=pend+1 + len
  extras REPEAT/RAW + footer tokc/lenC/litc/0 + END,
  invariant-checked).
- Reuse (untouched): u3 floors/gates, u4 modes/gates/pack, u7
  token_rep/esc_write/keep/header. No new grammar.
- Next: Task 5 compile-check, Task 3 freeze, Task 4 flips.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only`
  PASS + `-c -o` PASS, zero warnings. (-I needed: lzmesh.h
  include; first attempt without failed on header only.)
  No scratch left.
- Next: Task 3 byte-freeze probe, Task 4 flip probe.

## Task 4 — flips + vetoes (FLUSHED)

- Throwaway probe (source heredoc, binary repo tmp/, both
  deleted after; probe build zero warnings). 83 checks total
  (Tasks 3+4 combined run), 0 fails, first run green.
- E1-trigger flips (were RAW n+6, now COMP): [X1,A12,B12] n25
  e05/e01/e09 26B EXACT memcmp (bo15 fo15 TIER-2 equality,
  lit 58 41 42, tok 47 47, len 02, modes 0x40, footer
  2/2/3/0); [X2,A12,B12] n26 27B EXACT (tok 87 47, litc 4);
  [A12,X1,B12] n25 26B EXACT (tok 07 87 — U21-LIT2 live);
  [X1,A24] n25 24B; [X1,A20,B12] n33 27B (len-RAW); [X1,A300,
  B12] n313 31B (5B len esc); 3-singleton n51 COMP. e00 stays
  RAW 31B on all (L0 excluded).
- Vetoes hold (fail-safe RAW): trailing short; interior r2;
  adjacent shorts; n13 TIER-1 (13>13 false); n24 TIER-2
  (26<=24 false); lit-HUF (tokc10/litc21). All want==0.
- Disjointness PROVEN: u19 cells u19==1/u21==0; u21 cells
  u19==0/u21==1. Determinism + cap(need-1)->0 + cap(need)->
  need + NULL scratch PASS.
- C7 caveat stands: probe = same-reading E1 coherence
  (header/C-gates/TIER-1+2, modes/counts, coverage litc+sum
  ml==n, C18 consumed==litc), not oracle identity. Merge
  COMP-VERIFY decides byte-identity + oracle-accepts (expect
  RAW->COMP flips on short-bearing E1 cells; style delta vs
  Apple G8-class open; U21-LIT2 leg is the risk point).

## Task 3 — byte-freeze check (FLUSHED)

- Code: u9/u10/u11/u12/u14/u15/u16/u17/u18/u19/u20/u22 funcs
  untouched (4 u21 edits: decls + want arm + seam route +
  appended section; 2 doc comment re-pins).
- Bytes (same 83/83 run): u19 n24 25B EXACT memcmp e05+e01 +
  e00 RAW30 veto holds; u9 run22 23B EXACT memcmp; u10 run22
  e00 23B; run21 RAW; u12 altAB23 24B EXACT memcmp; u18 p9n100
  fo==bo+5; u15 AABA100 28B; u20 o79 79B (62880/62881) + o53
  53B; u22 sliver 16394 41B; enc0 ff; enc1 7B; bare0/e02
  reject 0.
- VERDICT: all prior paths byte-frozen (code untouched +
  bytes ident; u19/u21 disjoint by construction + proven).

## VERDICT

- SHAPE-R12 LIVE: short-bearing k-run rep-chain COMP at
  1/5/9 (lead r0 in {1,2} + isolated interior singletons,
  rest long, last long). 83/83 lane checks; C11 -Wall -Wextra
  clean; no commits.
- Expects merge compverify: short-bearing E1 cells flip
  ENC_DIFF -> byte-ident (lead-short, proven alphabet) or
  ident/style-delta (U21-LIT2 cells); self + oracle-accepts
  + p_dec_o legs decide U21-LIT2 validity.
- Gaps: U21-R12B (interior r2, adjacent/trailing shorts —
  needs non-first lit-esc + terminator); U21-LIT2 (non-first
  lit2, formula-consistent, oracle decides); k>10/lit-HUF +
  e00-E1 (Huffman lane); seq/text general (scheduler +
  Huffman + R-100/R-002); U19-REP1/U19-L9S/U12-L1VIS/R-002
  inherited; p33+ (U18-PMAX); short-G4 stays RAW by design.
- Byte-identity NOT claimed (S5.9.a; gaps above).
