# FRESHFRAC3-A — L6/L7/L8 fresh max-d bisect (E05)

Style: terse fragments. Host macOS 27 arm64. Selector E05. Black-box only.
Harness: ff3aenc.c (dlopen /usr/lib/libcompression.dylib, enc+decode-verify) → ff3aenc.
Driver: ff3a.py (planted-vs-control per cell) + ff3aparse.py (S2 walk/footer).
Verdict signal: planted distance_count (1=MATCH, 0=LIT), control dist=0 required, else AMBIG.
Decode-verify: every cell pm=1 cm=1 (Apple decodes own output, memcmp exact). All nb=1 OK-EXACT.

## PREDICTIONS (committed 2026-09-16T22:27:08Z, before any encode; see PREDICTIONS.md)
From FRESHFRAC2 U1: L3 4095|4096, L4 65535|65536, L5 1048575|1048576 → max-d+1 = 2^(4L).
H1 gain-rule (2^(4L)-1): L6 16777215|16777216; L7 268435455|268435456; L8 no testable edge (2^32).
H2 bit-width (24-bit cap): L6/L7/L8 all 16777215|16777216.
L6 non-distinguishing (H1=H2). L7/L8 distinguishing.

## RESULTS — both rules dead for L6/L7; no edges exist to 2^30
Layout: P(L distinct 0xA0+i) + CC*(d-L) + P + DD*200. Second P @ offset d.
Controls: L6 flip=1 (prefix 5); L7 flip=2 (prefix 5); L8 tail dd/cc/a0 (all L3 windows unique).

L6 takes (11): 2097152, 16777215, 16777216, 20000000, 33554432, 67108864, 134217728,
268435456, 100000000, 536870912, 1073741824. Skips: none.
L7 takes (5): 16777216, 20000000, 268435455, 268435456, 1073741824. Skips: none.
L8 takes (4): 16777216, 20000000, 268435456, 1073741824. Skips: none.
(H1's L7 skip-point 268435456: MATCH. H1/H2 L6/L7 skip-points: all MATCH.)
Planted footers: tok=3 lit=L+2 dist=1. Controls: tok=2 lit=2L+2 dist=0. (L8: 3/10/1 vs 2/18/0.)

Verdicts:
- L6: NEITHER. H1+H2 predicted edge 16777215|16777216; takes to 1073741824 (64x past).
- L7: NEITHER. H2 dead at 16M; H1 dead at 268435456 (predicted skip, measured MATCH).
- L8: H1* (consistent where testable: takes to 2^30, no edge; indistinguishable from unbounded;
  H2's 16M cap refuted; 2^(4L) rationale dead via L6/L7).
Finding: distance filter gates ONLY L3/L4/L5 (2^12/2^16/2^20 per FRESHFRAC2 U1). L>=6 unbounded
(to 2^30 tested). No last-taking/first-skipping pair exists for L6/L7/L8 in testable range.

## Method notes (for next probes)
- Size differential REJECTED: control encodes SMALLER (dist-suffix bitstream + token-mode effects
  outweigh saved literals; planted 46 vs control 43 @L6). Footer dist count is the clean signal.
- L8 control design iterated: P-flip tail matched L3@d=5 (sym 04), CC-flip tail matched L3@d=8
  (sym 07, filler tail) — both AMBIG(pdd=1,cdd=1), planted side unambiguous (lit=10). Inert tail
  [DD,CC,A0] verified: every L3 window unique → control dist=0 lit=18.
- Side finding (out of scope): fresh L3 TAKEN at d=5,8 — U1's d1-L3-literal does not generalize;
  L3 economics distance-dependent. Distances hand-verified via S3.11 (04→d5, 07→d8).
- S3.11 + token grammar hand-verified on L8-control blocks (tok c7/e1/4f replay exact).

## Evidence
cells.log (28 lines: 4 stale size-verdict format superseded by rerun + 24 footer-verdict).
checkpoint1.log stale (size verdicts); checkpoint2-7.log + diag_l8ctrl.log footer verdicts.
20 clean cells + 2 AMBIG iterations, all decode-verified.

## Unresolved
- 1G..MAX_SIZE (2G-1): untested (2G input ~10GB transient > 9GB avail). Expect takes (window =
  output buffer, S3.11 field limit 2^35). Single high cell on bigger box would close.
- Filter mechanism (table vs formula) for L3-5: out of scope.
- L3 small-d economics (take@5,8 vs lit@1): out of scope, flagged.
- Single-build validation (host /usr/lib only). R3.41 open.

## Files
PREDICTIONS.md, ff3aenc.c/ff3aenc, ff3a.py, ff3aparse.py, cells.log, checkpoint*.log,
diag_l8ctrl.log, FRESHFRAC3_A.md (this file).
