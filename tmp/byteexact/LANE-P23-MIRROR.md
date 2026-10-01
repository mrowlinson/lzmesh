# LANE-P23-MIRROR (oracle-strategy-mirror: decisions shared, slope mirrored)

lane: p23-mirror | base: lanes/lane-4 @33bc3daf (tip verified, drift 0)
branch: lanes/p23-mirror | box: MacBookAir M1 8-core, clang 21, pin t0l0
TARGET: in-process text-256k enc L9 gap 5.24ms (port 6.29ms vs orc 1.10ms)
evidence: tmp/p23mirror/ (trapbed+trap.tsv, mkdense, ploop/oloop, job23a/b,
air/remote/ raw TSVs+logs, smoke/) | oracle via oracle_probe plumbing ONLY
(wall: no disassembly, no teardowns, no patents)

## 0. HEADLINE: SHIP V5b+V5c+V5d (target +31.8% SEP, NEW=0, 0 slower)

Strategy-class ANSWERED: oracle's observable decisions == port's at EVERY
probed site (lazy cutoff 39|40, duel legs h/r0/n2 rules, scope frontier,
sel coding, rep path, block routing) — 0 splits in 296 traps. Gap is
SEARCH VOLUME not decisions: oracle length-slope 0.93ns/B vs port
10.7ns/B (11.5x) + fixed 12ns vs 82ns/take. SHIP: unconditional-stores
stack (span V5b + flood V5c + direct V5d; rules deleted, stores kept,
-277/+53 total): FULL NEW=0 FIXED=2, units 4/4, target +31.8% SEPARATED
(-1.75ms = 33% of gap, best single win to date), matrix 0 slower.
V5b shipped first (2153488c, +21.8%), stack supersedes (§8).

## 1. Decision census: oracle == port everywhere (296 traps, 0 splits)

Own h-leg grid (trapbed.py, text-carrier plants, q2probe rows + D-CENSUS):
- Port nice-cutoff 39|40 EXACT (duel iff clen<=39; 27 duel + 54 skip cells).
- Oracle OUTPUT-agrees 199/199 (full-blob IDENT; FLIP/HOLD match incl.
  (clen=39,hl=70) FLIP and (clen=40,hl=80) HOLD).
- Cost-based in (len,dist): (4,5) FLIPS at hd=201, HOLDS at hd=2600.
- Single-slot shadow CONFIRMED (+1 sees most-recent store only).
Memo arms (consumed): A1 L*=40 56/56 + ADD1 (port compute-gate==40, prize
0, N1/N2 withdrawn); A2 rep (r0l>=clen-2) + n2 (n2l>=clen-1) rules shared
39/39; HINT-P23-STRATSHARE D-SCOPE frontier shared 42/42 (len-3 Dc<=128,
len-4 Dc<=2048, len>=5 to 32768) + sel=len-class. N3 CLOSED by job23a.
Verdict: observable-decision mirror COMPLETE; lazy-site mirror gap = 0.

## 2. Air cliff (job23a): NO 39|40 cliff either side; slope is the whale

Gated --ab ploop vs oloop, L9, n=35, interleaved, load1 1.48, pin t0l0,
oracle-gate 24/24 PASS, TRANSFER-IDENT (Air==local bytes both sides 5/5),
port==oracle IDENT all 5 inputs. Dense-K validated: K=20/39 duel/take
0.97/0.95 (lazy1 12608/6367, all r0win); K=40/60 duel/take 0.000.

| cell | takes | port med | orc med | port/take | orc/take | ratio |
| dense-20 | 13002 | 3848us | 400us | 296ns | 31ns | 9.6x |
| dense-39 | 6678 | 3398us | 332us | 509ns | 50ns | 10.2x |
| dense-40 | 6526 | 3277us | 320us | 502ns | 49ns | 10.2x |
| dense-60 | 4352 | 3146us | 297us | 723ns | 68ns | 10.6x |
| text-256k | 32083 | 6294us | 1098us | 196ns | 34ns | 5.7x |
(SEPARATED all 5; bands in air/remote/timing/ab/)

Model fit: port ~82ns fixed + ~7ns duel + 10.7ns/B-take; oracle ~12ns +
~0 + 0.93ns/B. Duel ~1.4% (NOT whale). Slope 11.5x (text: 2.7ms = 52%
of gap). O-COUNT: extends cover ~1-3ns/B => span-store bodies dominate.
Killed as theses: interleave-vs-eager (losing-leg waste 190KB = 2-4%),
span-window W=512 (IDENT 5/5 but prize ~0, spans<512 mostly).

## 3. V5b unconditional-span (ship candidate)

Drops span per-byte skip verdicts (end1/legAB r==5, r==1..4, p0,
kd/f3/ns/tc, f3skip redirects, w9 link record, U9 debug knob); keeps the
3 stores verbatim (small + big + h1-mirror). +28/-168, 1 file, 0 warnings.
Ladder that sized it: no-span DIV everywhere (stores read); nos3/nos2
IDENT dense but DIV text/mixed; nos1 DIV everywhere (h1-mirror carries
tiling chains — kept). W9-on caveat: bedding tool (falsified wave-W),
default-0 unaffected. Local: 10/10 sniff IDENT, smoke 4928 NEW=0, units
RC=0 x2 modes, port_cli == validated copy bytes.

## 4. Byte-identity gate (Air, job23b): GREEN, NEW=0, FIXED=2

- oracle-gate 24/24 PASS (sha 1e627ce5); SMOKE-IDENT (79169) + ROUNDTRIP-OK.
- FULL base vs V5b, 8 shards/side -P8 (57,904 cells/side): base=91 / new=90
  ENC_DIFF, NEW=0 FIXED=1 (s62-n32768-alphabet e09; per-shard base
  0/0/17/13/24/11/17/9 = P11 EXACT, new identical except s6 17->16).
- HOLDOUT seeds 1000-1003: 3/3 same (NEW=0). FRESH seeds 2000-2003:
  base=9/new=8, NEW=0 FIXED=1 (s2002-n100000-alphabet e09).
  V5b IMPROVES parity (2 baseline diffs healed: unconditional stores hit
  oracle's bytes where skip rules over-fired).
- Units: new+base x default+scalar rc=0 all 4 (vectors staged; no artifact).
- Sizes/pins unchanged (all corpus outputs byte-identical base-vs-new).

## 5. Timing (Air, protocol v2): SHIP — target +21.8% SEP, 0 slower

- SINGLE n=70 target (text-256k L9 enc, interleaved, load1 1.79, pin t0l0):
  base 34.78 (34.42-35.10) vs V5b 42.35 (42.17-42.57) MiB/s = +21.8%
  SEPARATED (V5b faster). Time: 7.19ms -> 5.90ms = -1.29ms = 25% of the
  5.24ms gap (best single-site win to date; P21 lazy = 20%).
- dense-60 L9 enc n=70: 3448us -> 2468us = 1.40x SEPARATED (-28.4%).
  Slope-win confirmed (span-heavy input wins most).
- Full matrix n=70 (3 corpus x 0159 x enc+dec): 2 SEPARATED (text L9 enc
  +23.1%, mixed L9 enc +22.2%, both V5b-faster), 22 OVERLAP, 0 slower.
  Dec cells all OVERLAP ~0 (enc-only change, as designed).
- Raw: air/remote/job23b/ (log + cmp22 + cmp-target/dense60/full + TSVs).

## 6. Mailbox + hazards + protocol

- Q1 CLOSED by ANSWER-p23mirror-1+ADD1 (cutoff corroborated EXACT, indep.
  plants; compute-gate redirect consumed). Q2 CLOSED by ANSWER-p23mirror-2
  (rep/n2 rules shared). Q/A 2/2 filed <=15min (01:05/01:17), answers
  re-checked <=15min cadence, all consumed pre-finalize.
- HINT-P23-STRATSHARE consumed (D-SCOPE + verdict aligns with routing).
- NEEDS honored: N1/N2 withdrawn moot (ADD1); N3 (sub-40 vs supra-40
  oracle-vs-port timing) CLOSED by job23a §2 (dense-20/39 vs 40/60).
- 3 hazards: quiet-wait (1.23/1.71 < 3) + cool-down 60s; quantum (dense
  cells ms-scale, no pinned arms); pipe-floor (in-process loopers/bench
  only for timing; spawn untimed, sizes via cmp).
- Local presmoke disclosed, never quoted (spawn-folded + loaded box).

## 8. Stack V5c+V5d (job23c GREEN, supersedes V5b-alone)

Same class (per-byte/per-call rule eval deleted, stores kept verbatim):
- V5c: flood3 drops kd/f3/ns/tc + w9, KEEPS pinned pos0 guard (s13/s16).
- V5d: direct3 drops kd/f3/ns/tc + f3skip redirect + w9.
- Deleted orphaned statics: veb_nostore/tctr/tc_skip + w9_prev_record
  (last callers gone; default-0 path unaffected — w9 calls were NULL-safe
  no-ops; w9-on/env bedding knobs excepted, documented in code).
- Census: all kd/f3/ns/tc fire 0 on text/mixed/d20/d60 all paths (q4probe);
  r==1..4 = env-only variants (default r==5); i4_tier = read-only mirror
  of slot_best (2nd cascade site, untouched).
- Gate: FULL 91->90 NEW=0 FIXED=1 (same s62) + holdout 3=3 + fresh 9->8
  (same s2002), units 4/4 rc=0, SMOKE-IDENT + ROUNDTRIP-OK, oracle-gate.
- Timing n=70: target 34.42->45.37 MiB/s = +31.8% SEP (7.26->5.51ms,
  -1.75ms = 33% of gap); dense-60 3449->2177us = 1.58x SEP (-37%);
  matrix 2 SEP-faster (text +31.9%, mixed +32.2%) + 22 OVERLAP, 0 slower.
- Raw: air/remote/job23c/. Killed blunt leg-drop (W-ladder: no-h1/h2/h3
  all DIV text/mixed; dense mostly IDENT) — fixed-cost 82->12ns gap stays
  OPEN for P24 (needs hit-provenance census, q5probe-shaped).

## 7. Closes banked (JOINTLY with memo arms)

1. Lazy strategy shared (cutoff 39|40 + duel-leg rules, 0 splits/296).
2. Duel cost ~7ns/take (~1.4%) — lazy-site perf gap closed as 0-actionable.
3. Length slope = whale (10.7 vs 0.93ns/B; text ~2.7ms = 52% of gap).
4. Span stores ARE read (no-span DIV; h1-mirror load-bearing on dense).
5. Span-window W<=512: reads local but prize ~0 (spans short).
6. Local oracle == Air oracle (24/24 gate vecs, sha 1e627ce5) => census
   transfers (no per-bed Air re-verify needed for bytes).
