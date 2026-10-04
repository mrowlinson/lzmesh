# R23 land RECOMPUTE-LOG (every number re-derived first-hand)

Worktree lanes/r23-land, base 9a4c6fc0c. Scratch: NVME waves/r23-land/recompute/
(+ batt/, pgo-local/, asm/). Verbatim tools: port/bench/cmp.py (base tree),
port/bench/droprep1.py (matrix branch, md5 255ef543a4b4e99d1f06818b36291736),
recompute23.py md5 1c2551f3 == R22 verbatim.

## tL9d (lanes/r23-tL9d @9b2759b38; vehicle dec 0dae2df4 SHIPPED)

- gate cmp EXACT (byte-diff vs filed): tL9d 728.86 (712.25-739.64) ->
  902.53 (850.34-924.56) +23.8% SEP, margin 850.34-739.64=110.7.
  6 SEP (tL1e +10.8 / tL9e +4.1 / tL1d +15.9 / tL5d +21.6 / tL9d +23.8 /
  mL5e +5.2, all opt-faster), 18 OV, 0 slower. load1 1.54-1.59 flat.
  NOTE: 2 suspect flags on OV cells (tL5e suspect-opt:run2, mL9e
  suspect-opt:run5) — noise info, verdicts unaffected, hunter undisclosed.
- pp: rel (902.53-728.86)/728.86=23.83% -> +23.8pts; gap-share
  173.67/1543.21=11.25% -> +11.3pp; gap -52.8 -> -41.5. EXACT.
- prescreen cmp EXACT (8/16, tL9d +21.2 SEP). laypad cmp EXACT (0/24,
  tL9d +0.7 OV). drop-1 gate EXACT (12/12 + tL0e -1.1 SEP-slower:
  487.33 (485.16-490.20) vs 482.16 (478.74-483.56), margin 1.6).
- droprep1 counts: 5 files x24 cells dropped=120/side, kept=720/side.
- pins: dec-base.c == base dec db4ae6b7; dec-d1p4.c == branch src 0dae2df4.
  r23ab-d1p4.sh: BOTH arms use tree enc.c pinned 3fec8aa3 (lines 30/34/54)
  => enc-identical => tL0e delta is PGO-codegen-only. PGO recipe T0
  standard (-n 3 all + -n 200 -l 0, profdata merge).
- pgoident gate 24/24 (12 enc + 12 dec). WARMUP x4/GATE.log x3.
  lay-addrs: replay 0x1150 -> 0x16c0 (shift proven); r23ablay.sh CFLAGS-only
  (-falign-functions/loops=64), same sources + same profdata.
- profdata: hunter LANE-only d8fd4122 (no .md5 file: GAP). LAND CLOSED by
  re-train: T0 recipe + Air-matched basenames (dec-d1p4.c + lzmesh_enc.c)
  => pgo2.profdata md5 d8fd41221e7a090c6c23aa45e5d43cb9 EXACT.
  determinism proven Air==local. committed as ab-gate/ab1 profdata.md5.
  (basename-keyed: lzmesh_dec.c-basename train gives 16683192..., consistent
  with mL9's filename-key footgun note.)
- Q-tL9d-1 land-gate concurrence (memo wrapped): Q1 CONCUR — gates read in
  code (maxlen<=10 line 1231, lens<=maxlen FAIL line 1241, tab zeroed 1235,
  Kraft==1024 gate 1250/1263, single-len-1 early return unchanged);
  rev() equivalent for len<=10 (bit-analysis); canonical recurrence ==
  old double loop; complete code => dropped checks dead; same FAILs.
  Q2 CONCUR — first_lit_ok (line 185: first-block => lit_n>=1); round32>=id;
  lit_bound = tok_n + round32(lit_n) - 1 >= lit_n (loop => tok_n>=1);
  lit_used<=lit_n induction (base 0/1, skip preserves take=0, non-skip
  checks take<=lit_n-lit_used before +=); take=0 => check2 vacuous
  (0>X false), check1 passes (lit_used<=lit_bound); clamp/copy no-ops.
  No counterexample exists. Q3 MOOT-per-ship (shipped on measured +23.8;
  deccensus1 bless/kill + P2-park stand as the family record).
- -S land census (own recipe, stated): .s byte-IDENTICAL to hunter's
  (base 7328 lines / new 7224). fn 31==31 (Begin function; 32==32 col-0
  labels) — no add/drop; bl 40==40 EXACT-match; cond-br 869->866 (-3)
  delta EXACT-match; __text 21972->21928 (-44). PASS on safety properties.
  Hunter absolutes ("file 128099", "fn 52", "cond-br 633") NOT reproduced
  after 9 recipe attempts (-g, PGO, instrumented, -E, IR, otool, nm,
  full-binary) => recipe-unknown, land does not rely on them. The +1952
  growth claim contradicts land's measured shrinkage; safe direction,
  uncorroborated.

## mL9 (lanes/r23-mL9 @772a72b6e; 07700a11+T0 HOLD, src NOT merged)

- gate std EXACT (6/18, 0 slower): mL9e 113.33 (110.33-114.47) ->
  118.26 (114.62-119.96) +4.4% SEP margin 0.15. SHORT 0.6 of 5.
- gate drop-1 EXACT (9/15): mL9e 113.69 (112.19-114.48) ->
  118.60 (117.46-119.96) +4.3% SEP margin 2.98. SHORT 0.7.
  mL0e -3.5 SEP-SLOWER (408.50 (399.36-412.54) vs 394.32 (384.62-395.57)).
- pp: std rel 4.93/113.33=+4.4pts / gap 4.93/296.91=+1.7pp EXACT.
  drop-1 rel 4.91/113.69=+4.3pts / gap 4.91/296.91=+1.7pp (hunter +1.6pp:
  0.1pp slip, moot for HOLD).
- falsifier: std->drop-1 shifts +0.36/+0.34, same direction, both SEP:
  NOT tripped.
- pre1/pre2/t3 std+drop1 ALL 6 EXACT: pre1 mL9e +3.7 OV; pre2 +6.3 SEP
  (M2-kill +3.7>+6.3 same-rig); t3 +4.5 OV + tL5e +0.4/mL5e +2.0 OV
  (T3-kill, L5 collapse vs T0 +5.6/+6.5).
- committed d1base/d1new TSVs 10/10 IDENT to tool output (modulo trailer
  timestamp). vendored droprep1.py IDENTICAL to matrix canonical
  (md5 255ef543...). drop=0 cmp byte-IDENTICAL to std.
- pins: enc-base 3fec8aa3 / 07700a11 / 408c6642 / 8d3787b0 all EXACT.

## matrix (lanes/r23-matrix @ceee553b1; MERGED)

- recompute23.py md5 1c2551f3 == R22 verbatim. re-run on ev/:
  body IDENTICAL (WARN path-prefix only). MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (checker pair re-run).
- PGO re-run via rebuilt shim: body IDENTICAL. PGO EXACT-24/24 +
  PGO-UPLIFT EXACT-24/24.
- PGO filed: 6 SEP (tL1e +10.6 / tL5e +4.3 / tL9e +4.0 / tL9d +6.0 NEW /
  mL1e +5.5 / mL5e +5.8), 18 OV, 0 slower. tL9d margin 739.64-737.68=1.96
  (touch streak ENDS). mL9e OV +4.3 (touch at 114.47, suspect-base:run1).
  L0: tL0e -1.0 / mL0e -2.8 OV (PGO-L0 lean, no code delta: supports
  tL9d-ship ruling). tL5d +6.2 OV (3rd near-miss), mL9d +6.5 OV, mL5d +3.6.
- DIV: 30 datalines md5 5d68b09c == R22 DIV-lines.txt BYTE-IDENTICAL.
- anchors corroborated vs independent recompute: mL9e 296.91 / tL9e 226.86 /
  mL5e 350.63 / mL1e 461.25 / tL9d 1543.21. top-7 order IDENTICAL, deltas
  +0.1/+0.0/-0.2/-0.1/+0.1/+0.0/+0.0.
- UNMOVED 23/23 via land unmoved_check.py (this dir): median-inside +
  overlap all; rel range -1.7/+2.2. HOLD: tL9e R23 87.90 in R22 band
  (86.58-88.19), overlap, rel +0.0 gap +0.0pp.
- oracle-now.bin cc1e7e4b == oracle-local.bin (pulled == rebuilt).
  oracle sha 1e627ce5. build-pgo.log 2227c2df == R21/R22.
- PGO drop-1 re-derive (ADD1): 8/16, 0 slower. mL9e +4.1 SEP
  (113.58 (112.30-114.47) vs 118.26 (116.81-119.85)) margin 2.34.
  medians barely move (narrowing). 8 cells = 6 std + tL5d + mL9e.
  suspect tL0e run2 (OV noise, disclosed).
- matrix drop-1 uniformity: 23/1 both ways, 0 flips (land verdict-compare).
- R22 replication: 8/16, mL9e +3.8 (113.90 (112.51-114.78) vs
  118.26 (116.59-119.39)) margin 1.81 EXACT. R21 replication: 8/16,
  mL9e +4.4 (113.43 (112.01-114.69) vs 118.37 (115.84-119.50))
  margin 1.15 EXACT. 0 slower both.

## methodology blessing (prospective-only; retro OPPOSED)

- mechanism (climb1, read): allocator DEAD (ceiling ~20us vs 64-128us,
  sign 12/20) + pages DEAD (majflt 0/140) + ctx jitter-only + heap-reuse
  partial (rep1 15-22/24 -> rep3+ ~24/24) + residual OPEN. drop-rep1 hides
  no code term.
- uniformity (verified above): tool uniform by code read (first-row-per-cell
  per file, no exceptions) + bench.c/abench.c emit reps sequentially
  (first-hand read) + drop0 IDENTICAL + R21/R22 EXACT + R23 8/16 + matrix
  0-flip + mL9 live gate 4th dataset (falsifier clean).
- R22-held condition (pre-registered re-measure wave) SATISFIED:
  matrix-3 filed BEFORE R23 PGO submit + mL9 adopted + live-verified.
  BLESSED prospective-only. filed R21/R22 verdicts STAND.

## merged-tree bytes (union re-measure; src == tL9d bytes 0dae2df4)

- units x2 LAND-RERUN (port_cli built first, rc0 warn0): default
  1076P/6XFAIL/6XPASS/0F/0S + scalar (LZMESH_SCALAR=TRUE, separate NVME
  tree) 1076P/6XFAIL/6XPASS/0F/0S; PASS/FAIL streams IDENTICAL (md5 match).
- smoke x2 LAND-RERUN (oracle rebuilt in-tree, NVME out): 1232/0 PASS +
  1232/0 PASS scalar.
- FULL/HOLD/FRESH/d77 LAND-RERUN (base-vs-tree, NVME out): FULL 12784/0
  PASS + HOLD 3008/0 PASS + FRESH 3008/0 PASS + d77 57904/0 PASS, rc0 x4.
- PGO use-build local (T0 recipe, Air profdata reproduced): rc0 +
  warn1-known class; PGO-IDENT 24/24 local (enc+dec, roundtrip to corpus).
- NEVER make clean post-merge (no clean run).

## memo (lanes/r23-memo @64a7d1907; MERGED beds+LANE+drops)

- port/ + tools/ zero-diff vs base (verified). 3 drops + ANSWER read
  first-hand. Q/A 1/1 FORMAL+ADD1 (mL9), diff 0. PRELIM in-SLA (filed
  ~06:02 vs due 06:10:38, per record).

## dispatch (lanes/r23-dispatch @781bad7ef; MERGED, ack-log APPENDED)

- R23 window 130 rows = 113 msg + 15 drop + 2 Q. msg triples 113/113.
  e2e ack<15s 113/113 (111 sub-1s, 2 in 1-2s, worst 1.01s).
- land-tail: daemons rebooted + ANNOUNCE/hb/DONE (see LANE sec4).
- FIX OWNED: dispatch branch carried window-only log; land appended to
  base 846 (976 total) instead of replacing (clobber caught pre-push).
