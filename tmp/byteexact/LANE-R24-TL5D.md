# LANE-R24-TL5D (hunter, flagship tL5d-DECODE; FINAL — SHIP pure-PGO, B1P2 HOLD-banked)

- base: lanes/lane-4 @add6cd20d (R23 land, tL9d D1P4+PGO SHIP +23.8 tip).
  lane branch lanes/r24-tL5d, worktree wt-r24-tL5d (NVME, locked). style: caveman.
- verdict: SHIP pure-T0-PGO (gate tL5d +8.2% SEP n=35, 8 SEP/16 OV/0 slower;
  laypad PASS; all bytes green; deterministic; Air released). B1P2-code HOLD
  (banked b9f61d10, +2.4 OV code / +6.3 OV stack, neutral under PGO, 0 slower).
  tree == base + B1P2 vehicle (banked src) + Air vehicle + evidence (dec-only;
  enc 3fec8aa3 identical). PGO ship merges profile + recipe + pins (no src delta).

## ship: pure-T0-PGO on tip (zero code delta; Air-trained, standard recipe)

- gate n=35 (base-std vs base-PGO): 8 SEP / 16 OV / 0 slower. flagship tL5d
  +8.2% SEP (827.81 [801.28-833.33] -> 896.06 [842.89-924.56], margin 9.56).
  co-SEPs all opt-faster: tL1e +10.2 / tL5e +4.9 / tL9e +4.0 / tL9d +7.9 /
  mL1e +5.2 / mL5e +5.8 / mL9e +4.3. L5-neutrality HELD (all L5 OV-or-better,
  0 slower anywhere std). drop-1 n=30: 10 SEP / 14 OV + tL0e -1.2% SEP-slower
  (PGO-inherited, enc-identical — R23 tL0e-flag precedent, limitation not veto).
- pp (flagship tL5d, R24 apple anchor TBD by matrix; R23 anchor 1510.59):
  rel +8.2pts / gap-share +4.5pp ((896.06-827.81)/1510.59; matrix exact math theirs).
- laypad n=35 PASS (both pre-registered arms): laystd 0 SEP / 24 OV (layout
  alone prizeless); laypgo 12 SEP / 12 OV, flagship +8.6% SEP (margin 12.41,
  stronger than ship arm — PGO prize robust, not layout luck). CFLAGS perturb
  (-falign-functions/loops=64, R23 method), replay 0x1150->0x16c0 proven on
  Air (addr logs). flag: laypgo 4 zeros-floor SEP-slower (-34%/-49%, timer-
  quantum artifact; ship arm has 0 slower; bytes verified by ab roundtrips).
- bytes (PGO binary, ruling gates): units x2 1083/1076/6/0 + 1083/1076/6/0
  (PGO-default + PGO-scalar, both TRUE-rebuilt) | smoke x2 1232/0 + 1232/0
  vs Apple oracle | HOLD/FRESH 3008/0 x2 + FULL 12784/0 + d77 57904/0
  (base-vs-tree, ALL green) | PGO-IDENT 24/24 x2 arms | enc-identical 3fec8aa3.
- determinism: local T0 retrain md5 EXACT (166831923aec5c6c4eebef9d0d092c5a
  x2, prefix-matches memo tip-T0 16683192). Air profdata e616e5bd (box-differs
  precedent; same-box EXACT proven locally; land re-trains per R23 precedent).
- merge: profile + recipe (Makefile pgo = T0, in tree) + pins + README fold
  (land mechanics; zero src delta). export includes PGO path (R23 precedent).

## HOLD-banked: B1+P2 code (dec b9f61d10, +62/-26)

- B1 (mine, FRESH): huffman-build loop fusion. ncount fused into the lens-copy
  pass (was a separate 256-pass) + Kraft sum from ncount (11 iters, was per-sym
  shifts). Same sum (u32 addition commutes; identical shift addends), same FAILs
  (maxlen/nonzero/single_sym legs untouched). -S: build 225->222 lines, loops
  8->7, spills 10->10. local sign 2/2 negative (-0.96% n=10, -9.79% n=12;
  magnitudes = load noise, see rig note).
- P2 (mine, R23-PARKED rebuilt): single-alloc-per-block + carve. Two-phase:
  count0-check all hidx streams, one malloc(sum), carve+decode in hidx order.
  Same FAILs (count0/alloc/decode all FAIL either way; lanes trajectory
  identical until any decode FAIL; sum S4.2-bounded + wrap-guarded). malloc
  16->5/decode PROVEN (census bed, all-else-EXACT, bytes OK). local +0.51%
  n=10 (neutral-in-noise, Air followup per R23 note). free_ss signature
  (ss, base); fetch gains p_base out-param (single caller).
- timing: code-only n=35 0/24 0slower (tL5d +2.4 OV); stack (B1P2+PGO) n=35
  4/20 0slower (tL5d +6.3 OV, short on separation — the banked HOLD); iso
  (basePGO vs newPGO) n=35 0/24 0slower (tL5d -2.4 OV — neutral, NO collide,
  bankable). prescreen n=14 x2 matched (code +1.9 OV / stack +6.2 OV).
- bytes (vehicle b9f61d10): units x2 1083/1076/6/0 + 1083/1076/6/0 rc0
  (default + TRUE-scalar with forced rebuild; first scalar VOID caught by
  0-cc-lines check, redone with 51 scalar compiles) | smoke x2 1232/0 +
  1232/0 vs Apple oracle | HOLD/FRESH 3008/0 x2 + FULL 12784/0 + d77 57904/0
  (base-vs-tree, ALL green) | enc-identical 3fec8aa3 | fnv MATCH all corpus/levels.
- -S (vehicle vs base): fn labels 32==32; cond-br 651->655 (+4, P2 two-phase);
  bl 40->37 (-3, alloc/free consolidation); build fn 225->222 lines, loops
  8->7, spills 10->10; fetch dynamic malloc 16->5 (census-proven).
- seeds: R1m (Q3 OPEN, oracle bed unanswered) + sym qK-spill restructure
  (risky FAIL-state work) + build-remainder part 2 + stacking-code hunt
  (needs +1-2% that survives PGO).

## Air: prescreen + gate + pgoonly + laypad (SHIP; holder r24-tL5d throughout)

- continuous hold (claim-poll -> CONFIRM idle 1.36 + 23min cooldown -> 3 claim
  files -> RUN-START/STOP x4, RELEASE + claims rm + remote-clean at wrap).
  REPS=7 gate-matched everywhere (mL9-gate1 lesson). OUT per-phase (ab-gate/
  ab-pgoonly/ ab-laypad/; prescreen raws lost to OUT-reuse footgun, verdict
  citable from DROP-verdict1 + dispatch ack only).
- prescreen n=14 x2: code 0/24 (tL5d +1.9 OV) + stack 5/19 (tL5d +6.2 OV),
  0 slower; drop-1 separated both (code +1.9 margin 0.28 / stack +6.2 margin
  2.58) + tL0e -1.4 flag. PGO-IDENT 24/24.
- gate n=35 x2: code 0/24 0slower (tL5d +2.4 OV); stack 4/20 0slower (tL5d
  +6.3 OV) -> HOLD verdict2 (superseded by pivot, stands as banked result).
- pgoonly n=35 x2: pgoonly 8/16 0slower (tL5d +8.2 SEP) -> SHIP; pgoiso 0/24
  0slower (B1P2 neutral). PGO-IDENT-base 24/24. profdata-base e616e5bd.
- laypad n=35 x2: laystd 0/24 (prizeless) + laypgo 12/12 (tL5d +8.6 SEP) ->
  PASS. PGO-IDENT-lay 24/24. addr shift proven.
- all 12 cmps EXACT-recomputed first-hand (std x6 + drop-1 x6). builds warn
  0/0/2-known everywhere. gates 12/12 PASS all 8 A/Bs. load flat 1.1-1.3,
  bb none, all runs. WARMUP discarded (standard).

## FRESH hunt (tL9d playbook: shape/census/PMU/profile, same fresh-path logic)

- census EXACT (bed warn0, bytes OK; R23-replicating + memo-corroborated):
  tL5d vs tL9d shared <2% on every bucket >=5% bytes (sym 71.9K/71.2K, toks
  32.5K/32.1K, suffix-fetch 32.2K/31.8K, sm48/sm816 ops); L5-only = sm3/mt0-3
  +53% on 1.2% bytes + lenf1 +13.5% (memo FORMAL). P4 rate on tip: 83.4/82.5%.
- profile x2 (CPU Profiler, corroborated): replay ~40%, unchecked32 ~21%,
  build ~13%, substream ~9%, rev 0 (D1 dissolved), lanes_parse ~2%.
  packs verified-unpack + raws deleted same run (diff -r path footgun owned).
- kills: S1-checkfuse (compiler-fused, -S read) / S1i-div (0 divs) /
  D2-outline (PGO-collision per FORMAL Q2 + mechanism dead: calls ARE the
  spill source) / R1-guard (scan >= check arithmetic; uniform bound 4x loose)
  / -O3 (+18.1% slower measured) / R1m-PENDING (Q3 BREACHED, proceed-solo:
  check KEPT, no proof attempted solo; carried as land-gate).
- rig note: local timing USELESS this wave (3 inconsistent medians -15.6/+2.8/
  self+0.9 under bursty load 135->277; self-control +/-0.9%). Beds banked on
  -S/mechanism/proof; magnitudes AIR-ONLY. No local number cited as a gain.
- pivot note: matrix-2 (PGO-alone +8.4 SEP n=70) reframed the banked HOLD into
  a SHIP path; decision tree pre-registered in DROP-pivot1 BEFORE pgoonly ran
  (no post-hoc). B1P2 hunt stands as genuine fresh-path work (census/profile/
  5 kills/proofs); code banked HOLD, neutral under PGO, no collide.

## comms

- filed: ANNOUNCE + hb1-15 + DROP-census1/prof1/stack1/verdict1/verdict2/pivot1
  (+shipverdict at wrap) + QUESTION-1/2/3 (Q/A 3/2 FINAL: Q1/Q2 FORMAL in-SLA
  consumed; Q3 BREACHED, proceed-solo ruled, OPEN for LAND) + Air CLAIMs x3 +
  RUN-START/STOP x4 + PMU claim/RELEASE + 2 CORRECTIONs.
- consumed: BUS-UP + PMU/Air CONFIRMs + R23 LAND/S40/RULING/RANKING/D1P4-diffs +
  drops x15 (r23: deccensus1/prof1/stack1/matrix-1/matrix-2; r24memo:
  deccensus-L5/plateau1/pgoclose3; r24matrix-1/matrix-2; r24mL9-huf1/prereg2)
  + ANSWERs 1/2 (PRELIM+FORMAL) + STATUS-r24-{memo,matrix,mL9} + dispatch
  rulings (Q3-breach, Air-confirm, gap-note) + memo pings.
- footguns owned: (1) pack-verify path error + pipe-masked exit (recovered:
  clean unpack 8.9/8.5M, corrected on bus); (2) waitmsg head-truncate lost 1
  msg body (content recovered via file; never again); (3) scalar-units VOID
  (0-cc-lines, redone TRUE with 51 compiles); (4) prescreen raws lost
  (OUT-dir reuse; verdict citable, raws gone; future: OUT per-phase);
  (5) heartbeat timestamps hb8-14 hand-labeled, some ~1h off (wall-clock
  verified from hb15; ack proof is dispatcher triples, not my labels);
  (6) source-move laypad vacuous (compiler reorders; CFLAGS adopted per R23).
- acks: all <15s post-cold-start (BUS-UP 95.8s pre-park; rest dispatcher-
  measured at land from triples).

## evidence

- branch: port/src/lzmesh_dec.c (B1+P2 banked src) + port/bench/air/r24tL5d/
  (dec-base/dec-b1p2 pins + r24ab-{b1p2,pgoonly,laypad}.sh + ab-gate/
  ab-pgoonly/ ab-laypad/ pruned evidence) + port/results/r24tL5d-*.json
  (+ r24tL5d-pgo-*.json for PGO-binary tiers) + this record.
- NVME waves/r24-tL5d/: shape/ (census rig + decbench + ab.py + dec-*.s) +
  xt/ (packs + cpu.xml exports) + build/ (beds b1/p2/o3/stage/laypad +
  patchers) + build-pgo-{base,base-scalar,retrain}/ (PGO binaries + profdata)
  + tiers/ + tiers-pgo/ (battery out-dirs) + basecli/ + tmp/ (logs).
- mailbox (main checkout, land collects): Q-1/2/3 + 6 drops + STATUS-r24-tL5d.md.

## consumes (read-across)

- LANE-R23-LAND + SKIPPED-S40 + RULING-PGO-SHIP + RANKING-R23-full +
  D1/P4-diffs + DROP-r23-{memo-deccensus1,tL9d-prof1,tL9d-stack1,
  matrix-1-matrix,matrix-2-pgo} + DROP-r24-memo-{deccensus-L5,plateau1,
  pgoclose3} + DROP-r24-matrix-{1-matrix,2-pgo} + DROP-r24-mL9-{huf1,prereg2}
  + ANSWER-r24-tL5d-{1-PRELIM,1-FORMAL,2-PRELIM,2-FORMAL} + AIR-OFFLOAD.md +
  r23ab-d1p4.sh (template) + STATUS-r24-{memo,matrix,mL9}.
