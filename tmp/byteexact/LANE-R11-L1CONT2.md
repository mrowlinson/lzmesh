# LANE-R11-L1CONT2 (S27 l1cont re-staff: H1+H2+H3 L1 diet; HOLD)

branch: lanes/r11-l1cont2 | base: lanes/lane-4 @4962f2277 (rev-parse OK, drift 0)
worktree: tmp/wt-r11-l1cont2 | style: caveman. fragments. numbers-first.
verdict: HOLD (green below bar: NEW=0 + parity + 0 slower + text-L1 +3.8 SEP < 5).
claim: tmp/CLAIM-r11-l1cont2.md (main; removed at end).

## 0. HEADLINE

- mech: H1 span x4-unroll (nowin, L1-only) + H2 split B/M-hoist + level
  dispatch (shared) + H3 huff-put specialize n=1..10 (shared p16 site).
  enc.c +128/-53, md5 859286b6 (base 41ec58b7). 1 file. dec untouched.
- bytes: FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 = 18800 DIV=0 (base-vs-new).
  units 1076/0 x4 (default+scalar+base+base-scalar, PASS-lines IDENTICAL).
  smoke 1232/0 PASS (oracle). 12-cell matrix IDENT. build warn 0/0 both sides.
- PMU (branch counts, local): mixed-L1 -7.7% (x3 med), text-L1 -7.1% (x2),
  mixed-L5 -1.8% (x2/x2), text-L5 -3.1%. H1/H2/H3 all negative both L1s.
- Air ab1 n=25 enc-0159 (Air-built, pin t0l0, load1 1.27 flat, BB idle at
  run): text-L1 +3.8 SEP (122.73->127.36) + text-L5 +1.7 SEP, 22 OV,
  0 SEP-slower. mixed-L1 -0.4 OV (flat). cmp.py local recompute EXACT.
- 343-take lead: CONFIRMED present (bytes EXACT vs memo) but KILLED as
  extend play by time attribution (extend 1.2% mixed / 0 text). branch->time
  gap = memory-bound (span/query tables); next lead is memory-side (sec6).

## 1. PRICING (PMU/gcov/sample FIRST, then build)

- T4 re-bed tip: mixed 5178 (343 gt22, 67.7% extB, d6 x86, chw 0) EXACT vs
  HINT-L1-THIRD-R10. trace inert x2. bytes 34181/82232 EXACT.
- sample (15-20s, -g, cksum IDENT): parse 54/53% (best 35/20, skip 32/32,
  catchup-span 21/39 of parse); p16 9.3/9.2; h3split 3.6/9.6; h3probe
  5.4/7.4; g1 5.9/4.7; huff-build ~9/3; mem ~2/1.
- noinline attribution copy (cksums IDENT): link_ng 13.5/12.4%,
  extend_neon 1.2%/0 samples, backext ~0, wpins 1.7%, rep ~9% mixed.
- disasm: load-fusion ALREADY CSE'd (1 ldr feeds rep+hx). span stores 1.0/B
  (volume optimal). J4 chw=0 (0 surface). lit loops small.
- KILLS: long-extend, load-fusion, J4, store-volume, rep-leg, E6-tail,
  huff-build diet (tiny+shared-risk). KEEPS: span ILP, split gates, E1 puts.

## 2. MECHANISM (one diet, 3 hunks; each exact by construction)

- H1 (nowin): x4 unroll, 4 hashes hoisted (mul pipeline), 8 stores stock
  order/values (head/prev states identical; no src stores). tail stock.
  L1-only caller -> L5-neutral by construction.
- H2 (h3_split): B/M hoisted per take (blk-fixed; sea-cut arm refreshes);
  || L1-leg first (pure reorder); level==1 dispatch (L1 skips 3 dead L5/L9
  preds; others verbatim incl yf_l9cut_on call shape). -1 outline call/take.
- H3 (p16 E1 site): acc_put_huff (n in 1..10 proven: g1 q-floor+rank cap,
  stream bytes all used). drops dead n>32/n==32 arms; keeps n==0 no-op
  (skips flush) + mask (T2a contract). -1.96 br/put measured EXACT.
- PMU per-hunk: mixed H1 -3.8 / H2 -1.1 / H3 ~-2.9; text H1 -2.0 / H2 -2.0 /
  H3 -3.1. (one loaded-box outlier discarded by repeat; P22 r1..r3 method.)

## 3. GATES (all first-hand, final binary)

- build: clang 21 local + Air, warn 0/0. bins base de14f862 / new d9ddf287.
- FULL/HOLD/FRESH: 12784/0 (218s) + 3008/0 + 3008/0, e00,e01,e05,e09.
- units: default 1076 PASS-lines IDENTICAL base-vs-new (rc 0); scalar same.
  (R10 1074 = different grep; same-method counts identical first-hand.)
- smoke: 1232 cells fail 0 PASS (oracle_probe fresh-built).
- Air ab1: 2 SEP (both opt-faster) / 22 OV / 0 slower. bases corroborate
  R10 (tL1 122.73 vs 122.61; mL1 159.64 vs 158.33, drift <1%).
- Backblaze: bzfilelist ACTIVE at stage (18%), idle by A/B (0.3%, loads
  flat 1.27 all runs, interleaved immunizes; disclosed).

## 4. VERDICT (brief rules)

- SHIP needs >=5 SEP an L1 cell: text-L1 +3.8 SEP_fails_. mixed-L1 flat.
- HOLD: green below (NEW=0 + parity + 0 slower + 2 SEP). no mirror (mirrors
  confirm means; bar needs new mechanism, not statistics).
- KILLs banked: 343-extend (time), load-fusion (CSE), J4 (0 surf), span-vol.

## 5. FILES (this branch; local-only)

- port/src/lzmesh_enc.c (H1+H2+H3) + this LANE.
- tmp/r11l1cont2/{prescreen_full.py,prescreen.sh,rig/,bed/,pmu/,full/,hold/,
  fresh/,air/,units-*.log,smoke-final.log,smoke-summary.json}.
- excluded-regen: bins/objs/libs, battery vectors, PMU XMLs/traces (cells.csv
  kept), /tmp loops + coverage + disasm (recipes in LANE/bed).
- remote: surgical-rm verified (bins/libs/objs/staged/log gone; sibling
  ab-r5flag* untouched). local staged base rm'd after push.

## 6. CARRIES (next round)

1. memory-side L1: branches -7.7% -> time +0/+3.8 = tables dominate (head
   2^hb random in visit/span; skip path 40% mixed untouched). l1d PMU owed
   (call-mode xctrace hung once, teardown deadlock, target done; rerun).
2. probe-diet: per-take fixed arms ~30br x takes (12% text branches); lit
   memcpy only ~0.5%. needs bound-hoist design (measure/fill 2-pass?).
3. H123 = green HOLD base (text-L1 +3.8 SEP banked); stack another +1.5-2%
   (probe?) to clear 5, or land as L5-safe filler with a bigger flagship.
