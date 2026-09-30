# LANE-P14-MERGE (Tue Sep 29 2026) — STYLE caveman

## Verdicts (numbers first)

- MERGE = 4 conflict-free git merges onto 12c845b0 (struct,
  s3huff, f2sites, memo) + 1 HOLD commit reverting s3huff port
  hunks. Non-tmp delta vs base: 1 file (lzmesh_enc.c S1 fusion).
  port/ byte-IDENTICAL to struct ship 507b2e18 (git diff empty).
- SHIP S1-only (from struct): merged-tree first-hand (Air,
  oracle-gated): FULL 57904 base=91/new=91 NEW=0 FIXED=0.
  Holdout 3008 3=3 NEW=0. Fresh 2000-2003 3008 9=9 NEW=0.
  Units 1076/0 x4 (base+new, default+scalar). Smoke 12/12 +
  99 small 0 diff.
- COMBINED A/B merged vs base n=70 (Air slot 21:44-21:47,
  0 refusals, load1 1.45-1.53): 6 SEP (all faster) / 18
  OVERLAP / 0 slower. text-enc L1 +69.5/L5 +80.2/L9 +90.4,
  mixed-enc L1 +64.3/L5 +76.9/L9 +88.7. Same cells+signs as
  struct n70 (interaction ZERO — merged port/ == S1 bytes).
- HOLD s3huff B2a+B2b+test (byte-identical, 24/24 OVERLAP
  NOISE both sides, no value); f2sites tree=base (nothing to
  merge); memo docs-only MERGED (HINT + 2 ANSWERs + LANE).
- README (folded, no separate lane): port/README.md ##
  Performance = merged-tree CURRENT on Air (port single n=70
  + Apple back-to-back n=70 + PGO --ab n=70). 24/24 SEP.
  Apple-lead set 5->4 cells: text +4.8/+24.7/+117.3%, mixed
  L9 +26.5%. Mixed L5 FLIPS to port-higher (+40.4% SEP) ->
  NO-CLAIM bucket per discipline. PGO text: enc L9 +15.0%,
  dec +47.6/+46.9/+46.7%; caveats enc L0 -1.6% (text),
  enc L5 -1.4% (mixed) SEP slower.
- TSV CMP REPROS 5/5 byte-EXACT: merge A/B, port-vs-apple,
  pgo, struct n70, s3huff n70 (local cmp.py, diff-clean).
- WAVE VERDICT vs criterion (>=1 SEP win + FULL 0 NEW, or
  >=2 closes): PASS leg 1 (6 SEP + NEW=0). Leg 2 also true
  (S1 SHIP + s3 B2a/B2b/B2c/B4/H2 + F2 V3a/V3b/nested/flood/
  skipback/over-read + STRUCT-2/S2/E3/micros, 15+ items).

## Merges (pairwise, conflict-free)

- 54b84522 merge struct <- ad4e8481 merge s3huff <-
  50ef5f51 merge f2sites <- a93476e9 merge memo, all --no-ff.
  0 conflicts (s3huff ~L14000 vs S1 ~L1300-2000, disjoint;
  f2sites evidence-only, memo docs-only).
- c312cf90 HOLD s3huff: reverse-applied s3huff port diff +
  dropped test_p14_s3_msort.c (evidence kept). Ship subset ==
  S1 only; s3huff combo unshipped (NOISE-without-value ->
  no combo battery owed).
- Combo re-verify: S1-only tree = FULL/hold/fresh/unit +
  A/B first-hand here. +s3huff excluded (HELD). +f2sites =
  same bytes (non-tmp diff empty). +memo = same bytes
  (4 docs under tmp/).

## Ship / hold per item

| item | src | verdict | proof |
|---|---|---|---|
| S1 want/emit fusion | struct 507b2e18 | SHIP | NEW=0 all batts, 1076/0 x4, 6 SEP 0 slower |
| B2a msort + B2b delete + test | s3huff 281b7a99 | HOLD | byte-identical but 24/24 OVERLAP NOISE |
| B2c/B4/H2 kills | s3huff census/B5 | KILLED | 0 ceiling / 0 saving / 0-5516 fallback |
| V3a/V3b/nested/flood/skip/over-read | f2sites bed+asm | KILLED | ceilings << floor, memo-concurred |
| STRUCT-2/S2/E3/micros | struct beds | KILLED/PARKED | no predicate / <=6% / scope |
| HINT-P14-STRUCT + 2 ANSWERs | memo f9015df9 | MERGED | docs-only, S1 consumed+convergent |

## Timing (Air slot, merged tree, cmp.py verdicts only)

- Claim CLAIM-p14-merge.md filed/removed. PARTIAL PENDING->
  ACTIVE 21:44->DONE 21:47. 0 gate refusals all campaigns.
  bzfilelist/bztransmit absent, 0 batt procs, pin
  taskpolicy-t0l0 everywhere.
- A/B n70: 6 SEP faster (sec0), 0 slower, 18 OVERLAP. No
  suspect-run flags. Replicates struct n70 within 0.5pt.
- Port-vs-Apple n70: 24/24 SEP. Mixed-L5 flip disclosed;
  NO-CLAIM bucket grows by 1 (honesty discipline kept).
- PGO --ab n70: 12 SEP / 12 OVERLAP. Quoted cells SEP;
  both SEP-slower cells disclosed as caveats.

## Air protocol

- Oracle gate: fresh clang build, oraclegate 24/24 pinned
  IDENT sha 1e627ce5 (== P11/P12/P13/p14-sibling gates) +
  x-venue byte-IDENT (cmp clean). Batteries valid.
- Base 12c845b0 (md5 e366edad) + merge c312cf90 (md5
  9175e249) via git-archive tarballs into /tmp/p14merge/
  {port,port-new}. Builds 0 warnings. Air checkout
  ed9443a8 verified clean BEFORE and AFTER, never switched.
- Races avoided by sequence: batteries -> hold/fresh ->
  cmp-batt -> smoke -> units (clean-rebuild scalar AFTER
  batteries, port_cli+bench rebuilt default after) ->
  load decay -> timing slot. Nothing benched locally.
  Local runs were cmp.py/cmp-batt.py arithmetic on pulled
  TSVs/ev only (zero timing quoted) + oracle-local pin.
- /tmp/p14merge + tarballs removed at end. No Air residue.

## Provenance

- Base 12c845b0; merge = lanes/p14-merge @ c312cf90 +
  this ev + README refresh (this commit).
- This dir: ab-smoke/ + ab-n70/ (GATE + bbase/bnew TSVs) +
  cmp-n70.txt, gated-port/ + gated-apple/ + gated-pgoab/ +
  cmp-port-vs-apple.txt + cmp-pgo.txt, ev/ (20 shards
  summary+findings + stdout logs; vectors excluded, repro
  via --seed-offset), cmp-batt.log (+ local repro),
  unit-*.log x4, build-*.log x2, smoke.log, ident.log,
  pgo-build.log, pgo-ident.log, apple-schema-smoke.txt,
  oracle-air/local.pinned, oraclegate.py, cmp-batt.py,
  batt.sh, jobs-*.txt, smoke.sh, unit-merge.sh,
  PROVENANCE.txt, p14-merge.diff.
