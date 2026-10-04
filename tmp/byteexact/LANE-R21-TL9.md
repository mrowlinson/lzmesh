# LANE-R21-TL9 (hunter, flagship tL9e; V3+PGO KILLED prescreen, dust exhausted; HOLD)

- base: lanes/lane-4 @5947e2456 (R20 land, 0 ships, H9 tip enc 3fec8aa3).
  lane branch lanes/r21-tL9, worktree wt-r21-tL9. style: caveman.
- verdict: HOLD (V3 banked; T2+PGO killed 3rd prescreen; no >=5 stack exists).
  tree == base + V3 vehicle + evidence (no ship, nothing merged to port/ at land unless banked).

## vehicle: V3 separate-TU+attrs (enc 8ad7aabe + t2alloc 7470a305)

- V3 = R20-T2 best-fit policy verbatim in NEW TU port/src/lzmesh_t2alloc.c
  (external linkage, noinline) + 7-line rename in lzmesh_enc.c (same site as R20)
  + malloc/alloc_size(1) on t2_malloc BOTH decls (memo septu1 option-2 form, exact).
  Makefile wiring: root LIBSRC + port PGO 4 link lines (memo-flagged gap, fixed hunter-side).
- soundness: memo FORMAL Q1a SOUND (alloc_size understates, noalias; dealloc caveat risk~0);
  Q1b attr-set COMPLETE (free-opacity unfixable on clang).
- bytes (V3 snapshot 34cd5677): units x2 1076/6/0 + 1076/6/0 rc0 (port_cli first) |
  smoke x2 1232/0 + 1232/0 PASS (oracle) | FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0
  PASS (base-vs-tree) | d77 57904/0 PASS (77/0 base-vs-tree) |
  pins EXACT 79169/32708 + RT-OK.
- -S (V3 enc TU): file 76994 -> 77079 (+85; V1 +458, V2 +280); clean 69647 =
  memo-V3 EXACT; fn census 275 == 275 EXACT (layout-pure, zero new TU-local fns);
  bl count unchanged (pure call-target swap).
- V1-vs-V2 confirm (memo septu1 replicated to the digit, own cleaner): clean
  V0 69566 / V1 69993 / V2 69834 EXACT + V1vsV2 171 del / 12 add EXACT;
  u37_build 3214 lines V1==V2 IDENTICAL; u37_parse 3 changed. TU knob REFUTED.

## Air: V3+PGO prescreen n=6 (KILL, 3rd prescreen of T2+PGO)

- claim-poll -> CONFIRM m1791083602 -> submit pid 2795 -> pull -> remote-clean verified
  (0 binaries) -> RELEASE + mL9-notify. gates PASS load1 1.33, WARMUP discarded,
  PGO-IDENT 12/12, base/new warn0, pgo warn1 (known artifact, R20-identical text).
- tL9e +0.5% OV (87.92->88.34). 5 SEP all opt-faster (tL1e +10.6 / tL5e +3.9 /
  tL5d +5.9 / tL9d +5.3 / mL5e +4.3), 19 OV, 0 slower. PGO active.
- expected +4.3 (T2 +0.4 + PGO +3.9 R21 rebase); series V1-inline +0.3 / V1-noinline
  +0.8 / V3 +0.5 OV: codegen delta -81% moves NOTHING => drag BINARY (any-T2),
  not graded. mechanism refined (not TU, not wrapper magnitude). interpose test
  REFUSED on bar discipline (ceiling +4.3<5 either way, unshippable, curiosity-only).
- pp: rel-uplift +0.5pts + gap-share +0.2pp (gap -61.3->-61.1 vs apple ~227.2,
  R21 RANKING anchor). below-bar evidence, not a ship claim.
- L5-neutrality HELD (tL5e +3.9 SEP; 0 slower anywhere). layout gate NOT run
  (no ship claim; standing). no gate n=35 (prescreen decisive).

## FRESH hunt (text-L9; dust-split: mine g1/radix/split, ACCEPTED)

- enc-only rig (bench -l9 mixes enc+dec; u3_replay 19% is dec): parse 76.3 /
  h3_probe 5.1 / memset 3.1 / huf_emit 3.0 / h3_multi 2.4 / h3_split 2.2 /
  g1 1.2 / s3 1.2 / rank 0.9 / madvise 0.8 / radix 0.7 (6135 samples).
- dust census/encode (EXACT): g1 16 (qq-trips 1) / s3ord 16 / solve 0 / rank 16 /
  radix 12 (n1192/p31) / split 1 (nr32083) / probe 5 / qm 16 / canon 240.
- prices: q-floor DEAD (trips 1) | radix-gate ~0.06 PARK (R13-D1 stands) |
  canon/padsim ~0.3 PARK | mblk save/restore ~0.4 PARKED-risky |
  split-fusion KILLED (lookahead 32082/32083, recompute +3-5%) |
  div/mod NONE hot | g1/radix-carry corroborated <=0.3.
- memo Q2 FORMAL: text-parse dead-space EXHAUSTED (10 classes); dust = live ground (done).
- MICRO-1 (mL9's): not duplicated; text inherits via shared fns.

## stack obituary (tL9e R21; why HOLD not SHIP)

- PGO +3.9 needs +1.1; T2 drags under PGO in EVERY shippable form (V1/V2/V3);
  dust ceiling ~0.4 + M1-inherit ~0.3 still short even if all proven+additive.
- banked: V3 (mergeable +0.4, PGO-free stacks) + interpose ride-along (rebuilt first-hand,
  17/36/45/26MB, recon 12/12) + dust prices. R22 seeds: mblk ~0.4 + M1-inherit + policy ruling (still open).

## comms

- filed: ANNOUNCE + hb1-3 + DROP-t2tu1 + DROP-dust1(+ADD1) + DROP-v3kill + QUESTION-r21-tL9-1
  (Q/A 1/1 FORMAL, Q3 PMU deferred to mL9 with cause) + dust-split ACCEPT + Air CLAIM/RELEASE + peer notifies.
- consumed: BUS-UP + CONFIRM + septu1/2 + micro1sweep + legcensus1 + matrix-1/2 + pgoclose1 +
  ANSWER-r21-tL9-1 (PRELIM+FORMAL) + ANSWER-r21-mL9-1 + all R21 hbs + 11 inbox (2 bodies lost to
  truncate early, owned; file-read discipline after).
- claims: Air HELD prescreen only (released, remote-clean). PMU yielded (never claimed).
- acks: all sends routed/acked; triples in shared ack-log.

## evidence

- branch: port/src/lzmesh_t2alloc.c + port/src/lzmesh_enc.c + Makefiles +
  port/results/r21tL9-{full,hold,fresh,smoke,d77}.json +
  port/bench/air/r21tL9-v3/ (staged pins + script + ab1/) + this record.
- NVME waves/r21-tL9/: basecli/ + v3cli/ snapshots + asm/ (V0/V1/V2/V3 + cleaners) +
  shape/ (encloop + samples + dust/fusion beds) + t2d/ + unit/smoke/diff logs.
- mailbox (main checkout, land collects): Q + 4 drops + STATUS-r21-tL9.md.

## consumes (read-across)

- S37 + LANE-R20-PARENT/TL9/ML9/MEMO + DROP-r20-tL9-{t2,stackkill,census1} +
  DROP-r20-memo-bestcall1 + DROP-r14-mL9-profile1 + DROP-r13-{l0res-pricing,memo-l0res} +
  ANSWER-r19-tL9-1 + all R21 drops/answers above + DROP-r21-memo-v3killread
  (concur all, predictions revised, PMU leg moot) + DROP-r21-mL9-putcensus1
  (MICRO-2 dust mL9's, unbuilt) + ANSWER-r21-mL9-1 ADD1.
