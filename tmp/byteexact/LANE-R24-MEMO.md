# LANE-R24-MEMO (resident memo: 3/3 levers + Q/A 2/2 FORMAL)

branch lanes/r24-memo @add6cd20d (R23 land: tL9d D1P4+PGO SHIP +23.8 tip, enc 3fec8aa3/dec 0dae2df4 EXACT first-hand). bed-only lane: port/ zero-diff. box load ~131 all wave: wall untrusted, counts/bytes/static only.

## drops x3 (one per lever)

- DROP-r24-memo-deccensus-L5: L5 decode census 12/12 EXACT byte-closed on D1P4 tip. tL5d 96.4% short-match ops (37.9K ops); mL5d bulk 70.1%; sm3 L5-only delta +53% ops (1.2% bytes, direction not prize); tL9d EXACT-replicates R23 (D1P4 mix-neutral).
- DROP-r24-memo-plateau1: warm-plateau support on R23 gates. W0 does NOT flatten intra-run ramp (rep1-cold every run); PGO climbs ~1.5-2.7x steeper (follows binary, laypad both-PGO both steep); plateau reps5-7 <=1.15% tight; zeros 0.00%. drop-rep1 legitimacy unchanged; PGO drop-1 deltas partly ramp-shape (matrix note).
- DROP-r24-memo-pgoclose3: tip-T0 rebuilt (16683192 NEW, PGO-IDENT 24/24) + fusion mega-fn + 8 colds. reprice: tL5d +6.2 OV THE closer (rel +6.2/gap ~+3.0); tL9d shipped +23.8/+11.3; mL9 needs +0.6-0.7 + L0 ruling owed. L5-neutral holds.

## Q/A 2/2 FORMAL (diff 0)

- QUESTION-r24-tL5d-1: PRELIM in-SLA (Q 10:22:07, PRELIM 10:23) + FORMAL 10:27. full token census (tok/litf/sel/lenf/sbh/malloc 16/70543+16/69889) + >2% table. EXACT-concurs tL5d-census1 on every shared counter; bucket-def deltas reconciled. CONCUR shared-surface attack + hunt order; ADD lenf1 +13.5% as L5 micro-surface.
- QUESTION-r24-tL5d-2: PRELIM in-SLA + FORMAL 10:30. tip-T0 codegen census (comp_block 4919-line fusion + 8 colds + build +33% ld; sym_fast identical) x PMU frame (replay ~40/un32 ~21/build ~13/sub ~9). +6.2 lives in fusion + cold-split + build-unroll. saturated: inline dimension only. OPEN: S1/R1/B1/P2 all stack.

## beds (sources tmp/r24memo/patch/, NVME waves/r24-memo/)

- deccensus/: mk_deccensus.py (re-pinned 0dae2df4, anchors PASS unmodified; R24-Q1 token extension: 3 token sites + 3 sb sites + P4 pair) + census_cli. 12/12 EXACT + re-gate + closures (262143+1, 131071+1) + sbh==new EXACT.
- deccensus/mallocnt/: libmallocnt.c (count-only interpose) + dec_nt.c (nodec-calibrated, FNV gate). 16/70543 + 16/69889; nodec baseline deterministic 4/4.
- plateau/: plateau.py (R23 unmodified) over 7 R23 gate/lay analyses (5 runs x 7 reps medians, archived plateau-r23gates.txt).
- pgo/: T0 make-pgo (NVME PGODIR) + PGO-IDENT 24/24 + llvm-profdata show-all.txt + dec-base/pgo.s + asmcensus.py.

## bus

- ANNOUNCE x2 (pre-boot, bounced home, triples intact) + BUS-UP + dispatch-ack consumed. tag-drop learned mid-wave (tagged subjects self-bounce; untagged resends route clean). notifies: deccensus-L5 x4, plateau1 x4, pgoclose3 x4, PRELIMs + FORMALs. inbox drained each turn to rc=2. Q PRELIM<=15min armed throughout. Air NONE held. PMU FREE/yielded.
- open at wrap: hunters mid-wave (tL5d S1/R1/B1/P2 priced post-prof1; matrix Air-held serial; mL9 dark at last check). late-Q risk: successor/LAND polls queries/ + inbox.

## consumes

- RULING-PGO-SHIP + LANE-R23-LAND + DROP-r23-{memo-climb1,memo-deccensus1,memo-pgoclose2,matrix-1,matrix-2-pgo,matrix-3(+ADD1),mL9-gates1,mL9-t3,tL9d-prof1,tL9d-stack1,tL9d-verdict1} + QUESTION-r24-tL5d-{1,2} + DROP-r24-tL5d-{census1,prof1} + ANSWER-r24-tL5d-{1,2}-{PRELIM,FORMAL} + BUS-UP + D1P4-diff + R23 gate TSVs (in-tree).
