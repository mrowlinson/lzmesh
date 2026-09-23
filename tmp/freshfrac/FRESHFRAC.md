# FRESHFRAC — fresh-min + short-match encoder decisions (black-box)

Style: terse fragments. Numbers first. All artifacts local tmp/freshfrac/.

## Setup
- TARGET_DYLIB: `libcompression.dylib` (dyld cache, dlopen by name). Host macOS 27.0 26A428.
- Harness: `ffenc.c` → `ffenc` (dlopen + compression_encode/decode_buffer only). No static.
- Scratch: E05 enc 1388428 dec 65536; E09 enc 8728460 dec 65536; E00 323468; E01 1372044.
- Cell input: `A`*400 + 00 + head(d distinct 0x80..) + match(L periodic) + 01 + `B`*10.
  Control B: match region → distinct 0xC0... Differential delta = enca − encb.
- Parse: container walk + footer + RAW/REPEAT tokens/lens/dists; replay exact per token.
- Coverage: grid L3..8 × d1..64 × {E05,E09} = 768 encodes + 768 controls. Replay ok 768/768.
  Tokens all RAW (tok mode 0, 768/768). Dist mode REPEAT (756) or RAW-empty (12, rep d1).
  Single compressed block + FF every cell. Roundtrip 1536/1536.

## (a) fresh-min = 3 (fresh), 2 (rep only)
- Fresh-2 NEVER: L2 d2/8/9/32/64 × E05+E09 = 10/10 LITERALS. Tok c7 covers test_p.
  e.g. L2d32 E05: toks `07 c7`, lit_run 37, delta +0, enca 67. Same E09.
- Fresh-3 ALWAYS: L3 d1..64 × 2 levels = 128/128 MATCH.
  d1 rep: tok1 `81` (new0 rep0 lr2 ml3), delta −3, enca 34.
  d2..64 fresh: tok1 `e1` (new1 lr1+d ml3). d2..8 delta −1; d9..64 delta +4.
- Rep-2 emitted: L2d1 E05+E09 MATCH tok1 `80` (new0 rep0 lr2 ml2), delta −2, enca 34.
- Verdict: shortest fresh emitted 3. Shortest overall 2 (rep d1 only).

## (b) profitability grid L3..8 × d1..64 — ALL MATCH, zero literals
- Verdicts: 384/384 MATCH per level. No cell LITERALS/RAW.
- Token bytes: d1 → rep `80+(L−2)` (81..86), lr2. d≥2 → fresh `e0+(L−2)` (e1..e6), lr1+d.
- Delta (A−B) exact, both levels identical:
  - d1 (rep): −L (L3 −3 … L8 −8).
  - d2..8 (fresh sb0, bs0): −(L−2) (L3 −1 … L8 −6). All profitable.
  - d9..64 (fresh sb≥1, bs5): 7−L (L3 +4, L4 +3, L5 +2, L6 +1, L7 0, L8 −1).
- Step at d8/9: dist sym 07 (sb0) → 08 (sb1); bitstream 0 → 5B. Delta jumps 5B.
  e.g. L3d8 enca43/bs0 vs L3d9 enca49/bs5.
- Dist syms (L3 E05): d2 `01`, d8 `07`, d9 `08`, d25 `10`, d32 `17`, d57 `18`, d64 `1f`. S3.11 exact.
- Full per-cell: matrix_L5.tsv, matrix_L9.tsv (M+delta), tokens_L5.tsv, tokens_L9.tsv, grid_raw.log.

## (c) fresh-3 byte-negative CONFIRMED
- L3 d9..64: MATCH tok `e1` fresh, delta +4 (enca = encb+4). 56 d's × 2 levels.
  e.g. d32: enca72 encb68, toks `07 e1 8f`, lens `ff 86 01 00 00 1e 00`, dist `17`, bs5.
- Negative also emitted: L4 +3, L5 +2, L6 +1 (all d9..64 MATCH). L7 break-even 0 MATCH.
- L8 profitable −1 MATCH. Profitability does NOT gate emission in 3..8.

## (d) L5 vs L9 contrast — 0/384 differ
- contrast_L5_L9.txt: 0 diffs. Same verdict, same enca, same delta, same token bytes every cell.
- Lazy cells also identical L5/L9 (8/8 configs).

## (e) lazy: fresh-short DEFERRED, rep-short TAKEN
- Valid configs (best_p/best_q brute-forced, disjoint sources unless noted):
  - (Ls3,Ll10,d20,50): DEFERRED both. tok1 `e8` fresh lr57 ml10 @p+1. E05+E09.
  - (Ls3,Ll25,d50,30): DEFERRED both. tok1 `f7` fresh lr57 ml25 @p+1.
  - (Ls3,Ll19eff,d40,60): DEFERRED both. tok1 `f1` fresh lr67 ml19 @p+1. (Ll20→19: 1B src overlap.)
  - (Ls4,Ll19eff,d40,60): DEFERRED both (tok2 `f1`). Accidental tok1 `e1` len3 @427 (Ls−1 artifact).
  - (Ls5,Ll19eff,d40,60): DEFERRED both (tok2 `f1`). Same artifact class.
  - (Ls6,Ll19eff,d40,60): DEFERRED both (tok2 `f1`). Same.
  - R1 (Ls5,Ll12,d20,50): DEFERRED both. tok2 `ea` fresh lr16 ml12 @p+1. tok1 `e2` len4 @437 artifact.
  - R2 rep2 vs fresh12 (d1,50): TAKEN-rep2 both. tok1 `c0` rep0 lr56 ml2 @p. Remnant tok2 `29` fresh ml11 @p+2. (lazy2_raw.log)
- Rule: fresh short defers to longer at p+1 (7 fresh configs × 2 = 14/14 DEFERRED).
  Rep short takes immediately, kills long (1/1 × 2 TAKEN). Matches S5.8 step1 shape.
- Invalid (discarded, documented): (5,12,30,35) src overlap → best_q 4 (not 12); (4,20,1,60) d1<Ls periodic → planted short absent.
- Log: lazy_raw.log (+ R1/R2 in fflazy2 output; rerun logged below).

## Files
- ffenc.c, ffenc (harness). ffparse.py (walk/footer/replay). ffcell.py (cell A/B + verdict).
- ffgrid.py → grid_raw.log, matrix_L5/L9.tsv, tokens_L5/L9.tsv, contrast_L5_L9.txt.
- fflazy.py → lazy_raw.log. fflazy2.py → lazy2_raw.log (R1/R2). minmatch_raw.log (L2 sweep + L9/10 spot).
- This file FRESHFRAC.md.

## Evidence lines (sample, E05; E09 identical)
- L3d1: MATCH t1=81R lr2 ml3 delta−3 enca34 toks 07 81 87
- L3d2: MATCH t1=e1N lr3 ml3 delta−1 enca37 dist 01 bs0
- L3d8: MATCH t1=e1N lr9 ml3 delta−1 enca43 dist 07 bs0
- L3d9: MATCH t1=e1N lr10 ml3 delta+4 enca49 dist 08 bs5
- L3d32: MATCH t1=e1N lr33 ml3 delta+4 enca72 dist 17 bs5
- L3d64: MATCH t1=e1N lr65 ml3 delta+4 enca104 dist 1f bs5
- L2d1: MATCH t1=80R lr2 ml2 delta−2 (rep-min)
- L2d32: LITERALS t1=c7 lit_run37 delta+0 (fresh-2 absent)
- Lazy R2: TAKEN-rep2 c0 vs DEFERRED e8/ea/f1/f7 fresh (above)

## Unresolved
- U1: d>64 fresh-3..8: grid stops 64. Expect same emit-all (sb grows, bs fixed 5B?) — untested.
- U2: L>10 short boundary: L9/L10 spot MATCH (e7/e8). Full L sweep to lazy-take threshold (>39 per S5.8?) open.
- U3: rep1/2/3 short minima: only rep0 probed. rep1-as-rep min unknown here.
- U4: suffix-bit lane decode: dist values d>8 inferred via construction+roundtrip, suffix bits not lane-decoded.
- U5: lazy gap2 (p+2) + cost constants (+5/4×/+4/+8): not probed.
- U6: E00/E01 grid: E05/E09 only. Prior heads suggest E01 differs (hash min6) — not re-tested here.
- U7: block-split interaction: all single-block (n<500). Multi-block short-match behavior open.
