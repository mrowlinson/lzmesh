# Q15-REQUEST — pack7's 5 legs: input bytes + coverage goldens

Owner: queryprobe-runner Q15. Rig: oq.py (dlopen Apple libcompression),
alg 0xE01 all, rt = roundtrip decode check. No commits.
Wall: sibling ONLY. Reads: GAPLOG-pack7 + Q11-ANSWERS + Q11-REQUEST +
run_q11.py (Q11 round filial: recipes/seed specs) + SPECFINAL-v2
§5.5/§5.6 + oq.py. FORBIDDEN: LZMESH/, evidence, all other lanes
(Q7/Q9/Q10/pack2/pack6f pins not consulted).
Goal: close pack7 gaps — every leg files INPUT bytes alongside
OUTPUT (pack7 NO-INPUT gap must not recur). Budget: 14 encodes /
cap 30. Headroom 16.

## Shared specs (self-contained, ex Q11-REQUEST + run_q11.py)

- C (canonical 510B, = Q10 e5 input layout per Q11-REQUEST L30-32
  restatement): bytes 01..07 as a block repeated x10, then bytes
  01..2C as a block repeated x10. Code: `bytes(list(range(1,8))*10
  + list(range(1,0x2D))*10)`. n=510, u=44 (01..07 x20, 08..2C x10).
- xorshift32/Fisher-Yates SHUF, STRIDE, DEAL10: exact copies of
  run_q11.py funcs (see run_q15.py). h1 = SHUF(C, seed=7).
- BLOCK51 (h6 input head, ex GAPLOG-pack7 FLUSH1 + DEAL10 P0):
  01 01 02 02 03 03 04 04 05 05 06 06 07 07 08..2C.
  n=51, u=44. Code: `bytes([b for s in range(1,8) for b in (s,s)]
  + list(range(8,0x2D)))`.
- Dist formula (ex pack7 battery): d=(8<<sb)+low+8*suf-7, sb=0:
  d=1+low+8*suf. d=8 -> sb0/suf0/low7 (unique max). d=9 ->
  sb0/suf1/low0 OR sb1/suf0/low0 (AMBIGUOUS: the sb boundary).

## Legs (7 vectors, x2 encodes each = determinism + rerun-hash)

| leg | vec | construction | n | prediction |
|-----|-----|--------------|---|------------|
| (p) | e5 | C exactly (byte order re-derived: [01..07]x10 ++ [01..2C]x10) | 510 | COMP 80B, 44 RAW lits + 2 matches (Q11-REQUEST L16) |
| (q) | h1 | SHUF(C,7) ex run_q11.py recipe | 510 | COMP 402B lit-HUF, ident to filed Q11 h1 FULL (L133) |
| (r) | r43 | 43-byte source = C[0:43] ([01..07]x6 ++ 01) | 43 | COMP or RAW per oracle; files 43B-input golden |
| (s) | d8 | bytes 01..08 x63 (all-distinct 8-block) | 504 | COMP via d=8 matches (sb0/suf0/low7) |
| (s) | d9 | bytes 01..09 x56 (all-distinct 9-block) | 504 | COMP via d=9 matches (sb-boundary golden) |
| (t) | t5a | BLOCK51 pure (S5.5 T5 n=51 u=44 case) | 51 | COMP or RAW per test4 path |
| (t) | t5b | bytes 01..33 x10 (51-distinct block x10, 2nd T5-shape) | 510 | COMP lit-RAW-51 + d51 matches (h6-shape check) |

Notes:
- (r): pack2 43B source out-of-wall (pack7 gap-4, parent cite still
  owed). This leg files a DEFINED 43-byte-input golden (C-prefix)
  so byte-compare is unblocked; if (p) e5 body == 43B the linkage
  is recorded in ANSWERS.
- (s): Q7 d8/d9 vectors walled; these are fresh analog goldens
  (minimal-distinct-block construction forces d=8 / d=9 as the
  minimum match distance). Symbolic (sb,suf,low) decode parent-side.
- (t): pack6f g5 walled; t5a = S5.5 test4 case, t5b = 2nd 510B
  T5-shape with distinct block (u=51 vs h6 u=44).

## Returns (per vector)

n, u, tag, outlen, FULL input hex + FULL output hex TOGETHER,
modes/m1m2m3m4, tc/lc/litc/dc, bo/fo, ib, rt-ok, rerun sha256
(2nd encode ident), plus leg verdict.

## Budget

7 vecs x2 = 14 encodes / 30. Headroom 16 (1-2 alt probes spare).
Determinism: every vector encoded twice; mismatch = STOP + report.
