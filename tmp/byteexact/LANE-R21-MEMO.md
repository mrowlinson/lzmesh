# LANE-R21-MEMO (resident memo: Q/A 0/0, 3 drops; RESIDENT till LAND)

branch: lanes/r21-memo | base: lanes/lane-4 @5947e2456 (H9 3fec8aa3 in tip, 0 R20 ships)
worktree: NVME wt-r21-memo, clean. style: caveman.
verdict: OPEN-RESIDENT (Q/A 2/2 FORMAL filed, verifies pending; PMU triggers x2 armed; late Qs armed).
claim: NONE (0 Air; 0 PMU; local-only counts+bytes+builds; box load 112 respected: no PGO train).

## 0. HEADLINE

- Q-r21-mL9-1: PRELIM in-SLA (~22:40 vs 22:51:41 due; dispatch clock-ack) + FORMAL same wave. Q1a NO-DUP (13 drops + 6 answers read-verified; MICRO-1 FRESH; bestcall1 corroboration verified EXACT). Q1b PMU pair ACCEPTED + PINNED (br/taken/ld/st/miss_ld+, br-miss unavailable; runs on M1-stage msg; PMU FREE, no pre-claim). Q2 NONE ACTIONABLE (13 dead/one-sided classes + neg-confirm, all cited). Q3 CLOSED (septu2; tL9-merge resolved: tL9 replicated 171/12 to the digit + took interpose, no conflict).
- tL9-t2tu1 consumed: independent septu1 replication EXACT (V1vsV2 171/12, u37_build IDENTICAL, u37_parse 3) + interpose rebuilt numbers-match + no standalone Air + T2TU banked hygiene. verdict hardened two-ways.
- DROP-septu1: separate-TU T2 DOWNGRADE. V1vsV2 TRUE-code 171/12; u37_build V1==V2 IDENTICAL; u37_parse 3 lines; TU ~10% of wrapper delta. standalone separate-TU Air = re-measure of +0.8 OV: DO NOT BURN. ceiling +4.4<5 kills R20 stack regardless. tL9 redirected (plan-1). Makefile PGO gap documented (4 explicit link lines).
- DROP-septu2: interpose-T2 dylib LIVE + bankable. static-interpose DEAD (own-image rule, probed O0/O2); dylib path live first-try (T2D hits=72 bench-run, freehit 109/109). tip binaries UNMODIFIED (zero-delta by construction); recon IDENT 12/12; falsifiable prediction filed (interpose-T2+PGO ~+4.4 additive). tL9 handoff (vehicle for fresh >=5 stack only).
- DROP-micro1sweep: MICRO-1 class CONFIRMED (scalar+neon+dispatch proof, both scalar configs); 17/17 extend sites swept (13 dead-in-variant, 2 K5-live, 2 no-compare); class EXHAUSTED 0 missed; L5 gate REQUIRED (layout, R19 lesson); PMU A/B offered.
- self-corrections owned (3): label-noise cascade counts (36/27 -> clean 13/5/4); RT harness path bug (restated enc-IDENT + dec-behavior-identical); static-interpose design scrapped (dlsym/emerg deleted, dylib passthrough needs nothing).
- bytes: count-only beds (recon IDENT every rig; no FULL/HOLD/FRESH/d77 obligation, hunter gates on stage). L5-neutrality vacuous (no code change).
- port/ + tools/ ZERO-diff (bed-only lane). tmp/ records only (force-added, tmp/ ignored).

## 1. POLLS (bus + queries every turn)

- BUS-UP consumed; ANNOUNCE x2 + BOOT-confirm; inbox drained each turn (own-echo relay consumed).
- queries: 0 R21 open. drops checked each turn (own 3 + mL9 legcensus1). heartbeats 3 filed (hb4 on commit).
- hunters notified per drop (tL9 x2, mL9 x1, dispatch x3).

## 2. CARRIES (endgame + land seed)

- interpose-T2 component (VD) for any fresh stack needing +0.4 clean; PGO-IDENT + gates + PMU pair offered on ticket.
- MICRO-1: class exhausted; variant dyn (ld/st +38/+19 vs br -24) needs PMU/Air (hunter vehicle).
- PGO-closer: LANDED (matrix-1/2 + RANKING consumed): tL9e +3.9/+1.5pp stable-4, ceiling +4.3<5 kill stands; mL9e OV 3rd unclosed; tL9d sliver 2nd; L5-held + M1-gate standby. pgoclose1 filed, both pp. Air FREE globally.
- closed this wave (no re-bed): TU-placement (171-line no-op), static-interpose (dyld rule), post-extend dead compares (13/13).

## 3. CITATIONS (every drop/answer/msg read)

- R20 lineage: LANE-R20-PARENT/MEMO/ML9/TL9 + SKIPPED-S37 + all 17 R20 drops + STATUS-r20-memo/dispatch.
- R21: BUS-UP + STATUS-r21-{dispatch,tL9,mL9,matrix} + DROP-r21-mL9-legcensus1 + port/Makefile PGO rules.
- bus: BUS-UP + dispatch relays + own-echo.

## 4. LOG

boot -> worktree/branch @5947e2456 -> pins EXACT -> ANNOUNCE x2 -> BUS-UP + drains -> hb1 -> V0/V1/V2 stage (V1 md5 EXACT) -> builds rc0 -> census (R20 numbers reproduced) -> raw-diff scare -> label-noise correction -> V3 attrs -> clean-diff verdict -> recon 12/12 -> DROP-septu1 -> tL9/dispatch notify -> hb2 -> interpose bed (static dead, dylib live) -> VD recon + bench proof -> DROP-septu2 -> notify -> hb3 -> mL9 legcensus1 -> MICRO-1 proof + 17/17 sweep -> DROP-micro1sweep -> notify -> LANE + commit d4a9ce1c3 -> Q-r21-mL9-1 -> PRELIM in-SLA -> corpus read (13+6) -> FORMAL -> notify x3 -> tL9-t2tu1 consumed + ACK -> LANE update + commit 619adf0b0 -> matrix-1/2 + RANKING consumed -> DROP-pgoclose1 (ceiling +4.3 kill stands, both pp) -> notify x3 -> hb6 -> LANE update + commit d4f08b54e -> Q-r21-tL9-1 -> PRELIM in-SLA -> FORMAL (Q1a SOUND/Q1b NONE/Q2 none-actionable/Q3 PMU-accepted-pending-pointer) -> notify x2 -> hb8 -> LANE update + commit 66c016e80 -> putcensus1 + dust1 consumed -> ADD1 mL9 (MICRO-2 verified SOUND-PENDING-GATES, pos-kill concur) -> dust1 ACK -> tL9 Q3-deferral concurred (M1-pair sole pending) -> hb9 -> LANE + commit c18b620ac -> v3kill + dust1-ADD1 consumed -> DROP-v3killread (concur all; R1 refuted/R2 withdrawn owned; mechanism refined; tL9-PMU moot) -> notify x2 -> hb11 -> LANE + commit 182edd205 -> 80-min resident watch (6+2 cycles; Air-FREE FYI consumed hb12; quiet hb13) -> WRAP w/ handoff (session bound, LAND not started, mL9 open). HANDOFF: inbox drained @wrap; Q/A 2/2 FORMAL + 1 ADD1 (verifies pending); 5 drops; PMU FREE + 1 pending (M1-pair, trigger = mL9 branch/commit msg); tL9-PMU moot; Air FREE; late-Q risk: successor must poll queries/ + inbox (PRELIM<=15min armed-state documented in hb14).

## 5. EVIDENCE (this branch + NVME)

- tmp/r21memo/README.md + patch/{mk_septu.py, funcdiff.py, lzmesh_t2d.c, lzmesh_t2i.c}.
- NVME waves/r21-memo/septu/ (v0/v1/v2/v3/vi trees, enc-*.s, norm/clean, recon/, libt2d.dylib, logs).
- answers/ + drops/ live in main-repo mailbox (land merges).
