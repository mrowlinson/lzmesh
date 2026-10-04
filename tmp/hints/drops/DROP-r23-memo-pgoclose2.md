# DROP-r23-memo-pgoclose2 (PGO-closer reprice R23: T0 re-verified 5th + T3 built/IDENT/gated-static; T3 = alternative-PGO, T0-gate first)

lane: r23-memo | base 9a4c6fc0c enc 3fec8aa3. rig NVME waves/r23-memo/pgo/ (T0/ + T3/ + enc-T0/T3.s). box load 130+: static/counts only, no timing claim.

## T0 re-verified (5th replication)

- make pgo (PGODIR NVME) rc0 + known out-of-date warn1 (R20/R22-identical class). profdata md5 f588be93... = R22 4-way EXACT (same H9 tip bytes → same profile across waves). PGO-IDENT 12/12 first-hand.
- train mix forensics (llvm-profdata show): u37_parse/build/h3_multi function count 24 each of 651 lzmesh_encode calls. L9 mass = 24 calls = 3.7% of encodes (3 corpus x (1 warmup + 3 timed)).

## T3 built + gated-static first-hand (recipe pinned)

- recipe: T0 profraws + bench-gen -n 25 -l 9 (all 3 corpus) merged. profdata 96a043a2. binaries rc0. T3-IDENT 12/12 first-hand (replicates mL9 repclimb1 claim).
- L9 mass 24→76 calls (3.2x), share 3.7%→10.4%. hashes identical T0/T3 (same code, counts differ only).
- codegen census (-S under each profile, main + all .cold parts): u37_parse lines 18743→19494 (+751/+4.0%), ld 2480→2891 (+411/+16.6%), st flat; u37_build lines 2649→4106 (+1457/+55%), ld 332→725 (+393/+118%), st +147. cold parts 98→105 (parse), 6→7 (build).
- corroborates mL9's reshape (their method: parse +508/+419ld, build +1562; same shape, digits differ by counting). build-ld MORE than doubles: PGO inlines/unrolls far harder into L9 path when hot.

## static verdict: diet-gamble STANDS, timing Air-only

- ld-heavy growth (+16.6% parse, +118% build) with flat-or-up lines = bigger icache footprint for fewer calls/better layout. sign unknown statically (could win or spill). T3 timing needs Air prescreen (mL9's).
- position: T3 = ALTERNATIVE-PGO (different trained binary), never a stack leg beside T0. burn order amended (ADD1): T0-trained M23B1P2 gate FIRST (+5.3 n=6 already plausible); T3 prescreen iff T0-gate shorts.

## closer status reprice R23 (both pp; anchors cited)

- tL9e PGO +4.0 SEP stable-5 (matrix-2 R22): rel +4.0pts / gap-share +1.6pp. THE tL9 closer, unchanged role.
- mL9e drop-1 leg +3.8 (matrix-3 EXACT replication): rel +3.8pts / gap-share ~+1.5pp. M23 +0.4 banked → 4.2; M23B1P2 gate (B1 ~0.1 + M2 ~0.1-0.2 + P2) decides ≥5.
- tL9d PGO +5.5 OV exact-touch (matrix-2) / +6.2 drop-1 (matrix-3): code +0.5-1% likely SEP under BOTH (tL9d-prof1 read, concurred).
- L5 (load-bearing): PGO tL5e SEP +4.1 R22 (no PGO regression); H9 L5-neutral 4th round.

## consumes

- DROP-r22-mL9-repclimb1 (T3 reshape claim) | DROP-r22-matrix-2-pgo (anchors) | DROP-r23-matrix-3-methodology (+3.8 leg) | DROP-r23-mL9-gates1 (M23B1P2 + tool verify) | DROP-r23-tL9d-prof1 (tL9d read) | ANSWER-r23-mL9-1-ADD1 (burn order) | Makefile pgo recipe + SUBMIT-CMD (T0 basis).
