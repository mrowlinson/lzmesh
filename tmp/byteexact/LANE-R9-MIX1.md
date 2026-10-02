# LANE-R9-MIX1 (mixed-L1 F6-PRE; SHIP-CANDIDATE)

- Base: lanes/lane-4 @da1ecef95. rev-parse match, drift 0.
- Branch: lanes/r9-mix1 (local-only). Cell: mixed-L1-enc (-70.8%).
- Verdict: SHIP-CANDIDATE (mixed-L1 +10.9 SEP, 0 slower, CMP-EXACT).

## 0. HEADLINE

- Mech: F6-PRE (fresh6 4K-stack prefilter + verbatim full fallback).
  port/src/lzmesh_enc.c +23/-0. tip md5 8dd60984 (base 155d258a).
- Why: fresh6 = top L1 fn both corpora (gcov 21.81%/17.28%); bench
  j_hit 292/12 with 4MB/8MB malloc+init per encode = pure overhead
  (want==0). Census: M6 taken 2/3196 FULL; 46/47 hits within J=2048.
- PMU (xctrace, out-exact): mx br -6.4% taken -10.3% cyc -13.0%
  st -25.9% ldmiss -32.7% wb -50.4%; tx br -4.6% taken -8.1% cyc -9.3%.
- Killed priced: vstored (br +1.1%/+0.3% confounded) / vj4 (<=0.6%)
  / V1-fuse (census: 2 taken cells).
- L5-neutral by construction: fresh6 callers (u35m6 want/emit) gate
  level==1 first; L5 executes zero bytes here. Regression cell proves.
- Bytes: FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 = 18800 DIV=0.
  units new 1076/0 x2 vs base 1076/0 x2 (parity first-hand). smoke PASS.

## 1. BUILT (port/src/lzmesh_enc.c)

- F6-PRE block in lzmesh_h6_has_fresh6 (after NMAX gate, before hb):
  4K-slot stack table (32KB), J=2048 probes, same open-hash insert/
  query fns. Hit => return 1 (memcmp-verified, sound). Miss => full
  table verbatim. No __thread, no persistent state, no new idiom.
- Soundness: each table self-consistent (same mask for its insert
  set + queries); prefilter hit ⟹ true 6-gram repeat + i+2<=j.
  21 FULL fresh6-absent cells pay +2048 probes (bytes-identical).
- L1-only proof: only callers u35m6_want:10906 + u35m6_emit:10960
  (grep); both `if (level != 1 ...) return 0` first lines.

## 2. PROFILE (shipped tip, not stale bases)

- gcov (llvm-cov region sums, cov-cli byte-ident 34181/82232):
  mx: fresh6 21.81% > parse 8.34% > best 4.31% > h3split 4.25%...
  tx: fresh6 17.28% > h3split 11.23% > parse 9.10% > h3probe 5.30%.
- census (copy-only count9 rig, byte-ident x3): bench arms TRY19
  x2 (M6 missed); stored 131072/262144; J4 1594/46 + 3894/184;
  takes 5178/41rep + 34626/102rep; h3s 1/1 h3p 3/5.
- FULL L1 (3196 cells, BAD=0): TRY19 1793 / NONE 366 / run 370 /
  U38 251 / U12 175 / ... / M6 2. fresh6: 70 calls (68 cells),
  47 hit (med j 13, max 4105; bk <64:40 <512:3 <4k:3 <32k:1),
  21 full, 190MB malloc-total. J4 7478/368 (4.9% hit).

## 3. PRICED (PMU; retired br/taken load-immune)

- vf6: mx br -6.4 taken -10.3 cyc -13.0 st -25.9 ldmiss -32.7 wb -50.4;
  tx br -4.6 taken -8.1 cyc -9.3. SHIP-TRACK (10x nearest).
- vstored: mx br +1.1 taken +4.4 (malloc-path) / tx +0.3/+3.2.
  KILLED (confounded, weak; vf6 changes malloc landscape anyway).
- vj4: mx br -0.1 / tx br -0.6. KILLED (prizeless; shared L1/L5 path).
- V1-fuse: KILLED by census (2/3196 taken, prize ~0, never built).
- Caveats: single runs (cycles 3-14% spread); l1d+text xctrace
  fails 3/3 (quirk); 3 cells needed high-rep retry (attach flake).

## 4. BYTE GATE (LOCAL; base CLI 3207ef5a frozen pre-edit)

- FULL(17/0) 12784 DIV=0 (63.4s) + HOLD(4/17) 3008/0 + FRESH(4/21)
  3008/0, selectors e00,e01,e05,e09. new CLI 03333b39. warn 0/0.
- units: new 1076/0 default + 1076/0 scalar; base 1076/0 + 1076/0
  (first-hand, /tmp base port-tree @155d258a). xfail=2 pre both.
  (First new-default run 1067 = missing ./port_cli CLI edges; rebuilt
  via make all, re-ran 1076. No SKIP.)
- smoke: new PASS all (RC=0) + base PASS all (RC=0).

## 5. AIR PRESCREEN (gated A/B 951 n=25, Air-built, quiet box)

- Builds: clang 21.0.0; warn 0/0; base bin 0c4e1516 / new 75560654;
  load1 1.33 flat; Backblaze idle (no bz procs); pin taskpolicy-t0l0.
- ab1: mixed-L1-enc +10.9 SEP (135.43 -> 150.24, bands 132-137 vs
  148-152, wide margin). text-L1 +9.6 OV (suspect-opt run1, wide
  bands both sides; sibling, not regression). mixed-L5 -0.1 OV /
  text-L5 -0.6 OV (regression cells GREEN). L9s +0.0 OV x4. dec OV x6.
  zeros OV (timer-floor quanta, NO-CLAIM per R7). 1 SEP / 17 OV.
- 0 SEP-slower anywhere (only SEP is opt-faster flagship).
- Local cmp recompute from pulled TSVs: EXACT (all L1/L5/L9 lines).
- Bases corroborate R8 union (mixed-L1 135.43 vs 134.41 union-Air;
  mixed-L5 117.48; drift <1%, interleaved A/B => uplift valid).
- Remote surgical-rm verified (bins/libs/objs/staged/log gone;
  sibling liblzmesh.a + bench/* untouched).
- Meets all: NEW=0 (18800) + parity (1076/0 x2 both) + 0 slower +
  mixed-L1 +10.9 SEP >= 5. No mirror (flagship margin 2x bar, L5s
  centered; land matrix re-verifies at n=70 per R8 precedent).
- Layout note: __text +612B, 100% inside fresh6 (672->1284B); parse
  size IDENT (56068); parse shifts +612 in .o (L5 I-cache effect =
  Air-proven neutral: L5s -0.1/-0.6 OV centered).

## 6. MAILBOX

- Q1 (oracle prescan?) -> ANSWER-1: oracle FLAT (157k vs 160k OV,
  n=50); port cliff 3.83x = port-only; restructure freely, fuse-only
  lifted. Consumed: justifies prefilter+fallback shape (B-path kept
  verbatim, priced +1.7% br via NEEDS-(b) PMU).
- Q2 followup filed (NEEDS-(b) B-PMU inline + NEEDS-(a) re-bed accept
  with tip SHA 65a21606a + recipe; asks memo A2 re-bed). Re-checked
  answers/ at finalize: A1 present, A2 pending (memo FINAL'd; Q2 is
  self-sufficient + optional re-bed; land may close on my numbers).
- Q2 held until ANSWER-1 (quota-vs-real rule: no noise Qs; followup
  norm). h3split (text-L1 #2, 11.23%, shared-risk) = next-whale note.

## 7. FILES (this branch; local-only, never push)

- port/src/lzmesh_enc.c (F6-PRE) + this LANE.
- tmp/r9mix1/{mkcount9.py,count9.c,census_full9.py,mkvar9.py,
  run_pmu9.sh,prescreen_full.py,prescreen.sh,census-bench9.txt,
  census-full9.txt,gcov-top9.txt,pmu9-summary.txt,full/,hold/,fresh/,
  units-default.log,units-scalar.log,base-units-*.log,
  port-all*.log,smoke-new.txt,pmu/{cells.csv,runs.log,tsv/},
  prescreen/{ab1/{GATE.log,bbase/,bnew/},build-ab1.log,job-ab1.log,
  cmp1-local.txt}}.
- Regen-excluded: enc_count9.c, /tmp loopers/CLIs/gcov tree/A/B bins
  (recipes in LANE/scripts; memo A/B inputs pinned by sha on
  lanes/r9-memo tmp/r9memo/q-r9-mix1-1/).
