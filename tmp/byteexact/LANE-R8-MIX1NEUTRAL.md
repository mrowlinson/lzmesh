# LANE-R8-MIX1NEUTRAL (S23: cure mix1push L5 regression; SHIP try-3)

- Base: lanes/lane-4 @22665c5d8. rev-parse match, drift 0.
- Branch: lanes/r8-mix1neutral (local-only). Cell: mixed L1 enc.
- Verdict: SHIP-CANDIDATE try-3 (mixed-L1 +7.4/+7.8 SEP x2 incl
  mirror, L5s OV-or-better x2, 0 slower, 18800 DIV=0, units
  1076/0 x2, smoke PASS). try-2 also green (+6.8, alternate).
  try-1 priced insufficient (+4.1 below bar, L5 -1.3 uncured).

## 0. Attribution (E2 L5 -1.4 = redispatch order, not bloat)

- E2 bloats inlined u37_parse mega-function +2024B (53188->55212,
  nm; all best/store/catchup single-caller => flattened).
- try-1 (mx_r0+nowin noinline, EOF): u37_parse -960B vs base
  (52228), gcov taken -17.68% E2-IDENT. Air: L1 +4.1 SEP
  (call cost -2.6pts, unaffordable), L5 -1.3 OV point-unchanged.
  => bloat INNOCENT, noinline DEAD.
- try-2 (stock order rep-first, rep_r0 elided, mx inline):
  L5 executed path = stock op-for-op. Air: L1 +6.8 SEP,
  mixed-L5 -0.3 OV / text-L5 -0.1 OV. => ORDER was the mover.
- try-3 (try-2 + dehoist to stock loop shape, D1 kept): loops
  dead at L1-nowin (gcov taken IDENT try-2: 857480298).
  Air: L1 +7.4 SEP / +7.8 mirror SEP, L5 -0.2/+0.1 OV x2.
- L1-neutral proof chain (gcov taken, 200rep mixL1): base
  1022647827, E2/try-1 841867623 (-17.68%), try-2/try-3
  857480298 (-16.15%, rep-loop +1.53pp).

## 1. Built (port/src/lzmesh_enc.c; try-3 = tip)

- try-1 @f489b36a4: noinline extraction (E2 logic verbatim).
- try-2 @1885c9e81: stockorder + rep_r0 elision.
- try-3 @TIP: try-2 + span/gap dehoist (D1/nobin/nowin/mx kept).
- SHAs: enc t1 cf1da579 / t2 2d1d5222 / t3 0cd1b97a.
  base blob ac44f320, dec 5fa2dea5 (match R7 pins).

## 2. Byte gate (LOCAL; base CLI ce084c77 deterministic x2)

- try-1/2/3 each: FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 =
  18800 DIV=0; NOWIN0 12784/0; units 1076/0 x2 (xfail=2 pre);
  smoke PASS (main oracle_probe).
- NOTE: /tmp/r8base foreign-rebuilt once mid-lane (04:55, same
  source ac44f320, diff flags); gates ran vs behavior-base
  (DIV=0 + 0 RC errors throughout); restored + verified
  ce084c77 deterministic after. Cov trees untouched (md5s PIN).

## 3. Timing prescreen (Air M1, Air-built, gated A/B 951 n=25)

- Builds: clang 21.0.0; warn 0/0 all; corpus 3/3 OK; base bin
  9d9051e9 BIT-IDENTICAL across rebuilds; t2 4c780006,
  t3 (see job log); load1 1.12-1.35; Backblaze idle 0.4%;
  pin taskpolicy-t0l0 uniform; EGATED=0.
- ab1 (try-1): mixed-L1 +4.1 SEP (below bar); mixed-L5 -1.3
  OV; text-L5 -1.2 OV; text-L9 +1.2 SEP. 2/16.
- ab2 (try-2): mixed-L1 +6.8 SEP (117.04 -> 125.00);
  mixed-L5 -0.3 OV; text-L5 -0.1 OV; text-L9 +3.0 SEP. 2/16.
- ab3 (try-3): mixed-L1 +7.4 SEP (116.93 -> 125.63);
  mixed-L5 -0.2 OV; text-L5 +0.1 OV; text-L9 +3.3 SEP. 2/16.
- ab4 (try-3 MIRROR, swapped bins): mixed-L1 +7.8 SEP;
  mixed-L5 -0.2 OV; text-L5 +0.1 OV; text-L9 +3.6 SEP.
  Order-bias EXCLUDED. 2/16.
- Base corroborated vs R7/matrix (text-L5 86.09 EXACT ab1,
  mixed-L5 -0.2..-0.1%, mixed-L1 +0.3..+0.8% session drift;
  interleaved A/B => uplifts valid).
- 0 SEP-slower in ab2/ab3/ab4 (all SEPs opt-faster).
- Local cmp recompute from pulled TSVs: EXACT x4.

## 4. Ship (try-3)

- Meets all: NEW=0, parity x2, 0 slower (L5 OV-or-better x2
  runs), mixed-L1 +7.4/+7.8 SEP >= 5.
- try-2 kept as alternate (same prize class, hoist variant).
- Parent gate: full matrix will re-verify (bins rebuildable
  from tip source; base 9d9051e9 reproducible).

## 5. Mailbox

- No QUESTION filed (never blocked on missing info).
- ANSWER-r6-mix1-1 + HINT-R6-L1VIRGIN consumed (D-item proofs).
- answers/ re-checked at land: nothing for this lane.

## 6. Files (this branch; local-only, never push)

- port/src/lzmesh_enc.c @TIP (try-3) + this LANE.
- tmp/r8mix1neutral/{prescreen_full.py,{full,hold,fresh,nowin0},
  t2/{...},t3/{...},units-*.log,prescreen/{ab1..ab4/GATE.log+
  bbase+bnew TSVs, cmp1..4.txt, build-*.log, job-ab1.log}}.
- Scratch NOT committed (/tmp/r8base /tmp/r8cov* /tmp/r8pmu
  /tmp/r8size). Air outputs surgical-rm'd; remote tree left
  at pushed tip source, artifacts removed.
