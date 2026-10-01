# LANE-P21-PARSE (Branch B text beds: counters + KNEE + PARSESELF split; Air slot)

lane: p21-parse | base: lanes/lane-4 @6969fb9c (tip verified, drift 0)
port/ UNTOUCHED (beds only: instrumented COPIES + timing variants, zero edits)
box: MacBookAir M1 4P+4E, clang 21, pin taskpolicy-t0l0 all timed arms
evidence: tmp/p21parse/ (bed .c/.py/.sh, air/*.log/*.tsv/*.e09, filed below)

## 0. HEADLINE: NO SHIP — L9-increment 56% attributed, not minimally fixable

Cell anchor (knee, 9/9 IDENT, .e09s = P20 blobs byte-exact both sides):
port 6340333ns vs orc 1096000ns = gap 5244333ns (5.24ms, 5.79x).
e05 same input: port 3320666 vs orc 1012000 (3.28x, IDENT 79704B).
gap(L9)-gap(L5) = 5244333-2308666 = 2936us = 56% of gap = L9-ONLY increment
(port pays +3019 going L5->L9, oracle +84). Sub-splits (same-box, pinned):
lazy-peek 1037us (20%, Vnolazy), table-init delta ~160 (3%, micro2),
residual L9 machinery (i5/flood/T4/YF/visited/h1-store/score) ~1739 (33%).
L5-shared gap 2309us (44%): cascade+store+emit both levels share.
Largest REMOVABLE single site = lazy 20% < 50% bar; lazy + all L9 machinery
byte-load-bearing (E3/YF/T4 lanes) -> no minimal byte-identical fix exists.
Fix bar (>=50% site + counters proof) NOT met -> NO SHIP. Route P22:
faster-equivalent lazy (Q2 margins pending) + L9 store-path diet.

## 1. Counters glance FIRST (E5/S5 kill-or-revive; S1/S3 sizing)

PMU INFEASIBLE on Air (probed, evidence in job1 session): xctrace needs full
Xcode (CLT only), powermetrics/kpc need root. Substitute (no timing needed):
software op census (mkcount.py, COPY of enc, gates 3/3 bytes IDENT) + hash
micro + disasm glance. Census Air==local EXACT all 4 arms (determinism x-check).
- E5 64-bit hash: DEAD. h1-h3 delta 0.03ns/op (2.747 vs 2.717, micro.tsv)
  x ~144k mults (s1+s2+i5d) = ~4us = 0.08% of gap. Present but weightless.
- S5: DEAD. crc32 x0 in enc disasm; mul-x 81 sites (sized dead above).
- S1 shape: NO chain walk (single-slot cascade; W9 steps 0 confirmed).
  text e09: pos 32620 (12.4% visited, 87.6% take-skipped zero-probe),
  rep 91157 (=P20), s1/s2/s3 64427/15620/3751 (=83798 legs, =memo EXACT),
  s1h/s2h 48807/11869 (=P20 h1/h2), s3h 3122 (h3 takes 2907 + 215 loss/YF
  declines), heq 64689 pass 98.8%, i5d 64475 (L9 stores ALL via i5_direct;
  g6_store 0 on L9 vs 262148 on L5 — store paths differ structurally),
  lazy1r/lazy1h 31948 (98% of pos!), lazy2 26589 (82%). ~193ns/parse-pos
  (~617c/pos); oracle 13.4c/B vs port 76.8c/B.
- S3-full: dead (P20). S3-partial (lazy re-eval ~3x best-evals/pos): REAL,
  sized by Vnolazy = 1037us (20%) — contributor, not whale.
- EXTEND exonerated by counts (ext ~134kB compared, 0.5 B/B) AND ablation
  (Vnoext +988us SLOWER: shorter takes -> more positions; extend is a net
  optimization, untouchable). h1 leg likewise (Vnoh1 +668us, +7026B).
- Memo ANSWER-p21parse-1 reconciled: legs/h1/h2/rep EXACT; ladder CLOSED
  (text = 1 build/1 attempt — ladder never enters text cell); open micro:
  heq 64689 vs memo 64586 (d103, 0.16%), s1 vs slot d7 (0.01%) — noted.

## 2. B-WORKSET-KNEE: S2 DEAD either way (no knee; E2-warm dead)

ns/B port: 44.6/41.0/38.4/29.9/27.9/26.4/25.5/24.7/24.2 (4k->256k);
orc: 6.0/5.1/4.9/5.5/5.2/4.8/4.6/4.3/4.2; ratio 7.4/8.1/7.8/5.4/5.3/5.4/
5.5/5.7/5.8x. Port ns/B FALLS 46% (fixed/table costs amortize; table scales
with n per ANSWER-5); ratio FLAT 5.3-5.8x for n>=32k. No upward knee 4k->256k
-> S2 footprint-whale DEAD. Gap = constant ~5.5x op-rate for n>=32k (S1-rate,
not footprint). E2 warm-loop DEAD (cold premium = provisioning; T5 1.1/0.71
re-scoped out of warm loop; micro2 calloc5n 19us = 0.4%).
Bonus: 196608 -> 59667B BOTH sides IDENT resolves P20 "59667 matches neither"
(step-500 grid missed n=196608; non-blocking transcription note).

## 3. B-PARSESELF split (ablations V0..Vnoh1, pinned, text e09, NON-GATE)

V0 6285333 (control IDENT 79169, -0.9% vs knee anchor: session stable).
Vnorep 5959333 (-326, 6.2%, out 78893); Vnolazy 5248333 (-1037, 19.8%, +261B);
Vnoext 7272000 (+988 SLOWER); Vnoh1 6953333 (+668 SLOWER, +7026B).
Removables (standalone deltas, NOT additive — ablation-interaction caveat):
lazy 20% + rep 6% + table-init 4% (micro2 memset-8M 186us + calloc 19us)
~= 30%; residual ~70% = core per-query slot/i5 machinery + L5-shared 44%.
Text-only-wins corollary honored (all timing text; rand/zeros controls only:
rand splitmix 4844/332us = 14.6x IDENT 262150B, reproduces P20 14.57x on a
DIFFERENT stream — A1 robust).

## 4. Zeros-oracle anomaly: RESOLVED as scratch-state (A2 substance stands)

knee orc-zeros 61.7us vs P20 142.9us vs zrev 138.8/141.8us (both orders,
file+calloc). 5-arm triangulation: P20 shape256 mallocs scratch PER FILE
(port-zeros SHAPE path doesn't warm it -> orc-zeros cold -> ~140);
my knee mallocs ONCE (orc-text arms warmed it -> orc-zeros hot -> ~62);
zrev scratch-once but orc arms 1st/2nd (cold -> ~140). 5/5 fit: oracle
zeros carries ~80us first-use premium; port zeros 82us cold==hot (SHAPE
path scratch-free). A2-dead SUBSTANCE strengthened (port zeros path leaner);
"port FASTER" phrasing now cold/warm-qualified (0.57x cold, 1.33x warm).
Text cell unaffected. Mechanism inferred from triangulation, not re-bedded.

## 5. Memo NEEDS reconciliation (HINT-P21-PARSESELF sec 7)

M1: verified (port parse-attrib 6258/6340 = 98.7%; orc 956/1096 = 87.2%
cold-scratch; matches memo sec 2). Period cross-check NOT run (no period
file on Air; zeros + P20 precedent suffice — open micro-item).
M2 phase table: delivered via ABLATION (method substitution: per-pos
clock_gettime ~20-40ns x 123k evals = 2.5-5ms = 40-80% distortion; removal
is the sound method) + subtraction bounds (sec 1-3).
M3 counters: PMU infeasible (probe evidence sec 1); substitutes delivered
(census Air==local exact, hash micro, disasm glance). S1-cache vs S1-compute
split: no PMU -> unresolved at L1D-miss/B level; S1 site named structurally
(per-query slot/i5/lazy mix, sec 1) + L9-increment timed (sec 0).
KNEE curve + per-session anchors: delivered (sec 2; job1 6340, job2-V0 6285).

## 6. Mailbox + hazards + protocol

Q1 (finder census + ladder) CLOSED by ANSWER-p21parse-1 (legs/h1/h2/rep EXACT,
ladder rule, W9-0, ext shape). Q2 (lazy-duel outcomes + visited fracs) OPEN —
re-checked answers/ before finalize (no ANSWER-2 yet; P22 consumer).
Quiet: load 1.3-1.8 all sessions, backupd idle (Running=0), med/min tight
(+-0.05% text arms). Timer-quantum: reps scaled per n (192->3), degenerate
lifted (200x). Pipe-floor: n/a (all in-process). n=11 medians (P20 shape256
pattern for attribution; n=70 reserved for ship-gate, untriggered).
3 hazards honored. Text-only-wins corollary honored.
