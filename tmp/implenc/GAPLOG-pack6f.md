# GAPLOG-pack6f — packer PACK6F: SOLVER-UNBLOCK (first emission attempt)

Owner: enc-pack6f. Scope: S3.3-verify + T5 solver + minimal emission seam. No commits.
Wall: sibling ONLY. Reads: GAPLOG-pack6d (H1 GREEN len44 Kraft exact) +
GAPLOG-pack6e (H2-FLAG rollback-h6, margins proxied, residue predicted, PAD1
predicted, 329/329, h6 falsifier lit-C<408) + SPECFINAL-v2 S5.5+S5.6+S3.12+
S3.7+S3.8+S3.3 (S3.3 lane-split GRANTED this round; SPEC-v2 cleanroom-clean,
cite lines) + Q11-ANSWERS (2 errata noted: FULL[9:-11] carve, 17->16 count)
+ lzmesh_enc.c tail S5.6+S5.5 region (PACK1 S3.7/S3.8/S3.5/S3.3/S5.6+S5.5,
L5737-6356). FORBIDDEN: LZMESH/, evidence, other lanes/rounds/pins, ALL .c
outside enc-tail. Encodes spent: 0. Runner: throwaway-first; enc-tail edit
only if clean + compile-clean + oracle-gate re-green.

## FLUSH1 — Task-1 S3.3-VERIFY (lane-split 17/17 GREEN; margins bounded; residue+PAD1 need C)

Runner: `tmp/implenc/tmp/run_pack6f_s33.py` (throwaway, Appendix-A FULL only,
FULL[9:-11] carve, exit 0). Region=[bo,fo), pre=[9,bo), ib=region[-1]>>3
(S3.3 L223-244), idx_size=max(4,(7*ib+12)>>3), 7 LSB-first fields, L7=rem.

Lane-split (all OK: ib 1..23, topib echo, region>index, starts<=payload):
- h1 L=[54,45,46,45,45,45,45,45] pay370 (=pack6d EXACT)
- h2 L=[54,45,45,45,45,45,44,45] pay368 (=pack6d EXACT)
- h3 L=[53,45,46,45,44,45,44,45] pay367 ib6
- h4 L=[47,21,23,23,22,21,22,21] pay200 ib6 (mixed tc36/dc1)
- h5 L=[50,35,33,34,33,34,34,34] pay287 ib6 (mixed tc38/dc1)
- h6 L=[1,0,0,0,0,0,0,0] pay1 ib1 idx4 region=`07 01000008` pre59
- i1 L=[52,44,44,44,43,43,43,44] pay357 (=pack6d EXACT)
- i2 L=[53,46,45,46,46,44,44,45] pay369 (=pack6d EXACT)
- i3 L=[52,44,43,43,43,44,45,45] pay359 ib6
- i4 L=[53,44,42,42,41,40,41,43] pay346 ib6
- j1 L=[31,24,23,24,24,23,24,23] pay196 ib5
- j2 L=[96,89,89,89,88,89,88,88] pay716 ib7
- j3 L=[183,175,176,177,176,177,176,175] pay1415 ib8
- k1 L=[32,24,24,24,24,24,24,24] pay200 ib6 pre16
- k2 L=[40,33,32,32,32,32,31,31] pay263 ib6 pre12
- k3 L=[57,49,49,49,49,49,49,49] pay400 ib6
- l1 L=[52,43,43,44,44,43,43,43] pay355 (=pack6d EXACT)
- l2 block-RAW, no lanes. 17 COMP + l2 = 18/18 accounted.

MARGINS (bound: Ctot in [8*pay-56,8*pay]; pure-lit vecs pay=lit-only):
- h1 [140.0,147.0]B h2 [142,149] h3 [141,148] i1 [127,134] i2 [141,148]
  i3 [147,154] i4 [162,169] j1 [59,66] j2 [302,309] j3 [625,632]
  k1 [297,304] k2 [238,245] k3 [104,111] l1 [129,136] — ALL wide, STABLE,
  nowhere near flip. Confirms pack6e byte-proxy verdict (min SAVE j1 38B).
- h4 [13,20]B h5 [75,82]B are MIXED-stream bounds (pay incl tok/len/dist
  bits) not pure-lit margins — lower-bound only, still positive.
- h6 [50,57]B is MEANINGLESS (lit RAW; pay1 = suffix lane, NOT lit HUF).
  True h6 lit-C is speculative via solver -> Task-2 falsifier check.
- Exact bit-margins need per-lane C (header+payload bits) -> solver (g2).

RESIDUE (h6 refined, still UNCONFIRMED):
- pre=[9,68)=59B = 51 lits +1 tok +6 len +1 dist (all streams pre-data,
  zero HUF kept). Lane region 5B = 1B lane0 (`07`) + 4B index.
- Lane0 1B `07`=0b00000111 is the dist-suffix lane (dc=1, d>=9 suffix
  bits per S3.6/S3.11; no HUF headers chained). C=suffix bits unknown
  until dist value decoded from pre-data. Pads = high bits above m=C%8.
- Stale speculative lit-HUF (~50B) fully overwritten by RAW pre-data +
  compact lanes; surviving residue (if any) is <=7 pad bits in `07`.
  Needs C (dist decode + solver) -> Task-2/3. Pack6e prediction stands.

RULE-PAD1 (predictions STAND, verify needs C):
- dc=0 (14 vecs): padbit0=0 on every k>0 lane; dc=1 (h4/h5/h6): lane0
  only. Final bytes recorded per lane (see runner output); k=C%8 unknown
  without payload decode, so no lane falsifies yet (k=0 always consistent).
- L00-path hi-bit gate (S5.6 L595-598 OPEN U3/GATE) still unresolved;
  Q11 vectors' L00 status unknown in-wall. Full verify rides solver+C.
- VERDICT Task-1: S3.3-VERIFIED (lane math exact, pack6d L-vectors
  replicated 5/5, margins bounded stable, h6 anchors refined). Exact
  margins + residue + PAD1 confirmations ride Task-2 solver.

## FLUSH2 — RESUME + Task-1 REMAINDER (S3.3 round-trip 17/17; h6 FULLY decoded; residue REFUTED)

Resume state: FLUSH1 survived (lane-split 17/17, margins bounded,
residue+PAD1 open). Owed at resume: S3.3-verify remainder (encode-side
round-trip, h6 C/dist) + SOLVER (T5 n=51 u=44, h6 falsifier) + EMISSION
(throwaway-first) + VERDICT-line. Prior throwaway re-ran exit 0 (green).
This flush closes S3.3-verify remainder. Runner:
`tmp/implenc/tmp/run_pack6f_s33b.py` (throwaway, FULL only, exit 0).

S3.3 ENCODE-SIDE (L223-244 cite: L224-228 payload+index-at-END/ib/
size/7-fields/L7-remainder; L231-232 ib5 dissection; L234-236 range/
region/starts; L242-244 ib1-trunc OPEN):
- Round-trip 17/17 OK: re-encode L0..6 + ib-top5 reproduces index
  bytes EXACTLY on all 17 COMP (ib 1/5/6/7/8 covered, incl h6 ib1
  `07 01000008` and j3 ib8). Middle-bits-zero 17/17 (no hidden
  fields; encoder layout = fields + ib-top5 + zero-fill).
- R-018/U-G1-ibtrunc note: h6 ib1 L0=1 (not the L0=2 trunc case);
  trunc behavior still unprobed, stays OPEN per L242-244.
- VERDICT S3.3: VERIFIED both directions (decode FLUSH1 + encode
  round-trip here). S3.3-VERIFY COMPLETE except exact bit-margins
  (need per-lane C -> solver/emission) and PAD1-hi L00 gate (U3).

h6 FULL DECODE (pre=[9,68)=59B = 51 lit + 1 tok + 6 len + 1 dist):
- lits `01 01..07 07 08..2c` (51B, freq: 1-7 x2, 8-44 x1, u=44);
  tok=`ff` (lit=3 ESC, sel=7 new-dist, lenlo=7 -> len_short=31 ESC);
  len=`2f ff aa010000` (lit-extra 0x2f=47 -> lit_run=50, +1
  pre-emit = 51 = litc EXACT; match-extra 0xff -> u32le 0x1aa=426
  -> mc=31+426=457, ml=459); dist=`12` (sb=2, low3=2).
- Suffix: 2b LSB-first from lane0 `07` = 3 -> d=(8<<2)+2+8*3-7=51.
- Totals: 1+50+459 = 510 = ds EXACT; tc=1 lc=6 (1+5 len bytes)
  litc=51 dc=1 all EXACT. h6 = 51 lits + 1 match (ml459, d51).
- h6 lane0: C=2 (suffix only; lit-RAW/tok-REPEAT/len-RAW/dist-
  REPEAT chain NO HUF headers) -> m=2 k=6, fb=0x07: data=0x3,
  padfield=0x1 -> padbit0=1 EXACT (S5.6 L584-586: dc=1 lane0
  assigned), hi 5b = 0. ALL 8 BITS ACCOUNTED.
- RESIDUE: REFUTED on h6 (pack6e Task-4 prediction falsified for
  the lane region: region = 1B lane0 + 4B index, every bit
  explained; pre-data 59B fully parsed, no stale window).
  Consistent with pack5 T5-pads precedent (RAW overwrites
  speculative bytes; zero stale window even on rollback path
  here). S5.5.b residue-in-pads UNOBSERVED in Q11 (n=1 rollback
  sample); spec claim stands on its own evidence, not this vec.
- PAD1 (S5.6 L584-586): h6 lane0 CONFIRMED (padbit0=1). dc=0 vecs
  (all-zero prediction) still need per-lane C -> solver/emission.

## FLUSH3 — Task-2 SOLVER (T5 C=416 >= 408 TAKEN; S5.5 HOLDS; tie-break EXACT x2)

Runner: `tmp/implenc/tmp/run_pack6f_solver.py` (throwaway, exit 0).
Method: package-merge (S3.7 L272-283) + slot-DP exact-minimum as 2nd
method + 300 random PM-vs-DP trials. h6 lit freqs from verbatim RAW
pre-data (FLUSH2): syms 1-7 x2, syms 8-44 x1 (n=51, u=44).

VALIDATION: PM-vs-DP cost agree 300/300 random (n 2..30, L 2..8).
PM port is cost-optimal everywhere tested.

T5 h6 (q=8 under nSym=used=44; q=10 under nSym=256 — both
non-binding, same result; nSym-interp HELD, see gaps):
- Lengths: mix 20x5+24x6 (ONLY Kraft-exact 44-mix at 5/6),
  Kraft16=0x10000 EXACT, PM cost 279 = DP-min, maxlen 6.
- len[1..44] = 1-7:5, 8-31:6, 32-44:5 — SAME SHAPE as observed
  h1/h2 skew profile (pack6d). Predicted, byte-checkable only on
  next T5-shape HUF-kept vector (rollback hid h6's table).
- Header: syms 1..44 -> groups 0-5, bm=0x3f, used=48, values
  {0:4, 5:20, 6:24}; meta PM (L=4/5, non-binding) = 0->2, 5->2,
  6->1, cost 72 = DP-min, Kraft exact.
- h6 lit-C = 33 (meta) + 32 (bitmap) + 72 (values) + 279
  (payload) = 416 bits vs threshold 8*51=408 -> TAKEN by 8 bits.
- FALSIFIER (pack6e Task-3): RESOLVED for spec. C=416 >= 408,
  S5.5 bits-rule HOLDS; rollback-taken @h6 CONFIRMED
  quantitatively. Near-tie hypothesis CONFIRMED (8b margin).
  Pack6e estimate (~395) was 21b low (payload 275 vs 279,
  table ~120 vs 137).

TIE-BREAK (Apple order reproduced by PM port, unforced):
- uniform44 (i1/l1 shape, 11 each): mix 20x5+24x6, len5 syms =
  25-44 EXACT (observed i1/l1: 25-44). Cost 2684 = DP-min.
- h1-meta {0:4,5:20,6:24}: 0->2, 5->2, 6->1 EXACT (pack6d).
- 2/2 byte-checkable tie-breaks EXACT + h-shape match. PM port
  tie order == Apple tie order on all observed evidence.

OWED (not solver-blocked): per-vector exact TOTAL C for the 16
HUF vectors needs per-symbol freqs (unknown; only h6 freqs are
observable via RAW) -> HELD on parse/counts, not solver.
Overflow double+rebuild path untested (all observed/solved
lengths <= 6 << q; needs limit-binding case). nSym-interp
(used vs 256) needs binding case too (filed as gap).

## FLUSH4 — Task-3 EMISSION (solver PORTED; header seam LIVE; 8/8 oracle-prefix)

Gate check (enc-tail edit allowed iff clean+compile+oracle-re-green):
- CLEAN: single-region diff (lzmesh_pack1_solve stub -> PM port,
  ~150 lines + comment header); no other enc-tail lines touched;
  zero behavior regression possible (stub declined ALL multi-
  symbol cases; port only ADDS acceptances; 257+ still declines).
- COMPILE: `cc -std=c11 -Wall -Wextra -O2` zero warnings, same as
  pre-edit baseline (mechanical `tmp/shim/lzmesh.h` = stdint/
  stddef/string only; no lzmesh.h exists in cleanroom; the shim
  is build-only, reveals nothing, never committed).
- ORACLE-RE-GREEN: `lzmesh_pack1_selftest_pack1()` = 0 fails.
Runner: `tmp/implenc/tmp/run_pack6f_c.c` (throwaway C) driven by
`tmp/implenc/tmp/run_pack6f_emit.py` (throwaway Python, exit 0).

C SOLVER vectors (exact): H6 ok=1 cost=279 Kraft=1, len[1..44] =
1-7:5/8-31:6/32-44:5 (== Python); U44 cost=2684, len5 = 25-44
(== Python == Apple i1/l1); META {0:4,5:20,6:24} -> 2,0,0,0,0,
2,1,0,0,0,0 (== Python == pack6d). Edges: used0->0, used1->1
(len9=1), nsym300->0 (257+ decline), 33-syms-L5->0 (over-cap).
FUZZ: 400/400 full-vector C-vs-Python EXACT (seeds 7+99,
N 8..128, n 2..64) — tie-break port is bit-faithful.

HEADER SEAM (first emission): `lzmesh_pack1_header(h1 lens)` now
returns 1 (was 0 on solver stub — THE unblock). All 8 lanes ==
Python theory (S3.7 canon + S3.8 deal) EXACTLY (lane0 nbits=74
`020005007e000000c203`, lanes1-7 nbits=9). All 8 lanes prefix-
match observed h1 oracle lanes (masked last byte): lane0 74b
(`...c2|83` vs `...c2|03`, shared 2b = 3), lanes1-7 9b (`e3`
+ 1 payload bit). Bytes past the header frontier = payload
(symbol order unknown) — correctly out of scope.

Emission bytes produced: h1 lit-header lane content (74 + 7x9 =
137 bits = 17.125B, == FLUSH3 header budget 33+32+72). Full
payload/block emission rides parse (symbol order) — next pack.

## Gaps (owed, parent-side, ordered)

1. Per-vector exact TOTAL C (16 HUF): needs per-symbol freqs
   (only h6 observable via RAW). Rides parse/counts, not solver.
2. nSym-interp for w23 (used-count vs array-size): all Q11 cases
   non-binding under either (lengths <= 6, q 8/10 or 4/5). Needs
   limit-binding vector. Code keeps R1 call (array-size); change
   iff binding evidence lands. (Side note: array-interp makes
   L=10 unreachable for nsym<=256 since solve caps at 256 —
   revisit with binding case.)
3. Overflow double+rebuild path: untested live (capacity guard +
   decline paths covered by EDGE33/EDGE257; no natural case).
4. Payload emission (symbol order, batch-40 deal, suffix pass,
   pads, index, footer): rides parse. Header seam done here.
5. 2nd T5-shape vector (pack6e g5): h6 len[44] prediction
   (h-shape) byte-checkable only on a HUF-kept T5 cousin.
6. Q11 errata to queryprobe owner (pack6e g3, restated): BODY
   carve -1B (17/17 COMP); headline 17/18 -> 16/18 lit-HUF.
7. R-018/U-G1 ib1-trunc (L0=2): h6 ib1 has L0=1, still unprobed.
8. U3/GATE L00-hi + dc=0 PAD1-verify: needs per-lane C (gap 4).

## VERDICT-line (pack6f-resume)

- S3.3-VERIFIED both directions (decode 17/17 FLUSH1 + encode
  round-trip 17/17 + middle-zero 17/17 FLUSH2). Cite S3.3 L223-
  244 (fields L224-228, dissection L231-232, gates L234-236,
  ib1-OPEN L242-244). h6 FULLY decoded (51 lits + match
  ml459/d51, ds=510 EXACT). Residue REFUTED on h6 (all bits
  accounted; RAW overwrote speculative window). PAD1: h6 lane0
  CONFIRMED (padbit0=1, hi 5b zero).
- SOLVER DONE: PM validated (300/300 DP), T5 h6 lit-C=416 >=
  408 -> rollback TAKEN, S5.5 bits-rule HOLDS (8b near-tie).
  Tie-break == Apple on 2/2 byte-checkable cases + h-shape.
- EMISSION: solver PORTED to enc-tail (clean/compile/oracle-
  green); header seam LIVE; first bytes out (h1 lit-header,
  8/8 theory-exact, 8/8 oracle-prefix). Payload rides parse.
- Runners (throwaway, all exit 0): run_pack6f_s33.py (re-green),
  run_pack6f_s33b.py, run_pack6f_solver.py, run_pack6f_c.c,
  run_pack6f_emit.py, run_pack6f_fuzz.py. No commits.
- ## VERDICT (pack6f): SOLVER-UNBLOCK COMPLETE. S3.3-verified;
  solver done+ported; emission started (header seam, oracle-
  confirmed bytes); falsifier resolved for spec; gaps 1-8 owed.
