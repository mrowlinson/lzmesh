# DROP-r26-flex9-garnish1 (u37 sub-site counters + duel micro census for Q-r26-mL9-1 Q1/Q3)

lane: r26-flex9 (for r26-memo) | base 3acc740e6 | local only, ZERO Air bytes.
rig: cov build `-O2 -fprofile-instr-generate -fcoverage-mapping` (warn0) +
L9 train `bench-cov -n 3 -l 9` (3 corpus files, 8 encodes, 218932 parse pos) +
L0 train `-n 200 -l 0`; llvm-cov export regions (authoritative; segments miss
some arms). -S: tip `-O2 -S` (code-identical to memo enc-tip.s, md5 4df7ce4f)
+ scratch outline vehicle (always_inline stripped, -fno-inline; analysis only).
TRAIN CAVEAT: absolute mass% NOT comparable to FORMAL's 38M-block train; arm
RATES + ratios are the deliverable (still corpus-dependent, flag before citing
as universal). every count below cross-reconciles (ledger closed, see ev).

## A. #3 sub-site ledger (per 218932 parse pos; L0=0 all)

- u37_best 218932 -> tail-elig 32 -> rep_r0 218900 -> rep hits 696 (0.32%:
  p0 48 / p1 292 / p2 356, anti-sorted, see G5) -> slot_r0 218204 ->
  slot hits 150928 (69.2%) -> best miss 67276. chave 151624 (69.3%).
- J4: litrun-pass 3180/150928 (2.1%; r6_wj4=1 live) -> !m1 3064 ->
  backext 3056 -> hits 44 (28 raw-back1 + 16 ZDUEL; 3012 WPINS-zeroed).
- lazy entries 150152 (m1-true 732 + j4 44 excluded). peek: r0have 2060
  (1.37%), hhave 148252 (98.7%; ALL r1-fast, stock 4 = n2 tails).
- rep+1 wins 536 (0.36%: force 88 + m4 448/1972 = 22.7%; score arm 0,
  r6_m4=1 const) / hash+1 wins 24636 (16.8% of 147048 t4 evals) /
  M4 entries 124980 (83.2%) -> n2have 1492 (1.19%) -> +2 wins 68.
- chal_win 25240 (16.8%); cur stands 124912 (83.2%). T4 peek-store
  149612/150152 (99.6%; skip 68 +2-won + 472 TC-rep cdist>19).

## B. #4 duel cascades (L0=0 all; YF decline 0/18280 combined)

- slot_r0 (218204): h1 eval 112596 (51.6% range-pass) -> head-pass 110452
  (98.1%) -> strict-fail 0 -> HIT 110452 (50.6%). h2 (FT 107752): eval
  31312 -> pass 30040 (95.9%) -> fail 0 -> HIT 30040. h3 (FT 77712): eval
  62376 -> pass 11412 (18.3%) -> strict-fail 976 (8.6%) -> YF 10436 ->
  decline 0 -> HIT 10436. miss 66300. hits sum 150928 EXACT (= best).
- slot_r1 (150152): h1 HIT 109024 (72.6%, head-pass 99.0%) / h2 HIT 30700 /
  h3 pass 8528 -> strict 684 -> YF 7844 -> decline 0 -> HIT 7844 /
  miss 1900 (1.3%). order OPTIMAL (cheap range first; head is filter at h3).
- rep_probe (931440 = r0 656312 + r1 275128): r-fuse reject 0; head
  reject 927192 (99.54%); extend 4248 (0.46%); MINREP reject 0; hits 4248.
- extend_neon (304404, scalar 0): vec-iters 323724 (1.063/call); +16 back
  19352 (6.0%); lo-lane exit 302396 (99.35%); hi 1976; tail entries 32.
- mf_head_eq 1288584 (rep 931440 + slot 357144); extend rate 23.6%.
  hashes STORE-dominated: u2_h1 3.8M vs slot queries 368K (~10x).

## C. #1 remainder runs14_scan (Q1; 8 calls, L0=0)

- outer 174776 (21847/enc = nb-cap 21846 HIT every encode); inner cond
  233568 (1.34/run); advance 58800. mass: inner 50% / outer 37.5% / adv 12.6%.
- -S: inner loop SCALAR ldrb+cmp+b.ne (NOT vectorized) -> word/NEON
  first-diff LIVE but advance-mass only 12.6% of ticket; per-run overhead
  (store+setup) dominates; cap-bound + decision-frozen. econ: LOW (<0.1%
  cell est). micro-stack only, not a +0.6 ticket.

## D. -S census (outline vehicle lines/ld/st/cbr; warn1 benign ignored-flag)

- parse 2038/392/226/176; best 129/16/12/7; rep_best 102; slot_best 286;
  probe 64/5/7/3; head_eq 27/3/2/0; extend 46; neon 77/4/0/8; runs14 41;
  m1 15 (L9: 1-2br + cset); score 23 cbr0 (branchless); t4win 35; m4win 22
  cbr0; j3win 28; backext 40; i5_direct 137; t4_drain 90; h1 12 / h2 11 /
  h3 8 cbr0; ld64 5; rep_r0 80; rep_r1 38 cbr0 (IPO specialized nrep=1,
  residual loop GONE, tail-call); slot_r0 179/21br; slot_r1 175/20br.
- real build: ALL inline into parse (19232 lines / 2745 ld / 1186 st /
  1552 cbr). m1 L9-shape: cmp+cset (+tail-call u3_long_take off-arm, 0-hot).

## E. micro candidates (additive/micro class only; PGO read each)

1. ImmMask (head_eq mask-table -> logical-imm per const-need clone; needs
   {2,3,4,5,7} all ARM-encodable; need CONST at all sites): kills 1 table
   load x 1.288M/train (0.94% mass). zero decision risk, additive-SAFE.
   BEST duel micro, ~0.02% cell est. (ev: needs {2u,4u} x7 sites verified.)
2. strict-half delete (`ln<N` halves, 6 sites r0/r1 x h1/h2/h3): PROVEN
   dead (extend>=need always); ~300K cmps/train. micro-additive (re-verify
   layout post-delete). ~0.05% optimistic. `dist>=filt` halves: 0 at h1/h2
   in-train but NOT proven (fires by construction elsewhere: h3 8.6%) -> KEEP.
3. MINREP delete (L11754): PROVEN dead (need>=2=MINREP, all 7 sites) +
   0/4248 in-train. ~0.003%. PROVEN but IMMATERIAL (take iff touching probe).
4. runs14 first-diff (C): micro-class, layout contained. LOW, stack-only.
5. rep order re-sort: KILLED (miss-dominated 99.68%: all-3-probes anyway;
   saves ~500 probes/train) + decision-POISON (first-hit-wins). DO NOT BED.
6. r1 residual loop: compiler-DELETED already (D). nothing.
7. L1/relax arms (best): 0 in L9 train, predictable; LIVE other levels;
   decision -> NO-TOUCH (PGO-shaped).
8. YF h3 gates: decline 0/18280, predictable; decision load-bearing
   elsewhere -> NO-TOUCH.
9. r-fuse reorder (after head_eq): KILLED (qq-underflow guard must stay
   first; 0/931440 in-train is corpus luck, r>pos constructible).
10. h1/h2 `dist>=filt`: KEEP (E2).

## F. Q3 rank input (memo decides; numbers only)

- #3/#4 micro pool = E1+E2+E3 ~ 0.05-0.1% cell optimistic -> NO single
  >=+0.6 ticket in parse-own/duel micro; union pricing needed (concurs Q3
  parenthetical). bed cost: E1 small (clone), E2 trivial, both bytes-gated.
- #4 vs #5 OVERLAP: r8_rep_probe body is SHARED (931440 = r0+r1 legs) ->
  rank as ONE pool; do NOT sum #4+#5 masses for micro economics.
- #1 remainder LOW standalone (C). #2 CLOSED-micro (h3probe1 + h3micro1).
  P3 odds: no read (warmed-shape, out of static scope).

## G. L0-inert (L0 train; control pack1_canon 4020 = L0-live as known)

- L0=0: parse/build/runs14/best/rep_r0/rep_r1/slot_r0/slot_r1/probe/
  head_eq/extend/neon/m1/score/t4win/m4win/j3win/backext/i5_direct/i5_on/
  t4_drain/h3_split/h3_probe/u2_h1/h2/h3/wl_ld64/stock legs/u29/u30/u32.
  FORMAL L0c-0 reconfirmed on tip; E1-E4 touch L0-dead code only.

## consumes + ev

- Q-r26-mL9-1 + ANSWER-r25-mL9-1-FORMAL/ADD1/ADD2 + memo tipfrozen1 +
  runscan-erratum1 + h3probe1 + JOBS R26-MEMO-STACK + flex5 v0s1 (Q2 no-dup).
- ev: NVME waves/r26-flex9/ (asm/enc-tip.s + enc-outline.s + garnish.py +
  garnish2.py + asmcensus.py + garnish/{cov-l9.json,cov-l0.json,*.profdata,
  bench-cov,trains,logs}). worktree clean, nothing to commit (scratch only).
