# LANE-R22-ML9 (FRESH MICRO-3 + rep-climb SEP-flip + stack +0.0 dissected to T2D; HOLD)

branch: lanes/r22-mL9 | base: lanes/lane-4 @2c5fc993f (R21 land, 0 ships, H9 tip enc 3fec8aa3).
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r22-mL9 | style: caveman.
verdict: HOLD lane (stack dead w/o T2D: 4.1-4.8 <5; M23 banked +0.4; T2D killed -4; drop-1 procedure + T3 + predictions banked). 0 ships.

## 0. HEADLINE

- rep-climb FOUND (mL9e PGO OV root cause): rep1>rep7 +3.9% base/+4.4% opt (R21 PGO), corroborated R20 + R21-matrix (+6.2%). gradient = rep shortness (mL0e 7.6% > mL9e > ... > tL9e 1%). position-paired gaps all favor opt (+2.9..+5.3): pooled cold-vs-warm artifact.
- drop-rep1 flips SEP 2/2 rounds, 0 -SEP: R21 mL9e +SEP +4.4 margin 1.15 (+ tL5d/tL9d SEP); R22 mL9e +SEP +3.8 margin 1.81 (same 8 SEP). medians ~unchanged (narrowing). memo: SUPPORT prospective / OPPOSE retroactive (ruling needed).
- M2 BUILT (put_huff n==0): enc 04dd7b90, pins EXACT, smoke 4928/0 PASS.
- M3 FRESH (i5ts write-only calloc>malloc): enc cf2429be, proof source-complete (receivers void, ho_tc 0 consumers, 0 reads, all env), memo CONCUR SOUND + NO-DUP + OOM-identical (ANSWER-2-Q1). L9-only: L5-neutral by construction. adopted by tL9 (credited).
- M23 (M2+M3): enc be2b624b, pins EXACT, -S -4. bytes FINAL: smoke 4928/0 + 1232/0 x2 + FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 + units x2 1076/0, all PASS warn0. L5-neutral (mL5e +0.6 D1).
- stack prescreen n=6 (M23+PGO+T2D): mL9e +0.0% OV (rel +0.0pts + gap-share +0.0pp vs R22 apple 296.91). 5 SEP elsewhere (PGO active). PGO gain missing L9-both (-3.7) + mL1e (-3.6) + mL5e (-2.4).
- D1 (M23-solo): mL9e +0.4 (rel +0.4pts + gap-share +0.2pp) / tL9e +0.6 (+0.6pts/+0.2pp vs 227.07) / mL5e +0.6 (+0.6pts/+0.2pp vs 349.16) OV, 0 slower. M23 LIVES (M1-class refuted). T2D guilty by elimination (~-4 hole).
- hole forensics (load-proof): T2D-scan counts ~1% (5456 iters/2enc) << -4%; codegen identical (Air-use==local==tip PGO, ld/bl/br/cmp EXACT); profile diff benign (same decisions); env/toolchain clean. residual -3% mechanism OPEN (memo gap-filed).
- yielded Air to tL9 (their B1P2M3+PGO ~5.0 ship-shot, no T2D). ASK2 answered: B1 adoptable YES (mixed +0.1-0.2, ea870b576), adoption contingent on their prescreen validation (pending at wrap). ASK1 (L9-gain-intactness) pending at wrap; either outcome leaves this verdict HOLD (mechanism attribution only).

## 1. VEHICLES (banked)

- M23 @be2b624b: M2 (put_huff n==0 delete, R21-priced) + M3 (i5ts calloc>malloc, FRESH dead-bitmap family first). patchers tmp/r22mL9/patch/mk_micro{2,3}.py. staged port/bench/air/r22mL9/enc-new.c.
- -S: file 76994>76990 (-4); u37_parse/u37_build census IDENTICAL tip-vs-M23 (PGO + non-PGO). layout-pure.
- T3-train (L9-boost PGO alternative): built, IDENT 12/12, u37_parse +508 (ld +15%, spills DOWN), u37_build +69%. needs prescreen (r22ab-pgot3.sh staged). diet-gamble flag respected.
- T1 (L0-boost 200>25): KILLED as no-op (u37 IDENTICAL to T0; L0 mass doesn't perturb L9).

## 2. AIR (2 prescreens, both exit 0, serial clean)

- stack (pid 12519): mL9e +0.0 OV (rel +0.0pts + gap-share +0.0pp). gates: pins 4/4, warn0 (use-warn2 known class), IDENTs 12/12 x3, T2D live (hits=56). 5 SEP faster / 0 slower / 19 OV. evidence abstack1/.
- D1 (pid 12926): mL9e +0.4 / tL9e +0.6 / mL5e +0.6 OV, 24 OV, 0 slower. NEW-IDENT 12/12, warn0. evidence ab1/.
- hygiene: claim-poll + CONFIRM (visible-await honored D1) + idle-checks + 60s cooldowns + RUN-START/STOP + pulls complete + remote-clean + RELEASEs. serial 3 holders 0 contention.

## 3. KILLS (with cause)

- full stack as-built (M23+PGO+T2D): +0.0 prescreen, below gray (<=4.5). T2D-included form dead.
- T2D as stack leg: ~-4 on L9 (by elimination; mechanism gap open: counts ~1%). interpose-T2 +0.4 (text, septu2) does NOT transfer to mixed-L9/PGO-stack.
- T1-train: no-op (u37 identical).
- full-overwrite (i5v/i5m/ycon/ywin): DEAD (live default readers; yf_svisg default ON). ONLY i5ts dead (verified).
- page-fault climb mechanism: DEAD (rusage ~0). BP/uop: disfavored (memo timescale). DVFS: DEAD (inverted gradient).
- huf code+len pack (~0.3): PARKED R23 (table-repack project, ctx-shared risk, unbedded).

## 4. COMMS

- filed: ANNOUNCE + hb1-10, DROP-repclimb1/repclimb2/micro23/stack1 + notifies x8, QUESTION-1 + QUESTION-2 (Q/A 2/2 FORMAL), tL9 cross-talks x6 (M3-FYI/adopt-ACK/HOLD-warn/CLEAR/yield/B1-ACK), dispatch x10 (claim-polls/CONFIRMs/RUN/RELEASE/yield), ~27 sent total; 14 received, all consumed; 26 lane-acks on file (daemon triples authoritative at land).
- consumed: BUS-UP (resent after blind-pop) + R21 LANE/records/answers/drops + RULING-PGO-SHIP + R22 matrix-1/2 + memo pgoflip1/interpose1/memset1 + tL9 mblk1/prof1 + tL9 B1 msg + ANSWER-1/2 FORMAL + every routed msg (inbox drained per-turn; answers/ re-checked before finalizing).
- footguns owned: 1 blind-pop drain (resend-req, never again) + 1 pre-CONFIRM submit (timing skew, ACKd, visible-await honored D1) + 1 patcher anchor (fixed, asserted) + 1 stray ar typo (inert file lib$ in NVME only).

## 5. EVIDENCE

- branch tmp/r22mL9/: patch/ (mk_micro2.py + mk_micro3.py) + beds/ (8 summaries + t1/t3.profdata + enc-m3.c).
- branch port/bench/air/r22mL9/: enc-base.c (3fec8aa3) + enc-new.c (be2b624b) + lzmesh_t2d.c (9ebda3c6) + r22ab-m23.sh + r22ab-m23stack.sh + r22ab-pgot3.sh + abstack1/ (cmp+4TSVs+GATE+builds+md5s+identsx3+t2stat+profdata.md5, bins stripped) + ab1/ (cmp+4TSVs+GATE+builds+md5s+12IDENT, bins stripped).
- branch port/results/r22mL9-{full,hold,fresh,d77,smoke,smoke-scalar}/ (summary.json + empty findings.jsonl, R21 land-shape).
- branch tmp/byteexact/LANE-R22-ML9.md (this file).
- NVME waves/r22-mL9/: prof/ (T0/T1/T3/M23 trains + -S) + t2/ (T2D rebuild + scan-counter) + mcount/ (malloc census) + fault/ (rusage) + m2/ (variants + gates + units) + tmp/ (TSV forensics) — scratch, excluded.

## 6. VERDICT: HOLD lane + banked stack (0 ships)

- bar: 0 SEP-slower anywhere + >=5 rel-pts SEP flagship (Air n=35 A/B). best measured: stack +0.0 OV / D1 M23 +0.4 OV. no ship claim (nothing >=5). layout-perturb gate unrun (no claim, standing). L5-neutrality HELD (mL5e +0.6 OV D1; M3 L9-only by construction).
- land: tip port/src == base (md5 3fec8aa3 verified at wrap). merge records only: LANE + tmp/r22mL9/ + port/bench/air/r22mL9/ + port/results/r22mL9-*/. vehicles NOT for merge (M23 banked in staged enc-new.c + patchers).
- D2 SKIPPED with cause (not forgotten): M23+PGO-noT2 predicted +4.1 (still <5 even if perfect); tL9's B1P2M3+PGO prescreen tests shared M23-PGO independently (ASK1); re-add iff their read is gray. T2D-guilt stands on elimination (codegen-identical + counts + D1 + profile-benign).
- R23 seeds: M23 banked (fully gated, +0.4) + drop-1 prospective procedure (memo ruling text banked; flip 2/2 rounds 8/0) + T3 alternative-PGO (built, IDENT, script staged) + huf-pack ~0.3 (scoped, ctx-risk) + T2D -4 mechanism (memo gap open; residual -3% after counts) + B1-adopt-contingent (tL9 ea870b576, mixed +0.1-0.2, needs their prescreen validation).
- pp conventions (flagship mL9e, R22 apple 296.91): stack n=6 OV rel +0.0pts + gap-share +0.0pp; D1 n=6 OV rel +0.4pts + gap-share +0.2pp.
