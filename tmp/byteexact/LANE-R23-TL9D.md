# LANE-R23-TL9D (hunter, flagship tL9d-DECODE; D1P4+PGO gate +23.8% SEP n=35, SHIP)

- base: lanes/lane-4 @9a4c6fc0c (R22 land, 0 ships, H9 tip dec db4ae6b7).
  lane branch lanes/r23-tL9d, worktree wt-r23-tL9d. style: caveman.
- verdict: SHIP (D1P4+PGO: gate tL9d +23.8% SEP n=35, 6 SEP/18 OV/0 slower;
  laypad 0/24; all bytes green; L5 held; PGO deterministic; Air released).
  tree == base + D1 + P4 + vehicle + evidence (dec-only; enc untouched).

## vehicle: D1+P4 (dec 0dae2df4) + T0-PGO (Air-trained, standard recipe)

- D1 (mine, FRESH ~3.5% local): huffman-build package. rev-loop (len iters
  shift/or) => branchless 16-bit reverse + shift (exhaustive bed-proof all
  2046 pairs == loop). scatter double loop (10x256 + per-cell collision
  branch + per-sym over-subscribe branch) => counting form (2x256 passes +
  first-code closed form, same canonical codes/tables) with both checks
  DROPPED (Kraft==1024 verified above => complete code => never
  over-subscribes, every cell written once; old comments cited the same
  theorem as "unreachable"). Same FAILs (Kraft gate unchanged).
- P4 (mine, FRESH ~8% local p10, layout-independent): replay fast-loop
  lit_f==0 skip (82% text-L9 tokens skip bound/lit_n legs + reloads).
  Proof: run==0 => take==0; both checks vacuous under lit_used<=lit_n
  invariant (base gated, step checked) + lit_n<=lit_bound (tok_n>=1).
  Same bytes, same FAILs. v6b layout-shift == v6 (12/12 p10s beat D1).
- PGO: T0 standard recipe (matrix precedent: -n 3 all + -n 200 -l 0,
  llvm-profdata merge). Air-trained per run; prescreen==gate profdata md5
  EXACT (d8fd4122, deterministic trains). RULING-PGO-SHIP covers shippability.
- bytes (final 0dae2df4): units x2 1076/6/0 + 1076/6/0 rc0 (default +
  TRUE-scalar, port_cli first) | smoke x2 1232/0 + 1232/0 PASS (Apple oracle)
  | FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 PASS (base-vs-tree)
  | pins EXACT 79169/32708 + PGO-IDENT enc+dec 24/24 (local + Air x3 runs).
- -S (final): file 128099 -> 130051 (+1952 comments/P4 re-indent); fn census
  52 == 52 EXACT; cond-br 633 -> 630 (-3); bl 40 == 40.

## Air: prescreen n=14 + gate n=35 + laypad n=35 (SHIP)

- continuous hold (claim-poll x3 -> CONFIRM x3, RUN-START/STOP x3, RELEASE +
  claims rm, remote-clean 0 bins/0 procs). REPS=7 prescreen per mL9-gate1
  lesson (prescreen REPS must match gate).
- prescreen n=14: tL9d +21.2% SEP (729.93->884.96, bands gap 113). 8 SEP all
  opt-faster (tL1e +10.5 / tL5e +4.6 / tL9e +3.9 / tL1d +16.4 / tL5d +24.3 /
  tL9d +21.2 / mL5e +5.8 / mL9e +4.2), 16 OV, 0 slower. gates PASS load1 1.19
  flat, WARMUP discarded, PGO-IDENT 24/24, warn0/0/2-known, cmp EXACT.
- gate n=35: tL9d +23.8% SEP (728.86 (712.25-739.64) -> 902.53 (850.34-924.56),
  margin 110.7). 6 SEP all opt-faster (tL1e +10.8 / tL9e +4.1 / tL1d +15.9 /
  tL5d +21.6 / tL9d +23.8 / mL5e +5.2), 18 OV, 0 slower. load1 1.54-1.59 flat,
  cmp EXACT-recomputed. drop-1 alongside: 12 SEP/12 OV + tL0e -1.1 SEP-slower
  (PGO-L0 physics, enc untouched by this lane; std primary clean).
- pp: rel-uplift +23.8pts + gap-share +11.3pp (gap -52.8% -> -41.5% vs apple
  1543.21, R23 RANKING anchor). ship evidence, land rules exact math.
- L5-neutrality HELD (tL5d +21.6 SEP / mL5e +5.2 SEP; tL5e +4.2 OV; 0 slower
  anywhere std). L0: tL0e -1.2 OV / mL0e -4.4 OV std (PGO-inherited, OV).
- laypad n=35 (standing, CFLAGS-only perturb -falign-functions/loops=64, zero
  logic delta, replay shift 0x1150->0x16c0 proven): 0 SEP / 24 OV (tL9d +0.7%
  OV noise). win is LOGIC, not layout. IDENT 24/24, cmp EXACT.

## FRESH hunt (decode path from zero; encode waves untouched here)

- census EXACT (bed warn0, pins EXACT): 5 comp blocks, tok/lit/dist all huf,
  16 mallocs (~70KB), 32 builds, 71K unchecked syms (99.93%), 32K toks (99.2%
  new-dist), lit_f 0=82%, m_take 4-16 = 98%, match_copy 16 calls all scalar,
  suffix slow 0-fire. memo deccensus1 cross-check EXACT (all counts agree).
- profile x2 (CPU Profiler, corroborated): replay ~30%, unchecked32 ~19%,
  build ~12%, substream ~9%, rev ~2.5%, lanes_parse ~1.5%. packs verified +
  raw deleted same run. asm: no per-token/per-sym calls (all inlined).
- kills: P3 lanes_parse byte-walk (branch-per-bit worse than const-8 shifts,
  measured -2.5%); P2 single-alloc parked (local neutral, needs Air followup);
  bulk-memcpy/checked-tails/fill (0-fire/dust, memo-concurred). replay
  remainder near-optimal scalar (unroll/vectorize parked as risky).
- D1+P4 found via profile + asm spill/branch-ladder read (not guesswork).

## comms

- filed: ANNOUNCE + hb1-8 + DROP-prof1/stack1/verdict1 + QUESTION-1 (Q/A 1/0:
  memo WRAPPED pre-PRELIM, dispatcher ruled proceed-on-self-proofs +
  land-gate concurrence) + Air CLAIM/RELEASE + peer FYIs.
- consumed: BUS-UP + PMU/Air CONFIRMs + climb1 + matrix-3/methodology-ADD1 +
  matrix-1/2 (tL9d +6.0 SEP anchor) + memo deccensus1/pgoclose2 + mL9
  gates1/pre2/gate1 (REPS lesson, HOLD) /t3 (T3 killed) + B1P2-adopt FYI.
- claims: PMU once (profile x2, RELEASED) + Air continuous (prescreen + gate
  + laypad, RELEASED, remote-clean). acks all <15s post-cold-start.

## evidence

- branch: port/src/lzmesh_dec.c (D1+P4) + port/results/r23tL9d-* (6 tiers) +
  port/bench/air/r23tL9d/ (dec-base/dec-d1p4 pins + r23ab-d1p4.sh + r23ablay.sh
  + ab1/ab-gate/ab-lay pruned: logs + md5s + cmp + cmp-drop1 + pgoident +
  profdata + TSVs) + this record.
- NVME waves/r23-tL9d/: shape/bench-deccensus (census+phase beds) + xt/
  (packs + exports + bench-g/decbench-g) + build/ (V1-V6 beds + revproof +
  ab_bed + interleave logs) + tiers/ (battery out-dirs) + build-pgo/ (local
  profdata) + basecli/ (base port_cli) + tmp/.
- mailbox (main checkout, land collects): Q-1 + 3 drops + STATUS-r23-tL9d.md.

## consumes (read-across)

- LANE-R22-TL9/ML9/MATRIX/MEMO/LAND + DROP-r22-tL9-{mblk1,prof1,stack1,
  verdict1} + DROP-r22-matrix-2-pgo + RULING-PGO-SHIP + DROP-r23-memo-climb1 +
  DROP-r23-matrix-3-methodology(+ADD1) + DROP-r23-matrix-1-matrix +
  DROP-r23-matrix-2-pgo + DROP-r23-memo-deccensus1 + DROP-r23-memo-pgoclose2 +
  DROP-r23-mL9-{gates1,pre2,gate1,t3} + r18mL9lay (laypad precedent).
