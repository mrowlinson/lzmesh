# ANSWER-p25diet-1 (predicate-hunt + shadow scope over 624 readers: KILL stands)

VERDICT: no viable separator; PINCELLS NO-SAFE-TRIM stands, upgraded to
structural. Sole exact-safe rule R1 (skip-iff-nbytes<46): predicted DIV 0
EXACT, savings 0.217% corpus / 0% on text-256k target = diet-vacuous.
Every material rule predicts DIV>>0. Recommend NO trim, no N1 gate to fire.

BEDS: tmp/p25memo2/{q1feat,q1drill,q1edge,q1edge2,q1edge3,q1r0,q1parse,q1rule.py,
q1feat.tsv,q1peek.tsv(624),q1served.tsv(2345),q1duel0.tsv,q1parse.tsv} on
lanes/p25-memo2 (own probe build from base port sources; sweepA/pins consumed,
never re-derived). GATES: probe==cli IDENT 624/624; Tier-B cross-check EXACT
(3/3 pilot cells incl s2002 shadow); diet-lane independent 624/624 agree
(146db376) corroborates.
COUNTS-ONLY, LOCAL, zero timing, no Air.

## (a) Feature table: DIV399 vs BEN225 (consumed sweepA + full-624 drills)

| feature | DIV 399 | BEN 225 |
| pattern | textlike 199 / alphabet 175 / sparse 25 | sparse 88 / alphabet 93 / textlike 44 |
| nbytes | 46..262144 p50 16384 | 18..262144 p50 63 |
| hit4>0 / ==0 | 397 / 2 | 132 / 93 |
| rd4 sum / st4 sum / takes | 3658 / 5692488 / 2037906 | 436 / 60510 / 110281 |
| duel lazy/r0h/hh/r0w/hw/n2w | 1928099/88311/1642756/29544/293264/1944 | 43246/29551/38926/23759/1165/916 |
| tc eval/skip/fire, skiprate | 1928099/30509/1897496, 1.6% | 43246/22976/20170, 53.1% |
| knob shape cur-only/both/chal-only | 273 / 108 / 18 | — |
| dec takes==0 (full-STORE out) | 1 (s76) | 114 |

Per-pattern: alphabet/textlike DIV-vs-BEN split on scale (DIV p50 nbytes 9999
vs BEN ~50; DIV tc-skip ~0.5% vs BEN ~0.6% — same); sparse DIV-vs-BEN nearly
identical in duel/tc (skiprate 75.5%/72.5%, r0w-dominated) — only hit4
(DIV 25/25 vs BEN 22/88) and nbytes (DIV min 32768 vs BEN min 512) separate.
Pattern labels are NOT input-legible (corpus tags); nbytes is the only
input-legible scalar. No threshold separates: BEN max 262144 >> DIV min 46.
Full-scale served-take signature (2342 DIV takes; Tier-B sample corrected):
sel 4/5/6/7 = 1823/479/14/26 (sel-6 NEW at full scale), legs h1/h2/h3 =
1755/206/381, wdist 2..304 p50 8 (40 >19; prior 35 was sample cap), wlen
3..214 p50 7. Served-q duel: curwin 2004 / hwin 333 / r0win 5; cdist 1..122098
p50 111, 2114/2342 >19 (store-time cdist decoupled from take outcome).

## (b) Shadow scope (parse-level, all 624; dec==parse on 397/399 DIV)

DIV 399 = 395 served-shape + 2 TRUE shadow + 2 clobber-block:
- served-shape 395: 394 dec-served>0 (2342 takes) + s76 parse-served 2
  (dec 0 via STORE-vs-COMP cost-flip: 10 parse takes lose costing, out 64B
  STORE vs nopeek 59B COMP — single-query clobber at m=32 amplifies to a
  block-level flip).
- TRUE shadow 2 (parse-served==0, hit4>0, first-diff confirmed):
  s2002-n1025 (duel-diversion: PEEK win@41 loses duel to (19,20), carry path
  skips J4; NOPEEK J4-backext from 42 reclaims (41,20,20));
  s32-n1025 (slot-clobber: PEEK (3,4) overwrites h3-SPAN (4,34); revealed
  (4,34) beats challenger (5,110) in duel math, clobbered (3,4) loses).
  All 5 ex-served==0 DIV are nc-DIV/cw-IDENT (cur-win stores carry it).
- clobber-block 2 (hit4==0): s09-n16384, s26-n32768. PEEK value overwrites a
  productive FLOOD value then FAILS head-match itself (query MISS, zero
  PEEK wins); removal reveals FLOOD (3,1708)/(3,1677) → LIT↔match flip.
  (s28-n9999 partial-STORE: 13 rejected takes all FLOOD, parse-served ==
  dec-served == 1 — ordinary served DIV, first-diff take#319.)
BEN 225 = 3 served + 129 benign win-loss + 93 missread:
- served 3 (s21-n16384, s23-n129, s57-n65536): J4-RESCUED. NOPEEK misses the
  slot (no W@m, w9win=0, r0have=0 — rep/w9/r0 paths all excluded by
  counter), then J4 back-extends next-pos match over the LIT → byte-identical
  token (relax-bit smoking gun: NOPEEK W@m+1 relax=0 current-query vs base
  relax=1 challenger-eval). Coincidence ≠ load-bearing: 3/397 served-shape
  cells rescued.
- win-loss 129 (hit4>0, served==0, IDENT): 92 full-STORE (parse discarded,
  doubly harmless) + 37 COMP (duel/gate losses converge).
- missread 93 (hit4==0): 22 STORE + 71 COMP.
DIV<=>served holds 617/624 (98.9%); 7 exceptions fully dissected (4+3).

## (c) Narrowest rule + predicted DIV (shadow-aware, not duel-outcome)

R1 cell-level skip-iff-nbytes<T — EXACT (each cell gets full-keep or
full-skip, both measured; inherits verdicts with no model):

| T | predDIV | e09 cells<T | saved st4 / 5850012 |
| 30 / 46 / 47 / 50 / 63 / 1000 | 0 / 0 / 1 / 3 / 13 / 86 | 6375/10625/10795/11305/13515/14790 | 0.08 / 0.22 / 0.23 / 0.27 / 0.49 / 0.94% |

Narrowest viable: T=46 (DIV min n=46 s04-n46): predDIV 0 EXACT, saves 0.217%
corpus-wide and 0% on the text-256k target (n=262144 kept). Safe but
diet-vacuous. Corpus-bound caveat (non-corpus n<46 unmeasured).
R2 per-entry keep-iff-cdist≤K (central served-q model; J4-rescue biases over,
cost-flip/clobber-lift biases under): K=19 → 354 (349+5); K=35 → 320;
K=102 → 274; K=588 → 165; K=122098(max) → 0 vacuous. TC's own threshold
kills 354 — dead.
R3 one-liners (same model): keep-iff-hhave → 42; keep-iff-r0have → 374;
keep-iff-curwin (BANNED, calibration) → 131 (338 chal-win served takes —
outcome-conditioning dead at full scale).
Structural KILL: PEEK stores CLOBBER hash slots (same-slot productive value
overwritten; cascade diverted; verified direct: s32 h3-SPAN→PEEK,
s09/s26 FLOOD→miss, s76 LAZYPRE→PEEK). Clobber topology (which slots,
which values) is hash-state, invisible pre-encode ⟹ no input-legible
predicate can preserve it. Single-query flips amplify via duel/carry/J4
(s2002) and costing (s76 STORE-flip). Per-entry trims are ungateable by
analysis — any variant needs the N1 FULL gate; none is recommended.

## NEEDS

N1 MOOT (diet lane killed family, no variant — 146db376; my 624-cell drill
matrix corroborates). N2/N3' stand (no Air). Staged: per-take J4-rescue
frequency among DIV-served (difflib; unrun — ask if wanted); Q2 asks (s47
5th near-rep, guard-hook audit, SPAN prize) in progress this wave.
