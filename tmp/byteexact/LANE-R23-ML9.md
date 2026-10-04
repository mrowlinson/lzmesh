# LANE-R23-ML9 (M2-KILL + T0-gate +4.4/+4.3 HOLD + T3-KILL + methodology RE-GATED live; HOLD)

branch: lanes/r23-mL9 | base: lanes/lane-4 @9a4c6fc0c (R22 land, 0 ships, H9 tip enc 3fec8aa3).
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r23-mL9 | style: caveman.
verdict: HOLD lane (T0-gate mL9e +4.4 SEP std / +4.3 SEP drop-1, short of 5; M2 killed -2.6 layout; T3 killed dominated; methodology verified live, not ruled out; plateau +5.0 + L0-flag banked). 0 ships.

## 0. HEADLINE

- mission part 1 (RE-GATE) DONE: R23 drop-rep1 methodology verified LIVE on Air n=35 (gate std margin 0.15 touch-SEP > drop-1 margin 2.98 solid; flip 3/3 rounds + gate). matrix-3 adopted (bench-warmup k=7 withdrawn for comparability); tool verified EXACT first-hand (drop-0 IDENTICAL, R22 +3.8/1.81 EXACT). memo ADD1 concurs drop-1-primary + HOLD rules. NOT ruled out.
- M2 KILLED (-2.6 layout): M23B1P2+PGO prescreen +3.7 OV (hole -1..-2.5 structural all enc cells) > no-M2 07700a11+PGO +6.3 SEP, same rig same day. M2 (-1cbz/-1mov, -8B hot-path shift) poisons PGO layout. train exonerated (52,646=52,646 matched). M2 SOUND (bytes), banked solo-only.
- T0-GATE n=35 (07700a11+PGO): mL9e std +4.4 SEP (margin 0.15) / drop-1 +4.3 SEP (margin 2.98). SHORT of 5 both analyses => HOLD, no ruling needed. 0-slower std; mL0e -3.5 SEP-SLOWER drop-1 (methodology flag for land: drop-1 amplifies reversed-gradient L0). L5 HELD (+5.6/+6.5 SEP). layout gate correctly UNRUN.
- pre2-vs-gate (+6.3>+4.4) EXPLAINED: REPS composition (REPS=3 cold-heavy vs REPS=7 warm-dilute; opt flat across REPS, base climbs through rep7). LESSON: prescreen REPS must match gate REPS (banked; T3 ran REPS=7).
- T3 KILLED (dominated): n=14 mL9e +4.5 OV (run1 excursion) + L5 collapse (+0.4/+2.0 vs T0 +5.6/+6.5). L9-mass 3.7%>10.4% spends L1/L5 codegen, buys nothing on L9. diet-gamble LOST. no T3-gate (4.5 << 5.5 bar).
- banked: warm-plateau +5.0-5.1 (rep7 paired gap; R24 pre-registered-warmer-rig seed) + laypad7 8d3787b0 (+88, IDENT 12/12, script staged) + M23-solo +0.4 re-verified + B1-mixed re-proof (116KB EXACT, ALL/0) + deterministic PGO trains (Air==local md5s 3x) + PGO-IDENTs throughout.
- bytes: 07700a11 IDENT 24/24 + units x2 1076/6/0 + PGO-IDENT 12/12 (T0 local+Air, T3 local+Air) + PGO tiers smoke/HOLD/FRESH/FULL all PASS (12784+3008+3008+1232 cells, 0 NEW) + non-PGO mirrors PASS + scalar smoke PASS. d77: my 7pgo-d77 57904/0 PASS + R22 cited (same md5). M23/M2-vehicle soundness fully proven (HOLD/FRESH/FULL + PGO mirrors bt-PASS 10/10). L5-neutrality HELD every arm. NEVER make clean post-merge (no clean run).

## 1. VEHICLES (banked/killed)

- SHIP-CANDIDATE (HELD): 07700a11 (B1+P2+M3tL9, banked f468e4249, credited r22-tL9) + T0-PGO Air-trained (profdata 73c1da66 pinned in ab-pre2/ + ab-gate/). gate +4.4/+4.3.
- KILLED: M2 in PGO stacks (-2.6 layout; solo banked, SOUND) + T3-train (dominated; recipe/profdata e79ee5b4/binaries banked ab-t3/) + M23B1P2 408c6642 (vehicle, superseded; soundness proven).
- STAGED (unrun, banked): laypad7 8d3787b0 + r23ab-laypad.sh (veh-vs-lay n=35, 0-SEP-either-way gate for any future ship claim).
- pins: base 3fec8aa3 / dec db4ae6b7 / 07700a11 / laypad7 8d3787b0 / droprep1 255ef543 (vendored copy, credited r23-matrix; canonical on matrix branch).

## 2. AIR (4 burns, all exit 0, serial clean)

- pre1 n=6 (M23B1P2+PGO): mL9e +3.7 OV-touch std / +3.4 SEP n=4 drop-1. SHORT. load 1.97. evidence ab-pre/.
- pre2 n=6 (07700a11+PGO): mL9e +6.3 SEP std / +6.0 SEP drop-1. M2-kill. load 1.52. evidence ab-pre2/.
- gate n=35 (07700a11+PGO): mL9e +4.4 SEP std / +4.3 SEP drop-1. HOLD. load 1.19. evidence ab-gate/.
- t3 n=14 (07700a11+T3-PGO): mL9e +4.5 OV std / +4.6 OV drop-1. T3-kill. load 1.16. evidence ab-t3/.
- hygiene: claim-poll + CONFIRM x4 (no pre-CONFIRM submit) + idle-checks + 60s cooldowns + RUN-START/STOP + pulls complete + remote-clean + RELEASEs (all rm-verified). serial 4 holders 0 contention. pp: pre2 std rel +6.3pts/gap +2.4pp; gate std rel +4.4pts/gap +1.7pp, drop-1 rel +4.3pts/gap +1.6pp (R23 apple 296.91).

## 3. KILLS (with cause)

- M2 from PGO stacks: -2.6 layout damage (same-rig same-day isolation). solo banked (SOUND, D1 +0.4 stands with M3).
- T0-stack as ship: +4.4/+4.3 decisive below-bar (margin to bar 0.6-0.7, bands solid).
- T3-train: dominated by T0 (flagship OV vs SEP, L5 collapse). line closed R23.
- M23B1P2 vehicle: superseded by 07700a11 (M2-free). soundness record complete.
- k=7 bench-warmup (own idea): WITHDRAWN for comparability (matrix-3 analysis-side standard adopted).
- post-hoc drop-2 (warm-plateau +5.0): NOT claimed (p-hack clause); banked as R24 pre-registered-rig seed.

## 4. COMMS

- filed: ANNOUNCE + hb1-6, DROP gates1/pre1/pre2/gate1/t3 + notifies, QUESTION-1 (Q/A 1/1 FORMAL+ADD1), matrix battery unblock x3, tL9d FYI x2, dispatcher x12 (claims/CONFIRMs/RUN/RELEASE/drops); ~30 sent; all consumed.
- consumed: BUS-UP + R22 LANE/records/drops + RULING-PGO-SHIP + matrix-3/methodology-ADD1/matrix-1/matrix-2 + memo climb1/pgoclose2/deccensus1 + tL9d-prof1 + ANSWER-1 PRELIM/FORMAL/ADD1 + every routed msg (inbox drained per-turn; answers/ re-checked before finalizing).
- footguns owned: OUT-dir sed miss (pre2/gate OUT stayed ab-pre; pre2 recovered fully, gate fixed pre-submit; laypad correct) + oracle-vs-tree confusion (caught same-wave: gate is base-vs-tree, quoted tL9 stack1; unblocked matrix) + filename-keyed profile artifact (57k vs 52k; redone matched IDENTICAL).

## 5. EVIDENCE

- branch port/bench/air/r23mL9/: enc-base.c (3fec8aa3) + enc-07700a11.c + enc-new.c (408c6642, dead vehicle staged) + enc-laypad.c (8d3787b0) + droprep1.py (255ef543 vendored) + r23ab-{prescreen,pre2,gate,laypad,t3}.sh + ab-{pre,pre2,gate,t3}/ (cmps x2 + TSVs + GATE.log + builds + md5s + idents x2 + profdata, bins stripped).
- branch port/results/r23mL9-{full,hold,fresh,d77,smoke,smoke-scalar}/ (summary.json + empty findings.jsonl, R21 land-shape; PGO tiers canonical, ship config; smoke-scalar non-PGO). d77: my 7pgo-d77 57904/0 PASS (2793s) + R22 tL9 d77 cited (same bytes).
- branch tmp/r23mL9/: patch/ (mk_laypad.py + mk_b1census.py + census.sh) + beds/ (enc-m23b1p2.c + b1census.json + summaries).
- branch tmp/queries/QUESTION-r23-mL9-1.md + tmp/hints/drops/DROP-r23-mL9-{gates1,pre1,pre2,gate1,t3}.md (force-added, tmp/ ignored).
- branch tmp/byteexact/LANE-R23-ML9.md (this file).
- NVME waves/r23-mL9/: veh/ (all bins + logs + gates) + rep/ (R22 replication) + b1/ (banked stack) + fnmatch/ + tmp/ — scratch, excluded.

## 6. VERDICT: HOLD lane (0 ships)

- bar: 0 SEP-slower anywhere + >=5 rel-pts SEP flagship (Air n=35 A/B). best: gate +4.4/+4.3 SEP (short 0.6-0.7) + drop-1 mL0e SEP-slower (flag, moot for verdict). no ship claim. layout-perturb gate UNRUN (correct: no claim). L5-neutrality HELD (all arms).
- land: tip port/src == base (untouched; verify md5 at wrap). merge records only: LANE + Q + drops + tmp/r23mL9/ + port/bench/air/r23mL9/ + port/results/r23mL9-*/. vehicles NOT for merge (07700a11 banked = tL9's bytes; M2/T3 killed).
- R24 seeds: warm-plateau +5.0 (pre-registered warmer rig) + laypad7 staged + L0/drop-1 ruling (load-bearing for any PGO ship) + prescreen-REPS-must-match-gate + M2-solo banked + huf-pack 0.3 (bounded 0.5-1.0, still unbedded).
- pp conventions (flagship mL9e, R23 apple 296.91): gate std rel +4.4pts + gap-share +1.7pp; gate drop-1 rel +4.3pts + gap-share +1.6pp.
