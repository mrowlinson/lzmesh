# GAPLOG-u19 — encoder E1 COMP-decision closer (port-RAW vs Apple-COMP)

Owner: enc-u19. Scope: `lzmesh_enc.c` mode-select/COMP-decision region
(want_comp arms + S5.5 helpers + appended u19 section) + this log.
No other files. No commits.
Sources: SPECFINAL-v2.md, AMENDLOG.md, `portrepo/include/lzmesh.h`,
`portrepo/DECISIONS.md` (M21), `implenc/lzmesh_enc.c`,
GAPLOG-u9/u10/u11/u12/u14/u15/u16/u17/u18,
`tmp/fullbattery/round4/DIVERGENCE-R4.md`.
No search. No port src. No evidence. No oracle (merge decides ident).
Prior u19 attempt died pre-flush, NO u19 file — fresh start.
u9/u10/u11/u12/u14/u15/u16/u17/u18 landed work kept byte-frozen.
Concurrency: E2a sibling (u20) edits ANOTHER region concurrently.
Re-read before each edit; small unique-match edits; stay in
mode-select/COMP-decision region.

## Task 1 — reads + v2 rules + decision chain (FLUSHED)

- Target: R4 E1 = 20372 cells port-RAW-stored (n+6) where Apple COMP.
  Per-selector e00 4749 / e01 5306 / e05 5268 / e09 5284 (E1 subset;
  R4 total ENC_DIFF 20607 incl E2a 234 + E2b 1). Zero DEC/CROSS rows:
  pure encoder match-finding gap. Smallest: e00 s01-n43-zeros
  (Apple 44B vs port 49B); e01/e05/e09 s03-n24-runs (Apple 25B vs
  port 30B). Both sit on TIER-2 equality (fo+10==n single-block).
  Fresh-22 FIXED (u9/u10); E00-flip above-point still diverges.
- v2 gates (S5.3/P-E1): TIER-1 D>fo (D==fo RAW); TIER-2 pre-ff
  outpos<=n keep (<= keeps); no COMP-vs-RAW size compare ever.
  Q1 header tag+ds+bo+fo, len fo+10, C2/C4/C5/C6; Q18 first litc!=0.
  Measure-then-gate precedent (U9-R3/U12): D=ds single-block,
  outpos=fo+10; R-100 general fo sidestepped per shape.
- v2 modes (S5.5/P-E3): 0->RAW; all-equal->REPEAT; 8n<=n+73
  (n<=10)->RAW; else HUF candidate + rollback iff bits>=8n.
  Small-count multi-token no-H stays RAW/REPEAT via mode_trivial
  (same bo==fo layout as u9/u10/u12 when no suffix).
- v2 grammar (S3.9/S3.10/S3.11/Q17/Q6/Q16/Q5/Q35/Q7/Q32):
  token=(lit<<6)|(sel<<3)|len; rep sel 0..2 never 3; new-dist
  len_short 0..31 in bits 4:0; rep 0..6/7-esc, new 0..30/31-esc;
  ml=mc+2 mc0 legal; lit esc3; 255->5B; lit_run=lit-1;
  total=(first?1:0)+sum lit_run+sum ml==ds; suffix iff d>=9;
  recents {1,1,1,1} MTF-dedup (R-E-B8).
- v2 parse (S5.7c/S5.8/S7.3/Q28/Q34): L0 no finding (tc1/dc0);
  L1 rep0-2B + single-hash, no lazy, VIS-gated; L5/L9 3rep+3hash
  + lazy; floors E05 fresh3/rep2, E01 fresh(3,7]-nominal-6/rep2;
  R-002 F5 stub (assume none, S5.9.a); Q26 h1-last-win interim.
- Decision chain (u9-u18, frozen): want_comp routes is_run L0 ->
  u10/u16; is_run L1/5/9 -> u9; !is_run -> u12 then u15 then u18
  (u12 p2-8 new-dist no-H; u15 same bytes G4-relaxed iff long
  ml>38 R-026; u18 p9-32 + suffix lanes). Encode 3-way seam
  preserves each arm bytes verbatim. u19 fires ONLY where
  want_comp currently 0.
- E1 shape inference (spec-only, no vectors): n24-Apple-25B fo=14
  (payload 5B no-H) rules out SHAPE-P single-new-dist (p>=2 gives
  fo>=13 only at p=2, but runs texture non-periodic); rep-chain
  / short-head-single-rep classes open. e00-E1 needs Huffman lit
  (L0 litonly-RAW always TIER-2-vetoes) — out of no-H scope.

Next: Task 2a shape plan (no-H E1 class after P-SUF), then code.

## Task 2a — u19 shape plan SHAPE-R (FLUSHED)

- Shape: k-run rep-chain, k>=2, all runs r_i>=3, levels 1/5/9.
  Non-run input (is_run false; k==1 owned by u9). Tokens: take at 1
  (run0 rest, lit0/rep0/ml=r0-1) + take at each s_i+1 (run i rest,
  lit1/rep0/ml=r_i-1). No take at run starts s_i (rep dead B-vs-A;
  hash skipped by S5.9.a choice). Lits = first byte of each run
  (c-k); toks = k rep token bytes; lens = per-token len extras
  (mc=r_i-3, esc7 iff >6, 1B or 5B); dist c0 (all rep, like u9).
  Modes via mode_trivial (k/lc small -> RAW/REPEAT; HUF -> 0
  fail-safe); bo==fo (no suffix, d=1 sb0); footer (k,lc,k,0)+END.
- Pins: n24 two-run r12+r12 gives bo=14 fo=14 need=25B (matches R4
  E1 smallest Apple-25B length class); TIER-1 n>fo, TIER-2 fo+10<=n
  (equality keeps, S5.3). Replay: total 1+0+(r0-1)+1+(r1-1)+..==n;
  C13 d1<=w; C18 consumed k==litc; exact end, no terminator.
- Parse (S5.9.a, u9 precedent): rep takes need no slots_clean
  (rep probe table-free; hash NEW always loses cost vs d1-rep at
  equal/shorter len); no G4 (rep+1 loses cost; +1-true-rep0 order
  noted U19-REP1); floors rep2 via take_floor_ok; L1 VIS assumed
  (U12-L1VIS inherit); F5 none (R-002); L9-short divergence noted
  (U19-L9S, still valid COMP).
- Scope cuts (fail-safe 0): L0 excluded (no finding); r_i<3 out
  (U19-R12: single/doubleton runs need trailing-lit/multi-parse);
  k==1 out (u9); periodic overlap safe (u12/u15/u18 first, u19
  last — fires only where want==0); lit/tok/len HUF -> 0; TIER
  veto -> 0. e00-E1 needs Huffman lit (out of no-H scope, open).
- Byte-freeze: u9-u18 funcs untouched; want !is_run arm appends
  u19 last; encode seam routes (u12/u15)->u12_emit, u18->u18_emit,
  else u19_emit (u19-only inputs). Prior bytes verbatim.
- Next: CODE hunk-by-hunk (decls, want arm, seam route, u19
  section), flush per hunk.

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u19_want/u19_emit fwd decls after u18 decls. No other lines.
- Hunk2: want_comp !is_run arm now u12 -> u15 -> u18 -> u19 (was
  u12 -> u15 -> u18-or-0). u12/u15/u18 arms verbatim, order frozen.
- Hunk3: encode else route: (u12||u15) ? u12_emit : u18 ? u18_emit :
  u19_emit (was blanket u18_emit). u12/u15/u18 inputs route
  identically (frozen bytes); only want==u19-only reach u19_emit.
- Compile pending (u19_want/u19_emit undefined until hunk4).
- Next: hunk4 append u19 section.

## Task 2c — hunk4 u19 section (FLUSHED)

- Appended u19 SHAPE-R section (~200 lines): runs (k + minr scan),
  layout (k>=2/minr>=3, per-run mc=r-3 extras + all-eq, modes via
  trivial HUF->0, u64 bo guard), want (L1/5/9 + floors rep2 on min
  + layout + comp_keep litc=k), emit (header + lit heads + tok
  rep0 + len extras REPEAT/RAW + footer k/lc/k/0 + END,
  invariant-checked).
- Reuse (untouched): u3 floors, u4 modes/gates, u7 token/escape/
  keep/header. No new grammar.
- Seam doc comments re-pinned (want LIVE + encode seam note u19).
- Next: Task 5 compile-check, Task 3 freeze, Task 4 COMP-rate.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS + `-c -o
  /dev/null` PASS, zero warnings. No scratch left.
- Next: Task 3 byte-freeze probe, Task 4 COMP-rate probe.

## Task 3 — byte-freeze check (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after. Probe build zero warnings. 36 checks, 0 fails.
- run22/e05 23B EXACT + run22/e00 23B EXACT (memcmp); run300
  e05/e00 27B tok 07/C0; run21 RAW; run64 COMP all 4; enc0/enc1;
  seq22 RAW; altAB22 RAW / altAB23 COMP x3 / N35 7f00 pin;
  p7n28 RAW / p7n29 COMP; p3/4/5/6/8 n100 COMP; p2n100e00 RAW;
  altAB100 still u12 shape (fo==bo); AABA40 RAW / AABA100 28B /
  AABA100e00 RAW / AABA400 32B; p9n100 u18 shape (fo==bo+5);
  L0-62880 27B / L0-62881 53B / L0-65536 RAW; bare0/e02 reject 0.
- VERDICT: u9/u10/u11/u12/u14/u15/u16/u17/u18 paths byte-frozen
  (code untouched + bytes ident). u19 seam route preserves all.

## Task 4 — self-check COMP rate up (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after. 21 checks, 0 fails. Probe build zero warnings.
- E1-trigger flips (were RAW n+6, now COMP): 12+12 n24 e05 25B
  EXACT (bo14 fo14, lit 41 42, tok 07 47, len 02, modes 0x40,
  footer 2/2/2/0 — matches R4 E1 smallest Apple-25B length class)
  + E1-replay byte-exact; e01/e09 same 25B; e00 stays RAW 30B.
  10x3 n30, 12+20 n32 (len-RAW modes), 300+12 n312 (len 5B esc),
  8x4 n32 COMP + replay exact.
- Vetoes hold (fail-safe RAW): 3+3 n6 TIER-1 (D<fo); 10+10 n20
  TIER-2; 5+5+5 n15 D==fo->RAW pin; 12+2+12 short-run (U19-R12);
  11x5 k>10 Huffman (open); 11+11 n22 boundary RAW.
- Determinism + cap(need-1)->0 + cap(need)->need + NULL==explicit.
- C7 caveat stands: probe = same-reading E1 coherence (header/
  C2-C6/TIER-1+2, modes/counts, rep replay memcmp), not oracle
  identity. Merge COMP-VERIFY decides byte-identity (expect flips
  RAW->COMP on k-run E1 cells; style delta vs Apple G8-class open).

## Remaining gaps + merge notes

- SHAPE-R LIVE: k-run (k>=2, r_i>=3) rep-chain COMP at 1/5/9.
- Still open (not mine): runs<3 (U19-R12: single/doubleton runs,
  trailing-lit parses); k>10 + e00-E1 (Huffman lit/tok/len lane/
  bit packer + scheduler + R-100 general fo); seq/text general
  COMP (same); short-G4 (stays RAW by design); p33+ (U18-PMAX);
  R-002 F5 (assumed none); U12-L1VIS (inherited); U19-REP1
  (+1-true-rep0 order) + U19-L9S (L9-short divergence, valid COMP);
  U19-OVL (long-run periodic overlap u12-vs-u19 shape choice).
- Merge: COMP-VERIFY re-run decides byte-identity on k-run cells
  (expect flips RAW->COMP, ident iff oracle shape matches SHAPE-R
  fetch-order/modes/counts).
- VERDICT: SHAPE-R emission LIVE + wired + self-proven (21/21 +
  36/36 freeze). Byte-identity NOT claimed (S5.9.a; gaps above).
  No commits.
