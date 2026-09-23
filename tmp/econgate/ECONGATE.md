# ECONGATE — gain-gate existence probe (d=100 sweep + deep-negative)

Style: terse fragments. Selector E05. Harness econenc (linked libcompression,
dlopen-capable via $TARGET_DYLIB/argv4) + econparse (S2 walk/footer/byteregion/
lane-index with footer-tail overread, RAW/REPEAT bytes, dist-reconstruct sb/suf/d;
HUFFMAN counts+lanes only). All encodes byte-verified match=1. Single COMP every
encode. Layout U1: P (A0..AL-1) + CC*(d-L) + P + DD*200. Control reverse-P (same
symbols, max match 1; validated identical gain to flip1 at L3/d4095).

## (a) sweep d=100, 8 cells — ALL TAKEN, no gate

| L | enc_p v enc_c | gain | verdict | tok_p (RAW) | tok_c | dist_p | lanes_p | lanes_c |
|---|---|---|---|---|---|---|---|---|
| 3 | 37v33 | -4 | TAKE | c7214f (21=lit0 new len1 m3) | REP c7x2 | 1b sb3 suf5 d100 | 5B ib1 psz1 ll[1,0..] | EMPTY |
| 4 | 38v35 | -3 | TAKE | c7224f (len2 m4) | REP c7x2 | 1b d100 | 5B ib1 psz1 | EMPTY |
| 5 | 39v37 | -2 | TAKE | c7234f (len3 m5) | REP c7x2 | 1b d100 | 5B ib1 psz1 | EMPTY |
| 6 | 40v39 | -1 | TAKE | c7244f (len4 m6) | REP c7x2 | 1b d100 | 5B ib1 psz1 | EMPTY |
| 8 | 42v43 | +1 | TAKE | c7264f (len6 m8) | REP c7x2 | 1b d100 | 5B ib1 psz1 | EMPTY |
| 12 | 46v51 | +5 | TAKE | c72a4f (len10 m12) | REP c7x2 | 1b d100 | 5B ib1 psz1 | EMPTY |
| 16 | 50v64 | +14 | TAKE | c72e4f (len14 m16) | REP c7x2 | 1b d100 | 5B ib1 psz1 | 39B ib4 psz34 ll[12,4,3,3,3,3,3,3] lit-HUF |
| 24 | 58v80 | +22 | TAKE | c7364f (len22 m24) | REP c7x2 | 1b d100 | 5B ib1 psz1 | 55B ib4 psz50 ll[14,6,5,5,5,5,5,5] lit-HUF |

Counts_p: tc3 lc3 litc=L+2 dc1 modes 0,0,0,1. Counts_c L3-12: tc2 lc4
litc=2L+2 dc0 modes 0,1,0,0 EMPTY. L16c: tc2 lc4 litc34 dc0 modes 2,1,0,0.
L24c: tc2 lc4 litc50 dc0 modes 2,1,0,0. Lit_p holds P1+CC+DD; lit_c holds
P1+CC+Prev+DD. Gain linear +1/B L3-L12 (-4..+5); L16/L24 jump (+14/+22) via
control lit-HUF flip (probe lit RAW 18/26, control HUF 34/50).

(a) verdict: YES all taken. No gate down to -4 at d100.

## (b) gain threshold? NONE — no gain-driven skips to bisect

Main sweep zero skips. Deep-neg skips (dn1/fD/fE/fF/bg300+) proven NOT gain
(fF L8/d100 skips hypothetical +1 positive). Bisect N/A. See suppression note.

## cal + minlen

- cal_L3d4095_rev: 42v37 gain-5 TAKE. tok c7214f, dist 4e sb9 suf0 d4095,
  lanes 6B ib2 psz2 ll[2,0..]. lit5 tok3 len7 dist1 modes 0,0,0,1. Ctrl REP
  c7x2 lit8 len8 dist0 EMPTY. Matches AMORTCOST N0 exactly.
- cal_L3d4095_flip1: 42v37 gain-5 TAKE. Identical probe; ctrl lit differs
  1B (a0a1e2 v a2a1a0) same size. Reverse control validated.
- minlen_L2d100: 31v31 gain0 SKIP. tok 87c7 both, lit6 (a0a1cca0a1dd v
  a0a1cca1a0dd) lc3 tc2 dc0 modes 0,0,0,0 EMPTY both. Hypothetical take
  gain ~-5 (L3 -4 minus 1B savings) — same as L3/d4095 TAKEN at -5.
  => length gate (fresh min 3), not gain gate.

## (c) deep-negative: worst-gain taken = -5, lane-heavy TAKEN

- dn2_a16-2k_L3d4095 (all-HUF lane-heavy): 1227v1223 gain-4 TAKE. tc252v251
  lc133v134 lit1243v1246 dc247v246 modes 2,2,2,2 both. region1207v1203 ib8
  psz1199v1195 ll[177,148,146,147,146,144,146,145]v[176,148,145,146,146,146,
  144,144]. Token bytes HUF-coded (counts+dist+size prove take).
- dn3_runs10_L3d4095 (shared RAW): 72v68 gain-4 TAKE. tok
  07474747474747474747c7214f v 07474747474747474747c7c7. dist 4e d4095.
  lit15v18 tc13v12 lc17v18 dc1v0. Matches AMORTCOST N10.
- fG_zero2k_L3d4095: 49v45 gain-4 TAKE. tok 07c7214f v 07c7c7. dist 4e.
- fB_bg200_L3d4095: 242v237 gain-5 TAKE. tok c7214f, dist 4e. litc205.
- fC_L3d4095_bgAfter2k: 2048v2044 gain-4 TAKE. tok c7214fc0 v c7c7c0.
  dist 4e. BG after target harmless.
- Worst taken: -5 isolated (L3/d4095 = min savings 3B + max fresh cost sb9
  + 6B lanes + tok/len). No L/d inside filter beats it (L longer saves
  more; d smaller costs less sb3 v sb9). Shared only amortizes (-4/-2/0).
  Lane-heavy HUF taken (-4). No deeper-negative taken found; -5 floor held.

## suppression (orthogonal, NOT gain): incompressible prefix kills fresh

- dn1/fD/fE/fF bg2k-random + U1 (L3/d4095, L3/d100, L8/d4095, L8/d100):
  ALL SKIP gain0 dc0 tc2 REP c7x2 EMPTY. litc 2011-2024 holds P2 as lits.
  fF L8/d100 skips hypothetical +1 => not economics. Rep runs (CC/DD via
  rep0) still taken; only fresh (new_dist) suppressed.
- Threshold (random prefix, L3/d4095): bg200 TAKE(-5,dc1,litc205),
  bg250 TAKE(-5,dc1,litc255), bg300 SKIP(dc0,litc309), bg400/500/1k/1.5k/2k
  SKIP. => 250<BG<=300 bytes. Compressible prefixes immune (zero2k/a16-2k/
  runs10 all TAKE). BG-after immune (fC TAKE). Cause unresolved (finder
  give-up? lit-escape capacity 257? hash?); threshold exact TBD.

## (d) verdict: NO-GAIN-GATE (filter + minlen only)

- Filter (maxD per length, L3 dmax 4095) gates first (AMORTCOST + cal here).
- Minlen gates second (fresh L2 skipped, L3 taken at same hypothetical gain).
- Gain gates never: takes at -5/-4/-3/-2/-1 (6 uneconomic cells), takes at
  +1/+5/+14/+22, takes shared/HUF at -4. Skips at 0 gain are minlen
  (L2) or suppression (random prefix, incl. positive-hypothetical fF).
- No GAIN-THRESHOLD exists. Bisect refused (no gain-driven skip to bisect).

## Port-harness MUSTs

- MUST take uneconomic fresh matches: assert TAKE at gains -5 (L3/d4095
  42v37 c7214f/4e), -4 (L3/d100 37v33; dn2/dn3/fG -4), -3/-2/-1 (L4/L5/L6
  d100). Cost comparison MUST NOT gate decision.
- MUST enforce fresh minlen 3: L2/d100 SKIP (31v31 tok 87c7 dc0) while L3
  TAKEN. (Terminator L2 per S3.9.b exempt — encoder MAY emit L2 only as
  block-final rep0 token, never fresh.)
- MUST enforce maxD filter (L3 4095|4096) as hard cutoff, not cost (per
  AMORTCOST + cal here).
- MUST test sweep table above (8 cells token bytes + gains + dist 1b d100
  + lanes 5B ib1 / HUF controls) + cal + minlen + dn2/dn3/fG takes.
- MUST use counts+dist+size for verdict; token bytes when RAW/REPEAT
  (c7/21/4f family, c7 REP, 87c7, 07-runs); HUF cells via counts+dist+
  region/ib + delta (explicit HUF token bytes unresolved, same as AMORTCOST).
- MUST test suppression pair (bg200 TAKE v bg300 SKIP, same L3/d4095) for
  byte-identity ports; correctness-only ports MAY take (decodes fine).
  Threshold exact (251-300) open — MUST NOT hardcode 256 without bisect.
- MUST run linked + TARGET_DYLIB dlopen (harness supports both; here linked
  only, single-build open per R3.41).
- MUST keep reverse-P control method (same-symbol, no new table entries);
  flip1 equivalent at L3 (both -5) but reverse generalizes to L>3 (flip1
  leaves L3+ prefix matchable).

## Unresolved

- HUF token-byte values for dn2 (tc252/251) + sweep L16c/L24c lit-HUF
  symbol bytes: need full HUF decoder (S3.7/S3.8/S3.5/S3.4). Verdicts via
  counts+dist+size.
- Suffix bit values when HUF present (dn2): same blocker. Isolated cells
  have full suffix (1b suf5 d100; 4e suf0 d4095).
- L4/L5/L6+ maxD bounds + amortized edges (here d100 only for L>3; L3 bound
  4095|4096 from AMORTCOST+cal).
- Suppression exact threshold (251-300?) + mechanism (finder/parser?) + L
  dependence (L8 also suppressed; L12+ untested) + level dependence (E05
  only here).
- L16c/L24c lit-HUF larger than RAW estimate (39B region for 34 lits):
  S5.5 test-4 boundary reading open (measured HUF chosen where 8n approx
  equal; off-by-one?).
- Single-build (host linked only). TARGET_DYLIB 2nd-build run open.
- 1 P-variant per cell (A0.. base; reverse control). Content-independence
  from reverse symmetry + AMORTCOST U1 4-variant at L3 edge, not re-proven.

## Files

econenc.c/econenc, econparse.py, econrun.py, caldeep.py, dn1follow.py,
bgbisect.py, sweep.log, caldeep.log, dn1follow.log, bgbisect.log,
bgbisect2.log, bgbisect3.log, parse_fix.log, CHECKPOINT0/1.md, ECONGATE.md,
e_*_p/c.bin/.lz (sweep 8x2), cal_*, minlen_*, dn1/dn2/dn3_*, fB-fG_*, t_bg*,
bg*_*. (All under tmp/econgate/.)
