# DROP-r27-mL9-e1sites1 (E1 site census: 12 mf_masks consumers, constness per site)

lane: r27-mL9 | base 2b7238fd4 == R26 tip at E1/E2 region (V0 lines IDENT).
ZERO Air bytes. source-only (wall: own-code read).

## census (lzmesh_enc.c L11662-12324; V0 line numbers IDENTICAL)

- tables x2: mf_head_eq L11670 + mf_head_eq_r0 L11684 (static const u64[9]).
- stock-fn sites (5): L11727 rep_best need=RUNTIME {2,4} (j-loop) /
  L12033 h1only 7u / L12076 r0h1 7u / L12096 r0h2 5u / L12117 r0h3 3u CONST.
- r0-fn sites (7): L11751 r8_rep_probe need=CONST-PER-CALLER {2u,4u,4u,4u}
  (unrolled + residual loop, always_inline) / r0-cascade L12177 7u, L12189
  5u, L12203 3u / r1-cascade L12277 7u, L12289 5u, L12303 3u CONST.
- garnish1 "x7 sites" = the 7 r0 sites. full consumer count = 12.

## E1-build consequences (for r27-flex2)

- 11/12 sites const-foldable in principle (logical-imm masks: n=2 0xFFFF,
  n=3 0xFFFFFF, n=4 0xFFFFFFFF, n=5 0xFFFFFFFFFF, n=7 0xFFFFFFFFFFFFFF:
  16/24/32/40/56 low-ones, ALL ARM64-logical-imm-encodable by inspection;
  flex2 proves in asm).
- 1/12 NOT const: L11727 rep_best (need 2/4 runtime). options: (a) leave
  stock (table survives for this path only); (b) unroll/specialize j-loop
  x2 (adds code, layout risk); (c) select-form mask (kills load, keeps
  runtime). RECOMMEND (a) first, price (c) iff table survives elsewhere.
- premise check OWED (my job1 -S census, slot-blocked): do const-site
  table loads actually survive -O2 (1.288M/train per garnish1), or is the
  mass all from L11727? if all-L11727, E1 = (c)-only economics.

## consumes

- DROP-r26-flex9-garnish1 (E1 spec) + ANSWER-r26-mL9-1-ADD1 (E1 FIRST).
