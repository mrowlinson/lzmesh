# LANE-R12-L0 (FIRST flagship on mixed-L0-enc -69.7 #1: H123 L0 diet)

verdict: SHIP (0 SEP-slower + mixed-L0 +43.1 SEP / text-L0 +26.5 SEP, Air n=35; all bytes green incl 57904-direct NEW=0) | base: lanes/lane-4 @49c308acf (verified, drift 0) | adopt: r12-l0-adopt verified uncommitted tip live (rebuild warn0, units 4/4 IDENT, matrix 12/12, Air regen IDENTICAL) + ran d77 pair fresh
branch: lanes/r12-l0 | worktree: tmp/wt-r12-l0
territory: L0 enc (mixed-L0 -69.7 #1 + text-L0 -61.2 #7); port/src/lzmesh_enc.c ONLY (u35_lengths + r2_emit_write)
style: caveman. numbers-first.

## 0. HEADLINE

- MECH (profile-first, no blind pokes): sample 12k/cell + PMU + PGO-read.
  mixed-L0: emit puts 46.4% / freq chain 31.2% / bitc 8.9% / s3sort+rank 12.9%.
  text-L0: emit 69.1% / freq 19.5% / bitc 10.0% / huff 1.0%.
  PGO mixed-L0 +1.7% OV (data-flow bound, not branch-bound) => cut data flow.
  treewalk (s3 parent walk) 0.4% KILLED as mechanism; is_run probe ~0 KILLED.
- H1 C-FREQ: 4-lane x4-unroll histogram (chain-break), n-gated >=1024 (scalar
  below). H2 C-PUT: combined code|len u32 tab (1 load vs 2) + mask-free put
  clone (drops dead n==32/n>32 arms + mask; keeps n==0 + drain), size-gated
  >=512 (stock-verbatim below). H3 C-ZERO: zero-lanes delete (R4 proof).
  enc.c +122/-30ish, md5 GATED 5c35b9af (base 41ec58b7). 1 file. dec untouched.
- PMU (xctrace branch mode, repo-tmp scratch): gated mL0 cyc -28.9% br -24.1%
  taken -37.2%; tL0 gated cyc -20.2% br -33.0% taken -47.7%; mL1 gated cyc
  +0.8% br -0.1% taken -0.5% NEUTRAL (cyc run-noise +-2.9% proven by base
  rerun; br/taken stable +-0.5%). prize projects +25-40% rel.
- LOCAL n=35 gated (load 7.1): tL0 +25.2% SEP + mL0 +29.8% OV, 7 OV,
  0 SEP-slower. (ungated medians mL0 +44.8 / tL0 +26.0 OV on hot box.)
- AIR n=35 (load1 1.07-1.15, pin uniform, runs=5): mixed-L0 +43.1% SEP
  (261.51->374.25) + text-L0 +26.5% SEP (384.62->486.38), 22 OV,
  0 SEP-slower over 24 cells. bases corroborate R11 (mL0 261.51 EXACT).
  gap-pp vs R11 Apple: mL0 -69.7->-56.6 (+13.1pp), tL0 -61.2->-50.5 (+10.7pp).
- BYTES (gated 5c35b9af): FULL 12784 NEW=0 + HOLD 3008 NEW=0 + FRESH 3008
  NEW=0 (5 standing fails identical) + units 4/4 PASS-lines IDENTICAL +
  smoke 1232/0 + matrix 12/12 IDENT + 57904-direct NEW=0 FIXED=0
  (90 standing ENC_DIFF rows identical both sides).

## 1. PRICING (sample + PMU + PGO, then build)

- sample (15s -g looper, cksum IDENT, mixed 12133 codec samples):
  emit_write 5628 (46.4%, V2d puts lines 9210-9230 all of it; zero-lanes
  31 = 0.26% => C-ZERO ~0 alone, explains R4 HOLD); u35_lengths 6487
  (53.5%: freq@8749 3782 = 31.2% <<< #1; tryq-bitc 1078 = 8.9%;
  s3_huff_ord 871 = 7.2% (insertion sort lines 14967-75, NOT treewalk);
  rank_assign 696 = 5.7% (msort); micro ~1%).
- sample text (12072): emit 8340 = 69.1%; freq 2351 = 19.5%; bitc 1212 =
  10.0%; s3+rank 111 = 0.9%. zero-lanes TBD.
- PMU base (1500 reps): mixed 11.88 cyc/B (5.52 br/B); text 7.98 cyc/B
  (4.13 br/B). mixed costs 1.49x/cyc-B: probe side (freq+bitc+huff),
  emit identical/B. CONFIRMS sample (not misattribution).
- PGO-read (R11 RANKING): mixed-L0 +1.7% OV, text-L0 +2.7% SEP. L0-enc is
  NOT PGO-responsive => data-flow bound (freq chain, put ILP) => H1+H2
  cut data flow, not branches. PGO-IDENT 12/12 (R11, carried).
- disasm: freq loop scalar x2-interleaved single-table chain (confirms
  H1); acc_put_fast FULLY INLINED at all 10 emit sites (11 calls all to
  cold acc_put_slow; earlier outline-reading corrected) => H2 prize is
  loads+arms+mask, not call overhead.
- KILLS: treewalk diet (0.4%), is_run fuse (~0, R4-confirmed), pass fusion
  (lens/layout barriers, R4-confirmed), s3/rank radix (mixed-only 13%,
  wide blast radius incl L1/L5/L9 g1 callers; phase-2 garnish, NOT in v1),
  C-MBITS/C-BM (O(256) micro). KEEPS: H1+H2+H3 (77-89% of time covered).

## 2. MECHANISM (one diet, 3 hunks; each exact by construction)

- H1 (u35_lengths): 4 tables x 4-unroll; sums commute => identical freq[].
  lanes <= n <= ncap (no u32 overflow); tail n%4 (n<4 exact: scalar tail).
  N-GATE 1024: fixed ~1800 ops lose under ~700B (L1 litbufs); scalar-verbatim
  below (byte-proof: original loop verbatim), 4-lane above.
- H2 (emit_write data loop): ctab[s] = code|len<<16 (1 load); put_l0 clone:
  n = e>>16; n==0 no-op kept; drain verbatim; acc |= code<<nbits (mask-free:
  canon gate code<2^len line 6942 + Kraft gate; rev preserves width; len in
  1..10: s3/PM depths + rank cover + mx<=wbound<=10 gate; every stream byte
  freq>0). meta/bitmap puts keep stock acc_put. SIZE-GATE 512: stock-verbatim
  V2d loop below (byte-proof: original loop verbatim), ctab+clone above.
  Clone, NOT acc_put (P16 unit contract pins acc_put's mask; R4-C-PUT design).
- H3 (emit_write): zero-lanes delete (R4-ENC0 P1-P4 proof adopted verbatim;
  bm==0 arm still returns pre-puts = refusal, battery-ignored).
- blast radius: u35_lengths + emit_write = L0 enc + L1 litonly ONLY. dec.c
  untouched (md5 db4ae6b7). L5/L9 never call these fns (g1-owned paths).

## 3. GATES (LOCAL: bytes/counts first; timing on Air)

- build: gated matrix-bins + port_cli rc=0 warn 0 (clang 21 local).
  bins: port_cli.gated 782624a6, bench.gated 6b308987. enc 5c35b9af.
- units: gated default 1076/0/6/6 + scalar 1076/0/6/6, PASS-lines
  md5-IDENTICAL base (78dd0b77), XFAIL/XPASS IDENTICAL. (base=1076 here;
  lastblock-doc 1083 is a count-method delta, parity is the gate.)
- smoke: gated 1232/0 PASS (oracle 5bbada94 == R4 canonical).
- FULL: ungated pair 12784/0 PASS both (552s/534s) NEW=0 FIXED=0 (4-lane
  small-n edges + ctab on all cells); gated 12784/0 PASS (465s) NEW=0
  FIXED=0 vs full-base (selection-logic proof).
- HOLD: base 3008/0 PASS (116s) + gated 3008/0 PASS (121s) NEW=0 FIXED=0.
- FRESH: base 3008 fail 5 FAIL + gated 3008 fail 5 FAIL, rows identical
  NEW=0 FIXED=0 (5 standing alphabet ENC_DIFFs, R4-precedent, not regress).
- 57904-direct (77-seed FULL, adopt-rerun d77-base/d77-gated):
  base 57904 fail 90 ENC_DIFF (2604s) + gated 57904 fail 90
  (2346s), rows IDENTICAL, NEW=0 FIXED=0 (rc=1 both = findings-
  present exit, expected). prior partial direct-base superseded.
- matrix 12-cell enc IDENT 12/12 (base vs gated CLI, all corpora/levels).
- local n=35 gated: tL0 +25.2% SEP / mL0 +29.8% OV / 6 OV, 0 slower.

## 4. AIR (prescreen remote, serial slot; job exit 0)

- rig: port/bench/air/r12l0/ (enc-base.c 41ec58b7 + enc-new.c 5c35b9af +
  r12ab.sh; dec pin db4ae6b7). n=35 (RUNS=5 REPS=7), 24 cells, 60s cooldown.
- slot: claimed 11:20 ET, released after pull+cleanup (no contention).
  Backblaze present-but-quiet (bzserv 6.1%, rest <=1.8%); Air load1 1.24
  at submit, 1.07-1.15 during A/B (8 cpus). GATE.log 10/10 PASS, rows=168
  all, pin taskpolicy-t0l0 uniform. builds warn 0/0. bins differ (expected).
- cmp (remote): 2 SEP (both opt-faster) / 22 OV. grep SEPARATED(base
  faster) = 0. flags: mL0 +43.1% SEP (261.51->374.25, bands 252-264 vs
  352-377); tL0 +26.5% SEP (384.62->486.38, bands 381-387 vs 477-488).
  L1/L5/L9 enc OV (+0.3..+0.6, mL1 +0.5 = PMU-neutral confirmed); dec OV
  (dec.c untouched); zeros OV (floor artifacts, incl n=30/34 L0-dec).
- local regen: cmp.py on pulled TSVs IDENTICAL to remote cmp.txt.
- evidence: tmp/r12l0/air/n35/ (cmp.txt + build logs + GATE.log + 10 TSVs
  + run logs, 88K; .o/.a excluded-regen). remote surgically cleaned (ab/
  + bench12-* removed, staged sources remain; bench12 count 0 verified).

## 5. VERDICT

SHIP. Criterion: NEW=0 (FULL 12784 + HOLD 3008 + FRESH 3008 + smoke 1232 +
units 4/4 IDENTICAL + matrix 12/12 IDENT) + 0 slower (24 cells, grep 0) +
>=5 rel pts SEP flagship (mixed-L0 +43.1, 8x bar; text-L0 +26.5, 5x bar).
Both pp conventions: rel% (within-run A/B) mL0 +43.1% / tL0 +26.5%; gap-pp
(vs R11 Apple medians 862.07/982.95) mL0 -69.7->-56.6 (+13.1pp) / tL0
-61.2->-50.5 (+10.7pp). Dose-response: PMU projected +38.7/+24.7 from
-27.9/-20.2% cyc; measured +43.1/+26.5 (PMU conservative on mixed).
AFFECTED-CELLS: u35_lengths + emit_write = L0 + L1-litonly; L5/L9/dec
covered by the full 24-cell A/B (all OV, 0 slower). 57904-direct
LANDED: NEW=0 (extra rigor banked).

## 6. CARRIES

- s3 insertion->radix + rank msort->radix (mixed-only ~13%, stable-sort
  identical-output by construction; blast radius incl L1/L5/L9 => separate
  lane with full gates).
- bitc V2d loop (9-10% both cells; 8 lane accumulators required; no design).
- H123 small-n scalar arms keep battery-small cells at baseline (no prize
  claimed there; matrix blocks all >= 16385B).

## 7. FILES (this branch; local-only)

- port/src/lzmesh_enc.c (H1+H2+H3) + this LANE.
- port/bench/air/r12l0/ (enc-base/enc-new/r12ab.sh; lane evidence).
- tmp/r12l0/{enc_loop.c,pmu/,sample-*.txt,ab-local/,full/,hold/,fresh/,
  air/,units-*.log,smoke-*.log,bins/,cells...,d77-base/,d77-gated/}.
- EXCLUDED-regen: bins/objs, battery vectors, PMU traces/XMLs (cells12.csv
  kept), sample binaries.
- remote: surgical-rm verified (bins/libs/objs/staged/log gone). staged
  sources remain per precedent? (lastblock: staged sources remain).
