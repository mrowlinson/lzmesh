# LANE-R12-H123 (S28 H123 push: H123 re-apply + H4 probe-diet; SHIP)

branch: lanes/r12-h123 | base: lanes/lane-4 @49c308acf (rev-parse OK, drift 0)
worktree: tmp/wt-r12-h123 | style: caveman. fragments. numbers-first.
verdict: SHIP (6 SEP all opt-faster + 18 OV + 0 SEP-slower; 2 flagships >=5).
claim: none (prescreen lane; slot polled before every submit, never held).

## 0. HEADLINE

- mech: H123 verbatim (H1 span-x4 + H2 split-hoist + H3 huff-put,
  859286b6) + H4 probe-diet (L1-best-spec + L1-skip-spec + lazy-once).
  enc.c +173/-55 vs base, md5 2385588d (base 41ec58b7). 1 file. dec same.
- Air ab1 n=35 (Air-built, pin t0l0, load1 1.60 flat, BB quiet at A/B):
  mixed-L1 +5.2 SEP + mixed-L5 +5.8 SEP (flagships) + text-L1 +4.9 SEP +
  text-L5 +4.4 SEP + L9s +2.1/+3.3 SEP, 18 OV, 0 SEP-slower. cmp EXACT.
- bytes: FULL/HOLD/FRESH 12784/3008/3008 DIV=0 vs lane-4 base direct
  (18800) + same 18800 vs H123 (H4-only). units 1083+1074 rc=0 canon.
  smoke 1232/0 PASS. builds warn 0/0 all sides.
- gap-pp vs R12 ranking (opt median vs R12 apple): mL1/mL5 +2.3/+2.3pp,
  tL1/tL5 +2.0/+1.9pp, tL9/mL9 +0.9/+1.5pp. base drift <=1.4% disclosed.
- H4 story: H123 left mixed parse flat (mL1 -0.4 OV ab1-n25); H4 diets
  best+skip (52% of parse per r11 profile) -> mL1 -0.4 -> +5.2 SEP.

## 1. MECHANISM (H4: 3 hunks, each exact by construction)

- H4-best (u37_best head, L1+relax0 arm): fused tail (MINREP=2<9, both
  return 0, union identical) + single rep probe (nrep=1 const, mf_w8 +
  r8_rep_probe recent[0]/need2 = stock nrep=1 sequence verbatim) + mx
  leg (r6_l1_mx_r0 verbatim). -6 dead/query at +2 dispatch. L5/L9 +1
  predictable dispatch, stock order otherwise (E2 lesson kept: no
  reorder inside stock legs).
- H4-skip (!chave arm): L1 fast path (store_visit + tail-clamp = the
  i5_on-else arm verbatim; L1 always lands there). skips dead L5-drain,
  L9-drain, i5_on call+branch. qbr_cutlive block kept verbatim above
  (L1-with-cuts needs it). L5/L9 +1 dispatch, stock after.
- H4-lazy: lazy-once local (level loop-invariant, u3_lazy_on pure) +
  gate reorder lazy-before-longtake (both arms pure: m1/u3_long_take
  are len compares; invisible either order). L1 skips the m1 call;
  L5/L9 trade one lazy call for one local test.
- banked KILLs respected: no long-extend/load-fusion/J4/span-vol/rep/
  E6-tail/huff-build touches (LANE-R11-L1CONT2 sec1/4).

## 2. GATES (all first-hand, final binary)

- build: clang 21 local + Air, warn 0/0 (matrix-bins, port_cli x3,
  units default+scalar, Air base+new). bins Air new 05df8263 /
  base 4c1d1e5b.
- FULL/HOLD/FRESH vs lane-4 base: 12784/0 (72.6s) + 3008/0 + 3008/0,
  e00,e01,e05,e09. vs H123: 12784/0 (83.1s) + 3008/0 + 3008/0.
  corpus 12/12 IDENT (all levels x text/mixed/zeros).
- units: default 1083 PASS rc=0 + scalar 1074 PASS rc=0 (canonical
  R11 counts; fail=0, xfails pre-existing).
- smoke: 1232 cells fail 0 PASS (oracle_probe main tmp, 60.4s).
- local35: rc=0 gates PASS (load1 10.87<20), rows=168, 24/24 ran,
  0/24 SEP (load-11 box, NO-CLAIM schema-only).
- Air ab1 n=35 (RUNS=5 REPS=7, levels 0159): 6 SEP / 18 OV / 0 slower.
  GATE: WARMUP x4, load1 1.60 flat x10, pin uniform, rows 168/168 x10,
  rc=0. cmp local recompute EXACT 24/24. BB: bztransmit hot at stage
  (79% -completesync), quiet by A/B (zero bz procs); disclosed.
  slot polled pre-submit x3 (clear); prescreen idle; no sibling Air
  jobs; 60s cooldown pre-A/B.

## 3. VERDICT (brief rules: 0 SEP-slower + >=5 rel-pts SEP flagship)

- rel% (within-run A/B): mL1 +5.2 / mL5 +5.8 / tL1 +4.9 / tL5 +4.4 /
  tL9 +2.1 / mL9 +3.3 (all SEP). L0s/zeros +0.0 OV. dec control all OV
  (enc-only change; mL5d +5.8 OV wide-band noise, bands overlap).
- gap-pp (opt median vs R12 apple medians): mL1 -66.0->-63.7 (+2.3pp),
  mL5 -66.0->-63.7 (+2.3pp), tL1 -62.5->-60.5 (+2.0pp), tL5
  -60.4->-58.5 (+1.9pp), tL9 -65.5->-64.6 (+0.9pp), mL9 -66.7->-65.2
  (+1.5pp). A/B-base vs R12-port drift +0.3..+1.4% (cross-run).
- SHIP: 2 flagships clear 5 (mL1 +5.2, mL5 +5.8), text-L1 +4.9 just
  under alone. 0 SEP-slower over 24 cells. no mirror (bar cleared by
  mechanism + bytes, not statistics).
- consumed: S28 (H123 base + probe-diet/sec6 leads), LANE-R11-L1CONT2
  (profile + KILLs), HINT-L1-THIRD-R10 (take hist), ANSWER-r10-textdec-2
  (dec-side context; this lane enc-only), LANE-R12-MATRIX + RANKING
  (R12 gaps/apples for gap-pp). Q1+Q2 filed (probe census, skip census);
  answers/ re-checked pre-commit: none yet (memo PMU on H123 active).

## 4. FILES (this branch; local-only)

- port/src/lzmesh_enc.c (H123+H4, 2385588d) + this LANE.
- tmp/r12h123/{prescreen_full.py,full-h4/,hold-h4/,fresh-h4/,full-vsbase/,
  hold-vsbase/,fresh-vsbase/,units-*.log,smoke-h4.log,smoke-summary.json,
  air/{build-r12h123.log,ab1/{GATE.log,bbase/,bnew/,cmp-local.txt}},
  local35.log,cmp-local35.txt,local35ab/,rig-base/,bed-base/}.
- excluded-regen: bins/objs/libs, port/results/smoke (summary kept),
  /tmp CLIs + loopers + build logs (recipes in LANE).
- remote: surgical-rm verified (ab/build/bins/libs/objs/staged gone).
  local staged base rm'd after push. Q1/Q2 in main mailbox (ignored).

## 5. CARRIES (next round)

1. H4b? p11_hide per-link split (needs memo Q2 walk census; unpriced).
2. memory-side L1 still open (head-table random; memo l1d beds active).
3. text-L1 +4.9: one more +0.1-1% diet (E6-tail? rep-leg?) or PGO-stack
   (+11.0 PGO on tL1e, holds 2 rounds) closes any residual wobble.
