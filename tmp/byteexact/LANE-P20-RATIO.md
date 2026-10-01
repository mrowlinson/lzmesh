# LANE-P20-RATIO (B-CONTENTRATIO + E1 + E6 + C-SLOPE; Air timing slot)

lane: p20-ratio (FRESH successor; dead lane 0 commits, staged /tmp/p20ratio harvested intact)
base: lanes/lane-4 @4953268d (tip verified, drift 0) | port/ UNTOUCHED (beds only, zero edits)
box: MacBookAir M1 8-core, clang 21, L1D 64K/L2 4M | pin taskpolicy-t0l0 both sides
evidence: tmp/p20ratio/ (raw n70 TSVs 10+10, smoke, probes .c, filed .txt/.tsv, corpora .bin, outputs .e09)

## 0. HEADLINE (read first — reframes the cell)

Pipe-gated text-256k enc L9: port 39.71 vs Apple-pipe 41.34 MiB/s = +4.1% SEPARATED n=70/70
(load 1.33-1.46, cmp_bed.py = cmp.py verdict math, repro EXACT locally).
TRUE in-process text gap: port 6296us vs oracle 1094us = 5.75x (same box, same harness,
byte-ident outputs). Pipe overhead ~4.3-5.0ms DWARFS the codec: the +4.1% SEP is a floor
artifact, not the whale. Corroboration x4: port n70 6296 vs shape256 6289 (0.1%);
orc shape256 1094 vs coldwarm-warm 1096 (0.2%); pipe-minus-inprocess overhead scales
with output bytes (27B->4.29ms, 79kB->4.96ms, 262kB->4.75ms + codec); host G1 same order.

## 1. B-CONTENTRATIO verdict: SPLIT — A1-CONFIRMED (rand/store) + TEXT = S1 parse-rate

In-process medians e09 256k, port vs oracle (ns, 11 batches, bytes IDENT 4/4):
text 6288666 vs 1093666 (5.75x) | rand 4829000 vs 331333 (14.57x)
zeros 82010 vs 142895 (0.57x, port FASTER) | period64 182880 vs 109340 (1.67x)
Oracle spread text:rand:zeros:period = 3.3x : 1 : 0.43x : 0.33x (text slowest, G3 confirmed
same-box: 7.7x/3.3x/10x vs host 5x/4x/10x). Port text:rand = 1.30x (narrower) BUT port
rand:zeros = 59x vs oracle 2.3x: port pays ~text-rate on incompressible input while
oracle short-circuits to ~zeros-rate. Rank order matches (text>rand>degenerate both).
- A1 store-short-circuit: CONFIRMED as TIMING cost (port R-emit ~text-rate; T4: port 1R
  ramp-95 4.99ms SLOWER than its own mixed ramp-94 3.28ms (+52%); oracle flat 334->339us).
  Outputs byte-ident, so never a missing decision (memo ANSWER-1 agrees).
- A2 degenerate single-block: DEAD (port zeros 82us < oracle 143us).
- A3 period fast path: DEAD as router (1.67x same order; p128 CLIFF below is timing-only).
- (c) in-COMP finder skip: FALSE via C-SLOPE (mine): time(w) @OFF=98304:
  port 6346/6325/6220/5568us, orc 1099/1091/1062/932us, w=1k/4k/16k/64k — BOTH FALL
  together, ratio flat 5.77/5.80/5.86/5.97x. No oracle-unique skip. Text anchor stable
  (port +0.4%, orc +0.1% vs harvest). Splice .e09 filed both sides (w64k orc 126719B =
  memo all-C number: same rand stream confirmed). Tags per w pending memo (Q4).
- TEXT-CELL ROUTE: pure S1 parse-rate (Branch-B mechanism) at MACRO scale (5.75x =
  ~20ns/B ~64c/B, not the 1-2c/B micro-whale sized from SEP). B-PARSESELF + counters
  + WORKSET-KNEE are the text beds. A1 is a second, separable whale (store path).

## 2. Bed log: raw medians + quantum check per arm (n70 pipe harness, L9, ns, n=70)

PORT (in-process): text-enc 6296000 (44 distinct, narrow +-0.5%) CLEAN GATE ARM;
text-dec 974000 (18) narrow; zeros-enc 82000 (3 distinct 81/82k) QUANTUM-PINNED;
zeros-dec 4-5k (2) floor; rand-enc 4839500 (46) narrow CLEAN; rand-dec 5-6k (2) floor;
period-enc 164000 (6) coarse-quantum NOTE: shape256 batched-loop resolves 183us (+11%
vs single-call 164us; method note, A3-dead robust either way); period-dec 15-16k floor.
ORACLE (pipe): text-enc 6047146 (70 distinct) GATE (codec+pipe); zeros-enc 4432063,
rand-enc 5082771, period-enc 4458041, all dec 2.3-4.0ms = PIPE FLOOR (hazard 2: NO-CLAIM
absolute; rank shape text>rand>zeros~=period MATCHES in-process rank — shape-only use).
Lift: shape256 inner reps (200x zeros, 50x period) resolve degenerate arms (zeros
82.01/81.99 med/min tight, period 182.9/182.8 tight). Hazard 1 honored, hazard 2 honored.

## 3. E1 SETUP-GATE: DEAD (port cheaper 13-45x at every tiny-n; no inversion on Air)

Air in-process reused-scratch, ns/call (5000/5000/2000/200 inner x11):
port e09 n=0/1/22/1000: 4/7/18/445; orc e09: 180/431/871/1905. All selectors monotonic
rising (e00: 16/253/639/1085; e01: 13/238/659/1120; e05: 179/405/838/1410) — host G4
n=0>n=1000 inversion NOT reproduced quiet (load 1.07) = NOISE (hazard 3 honored).
E1-ALLOC tiebreak: NULL-scratch/call e09 95/96/96us ~= G4 155us order -> G4's "fixed
cost" is the PROVISIONING path (alloc/init), not warm per-call (180ns). Warm text cell
compares reused-scratch only. Setup contributes NOTHING to the gap.

## 4. E6 SCRATCH-SIZE: vendor-rule KILLED, mapping stands; port sizes IDENTICAL

Air oracle: 323468/1372044/1388428/8728460 (dec 65536) = host EXACT. F6 +16384 vendor
skew dead; mapping-theory re-derive owed memo-side (Q5). Port: same 4 numbers EXACT.

## 5. T3/T4/T5 (harvested, committed raw)

T3 period-p slope: port p8/16/32/64 164/164/183/183us CLIFFS 3.6x at p128 (592us, flat
~590 to p4096); oracle flat 142-146us all p (B-EXTENDCOST PREDICT confirmed). Outputs
IDENT all p (36/49/65/97/161/289, 1C, saturate p>=256). Distance-gated slow path d>=128
timing-only. Q3 OPEN (text distance census — if text matches sit >=128, suspect S1-cost).
T4 flip timing @94/95: above (A1 exhibit). T5 cold/warm 5 procs: port cold_first
7.4-12.7ms warm 6.3ms premium ~1.1ms; orc 1.81/1.10 premium ~0.71ms. E2 KILL-condition
met numerically (1.1>=0.71) but RE-SCOPED: identical 8.7MB scratch both sides -> cannot
be dead-pages-beyond-oracle; touch-pattern or cold-cache on slower parse. E2 OPEN,
narrowed; WORKSET-KNEE resolves (S2). Cold never enters warm-loop gate either way.

## 6. Mailbox + NEEDS ledger

Consumed: HINT-P20-CONTENTRATIO/ENCSTRUCT-BETS/PARSESELF-SITES/DIRTY-ENCSTRUCT/DIRTY-SCALE,
RATIO-SHAPE, ANSWER-p20ratio-1/2. Filed: Q4 (C-SLOPE tags @1k/4k/16k + T4 exhibit),
Q5 (E6 re-derive + G4 provisioning note). Q3 (p128 text census) OPEN — re-checked
answers/ before finalize: no ANSWER-3 yet. Memo NEEDS all HONORED: T1 medians+quantum
(sec 1-2), E1 floor (sec 3), T3 slope (sec 5), T5 premium (sec 5), C-SLOPE medians (sec 1),
E6 (sec 4). Q4 tag-half owed back by memo successor.

## 7. Hazard + protocol compliance

Timer-quantum: logged per arm (sec 2), degenerate lifted via inner reps. Pipe-floor:
NO-CLAIM on all oracle degenerate arms (only text-cell gate + rank-shape claimed).
n=0 inversion: re-ran quiet, absent -> noise. Protocol v2: 1 gated smoke (rc=0 both,
smoke-*/ committed) + SINGLE n=70 (RUNS=10 REPS=7, back-to-back P19-fold pattern);
run_gated.sh + cmp verdict math ONLY; cool-down between harvest session (load<=1.18)
and C-SLOPE session (load 0.96-1.04, text anchor stable). Raw TSVs committed.
