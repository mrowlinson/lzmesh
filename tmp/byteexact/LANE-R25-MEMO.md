# LANE-R25-MEMO (resident memo: 3/3 levers dropped + Q/A 2/2; CHECKPOINT — resident until LAND)

branch lanes/r25-memo @7b4e78291 (R24 land: tL5d pure-PGO SHIP +8.2 tip, enc 3fec8aa3/dec 0dae2df4 EXACT first-hand). bed-only lane: port/ zero-diff. box load ~26: wall untrusted, counts/bytes/static only. style: caveman.

## drops x9 (3 levers + 6 proactive)

- DROP-r25-memo-sep1: separation physics from R24 stack TSVs (60 files, recompute EXACT). band width = intra-run rep-ramp: opt-lo 4/4 rep1, base-hi reps5-7, run drift nil; opt climbs 2.4x steeper, unplateaued at rep7; drop-1 flips tL1d/tL9d SEP, tL5d thin-margin (convention flag: interp-SEP vs floor-TIE at 836.12); paired 35/35 x6 cells. levers: warmed-k7 decode primary (untested) / more REPS / drop-1 secondary-only.
- DROP-r25-memo-mL0e1: locus L1+L2 (L0-fn codegen inflation +21-28% lines via -S + global layout via diet-sensitivity; put_huff L0-count 0, NOT in L0 path); ablation KILL (noL0 -S == T0, p16 EXACT-identical); trains all dead; shape-track = lay only.
- DROP-r25-memo-pgoclose4: tip-T0 EXACT-repro (16683192 x4) + PGO-IDENT 24/24 + closer reprice (PGO-train era over; closers = lay + garnish + separation). L5-neutral holds (T0).
- DROP-r25-memo-h3micro1 (proactive): h3_split per-arm fires (24 cuts all arm1; twins/arm2/arm3 0-fire on bench, bedded elsewhere); helpers inlined; malloc-fusion DEAD (24/train); live = predicate-minimality beds + slim factoring.
- DROP-r25-memo-r1mrig1 (proactive): R1m rig survey + local pilot (oracle_probe built; OF-05 oracle==port==expected 174B); input recipe (matches-prefix + escape run) + verdict rule + N>=12+4. hunter owns the bed.
- DROP-r25-memo-p1valid1 (proactive): P1 scratch prototype (12 lines, NOT in tree): r2_emit_write T0 1839/347/239/132 -> P1 1529/300/192/120 (~base 1524/310/196/120); drain outlined 9 calls. P1 upgraded targeted->VALIDATED decision-flipper; direction needs Air.
- DROP-r25-memo-symspill1 (proactive): sym_fast 0 spills both arms; surface = replay/comp_block 223/792; blind-without-PMU verdict + gate-as-stack rule + build 12->26 note.
- DROP-r25-memo-p2valid1 (proactive): P2 scratch prototype (2 pragmas, NOT in tree): r2_emit_write -> 1527/313/196/120 (~base); mechanism NAMED (PGO over-unroll of x8 loops). P2 rank 1, P1 rank 2; battery order P2a then P1. L1 locus mechanistically CLOSED.
- DROP-r25-memo-buildmemset1 (proactive): build remainder (tab-zero 110K ~45% + scatter 119K ~50%; B1 fuses 5%); tab-zero memset FRESH (0 bl memset either arm, loop survives; P8-T2-class; distinguished from YF kill); scatter remainder-hard.

## Q/A 2/2 (diff 0)

- QUESTION-r23-tL9d-1: LATE-FORMAL post-ship (Q1 D1 CONCUR + Q2 P4 CONCUR, proofs re-verified first-hand on tip dec, no counterexample; Q3 moot-per-ship redirected R25 seeds). closes the file-less land-gated prose.
- QUESTION-r25-mL9-2 (to LAND): MEMO-OPINION 19:26Z (k-mid physics plausible-but-double-risky + methodology for/against, NO legitimacy position). Q stays OPEN for land-gate per ask. dietS1 consumed: ADD2 erratum (L2->noise-lottery, lean robust, P1/P2 survive).
- QUESTION-r25-mL9-1: PRELIM in-SLA (78s) + FORMAL 19:21Z (11min). Q1 16-site ranked table (L9 mass + L0-counts + verdicts: runscan garnish #1, h3_split/probe fresh, parse-diffuse open, trains/i5/duel slim, pack1/M1/p16emit/B1b dead). Q2 locus pinned + trains killed + prereg2/knob1 concurred. ADD1 19:24Z (extension 19:22Z, 2min): layS1 concurred + 9-fn locus table + perturbation ranking (P1 drain cold-split targeted / P2 unroll-cap / P3 Os-flush / P4-P7 skipped) + veto-only battery.

## beds (sources tmp/r25memo/, bulky NVME waves/r25-memo/)

- sep1.py (R24 TSV band decomposition; ROOT placeholder — point at lanes/r24-tL5d extract) + massrank.py (profdata block-mass ranker).
- show-T0/L9/L0only.txt (252KB) + mass-T0/L9/L0only.txt + asmcensus-locus.txt (base/T0/noL0) + profdata.md5 (T0 16683192 EXACT + noL0 4037828b).
- NVME (not committed): pgo/ (tip-T0 + bench-gen + show-all), pgo-noL0/, pgo-L9/, cov/ (llvm-cov L9 hot lines), asm/ (enc-base/pgo/noL0.s), ident/ (24/24 bytes), sep/ (TSV extract).

## bus

- ANNOUNCE + BUS-UP consumed + dispatch triples. notifies: sep1 x2 (tL5d relay + dispatch), mL0e1/FORMAL x2 (mL9 + dispatch), pgoclose4 x1. inbox drained each turn (full-body discipline after 1 head-cut loss, mL9 resend requested). PRELIM SLA armed throughout. Air NONE held. PMU none (yields).
- open at checkpoint: hunters mid-wave (mL9 B1reg staging, tL5d B1P2 apply, matrix prep). late-Q risk: resident until LAND (never close early).

## consumes

- LANE-R24-LAND + SKIPPED S41 + RULING-L0-DROP1-ENCODE + RULING-PGO-SHIP + ANSWER-r24-{mL9-1,tL5d-3} + ANSWER-r23-tL9d-1 (own) + QUESTION-r25-mL9-1 + DROP-r25-mL9-{prereg1,prereg2,knob1} + lanes/r24-tL5d TSVs (60) + cmp.py q() + tip src (enc 3fec8aa3/dec 0dae2df4) + tmp/r24memo/patch/asmcensus.py.
