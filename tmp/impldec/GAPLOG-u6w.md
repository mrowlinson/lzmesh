# GAPLOG-u6w — B1-gate narrow off later-block shapes (M31 rework)

Owner: cleanroom-re u6w. Wall: STAGE-6 BUILD, SPEC-v2 + lane + AUDIT +
merge-refutation (M31) + P1-ANSWERS only. No port-source, no evidence,
no oracle. WRITE-ALLOW: B1-gate region of impldec/lzmesh_dec.c + this file.
NO commits. C11 -Wall -Wextra clean.

## FLUSH1 — intake (M31 T5 + u6v hunks + P1-ANSWERS)

- M31 T5 READ (DECISIONS.md): u6v merged -> unit REGRESSION (L0cap n=62880
  decode=0) -> REVERTED. Refutation: zeros-62880 e00 port-enc 79B (o79);
  port-dec-port79 rc=10 REFUSED, oracle-dec-79 rc=0 62880B EXACT. Defect
  dec-side. Controls pass (single-L0 zeros-1000 27B, run22 e05) -> misfire
  is multi-block-L0 later-block shape. B1 arm (bo==fo+noHuf+dc0+tok-pattern)
  matches u17 later-block layouts whose L/range model B1 doesn't cover.
  Q1 skips (no-Huffman).
- u6v hunks READ (lane dec.c): lz_u6v_q1_gate @490-641 + call @1123 (fetch
  post-parse); lz_u6v_b1_gate @651-702 + call @1536-1539 (comp_block
  pre-fetch); B2 pin @1102, B3 pin @477. B1 arm: fo==bo, bo>=9, no mode-2,
  cnt[3]==0, br>=3, ds>=4, tok=blk[10] (C0-set, low3!=7); L=blk[11] or
  (FF-marker) LE-u16 blk[12..13]; FAIL iff L outside [ds-4,ALIGN32(ds)-4].
- P1-ANSWERS READ (full, 223 lines): Q1 A1-A6 (e00-8, Huffman-family,
  shape-gated); Q2 B1 UNIFIED LENGTH ds-4<=L<=ALIGN32(ds)-4, evidence
  single-block (R8R2 n=33 L=30; ds-sweep 6/6 + 8/8 extended closers);
  B2 ranges (bulk, accept-leg GAP); B3 validated (bulk-skip FALSIFIED).
- Lane mechanism for misfire: comp_block already takes is_first_block
  (pos==0, @1616-1645); replay uses it for D-B5 first-byte pre-emit
  (@1367-1371: first block pre-emits literals[0] pre-token, later blocks
  do NOT) -> later blocks have a DIFFERENT [9,bo)/literal layout model,
  so B1's fixed-offset L read (tok@10, L@11) parses wrong fields there.
  P1 validated B1's L/range model ONLY on single-block (=first-block)
  shapes; later-block family (u17 i>0 branch) is outside P1 evidence.
- NARROW (design, not yet applied): B1 arms on FIRST block only.
  Add `int is_first_block` param to lz_u6v_b1_gate, SKIP (return OK) when
  0; thread through at @1537 call site. Keeps: e00-8 (Q1 untouched) +
  ZA reject-leg intent (all P1 B1 evidence single-block -> pos==0 fires).
  Later blocks fail-open = pre-u6v port behavior (M30-green). No other
  B1 semantics touched. Single-block L0 (27B, L=ds-4=lo) still passes.
- Next: (2) apply narrow; (3) real lane-decoder verify; (4) no-regress;
  (5) compile.

## FLUSH2 — narrow applied (Task 2) + syntax green

- Edit 1 (gate @643-670): lz_u6v_b1_gate gains `int is_first_block` param;
  SKIP (return LZ_U3_OK) when 0; header comment re-pinned (u6w M31 note:
  later blocks = no-pre-emit D-B5 layout, outside P1 B1 evidence).
- Edit 2 (call @1544-1549): comp_block passes its existing is_first_block
  (pos==0) through. No other B1/Q1/fetch/replay bytes touched.
- Syntax: `cc -std=c11 -Wall -Wextra -fsyntax-only
  -I../portrepo/include lzmesh_dec.c` -> EXIT 0, zero warnings.
- NOTE (lane convention found while reading): LZ_U3_OK=1, LZ_U3_FAIL=0
  (@319-320, inverted vs u2); end_checks exact-equality C17..C21.
- Next: Task 3 real-decoder verify (scratch harness, transient, rm after).

## FLUSH3 — real lane-decoder verify (Task 3) ALL-OK

- Harness: tmp/u6w-verify/u6w_t.c (black-box lzmesh_decode) + u6w_g.c
  (white-box real lanes_parse/Q1/B1). Vectors hand-forged from SPEC-v2
  (S2.3/S2.5/S3.1/S3.3/Q3/Q18/D-B5) + in-lane fetch/replay semantics.
  Zero evidence bytes, zero oracle contact. PRE binary = exact reverse
  of the 2 u6w edits (scripted, assert-counted).
- Black-box POST (./u6w_t_post): 8/8 ALL-OK:
  V1 o79-shape 2-block (B1 ds100 extra96 + B2 ds100 extra95/litc98)
    -> rc=200, 200 zeros byte-exact (M31 regression FIXED);
  V8 later-in-range control -> 200 exact; V2 single-L0 ds100 -> 100
    exact; V7 single-L0 ds13 (C6-min) -> 13 exact; V3 ZA-out (ds33
    L=61) -> refuse 0 (reject leg FIRES); V4 ZA-in (L=30) -> refuse 0
    (replay C18, B1 passes); V5 e51-valid -> 0 (Huffman stage);
    V6 e51-mutant (0 actives) -> 0 (Q1).
- Black-box PRE (./u6w_t_pre pre): V1 rc=0 (MISFIRE REPRODUCED: B1
  reads later-block L=95 < ds-4=96, refuses); V2-V8 identical to POST.
- Gate-level (./u6w_g): 12/12 ALL-OK (OK=1/FAIL=0): Q1 valid->1,
  R8R1-analog (0 actives)->0, s02-analog (L0[8]=00)->0; B1 za-out
  first->0 + later->1, za-in first->1, later95 as-first->0 (misfire
  class) + as-later->1, first96->1.

## FLUSH4 — no-regress (Task 4) + compile (Task 5) FINAL

- No-regress: pre/post delta over 8 decoder vectors = ONLY V1 (0->200
  exact). V2-V8 byte-identical verdicts. By construction: B1 change is
  SKIP-widening on later blocks only (fail-open = M30-green behavior);
  first-block path executes identical logic (extra param inert when 1);
  Q1/fetch/replay/blocks bytes untouched (2-hunk diff, B1 region only).
  e00-8 intent kept (Q1 closes proven gate-level, decoder agrees);
  ZA reject-leg intent kept (V3 refuses, gate FAIL, first-block only).
- Compile: `cc -std=c11 -Wall -Wextra` full builds (u6w_t_post,
  u6w_t_pre, u6w_g incl. dec.c TU) -> zero warnings; fsyntax-only (FLUSH2)
  EXIT 0. COMPILE-OK this session.
- Gaps (lane-owned, unchanged): B1 accept leg (replay widen/clamp for
  in-range overshoot, e.g. V4/R8R2) still oracle-GAP per u6v FLUSH4;
  multi-block-first-block B1 coverage unprobed (fires, no evidence either
  way); true o79 bytes (79B/62880B) never run (no evidence contact —
  small-analog mechanism proof only: no-pre-emit later L=ds-5 < ds-4).
- Scratch tmp/u6w-verify/ removed after proofs (transient, merge precedent).
  Files: lzmesh_dec.c (2 B1 hunks) + this GAPLOG. NO commits. Wall kept.
