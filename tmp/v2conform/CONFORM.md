# CONFORM.md — v2conform lane (SPECFINAL-v2 patch record)

Source: SPECFINAL-v2.md + AMENDLOG.md only. Patched flip-affected regions
in the two lane .c files. No commits. C11 -Wall -Wextra clean (both TUs).

## Patches applied

### DEC `tmp/impldec/lzmesh_dec.c`
- Q2 (S2.5, PROVEN): `lz_u2_modes_ok` — mode lanes now lit,tok,len,dist
  (bits 2:0/5:3/8:6/11:9); count0-RAW pairs each lane with its substream
  count via lane->cnt map {2,0,1,3} (cnt arrives footer order
  tok,len,lit,dist). Was: lane i paired with cnt[i] (old A labels).
- Q2: REPEAT-lit ceiling in `lz_u3_comp_block` checks lane 0 (lit), was
  lane 2. Count index cnt[2]=lit unchanged (footer order).
- Q2: u3 header comment — m1..m4 map resolved (fetch wiring still GAP).
- Q17 (S3.9, PROVEN): `lz_u3_dist_resolve` — sel 4..7 are grammar-legal
  new-dist tokens (sel 5/6/7 = len_short 8..15/16..23/24..31); FAIL on
  that path is now fetch-GAP fail-closed, not grammar-reject (G-u3-4
  fail-closed flipped). rep3 accept path (sel<=3) unchanged, already OK.
- Q18 (S4.1, PROVEN): `lz_u2_first_lit_ok` flipped A->B — rejects iff
  literal_count==0, first token's lit field irrelevant. Signature
  (is_first_block, lit_count); replay call site passes ss[2].n.

### ENC `tmp/implenc/lzmesh_enc.c`
- Q2 (S2.5, PROVEN): `lzmesh_u4_modes_pack` body flipped to bits
  2:0=lit, 5:3=tok, 8:6=len, 11:9=dist (was tok,len,lit,dist).
  Signature unchanged (no in-TU callers yet).
- Q26 (S5.8, OPEN-guess INTERIM): `lzmesh_u2_insert` h1-last-write
  marked interim; flip to h2 on collision-cell mismatch; no
  conformance claim on winner until R-002 cell runs. Code already
  wrote h1 last — comment mark only, zero behavior change.

## Verified consistent, no patch (all 37 triaged)
- Q20 (S1.3): entry does exact full-integer match, no low-byte masking
  (`switch(level)` bare 0/1/5/9; wide/negative -> 0). Port API is bare
  per DECISIONS D5, so entry==interior here; full-vs-bare API shape is
  coordinator call O3/O4 (see Open). No code line contradicted.
- Q1/Q8/Q9/Q10: COMP header widths, sizer END-exact vs decoder
  ignore-trailing, framing-only sizer, sizer bit31 gate — all match.
- Q3/Q4/Q7/Q19: lane/Huffman/suffix fetch are GAP stubs failing closed;
  `lz_u3_dist` formula matches Q7. Nothing contradicts; fetch build is
  lane-owner work, not a flip.
- Q5/Q6/Q16: len codecs are GAP stubs failing closed (no len<2 reject
  coded, mc0-accept compatible); u4 `lit_run=lit-1`/5B-long consistent.
- Q12: C8..C12 count gates absent (see Open) — naming rule has no
  contradicting code; end codes 17..21 numeric order matches Q13 interim.
- Q13/Q15: numeric end-check order + C14-first match interim. Q14: C15
  unobservable (no predicate), C16-before-copy both paths, match-clamp
  via match_take — match; mid-loop lit pre-reject vs zero-fill-then-
  reject is ret0-dst-garbage-indistinguishable per App C (see Open).
- Q11/Q22/Q23: NULL fail-closed, encode gate src-only, >MAX->0, no
  split — match. Q21: dispatch pre-S0, n=0+valid->ff, invalid+n=0->0
  matches interim. Q24: no past-ret asserts in code.
- Q25/Q31: LE p[0]-low zero-extended loads — match. Q27: R==H REP-code
  + lowest-slot ties — match. Q28: step/anchor/VIS-take — match. Q29:
  F5 stub 0 + no-claim — match. Q30: loadable-heads-only, no overread,
  9B floor — match. Q32: `sb_of` equivalent to v=d+7 inverse (cap 28
  covers all d<=MAX). Q33: next-minus-cur dl>0 — match (Dsb<0 clamped
  to 0, see Open). Q34: L1 floor 6 nominal + envelope note — match, no
  flip per ruling. Q35: +1 extralits — match. Q36: precedence chain +
  short-block-first — match. Q37: TIER-1 D>fo / TIER-2 outpos<=n —
  match. Q17-enc: never-emit-sel3 (`rep_emittable` rep<=2) — match.

## Compile
- `cc -std=c11 -Wall -Wextra -c` both TUs, `-I tmp/portrepo/include`:
  DEC-OK, ENC-OK, zero warnings. Objects in this dir (scratch only).

## Open items
1. Q26 (only OPEN-guess): forge same-slot collision cell, byte-compare
   vs Apple; flip insert order to h2-first on mismatch (one-line).
2. Q20 API shape: S1.3 full-0xE00-form vs port bare-level API (D5/O3/O4)
   — coordinator decides; lane code needs no change either way until
   the API decision lands (entry stays exact-match).
3. C8..C12 count gates (Q12 naming applied, gates themselves absent in
   dec COMP path) — v1 gap, lane-owner work; replay currently rejects
   via codec stubs regardless.
4. Q14 zero-fill extent on lit-overhang reject (R-115/GAP06-U1): code
   pre-rejects without filling; observable only in ret0-dst garbage
   which App C declares unassertable. No patch.
5. Q33 `lazy_decide` clamps negative Dsb to 0 (spec formula raw Dsb);
   PROBABLE + caller-flippable — byte-identity on short-rule cells
   decides; left as-is.
6. First-byte pre-emit + C21 remain-after-fill + len/dist-used accounting
   in replay are pre-existing v1 gaps behind codec stubs — lane-owner
   work, unreachable until stubs land.
