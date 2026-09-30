# LANE-P15-PARSE (p15-parse; base 2bcd907d; P0 SHIP)

STYLE: caveman. wall: black-box + own-source only.

## 0. verdicts (numbers first)

- SHIP P0 (F1 fixpoint no-op skip): n=70 9 SEP all faster, 0
  slower, 15 OVERLAP. Enc: text-L1 +43.2/L5 +47.4/L9 +63.4,
  mixed-L1 +40.9/L5 +58.0/L9 +74.9 (all SEP). Gap: text-L1/L5 +
  mixed-L9 SHUT (port now higher); whale text-L9 +117% -> +33%.
  Text-dec L1/L5/L9 +1.8-2.4 SEP (layout artifact, enc-ident
  inputs; observed, not claimed).
- Census (Air, bed port_cli, NO oracle): FULL 9588 + hold 2256 +
  fresh 2256 = 14100 rows. P0 precision 100%: 156 fires, 156 ok,
  0 violations (incl all 16 real-work rows where takes differ: P0
  correctly silent). e01 exact (fires == ident 50/50); e05/e09
  silent-but-ident 88 rows = P1 headroom (routed close).
- KILLS: E1 est-stash MOOT post-S1 (1 build now; bench est-calls 0/6;
  FULL est only on small cells) — memo-concurred. Slot micro (hashes
  1-mult, head_eq word-cmp, extend NEON'd: floor reached). s2/L1
  (gap +5%, L1-only 437k links out of scope). J4 (hits <=368/enc).
  L5 g6-fuse NOT released (memo V2-inheritance stands, no bed).
  Store-side verify: tree-identical to p14 kills (no re-bed).
- PARK: E3 decline-stash (S1 slow-path bench rate 0, p14 B3 stands;
  P0 doesn't touch TRY arms). S2 want-chain (memo <=6% park stands;
  pack ~10% e01 datum noted: u27 pack-side theirs, h6 4-5% below
  10% bar alone; e01 gap +5% anyway — no re-bed).
- Gates: FULL base 91 = p14 exactly (0/0/17/13/24/11/17/9); new TBD
  sec5. Units 44 suites fail=0 x2 (default RC=0 + scalar RC=0).
- Timing: SECOND slot (after pack slot-done). TBD sec6.

## 1. backlog remainder triage (vs lane-4 @2bcd907d; commits verified)

- SHIPPED (skip): W1 (84bc4605), W2 PGO (Makefile pgo target present),
  W3 (f0b863be + 44e07923 C2 u64), W4 (a9bc1c58), W5 (3409482b),
  W6 (21d970c0), W8 (bd76c0a4), W9 (44e07923), W11 (3fd0046c
  rank-only; fe50ef56 micro reverted L9-slower), W12-shape (40aca35d
  x8), W16 (~0 CLOSED), P11-A (126c1448), P11-C1 (c6ad8923),
  P10-tabinit (a6721976), D5c (e065e708), S1 (507b2e18).
- HELD (skip): W7 owned (no cache in tree: 3 raw call sites),
  B2a/B2b (c312cf90 revert, byte-ident NOISE), s3/H2 (dead).
- KILLED (skip): W14-fusion (930aa496 tree=base, V1/V2 SEP slower),
  W20-full (D5a -17.7% in e065e708), F1/F2/F3 store-fuse (0 commits;
  ANSWER-p14-f2sites-1 + ANSWER-p13-spanfuse-1 ledger stands;
  tree-identical => verdicts transfer, no re-bed).
- ROUTED p15-close (TRIAGE, no touch): W10 hist, W13 replay,
  W14-remainder, W20-remainder, W9-row (B2 census), qlink (~1-2%),
  tc_skip, P1-fine (30 silent-ident FULL rows exhibited in Q-1).
- This lane: P0 (M1) + E1/slot/s2/J4 kills + 2 Qs filed.

## 2. fresh profile (Air, base, sample 18s/cell, 8.2-9.7k samples)

- enc-e01 tx/mx: parse-self 36/36, s2 12/15, split 11/4, probe 7/5,
  h6 5/4, u27 5/5, huf-tot 16/22, extend 3/3.
- enc-e05 tx/mx: parse-self 26/22, k2_drain 19/17, slot_best 17/25,
  split 9/5, probe 5/3, u27 4/4, extend 4/3, huf-tot 12/16.
- enc-e09 tx/mx: parse-self 35/36, catchup 26/25, slot_best 14/12,
  memset 5/5, i5_direct 4/7, split 3/2, extend 2/1, huf-tot 5/7.
- u37_build = 89-97% of encode (single build post-S1). Parse-phase
  (parse+query+drain/catchup) ~= 85% of build on gap cells.
- Raw: prof/*.sample + parsed tables (evidence dir).

## 3. beds (Air; rig: bed_patch.py counters-only + census.py)

- B0 bench-6 census (bed==base bytes 6/6 IDENT): parse=2/enc,
  F1 fires 6/6, takeid 6/6, est=0/6. slot: h1-win 92-99% tx
  (extends ~= wins: verify+extend floor). s2 L1: links 0.4-0.8/call.
  k2 L5: span 7-18 stores/take, win2 0-5%. catch L9: span 7.2/call,
  catchl1=0 (L1 legs dead). J4 hits <=368. lazy: 98% tx L5/L9, 0 L1.
- B-M1a FULL census (bed v1 strict + v2 P0, 14100 rows, 0 viol):
  strict==P0 fires everywhere (156; interior-cut delta 0). e01 P0
  exact (50 fires == 50 idents). 16 real-work rows all P0-silent.
  30 FULL silent-but-ident rows (*-random e05/e09, cutnz=2) = P1.
- B-M1b overhead: P0 walk O(ntok+h3n); measured via A/B (skip
  dominates: parse halved on firing inputs).
- E1: est-calls bench 0/6, FULL 7157/9588 (small cells only) +
  post-S1 single-build => MOOT (kill, memo-concurred).
- Files: bed_patch.py, census.py, census2-*.tsv (pulled), bed logs.

## 4. implementation (commit 8d4a10c1; +114, 1 file)

- p15_p0_fire (toks replay + two-pointer over it0 cuts; L1 uses
  rich-only l1cuts as passed to parse; L5/L9 walk h3b offs, no
  malloc). Fires => skip it-loop (conv=1 path): L5/L1 keep takes +
  h3b (same split pass => h3b2==h3b1); L9 runs split pass 2, adopts
  iff offs agree (exact it0-conv motion), else full loop.
- toks0 kept in place (fail-safe + f1=0-on-alloc-fail paths exact).
  All malloc-fail shapes fall through to the stock loop. O(1)
  branches/encode + O(ntok) walk on F1-eligible builds only.
- Proof (memo's, verified first-hand): cuts touch parse at exactly
  2 sites (S-reset :12857, S-trunc :13144, grep-verified); invariant
  litrun==pos-last_end; P0 => both sites dead => takes2==takes1.
  S-trunc straddle argument re-derived in lane notes (sec7).

## 5. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5 both venues)

- FULL: base 91 (0/0/17/13/24/11/17/9 = p14 exactly), new 91 same
  shards; cmp-batt NEW=0 FIXED=0 (per-cell identical).
- Holdout (seeds 1000x4): 3=3 NEW=0. Fresh (seeds 2000x4): 9=9 NEW=0.
- Unit: default RC=0 fail=0 (44 suites) + scalar RC=0 fail=0.
  port_cli + bench rebuilt default after scalar (re-verified 6/6).
- Smoke: 12/12 RT-OK; base-vs-new 9/9 IDENT (e01/e05/e09 bench +
  e00/zeros negative controls).
- NOTE: first new-FULL attempt voided (own `make clean` deleted
  port_cli mid-run: 8x NOSUMMARY; base shards valid). Re-ran clean
  (2325-2333s/shard under shared load; s7 1328s).
- Logs: batt-full.log, batt-newfull.log, batt-hf.log, cmp-batt.txt,
  unit-new-*.log.

## 6. timing (Air slot2 23:46-23:49 after pack slot-done; cmp.py only)

- Smoke (1x1 A/B): rc=0, 2/2 gate PASS, exit=0 rows=24 both sides.
- n=70 (RUNS=10 REPS=7): rc=0, 20/20 gate PASS, 0 refusals,
  exit=0 x20, load 1.25-1.31, pin taskpolicy-t0l0 both sides.
  9 SEP faster / 0 slower / 15 OVERLAP (sec0). No suspect flags.
  bzfilelist idle at slot start (0.0% CPU, rechecked).
- Gap math (README Apple pipe-floor): text-L1 70.83>51.87 SHUT,
  text-L5 58.06>49.14 SHUT, text-L9 31.19 vs 41.40 => +32.7%,
  mixed-L9 39.64>28.72 SHUT. Mixed-L1/L5 extend NO-CLAIM lead.
- Local cmp.py repro over pulled TSVs: EXACT (headers too).
- Files: ab-smoke.log, ab-n70.log, cmp-n70.txt, cmp-local-repro.txt,
  gated-n70/ (GATE.log + bbase/bnew x10 TSV), smoke/.

## 7. consumed / mailbox

- Consumed: HINT-P14-STRUCT (S1 shipped-context; S2 park-bar used;
  E1/E3 triaged) + HINT-P15-FIXPT M1 (P0 proof, re-verified) +
  HINT-P15-TRIAGE (routing: close owns WINS remainder; E1 kill) +
  ANSWER-p14-struct-1 (P0 sufficiency + B-M1a design, followed) +
  ANSWER-p14-f2sites-1/ANSWER-p13-spanfuse-1 (store CLOSED, no bed).
  Pack HANDOFF (~10% e01 chain) considered, declined with data (sec0).
- Filed: QUESTION-p15-parse-1 (P1 headroom, 30 exhibits, -> close),
  QUESTION-p15-parse-2 (k2 span/window rule, -> next memo).
- Polls: memo DONE 22:25 (FIXPT+TRIAGE+answer consumed same wave);
  own Qs filed after memo close (routed onward, no block).
- S-trunc re-derivation: lit-step straddling interior/end cut hops
  a take-m (pos can't sit inside spans; take starts take, not step)
  => contradicts pass-1 takes => trunc never fires under P0. QED.

## 8. provenance

- Base 2bcd907d; branch lanes/p15-parse; code commit 8d4a10c1.
- Air: /tmp/p15parse/{port,port-new/port,port-bed,port-bed2,
  oracle_probe,prof_harness,ev,census*.tsv,*.log} (base md5
  73d04801, new md5 1eabf3f7; repo @ed9443a8 untouched).
- This dir: LANE + bed_patch.py + census.py + jobs-*.txt + batt.sh +
  cmp-batt.py + oraclegate.py + oracle-*.pinned + prof/ + batt logs
  + census2-*.tsv + gated-*/cmp-* (timing).
