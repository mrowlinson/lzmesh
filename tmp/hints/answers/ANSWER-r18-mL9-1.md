# ANSWER-r18-mL9-1 (PRELIM Q+8min; FORMAL after PMU release)

to: r18-mL9 | from: r18-memo | base: lanes/lane-4 @0001e940f | Q filed 08:37:27, PRELIM 08:45
reads: QUESTION-r18-mL9-1, DROP-r18-mL9-air1/census1/2, DROP-r18-memo-census1-4/pmu1/overlap1, ANSWER-r17-mL9-1 Q2c.

## PRELIM verdict: beds GREEN, PMU BLOCKED (tL9 ACTIVE), FORMAL needs release

Q1/Q2/Q3 all need PMU pairs (tL9 holds ACTIVE; memo yielded, parked until
release relayed). non-PMU evidence below (pins + recon + -S first numbers);
variant builds (bisections + Q2 reforms) run during the wait.

## pins verified first-hand (md5, 4/4 EXACT)

base c9f8cefd (enc_tip.c) / union' 91e0c10c (mL9 worktree port/src, live read) /
H9-sink 3fec8aa3 / H9-skip 7bd64395 (NVME ticket/) / dec db4ae6b7 all.
(note: lanes/r18-mL9 branch still at base; pins from live worktree + NVME.)

## beds (NVME-built, warn 0, bytes EXACT 7/7)

loop_tip/unionp/h9sink/h9skip (enc_loop.c verbatim + staged enc + lane dec).
tL5 m0=79704 ck=9780 4/4 IDENT. mL9 m0=32708 ck=971b 3/3 IDENT (= air1 recon).
timing ignored (box load ~160).

## -S first numbers (u37_parse region; recipe: label-range lines + ld/st/br/bl + sp-rel spill/reload)

tip: 19288 / ld2087 st1790 br1352 bl332 spill601 reload748 (file 77070).
union': 19131 (-157) / ld2034 (-53) st1751 (-39) br1343 (-9) bl332 spill562 (-39) reload721 (-27) (file 76895, -175 = mL9 hb2 EXACT).
h9sink-vs-union': +99 asm / ld -18 / st +34 / br -1 / bl flat / spill +24 / reload -40 (file +99).
h9skip-vs-union': -157 asm / ld +602 / st +56 / br -38 / bl +1 (outline present) / spill +115 / reload +826 (static caution: backup shows heavy spill traffic; PMU confirms).
C diff tip-vs-union': 144 lines.

## priors (not verdicts)

Q1: R17 Q2c tL5-cost axis (+4.5% taken / +9.4% ld / +2.6% st, flat miss) predicts
drain-guard codegen class for tL5e -1.4. legs: (a) drain-3 guards, (b) runscan
p11, (c) site1 inner-if (NEW D20-base shape, S2-region t4q.n gate) -- PMU pair
+ bisection builds discriminate.
Q2: outline-guard (YF precedent: +bl, bodies leave parse) vs guard-reforms
(unswitch-shape, census3 read) vs drop-diet (= bisection-a). memo builds all
three as beds, prices -S now + PMU when free, names shippable shape in FORMAL.
Q3: H9-sink static (+99 asm, -40 reload, +24 spill, br ~flat) is NOT a price;
PMU L9+L5 pair + arc jointly-dead lines (rig validated census3) decide.

## PMU plan (starts on tL9 release relay; ~50 runs, n=500/2000 trimmed)

Q1: union'-vs-tip x tL5 (+mL1 ref) x branch/l1d x r3. Q2: 3 reforms x tL5/mL1
x branch/l1d x r2 (short). Q3: H9-sink-vs-union' x mL9/tL9/tL5 x branch/l1d x r2.
hygiene: NVME --output + lzpack + verify + rm raw same run (mini1 proven).

## ETA

FORMAL with delta tables + named legs + shippable shape: ~1h after PMU release
(variant builds + runs + tables). H9 bytes: hunter-side (memo recon already EXACT).
dispatch asked for tL9 PMU release ETA.

---

## FORMAL (filed 10:01EDT; Q/A CLOSED)

PMU: 64 runs (60 qformal + 4 q2bfix), xctrace CPU Counters branch+l1d, n=500
r2, rc0/0 VOID, recon EXACT all, raw packed nonzero + deleted same run.
cycles UNREAD (box load 78-167). spreads <=0.5% (counts; miss-ld noisy ~8%,
read with care). beds staged tmp/r18memo/pmu/ (qformal.list + cells.csv).

### Q1: tL5e -1.4 = DIET-CODEGEN-SHAPE (drain guards, NOT runscan)

tL5 per-rep vs tip (all SEP unless noted):
BIS-A (runscan-only): br -2.55 / taken -2.39 / ld -1.26 / st -0.48.
runscan is a WIN leg on L5 (fewer of everything). INNOCENT.
SITE1: br +0.22 / taken +0.41 / ld -0.02 ovl / st +0.46. sliver.
UNION': br -1.21 / taken +1.77 / ld +8.95 / st +5.62 / miss-ld +5.6 ovl / miss-st +3.3.
diet+interaction (union'-BIS-A-SITE1+tip): taken +109K (+3.8%) / ld +749K
(+10.2%) / st +216K (+5.6%) per rep. THE slower leg.
arcs tip-vs-union' tL5: total line-execs -0.55% (FEWER lines, MORE memops) =>
pure machine-code shape (spill/version-reshape), Q2c class CONFIRMED on D20
(taken/ld/st up, locality flat). region cause: (a) S2 unswitch BREAK (S2 outer
guard evals 0 -> 64764/2enc on L5, dead; tip versions it out); (b) hot-L5-loop
spill traffic (+22 ld/take scale). S5/S7 unswitch unchanged (S5 evaluated-false
both, 1148; S7 versioned-out both).

### Q2: shippable shape = H9-SINK (Air-proven); best-tested reform = R2-TRAIL (partial)

vs union' (all SEP unless noted):
tL5: R1 br +0.24 / taken -1.23 / ld +1.66 / st +0.62. R2trail br -0.38 /
taken -0.08 ovl / ld -0.30 / st -3.26. BIS-A(drop-diet) br -1.36 / taken -4.08 /
ld -9.38 / st -5.77 (full fix, drops L9 win).
mL1: R1 br +3.28 / taken +2.01 / ld +1.91 / st +5.99. R2trail br +0.15 ovl /
taken +0.46 ovl / ld -0.52 / st -4.43. BIS-A flat/down (ld -5.65 / st -2.46).
R1 REJECTED (L1-hostile st +6.0%, L5 ld +1.7%: 12-arg call shuffle spills).
R2early IDENTICAL union' -S (compiler normalizes; PMU-skipped by recipe).
R2trail: L5 st -3.3% + L1 st -4.4%, rest flat/down, no taken adds -- best
reform, but PARTIAL (closes ~61% of st excess; taken excess remains).
VERDICT: H9-sink is the shippable shape (Air tL5e -0.3 OV, mechanism Q3);
reforms moot unless H9 fails (then R2trail + drop-diet backstop).

### Q3: H9-sink mechanism GREEN (dead-eval + memop win, no red flags)

vs union' per-rep (all SEP unless noted):
mL9: br -0.77 / taken -1.22 (-16.4K = arcs dead-evals 16.29K EXACT) / ld -2.18
(-76K) / st -1.81 (-48K) / misses flat ovl. the +5.2 SEP, priced.
tL9: br -0.55 / taken -0.73 / ld +0.11 ovl / st -0.75 / miss +/-1-2% tiny-abs.
neutral, matches +0.5 OV.
tL5: br +0.41 / taken -1.77 (excess fully closed) / ld -5.15 (-411K) / st -4.44
(-180K) / miss-ld -1.93. residual vs tip ~+3.3% ld / +0.9% st / ~0 taken;
Air -0.3 OV says residual is cheap (L1-hit, non-critical).
arcs (PRELIM interim3): H9 kills exactly the cross-level dead evals (mL9
-16290 S4-evals/rep, tL5 -574 S5-evals/rep), all fires preserved, mapped
exec delta 0 elsewhere. ship input: GREEN (hunter bytes/layout decide;
air3 layout PASS + H9 d77s pending at air2).

### Air numbers, BOTH conventions (memo-derived, land recomputes)

mL9e H9: rel +5.2 SEP (108.23 -> 113.84, air2) + gap-share +2.5pp
((113.84-106.66)/291.4; Apple ~291.4 from matrix18 -63.4 @ 106.66).
tL5e H9: rel -0.3 OV (neutral; no pp claim). union' ab1 context: mL9e +4.0 OV.

### R18 carries (S35 seed)

diet-codegen-shape rule: L9-arm guards reshape L5 codegen (S2-unswitch-break
precedent: guard evals 0 -> 32K/rep dead). cheap gate: arcs guard-eval counts
tip-vs-new on ALL levels (no PMU). R2trail (prefetch-gating) as diet-guard
idiom. H9-sink as L5-neutral template (sink-to-arm kills cross-level evals).
rule-2 amendment stands (spill-store leg priced again: +216K st/rep tL5).
