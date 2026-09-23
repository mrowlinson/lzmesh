# FRESHFRAC3-A PREDICTIONS (committed BEFORE any encoder contact)

Timestamp: 2026-09-16T22:27:08Z. No ff3a encodes run yet.
Selector: E05. Fresh matches only. Layout: P(L distinct 0xA0+i) + CC*(d-L) + P + DD*200.
Control per cell: last byte(s) flipped to P bytes (no new symbols); prefix skips at d>16M.
Detector: planted-vs-control enc-size diff + planted size cliff across d.

## Derivation from FRESHFRAC2 (U1 filter edges, E05 fresh)
L3: take d<=4095, skip d>=4096. L4: 65535|65536. L5: 1048575|1048576.
max-d+1 = 4096/65536/1048576 = 2^12/2^16/2^20 = 2^(4L) for L=3/4/5.
So 4 bits of distance per length byte. Cost-model reading: take iff floor(log2(d)) < 4L.

## H1 — gain-rule extrapolation (max-d = 2^(4L)-1)
- L6: last-taking 16777215 (2^24-1), first-skipping 16777216 (2^24).
- L7: last-taking 268435455 (2^28-1), first-skipping 268435456 (2^28).
- L8: last-taking 4294967295 (2^32-1), first-skipping 4294967296 (2^32).
  Beyond MAX_SIZE (2147483647): H1 predicts L8 TAKES throughout testable range (no observable edge).
Inputs needed: L6 ~16MB, L7 ~268MB, L8 unbounded-testable.

## H2 — bit-width-rule (24-bit distance cap for all L>=6)
- L6: last-taking 16777215, first-skipping 16777216.
- L7: last-taking 16777215, first-skipping 16777216.
- L8: last-taking 16777215, first-skipping 16777216.
All three edges at 16MiB boundary. Inputs ~16MB each.

## Distinguishing power
- L6: H1=H2 (both 16777215|16777216). Verdict BOTH or NEITHER only. Non-distinguishing.
- L7: H1 268435455|268435456 vs H2 16777215|16777216. Test d=16M..20M first: take->H2 dead; skip->H1 dead.
- L8: H1 takes-past-16M (no edge testable) vs H2 16777215|16777216. Same first test.
- NEITHER: edge elsewhere, or unbounded L6 (takes past 16M kills both for L6).

## Falsification order (minimal cells)
1. L6 d=2M (expect MATCH, calibrates diff threshold; FRESHFRAC2 U1 says MATCH).
2. L6 d=16777215/16777216 (edge check), + 20M (expect LITERAL).
3. L7/L8 d=16777215/16777216/16777217/20M (H1-vs-H2 kill).
4. Only if takes-past-16M: coarse high bisect (L7: 100M/200M/268M-1/268M; L8: 50M/100M lower-bound).
Checkpoint every 4 cells.
