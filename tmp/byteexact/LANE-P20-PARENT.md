# LANE-P20-PARENT (parent landing report, Thu Oct 01 2026)

## Wave verdict: PROGRESS, landed — SPLIT, NO SHIP

P20 ships nothing: evidence-only wave, port/ untouched.
B-CONTENTRATIO verdict SPLIT: A1-CONFIRMED (store
short-circuit = TIMING cost, separable whale) + TEXT = S1
parse-rate at MACRO scale (Branch-B mechanism). lane-4:
4953268d -> 89bc8e50 (FF) incl. this report. Q/A 5/5
filed (QUESTION-1..5 + ANSWER-1..5, ANSWER-2 cmp-verified).

## Gate reframe (the wave's main result)

Pipe-gated text-256k enc L9: port 39.71 vs Apple-pipe 41.34
MiB/s = +4.1% SEPARATED n=70/70 — FLOOR ARTIFACT, not the
whale. TRUE in-process text gap: port 6296us vs oracle
1094us = 5.75x (same box, same harness, byte-ident outputs).
Pipe overhead ~4.3-5.0ms DWARFS the codec. Corroboration x4:
port n70 6296 vs shape256 6289 (0.1%); orc shape256 1094 vs
coldwarm-warm 1096 (0.2%); overhead scales with output bytes
(27B->4.29ms, 79kB->4.96ms, 262kB->4.75ms + codec); host G1
same order. Text cell re-sized: 5.75x = ~20ns/B ~64c/B, not
the 1-2c/B micro-whale sized from SEP.

## Ship/hold (parent decisions, autonomous)

- SHIP nothing in port/ (merge tip port/ == base EXACT,
  diff 0 lines; all three p20 branches port-clean
  pre-merge, merges additive-only, 0 conflicts).
- 8 closes banked (first-hand Air beds, all builds fresh):
  1. A1 store-short-circuit CONFIRMED as TIMING cost (port
     R-emit ~text-rate; T4: port 1R ramp-95 4.99ms SLOWER
     than own mixed ramp-94 3.28ms (+52%); oracle flat
     334->339us; outputs byte-ident, never a missing
     decision). Separable second whale.
  2. A2 degenerate single-block DEAD (port zeros 82us <
     oracle 143us — port FASTER).
  3. A3 period fast-path DEAD as router (1.67x same order;
     p128 CLIFF timing-only, distance-gated d>=128).
  4. (a) whole-input pre-scan DEAD (mixed R+C outputs both
     sides on spliced inputs; (b) CONFIRMED both sides).
  5. (c) in-COMP finder skip FALSE via C-SLOPE (time(w)
     @OFF=98304: port 6346/6325/6220/5568us, orc
     1099/1091/1062/932us, w=1k/4k/16k/64k — BOTH FALL,
     ratio flat 5.77/5.80/5.86/5.97x; no oracle-unique skip).
  6. E1 setup-gate DEAD (port cheaper 13-45x at every
     tiny-n; n=0/1/22/1000 port 4/7/18/445ns vs orc
     180/431/871/1905ns; setup contributes NOTHING).
  7. E6 F6-vendor-rule KILLED (Air oracle
     323468/1372044/1388428/8728460 EXACT = host; port same
     4 numbers EXACT; mapping re-derive owed memo-side).
  8. G4 n=0>n=1000 inversion = NOISE (not reproduced quiet
     load 1.07; all selectors monotonic rising; "fixed
     cost" = PROVISIONING path 95/96us, not warm 180ns).
- OPEN / narrowed: E2 re-scoped (kill-condition met
  numerically 1.1>=0.71ms but identical 8.7MB scratch both
  sides -> touch-pattern or cold-cache, not dead-pages;
  WORKSET-KNEE resolves); Q4 tag-half + E6 re-derive owed
  back by memo successor; Q3 answered (cliff 64|65 SHAPE
  switch, text ge128 93.8%).
- Route-slot failure noted: original p20-ratio lane died
  (0 commits); FRESH successor harvested staged /tmp/p20ratio
  intact and filed LANE-P20-RATIO. No evidence lost; mailbox
  protocol held (Q filed before give-up, answers/ re-checked
  before finalize — ANSWER-3 arrived post-finalize, filed
  via memo1 merge).

## Merges landed (evidence additive, 0 conflicts)

- lanes/p20-ratio @ d05c65ef: B-CONTENTRATIO split + E1/E6/
  C-SLOPE (tmp/p20ratio 112 files, raw n70 TSVs 10+10).
- lanes/p20-memo1 @ 60a0eb07: ANSWER-1/3/4/5 + HINT-P20-
  RATIO-SHAPE + probe beds (mkinstr, q3/4/5bed, ocount).
- lanes/p20-memo @ a2d95e2c: structural bets (contentratio/
  parseself/encstruct hints).
- Filing gap closed: ANSWER-p20ratio-2 + QUESTION-p20ratio-
  1..5 copied from main tmp/, cmp-verified byte-identical.

## NEXT = P21 B-PARSESELF text beds

Text cell is pure S1 parse-rate at 5.75x macro scale.
P21: B-PARSESELF + counters + WORKSET-KNEE beds on text-256k
in-process (never pipe-gated); memo owes Q4 tags + E6
mapping re-derive. A1 store-path is the separable second
target after text parses.
