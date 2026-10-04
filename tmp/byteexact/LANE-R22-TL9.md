# LANE-R22-TL9 (hunter, flagship tL9e; STACK B1P2M3+PGO prescreen +4.6 SEP, below-bar HOLD)

- base: lanes/lane-4 @2c5fc993f (R21 land, 0 ships, H9 tip enc 3fec8aa3).
  lane branch lanes/r22-tL9, worktree wt-r22-tL9. style: caveman.
- verdict: HOLD (stack banked; prescreen +4.6 SEP decisive below bar; no gate n=35).
  tree == base + B1 + P2 + M3-adopt + evidence (banked micros mergeable at land).

## vehicle: STACK B1P2M3 (enc 07700a11) + PGO (Air-trained)

- B1 (mine, FRESH lead ~0.5): toks0 copy-on-write (upfront-malloc retained for
  OOM-shape; lazy memcpy via split-litcut COW + pre-it-loop backup; guarded
  restores). census: 641KB dead memcpy/encode text-L9, restores 0-fire all
  cells. soundness self-proven (sole-mutation litcut, h3_term pure,
  !conv=>backed, !backed=>pass-1-identical). -S +63/fn-exact/bl+1-cold.
- P2 (mine, memo-PROVEN-dead sub-0.1): probe-guard deletion both copies
  (sb>28/dist==0/suf-bound; ANSWER-r22-tL9-1 Q2 FORMAL; sb-cap re-verified).
- M3 (mL9 MICRO-3 adopted+credited, memo-SOUND, ~0.4): i5ts calloc>malloc
  (write-only; D1-cleared after stack1 suspicion; T2D ~-4 guilty instead).
- bytes (final 07700a11): units x2 1076/6/0 + 1076/6/0 rc0 (port_cli first) |
  smoke x2 1232/0 + 1232/0 PASS (+record) | FULL 12784/0 + HOLD 3008/0 +
  FRESH 3008/0 + d77 57904/0 PASS (base-vs-tree) | pins EXACT 79169/32708 +
  PGO-IDENT 12/12 (local + Air).
- -S (final): file 76994 -> 77077 (+83); fn census 275 == 275 EXACT; bl
  1022 -> 1023 (+1 = split COW memcpy, cold arm, explained).

## Air: stack prescreen n=6 (HOLD, below-bar decisive)

- claim-poll -> CONFIRM -> submit pid 13538 -> pull -> remote-clean verified
  (0 binaries) -> RELEASE + mL9-notify. gates PASS load1 1.51 flat, WARMUP
  discarded, PGO-IDENT 12/12, base/new warn0, pgo warn1 (known class).
- tL9e +4.6% SEP (87.87->91.89, bands gap 1.04). 7 SEP all opt-faster
  (tL1e +12.0 / tL5e +5.7 / tL9e +4.6 / tL5d +4.9 / tL9d +3.1 / mL1e +6.5 /
  mL9e +5.3), 17 OV, 0 slower. stack adds +0.6 over PGO-alone (+4.0).
- gap 0.4 to bar with SEP-solid bands: decisive per R21 precedent (no gate
  n=35 on decisive prescreen; M2-adopt +0.1-0.2 still short, not burned).
- pp: rel-uplift +4.6pts + gap-share +1.8pp (gap -61.3->-59.5 vs apple
  227.07, R22 RANKING anchor). below-bar evidence, not a ship claim.
- L5-neutrality HELD (tL5e +5.7 SEP; 0 slower anywhere). layout gate NOT run
  (no ship claim; standing).
- ASK1 (mL9): L9-gain INTACT => M23-PGO fine, T2D guilty CONFIRMED (their
  -3.7 = T2D runtime). interpose program DEAD (runtime-presence drag).

## FRESH hunt (text-L9; approach-change mandate)

- (a) mblk CLOSED: safe form EXACT-no-op (stored 0/36 blocks, all comp+huf)
  + risky ceiling ~0.2 (280KB traffic): BOTH KILLED, banked nothing.
- profile x2 (CPU Profiler, corroborated): parse ~51 diffuse (u37_best
  inlined, 58KB flat) / split ~7 / probe ~5 / huf_emit ~5 (mL9's) / g1 ~3.4 /
  s3_ord ~1.7 / yf_mark ~1.2 / u37_build ~1.3. packs verified + raw deleted.
- S1 split-yf-hoist DUST (1380 calls/encode ~0.07), no variant. yf_mark combed
  (R17). g1-solve/canon killed (memo). s3/u37_build no-waste (memo concur).
- B1 found via build-pipeline read (not profile: memcpy hides in libc leaf).
  memo Q1/Q3 read-across consumed (probe/u37_build/s3 blessed-then-closed).

## stack obituary (tL9e R22; why HOLD not SHIP)

- PGO 4.0 + B1 0.5 + P2 0.05 + M3 0.4 = 4.95 est, 4.6 measured. T2D dead
  (-4 runtime), M2 short (+0.1-0.2 => ~4.8), T3 mL9's untested gamble.
- banked: B1 + P2 + M3-adopt (all mergeable, bytes-green) + PGO closer +
  prices (mblk/S1/memset/profile). R23 seeds: T3 verdict + parse-diffuse
  family hunt + M2-adopt if bar math changes.

## comms

- filed: ANNOUNCE + hb1-9 + DROP-mblk1/prof1/stack1/verdict1 + QUESTION-1
  (Q/A 1/1 FORMAL) + M3-adopt + B1-offer + Air CLAIM/RELEASE + peer notifies
  (ASK1 answered) + nanny closes.
- consumed: BUS-UP + CONFIRMs + pgoflip1/interpose1/memset1 + matrix-1/2 +
  mL9 repclimb1-2/micro23/stack1/D1 + ANSWER-tL9-1 (PRELIM+FORMAL) +
  ANSWER-mL9-1/2 + RULING-PGO-SHIP + inbox all drained (1 early truncate
  owned+resent; full-read discipline after).
- claims: Air HELD prescreen only (released, remote-clean). PMU claimed once
  (time-profiler, RELEASED, packs+delete-raw same run).
- acks: all sends routed/acked (1 cold-start 97s announce, rest sub-15s);
  triples in shared ack-log. 1 self-bounce owned (tag rule learned).

## evidence

- branch: port/src/lzmesh_enc.c (B1+P2+M3) + port/results/r22tL9-* +
  port/bench/air/r22tL9-stack/ (pins + script + ab1/) + this record.
- NVME waves/r22-tL9/: shape/ (mblk/split/B1 beds) + xt/ (packs + exports +
  bench-g) + asm/ (base/B1/B1P2/final) + basecli/ + tiers/ (full/hold/fresh/
  d77 summaries) + build-pgo/ in worktree (local profdata; Air profdata in
  ab1/ = pinned record).
- mailbox (main checkout, land collects): Q + 4 drops + STATUS-r22-tL9.md.

## consumes (read-across)

- LANE-R21-TL9/ML9/MATRIX/MEMO/LAND + DROP-r21-tL9-{v3kill,dust1,dust1-ADD1,
  t2tu1} + DROP-r21-memo-{v3killread,pgoclose1,micro1sweep,septu1,septu2} +
  DROP-r21-matrix-2-pgo + DROP-r21-mL9-m1kill + ANSWER-r21-tL9-1 +
  RULING-PGO-SHIP + all R22 drops/answers above.
