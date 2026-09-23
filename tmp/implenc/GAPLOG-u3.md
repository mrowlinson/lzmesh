# GAPLOG-u3 — lazy + budgets/splits + gates + level rows (S5.3/S5.4/S5.7c/S5.8)

Owner: u3. Scope: TODO-u3 section of `lzmesh_enc.c` only. u1/u2 untouched.
Sources read: SPECFINAL.md (S5.3/S5.4/S5.7/S5.8/S3.11/S7.3/CONST-TABLE/PERF),
`lzmesh.h`, DECISIONS.md, skeleton, GAPLOG-u1/u2.

## Implemented (spec-pinned)
- Budgets S5.4/CONST#19: `budget_for` (B0 0x4000, B1 by doubling, B2+ 0xF3F0
  sticky); `stop_after` lit+rem; `loop_live` pos<stop AND pos+9<=size;
  `lenbytes` 1 / 1+4 iff extra>=255; `spend` run+lenbytes+1+(5 iff new),
  first-byte-FREE caller-side; overshoot +0..+6 documented, not enforced.
- Splits S5.4/TEST2: `test2_absorb` (pos_or_stop)+9>E; `test2_x1`
  (E absorb else lpos+rem iff rem<=39||max(tc,lc)<0x4000 else +0);
  `tail_absorb` tail<=8 / >=9 splits.
- Caps S5.4c: `tok_interior_ok` tok<=16384; `len_end` len>=16384 post-account;
  `precheck_fail` (len+lit+tok+5*dist)/16>0xF40 -> fail -1 (u64 sum).
- Gates S5.3: `tier1_comp` D>fo (D==fo->RAW); `tier2_keep` outpos<=n;
  terminator `term_token` min(run,3)<<6|0x00, `term_class` R-map,
  `term_lc` R-3>=255?5:1 +1-first-block. No size-compare anywhere.
- Level rows S5.7c: `level_parse_ok` 0/1/5/9; `lazy_on` L5/L9 only;
  `nrep`/`nhash` (L1 1/1, L5/L9 3/3, L0 0/0); floors fresh 3/6, rep 2,
  L0-never via `take_floor_ok`; L1 `l1_vis_take` P&&S + `l1_anchor_init`.
- Lazy S5.8: `bitlen`, `sb_of` (S3.11 inverse), `score`
  4*len-(bitlen+5)-4*extralits, `long_take` len>38 (R-026 observed),
  `l5_skip` 4*Dlen>Dsb+4+P, `l9_skip` L<=4-TAKE else 4*(L-7)>diff+4,
  `backext` extend-to-mismatch, `p1_hash_wins` strict >, `rep_tie_pick`
  lowest-slot, `lazy_decide` 0/1/2 precedence chain.

## Gaps
- G-F5 (R-002 MAJOR): F5 trigger unknown. `f5_delay` forwards u2 stub (0).
  NO byte-identity claim on skip-affected cells. No trigger invented.
- G-SB: sb(dist) derived from S3.11 assuming suffix width = sb bits
  (max=2^(sb+4)-8). Spec gives forward codec, not inverse. One-fn change
  if width model differs.
- G-SHORTDIR: L5 Dlen/Dsb direction unstated; implemented next-minus-cur,
  signed, skip needs dl>0. `l5_skip` takes raw diffs so caller can flip.
- G-E01FLOOR: S5.7c fresh>=6 vs S7.3 takes-fresh-(3,7]. SPEC-ROW WINS:
  implemented 6. If (3,7] means floor 4, one-line change in `fresh_floor`.
- G-LONG38 (R-026): implemented observed len>38; spec text says >39.
  Recorded, not "fixed" toward text, per OPEN instruction.
- G-TERM: S5.3.a escape payload past C0 + non-final overhang-2 emission
  site are u4-owned. `term_class` returns C0 base for R>=3.
- G-VIS: P-VIS/S-VIS predicates open (u2 G-VIS). u3 ships AND-gate only;
  predicates + anchor update stay caller-owned.
- G-P: L5 P>=10 nominal 12. `lazy_decide` clamps P<10 to 10, else honors
  caller; nominal-12 choice is caller/scheduler config.
- G-EXTLIT: +1 rival scored at extralits+1 (skipped literal). Spec gives
  formula, not rival accounting. One-arg change if rival uses same count.
- G-ORDER: short-block checked before +1 rep0/cost (short-blocked TAKE
  wins); +2 checked after +1 loses. Precedence order unstated; recorded.
- G-BACKEXT: `backext` returns backward length incl full run (cap-7 DEAD,
  EXT-24 noted, no cap). `lazy_decide` takes `backext_applies` bool;
  threshold (>0 vs >=1) is caller policy.
- G-L9SCOPE: L5 single-probe vs L9 full-search+backfill is finder-call
  scope, not cost-model fork. `lazy_decide` is scope-blind per S5.9.
- G-SPLIT (R-057/CAPS): x1 +0 branch implemented static-blind; len>=16386
  unobserved. Gate on observed caps only.
- G-TOK16385: tail-race 16385 emission noted; `tok_interior_ok` still
  rejects >16384 (Apple decoders reject). Scheduler owns race policy.
- G-FO (R-100): fo model open. Gates take (D,fo)/(outpos,n) as inputs;
  no fo estimator invented. Gate on boundary pairs per S5.3 OPEN.

## Compile
- `cc -std=c11 -Wall -Wextra -fsyntax-only lzmesh_enc.c`: clean, 0 warnings.

## PERF notes (App. B)
- All helpers O(1) except `backext` (bounded by match run) and `sb_of`
  (<=28-iter loop,AVG ~3); no alloc, no per-symbol refill; score/sb math
  is integer-only. L9 search cost stays in finder call scope (u2 query).
