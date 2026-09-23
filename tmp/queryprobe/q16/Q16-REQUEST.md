# Q16-REQUEST — AFTERGREEN remainder half: gap-i + 1B-WATCH + skew (F3/F4/tc14 gaps recorded)

Owner: queryprobe-runner Q16. Rig: oq.py (dlopen Apple libcompression),
alg 0xE01 all, rt = roundtrip decode check. No commits.
Wall: sibling ONLY. Reads: Q15-REQUEST + Q15-ANSWERS + run_q15.py
(Q15 basis) + VERDICT-R31-SUPPLEMENT (GREEN context) + MAILBOX tail
(#97: Q16 remainder named as gap-i + F4 + F3 + Q13-1B-WATCH + tc14 +
skew; Q14 consumed). FORBIDDEN: LZMESH/, evidence, all other lanes
(Q7/Q9/Q10/Q13/pack2/pack6f/pack8/pack9 pins not consulted).
Goal: probe the AFTERGREEN-satisfiable remainder of the Q15 round
with in-wall-derivable vectors only; record the non-probeable
remainder as gaps with reasons. Budget: 22 encodes / cap 30.
Headroom 8.

## Shared specs (self-contained, ex Q15 basis)

- C (canonical 510B, = Q15 e5 input): `bytes(list(range(1,8))*10
  + list(range(1,0x2D))*10)`. n=510, u=44.
- E5 golden cross-check (ex Q15-ANSWERS L24, in-wall):
  sha256=7294a0f509c2156d098ecd33cc0ac1017eb7b687a0e3709f5831f3e165db7c4d.

## Remainder mapping (in-wall hypotheses, labeled)

- gap-i: no in-wall definition (GAPLOG-pack7 walled). HYPOTHESIS =
  the one open Q15 caveat (ANSWERS leg-r note): pack2 43B-body
  source parent-owed; e5 body=59B ruled out; defined 43B-input
  golden filed. Leg (u) sweeps C-prefixes n=40..46 hunting any
  43B outlen/body linkage in-wall.
- Q13-1B-WATCH: Q13 walled. ANALOG = 1-byte input-sensitivity watch:
  leg (w) encodes C vs C-with-1B-flip, measures output delta.
- skew-candidate (u18-skew analog): no in-wall skew vector. Leg (v)
  files two skewed alphabet-44 vectors (extreme + moderate,
  n=510 like C/h1) to observe the lit/HUF path under skew.
- F4/F3: the ONLY in-wall F3/F4 are R60-F3 (#93-body-scope) +
  R60-F4 (T5/XWALL-scope) audit INFO items (mailbox #97 audit
  rows; supplement §5: DISPOSED, checks ride A61/next-verdict).
  They are file-read scope items, NOT oracle-probeable: no
  oracle vector can satisfy them. 0 encodes. Recorded as gaps.
- tc14: no in-wall definition (no SPECFINAL/Q13/pack read
  allowed; no tc=14 in any Q15 parse). 0 encodes. Parent-owed
  definition. Recorded as gap.

## Legs (11 vectors, x2 encodes each = determinism + rerun-hash)

| leg | vec | construction | n | prediction |
|-----|-----|--------------|---|------------|
| (u) | g40..g46 | C[:n] for n=40..46 ([01..07] reps + partial) | 40..46 | COMP small; hunt 43B outlen/body linkage |
| (v) | sk1 | [01]x467 ++ [02..2C]x1 (extreme skew) | 510 | COMP or RAW per oracle; lit-path watch vs h1/e5 |
| (v) | sk2 | [01]x200 ++ [02..0A]x8 ++ [0B..2C]x7 (moderate skew) | 510 | COMP or RAW per oracle; skew-shape golden |
| (w) | w0 | C exactly (== e5 input; cross-check vs e5 golden sha) | 510 | COMP 80B, e5-ident (reproduces Q15 leg-p) |
| (w) | w1 | C with byte[0] 01->02 (1B flip, u still 44) | 510 | COMP; output delta vs w0 = 1B-sensitivity watch |

Notes:
- (u): u=7 for all (first-block region). If any g-vector yields
  outlen or body 43B, the 43B-body linkage is recorded; else the
  parent-owed cite stands and the sweep bounds the in-wall search.
- (v): u=44 both, n=510 both — same scale as e5/h1, only the
  distribution changes (uniform-block / shuffled-uniform / skewed).
- (w): w0 doubles as rig-stability proof (Q15 golden reproduce).

## Returns (per vector)

n, u, tag, outlen, FULL input hex + FULL output hex TOGETHER,
modes/m1m2m3m4, tc/lc/litc/dc, bo/fo, ib, rt-ok, rerun sha256
(2nd encode ident), plus leg verdict. w0 adds e5_golden_match.

## Budget

11 vecs x2 = 22 encodes / 30. Headroom 8 (alt probes spare).
Determinism: every vector encoded twice; mismatch = STOP + report.
