# LANE-P29-MF (matchfinder MSH-shape rebuild: SHIP A1+A2+A3 stack; runskip KILLED)

lane: p29-mf | base: lanes/lane-4 @25236985 (tip verified, drift 0)
branch: lanes/p29-mf @a43362f7 (port/) + evidence (this filing)
box: counts/beds LOCAL; timing + byte gates Air M1 (easy-ssh submit, serial)
TARGET: in-process text gap via MATCHFINDER REBUILD toward MSH-shape.
style: terse, numbers-first. sizes/pins unchanged.

## 0. HEADLINE (ship/kill per step, Air-gated)

- A1 QUERY-FUSE: SHIP. No-compare head gates + call-free query legs.
  Air n=70 vs base: 4 SEP all opt-faster (text-L1 +3.3 / L5 +4.0 / L9
  +3.9, mixed-L5 +3.0), 0 slower. FULL/HOLD/FRESH NEW=0 FIXED=0.
- A2 TIER-FUSE (D2 revived): SHIP as stack. Peek reuses winning tier
  (i4_tier deleted). Air a12 vs base: 2 SEP (text-L5 +4.2, mixed-L5
  +3.0), 0 slower. Incremental-vs-A1 unmeasured (cross-run box drift;
  warm run load 2.41) — ships on 0-slower + 192K recomputes/enc gone.
- A3 STORE-INLINE: SHIP as stack. Store path inline. Air a123 vs base:
  4 SEP (text-L1 +2.4 / L5 +7.6 / L9 +4.4, mixed-L5 +5.9), 0 slower.
- B RUNSKIP: KILLED first-hand + memo triangulation (below). Probe
  removed from ship tree (comment cites numbers).
- STACK headline: text-L5 +7.6% SEP, text-L9 +4.4% SEP, text-L1 +2.4%
  SEP; L0 clean (no P7-style layout regression); dec controls clean.

## 1. What was built (port/src/lzmesh_enc.c +94/-69, one file)

A1: mf_head_eq (u64 xor+mask tag-gate, byte fallback at tails) serving
rep 2/4 + cascade 7/5/3 from ONE ld64 per query (P10-F1 shape); elig +
loss_ok inlined; rep loss_ok(ln,r,1)=1 call dropped (provable);
always_inline rep/slot/mx/extend(x3). YF gate + W9 walk/trace verbatim.
A2: slot_best int *win_tier out-param (7/5/3/walk-3); peek reuses tier
for FIX-A (init 0, read-if-hhave); i4_tier DELETED (sole caller).
Sound: win at T => higher heads failed + T passed => i4 == T; P4
bedded 192048/192048 exact text-L5.
A3: always_inline h1_store_visit/i5_direct/k2_drain (outline in base).
All steps zero-behavior-change by construction (same decisions, same
order, same tables); no gates/knobs in ship tree.

## 2. Mechanism (own otool/nm, no reference contact)

- Base already inlined head_eq/loss/elig/rep/u37_best; outline calls in
  u37_parse were slot_best x2 / mx_best x2 / extend x6 / i5_direct x10 /
  k2_drain x5 / h1_store_visit x4 (static bl, same-window both sides).
  After: ALL 0 (nm-verified). i4_flush re-materializes x5 inside the
  ex-k2_drain loop (wash on drains); scalar_on x6 cached; mf_head_eq x1
  cold outline. Miss path now call-free except extend-on-hit.
- Port cascade was ALREADY single-slot/table (G6); MSH delta taken =
  call-free legs + tag-gate probes + single w8 across rep+cascade.
  W9 walk already default-off; YF kept verbatim (default-on).
- Text +16KB (+6%); layout risk gated (L0 watched all pairs: max 0.2%).
- P4/P7 priors mined for mechanisms (D2/D7), not verdicts.

## 3. Byte gates (Air, all GREEN)

- oracle-gate 12/12 pinned (local det 2/2; pin-set d7075235d80a7316;
  Air clang 21.0.0, macOS 27.0.1, load ~1.1 at submit).
- builds rc=0 warn=0 x4; units 1076 PASS rc=0 x4 x {default,scalar}.
- FULL(17/0) 12784: base 0 / a1 0 / a12 0 / a123 0 fail.
- HOLD(4/17) 3008: 0 / 0 / 0 / 0. FRESH(4/21) 3008: 5 / 5 / 5 / 5.
- newdiff (input,selector,check,bucket): NEW=0 FIXED=0 all 9 cells;
  fresh findings byte-IDENTICAL files (5 standing alphabet ENC_DIFFs).
- local: smoke-12/12 base-ident, RT 12/12, smoke-20 1280/0 PASS.

## 4. Timing (Air gated n=70 = RUNS-10 x REPS-7, protocol v2, pin
taskpolicy-t0l0 both sides, 0 refusals, 120s cooldowns, raw TSVs filed)

base-vs-a1 (load 1.54): 4 SEP / 20 OVERLAP / 0 slower.
 text enc L0 -0.0 OVER / L1 +3.3 SEP / L5 +4.0 SEP / L9 +3.9 SEP.
 mixed enc L0 +0.2 / L1 +3.7 OVER(suspect-opt run1) / L5 +3.0 SEP /
 L9 +3.4 OVER. dec all +-0.5 OVER. zeros quantized 0.0.
base-vs-a12 (load 2.41 warm): 2 SEP / 22 OVERLAP / 0 slower.
 text enc L0 +0.0 / L1 +3.1 OVER / L5 +4.2 SEP / L9 +3.8 OVER.
 mixed enc L0 -0.1 / L1 +2.8 OVER / L5 +3.0 SEP / L9 +2.8 OVER.
 dec +-1.1 OVER. Direction-consistent, bands widened by load.
base-vs-a123 (load 1.47): 4 SEP / 20 OVERLAP / 0 slower.
 text enc L0 -0.1 OVER / L1 +2.4 SEP / L5 +7.6 SEP / L9 +4.4 SEP.
 mixed enc L0 -0.1 / L1 +4.0 OVER(suspect-opt run1) / L5 +5.9 SEP /
 L9 +2.8 OVER. dec +-1.2 OVER (untouched path). zeros-L5 -4.8 OVER =
 timer quantization (bands 2976-3125 both sides), not a regression.
Caveats: cross-run base medians drift ~3% (no incremental A2/A3 claim
across runs; per-step verdicts are vs-base only). mixed-L1 run1
opt-outlier flagged twice (OVERLAP either way). zeros-dec n=66/69
(filtered reps, OVERLAP).

## 5. B kill (run-skip DEAD twice: first-hand + oracle-transferred memo)

Own knob bed (removed after): bench-12 N=8:6 N=32:3 N=128:3 N=1024:2
(mixed e01+e05) N=65536:0-vacuous; full-2seed N=8: 52/1504 DIV.
Smoke tier blind (run=self-similar, random=short takes).
ANSWER-p29mf-1: T-ladder every rung DIVs (T2 558 -> T4096 4/1883);
witness run1-L48-pair oracle-transferred. Crumb staged, NOT chased:
g6big-only 0/758 (diet-shaped, prize-unknown; parent-routed).
ANSWER-p29mf-2: L9 peek FULL-CASCADE (k1 DIV 323/1679; t5 187 / t3 14
clean wins). Scope-cut DEAD; A2 unaffected (semantics-preserving);
redirect confirms A1 load-fusion as the open shape. Do NOT re-bed 7B.
NEEDS N1 honored (FULL gates this run); N2 (PMU) no-PMU noted.

## 6. Files

- port/src/lzmesh_enc.c (+94/-69 @a43362f7).
- tmp/p29mf/air/: air-run.log, cmp-base-{a1,a12,a123}.txt, oracle-pins
  .txt, run_air.sh, newdiff.py, summaries/ (12 summary.json + 4 fresh
  findings + build/unit logs x4x3).
- tmp/p29mf/tsv/ab-base-{a1,a12,a123}/{bbase,bnew}/run{1..10}.tsv (60)
  + GATE.log x3 (0 refusals).
- tmp/byteexact/LANE-P29-MF.md (this file). Mailbox: QUESTION-p29mf-1/2
  + PARTIAL-p29-mf (main tmp/, parent force-adds at land; P28 precedent).

## 7. Repro (Air)

job dir /tmp/p29job/p29mf: 4 port trees + oracle_probe + pins +
run_air.sh + newdiff.py (enc.c sha16: base 0ab4f0e7f5922609, a1
ffdc00c76100cf68, a12 6a8afe15141ef22c, a123 747384afb4b1282e);
rsync to Air, easy-ssh submit "sh run_air.sh" (~2h: oracle-gate +
build/units x4 + FULL/HOLD/FRESH x4 + n=70 x3), pull, remote cleaned.
Variant trees rebuildable: a1 = base+A1 replay (diff-verified A1-only),
a12 = a1+A2 (diff-verified), a123 = lane tip a43362f7.

## 8. APPLIED-HINTS

- HINT-P23-DIRTY-SEARCH (MSH shape: call-free legs, tag-gate probes).
- HINT-P22-PMU (call/branch/load volume whale; targeted by A1/A3).
- LANE-P4/P7-MATCHFINDER (own priors: D2/D7 mechanisms, P7 L0 watch).
- ANSWER-p29mf-1/2 (runskip kill triangulation; L9 full-cascade).
