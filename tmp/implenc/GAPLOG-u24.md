# GAPLOG-u24 — encoder U21-TOKREPEAT style close (COMP-R9 12 cells)

Owner: enc-u24. Scope: `lzmesh_enc.c` u21 token-encode region ONLY
(u21_layout tok-mode + u21_emit TOK section) + this log. No commits.
Sources allowed: SPECFINAL-v2.md + AMENDLOG + appendices (token
sections), portrepo/include/lzmesh.h + DECISIONS.md (M25),
implenc/lzmesh_enc.c + GAPLOG-*.md, COMP-VERIFY-R9.md (12 delta
cells). No port src. No evidence. No oracle. No SHAPER12 hex.
u9-u23 landed work kept byte-frozen except the 12 target cells.

## Task 1 — reads (FLUSHED)

- R9 read: merge-7 x e01/e05/e09 = 21/21 COMP flips, SELF 21/21,
  ORACLE-ACCEPTS 21/21, p_dec_o 21/21, ident 9/21. LEAD2 3/3
  ident. LEAD1-family 12/12 style deltas, legs exact both dirs:
  lead1/lead1len/lead1esc oracle 1B shorter (tok-REPEAT 1B vs
  port tok-RAW 2B, fdiff=5 bo/fo differ by 1); lead1solo same
  size 24=24, modes 0x40 vs 0x48 (tokc=1: port tok-RAW, oracle
  tok-REPEAT). U21-LIT2 6/6 accepts + ident CONFIRMED (untouch).
- v2 read: S5.5 mode order exact (0->RAW; all-equal->REPEAT;
  n<=10->RAW; else HUF+rollback); S3.2 REPEAT = 1B x count
  const fill (decoder memset); S2.5 modes m1|m2<<3|m3<<6|m4<<9
  (lit/tok/len/dist); S3.9 rep token (lit<<6)|(rep<<3)|short;
  S2.6 count0-RAW (tc>=1 here, n/a). Single token is
  trivially all-equal -> REPEAT (lead1solo 0x48 pinned).
- enc.c read: u21_layout hardcodes tok all_eq=0 (line ~2832:
  mode_trivial(tc,0)) + modes_pack(RAW,mlen,RAW,RAW) (pack
  order = tok,len,lit,dist); u21_emit TOK loop writes tc raw
  bytes; invariant 9+litc+tokc+lenB==bo. u9 run precedent
  already packs tok=REPEAT (modes 0x49, S3.13 pin) — fix
  mirrors u9. u19/u23 own regions frozen (u23 same pattern =
  U23-TOKREPEAT follow-up, NOT this task; u23 sibling live).
- Merge-7 = u21 Task-4 flips (X=0x58/Y=0x59/Z=0x5A): lead1
  [X1,A12,B12] n25 26B; lead2 [X2,A12,B12] n26 27B (ident,
  freeze); litsingle [A12,X1,B12] n25 26B (ident, freeze);
  lead1solo [X1,A24] n25 24B; lead1len [X1,A20,B12] n33 27B;
  lead1esc [X1,A300,B12] n313 31B; singleton3 n51 32B (ident,
  freeze). Differ-tok cells (87/47, 07/87) stay RAW by
  construction; tc=1 TIER-1 n13 veto size-frozen (tokb=1=tc).
- Next: Task 2 implement (layout tok all-eq + mtok/tokb/bo;
  emit REPEAT-once + invariant tokb).

## Task 2 — implement (FLUSHED)

- 6 edits, u21 region only (lines ~2756-2968): L1 locals
  (mtok/tokb/first_tb/have_tb/tok_eq); L2 init; L3 tok-byte
  all-eq fold in layout long-run branch (same formula as
  emit: token_rep(litf,0,mc>6?7:mc)); L4 mtok via
  mode_trivial(tc,tok_eq) + HUF veto kept + tokb + pack
  (mtok,mlen,RAW,RAW) + bo=9+litc+tokb+lenb; E1 emit
  mtok/tokB from modes bits + invariant tokB; E2 TOK loop
  writes first byte only under REPEAT (ti==0 guard).
- u23 disambiguation: shared mode-block text matched 2x —
  widened with u21-only `nshort` guard line. u23 bytes
  untouched. No other function touched.
- Next: Task 5 compile-check, Task 3/4 probes.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include -fsyntax-only`
  PASS + `-c -o` PASS, zero warnings. Probe build zero warnings.

## Task 3 — target-21 verification (FLUSHED)

- Throwaway probe (u24probe.c + enc.o in tmp/u24probe/, deleted
  after). Full-golden memcmp on all 7 merge-7 layouts x e01/e05/
  e09 (direct u21_emit + level-identical + L0 veto): lead1 n25
  25B modes 0x48 (bo/fo 14, tok [47] once, len [02], counts
  2/2/3/0 — counts UNCHANGED vs pre-fix, tok stream identical
  via REPEAT fill); lead1len n33 26B modes 0x08 (len-RAW
  [0a 02]); lead1esc n313 30B modes 0x08 (5B len esc);
  lead1solo n25 24B modes 0x48 (same size, modes-only delta
  vs pre-fix 0x40 — R9 pin EXACT); lead2 27B / litsingle 26B /
  singleton3 32B byte-FROZEN (differ-tok -> RAW kept).
- 9 flip cells = R9 "oracle 1B shorter" closed (2B tok-RAW ->
  1B tok-REPEAT); 3 solo cells = modes-byte-only closed.
  Decode-equivalence static-proven (same counts + REPEAT byte
  == every recomputed token -> decoder memset == old RAW
  stream, S3.2). Oracle-accepts DERIVED (not probed — no
  oracle contact): R9 proved oracle accepts the decode-
  equivalent old bytes both directions; new bytes are the
  R9-pinned oracle recoding of the same stream.
- Key closure argument: every currently-ident cell has oracle
  RAW -> tokens differ (S5.5 exact) -> fix keeps RAW; every
  delta cell has oracle REPEAT -> all-equal -> fix emits
  REPEAT. Holds for unknown layouts (singleton3/E-long) too.
- Determinism + cap(need-1)->0 + cap(need)->need + seam
  end-to-end (e05 bytes == u21 bytes; e00 RAW n+6) PASS.

## Task 4 — byte-freeze check (FLUSHED)

- Vetoes hold (u21_want==0): trailing short, interior r2,
  adjacent shorts, n13 TIER-1 (+ seam RAW n+6), n24 TIER-2
  family [X1,Aa,Bb] a+b=23 ALL 18 veto (fo shrinks but
  outpos still > 24), lit-HUF tc10/litc21 (mtok flips but
  lit-veto still bites).
- Prior cells u21==0: run22, altAB23, AABA100, u19n24,
  p9n100. Sibling spots: u9 run22 23B, u12 altAB23 24B, u15
  AABA100 28B, u19 [A12,B12] 25B (want==1), boundary
  enc0/enc1/bare-reject. Code: only u21_layout/u21_emit
  bodies touched (6 hunks); u23 region untouched (2x-match
  disambiguated, verified intact).
- Sweep coherence 693 COMP / 1134 total ([X1,Aa,Bb]
  3..24 full matrix + solo 3..64 + doubleton): every COMP
  passes C-gates + TIER-1/2 + frame + modes/counts footer
  pins + bo identity + REPEAT-fill (all recomputed toks ==
  REPEAT byte). Total probe: 3287 checks, 0 fails.
- KNOWN STALENESS: u23 Task-3 golden "u21 n25 26B EXACT" is
  now 25B by design (this fix); merge compverify re-pins.

## VERDICT

- U21-TOKREPEAT CLOSED lane-side: u21 tok lane follows S5.5
  (all-equal->REPEAT incl tc==1) with bo/tokb/modes/emit
  consistent. 12/12 R9 delta cells match the pinned oracle
  encoding; 9/9 ident cells frozen; vetoes + siblings frozen.
- Gaps: U23-TOKREPEAT (u23 same tok-RAW-always pattern,
  sibling-owned — expect G8-class style deltas at its merge
  compverify); U21-R12B/U23-R12C/D (short gaps); k>10/lit-
  HUF + e00-E1 (Huffman lane); seq/text general; U19/U12/
  R-002 inherits. Oracle-accepts leg needs merge compverify
  (no oracle contact from this lane).
- C11 -Wall -Wextra clean; no commits; scratch deleted.
