# GAPLOG-u6j — dec D-B7 T-ceiling closer (R-D-B7 T-PIN, G15)

Owner: u6j. Sources: SPECFINAL-v2 + AMENDLOG + APPENDIX-E-AMEND2 +
APPENDIX-F-ADJUD, lzmesh.h, DECISIONS.md, lzmesh_dec.c,
GAPLOG-u6b/u6h/u6i, AUDIT.md. No other reads. No commits.
C11 -Wall -Wextra clean.

## Target (AUDIT D-B7 MINOR-OPEN + F-ADJUD R-D-B7 T-PIN, G15 gate)
- AUDIT §5 D-B7: S4.2 T62912/T62913 ceiling unimplemented; quantity
  ambiguous in v2 text. Declared G-u3-6. Fix held until vector pinned.
- F-ADJUD §3 R-D-B7 (PROVEN id+sum; PROBABLE template): T = tok_count.
  T-template: first-block COMP, litc>=1, lenc=0, dc=0, tokc=T.
  Binding sum: 2576 tables + 32 (lit ≥1B → round32, FORCED by
  S4.1.b/Q18 ACCEPT) + round32(tok bytes); len/dist/dsyms/u32dist 0B
  (0->0 CONFIRMED). T62912 → 65520 ACCEPT; T62913 → 62944+32+2576 =
  65552 REJECT (SIGNED b.gt). Base 2608 UNIQUE. Pal ceiling FORBIDDEN.
- Implementer guidance (F §3): general S-SC rule — Σ over substreams
  of (0 if count==0 else round32up(bytes)) + 2576 ≤ 65536, SIGNED
  compare, tables-LAST. Gate on T-pair (62912/62913) + R-pair
  (62880/62881, base 2640) + multiblock >64K ACCEPT (80004).
- v2 S4.2: buffers 32B-rounded + 2576 tables, order
  u32dist,dsyms,len,lit,tok, whole-stream lifetime; REPEAT-lit
  R≤62880 (round32(R)+64+2576); multiblock >64K allowed; T-pair.
- C-ADJ1: v2 "2576+32+32+round32up" string is R-template sum
  transplanted onto T-template; D2 draft corrects to general rule.
  0->0 rule CONFIRMED.

## Design (D-B7 region only; no fetch/Huffman/MTF/replay touch)
- Buffers (S4.2 order): tok = tokc*1, lit = litc*1, len = lenc*1,
  dsyms = distc*1, u32dist = distc*4. Each 0 if count==0 else
  round32up(bytes). Total + 2576 ≤ 65536, SIGNED (int32 b.gt).
- T-check: round32(62912)=62912 → 65520 A; round32(62913)=62944 →
  65552 R. R-check: round32(R)+32+32+2576 → 62880 A / 62881 R.
- Per-block header-pre-replay gate in lz_u3_comp_block (after
  counts_ok + REPEAT-lit, before fetch). Rejects leave dst untouched
  (App C). Multiblock total uncapped (each block checked alone).
- Keep REPEAT-lit 62880 check (MERGE-M12 L0-62881 oracle-confirmed;
  large-R forces len≥1 so base ≥2640; no over-reject in practice).
- New predicate lz_u2_scratch_ok(tok,len,lit,dist) + round32 helper.
  SIGNED via int32_t compare. u16 counts → no overflow (max
  dist*4 = 262140; total < 500K).

## Flush 1 (reads done)
- Read AUDIT D-B7 + F-ADJUD R-D-B7 + AMENDLOG ADJUDICATION +
  APPENDIX-E AM2-2 + v2 S4.2/S6.5/App C + dec.c full (u6b/u6h/u6i
  regions intact) + GAPLOG-u6b/u6h/u6i/u3b (G-u3-6) + lzmesh.h +
  DECISIONS.md (M12 L0-62881). No code edits yet.
- Next: implement scratch_ok + comp_block call.

## Flush 2 (fix LANDED)
- Added `lz_u2_round32` (static) + `lz_u2_scratch_ok(tok,len,lit,dist)`
  (non-static, u2 precedent) in check-chain section: 0-if-count0 else
  round32, +2576 tables, SIGNED int32 >65536 → REJECT. Dist adds both
  dsyms (dist*1) + u32dist (dist*4) buffers.
- Call in `lz_u3_comp_block` after counts_ok + REPEAT-lit, before
  fetch: header-pre-replay, dst untouched on reject (App C).
  REPEAT-lit kept (M12 oracle-confirmed; subsumed for R-template).
- 2 small unique-match edits, D-B7 region only. u6b/u6h/u6i
  fetch/Huffman/suffix/replay/MTF untouched.
- Next: verify T/R pairs + no-regress + compile.

## Flush 3 (verify + compile, FINAL u6j)
- Ceiling math (python3, no files): T62912 65520 ACCEPT / T62913
  65552 REJECT (base 2608); R62880 65520 ACCEPT / R62881 65552
  REJECT (base 2640). Matches F-ADJUD §3 + CR-169 totals exactly.
- No fetch/Huffman/MTF regression (header-pre-replay gate, small
  counts pass): u6i V1 (6,0,5,4) → 2704; u6h skew (850,50,100,788)
  → 7600; u6b rep13 (1,1,13,0) → 2672. All ≪65536. u6b/u6h/u6i
  code paths untouched (2 edits D-B7 region only). Multiblock
  >64K (80004) preserved: per-block check, total uncapped.
- Compile: `cc -std=c11 -Wall -Wextra -c -o /dev/null` OK zero
  warnings (SYNTAX-OK). No commits. Wall kept.
- G15 D-B7-IMPL CLOSED. Files: lzmesh_dec.c +34/-0 net (predicate
  + call); GAPLOG-u6j this file.
