# LANE-R15-TL1 (S31 TEXT-L1: stack + T2-fusion + S4-thread; verdict SHIP)

branch: lanes/r15-tl1 | base: lanes/lane-4 @a131f7ce8 (R14 land tip, enc 992a8804)
worktree: tmp/wt-r15-tl1 | style: caveman. fragments. numbers-first.
verdict: SHIP (tL1e +7.9 SEP, 0 slower n=35; bar 0 slower + >=5 flagship).
claim: Air held prescreen->gate->pull+rm, RELEASED (matrix next-holder none announced).

## 0. HEADLINE

- mech: banked H5+g1 stack (e4cc8936 verbatim, md5 EXACT, CLIs bit-ident
  ed23fda8/a161257c) + T2 per-site fusion (S3 h3_probe + S6 u37_build NEW
  legs, sb reused, T2 loops deleted) + S4-thread (probe publishes bitc[8]
  -> mblk save/restore -> p16 memo-path consumes; sufbits=bitc, sbb from
  dsym>>3, slim distc loop; re-probe keeps stock). parse-point fusion
  KILLED by memo (4 causes, asked-first). enc.c stack+86/-28 vs land tip,
  md5 c5ed7082. 1 file. dec untouched db4ae6b7.
- Air ab1 n=35 cand-vs-tip (prescreen pid 40854): tL1e +7.9% SEP
  (128.93->139.12, 35/35 reps) + tL5e +4.3 SEP (35/35) + tL9e +2.9 SEP
  (35/35), 21 OV, 0 SEP-slower. prescreen n=6 +8.2 SEP consistent.
- bytes: FULL 12784/0 + 57904-direct/0 + HOLD 3008/0 + FRESH 3008/0 (vs
  tip, e00,e01,e05,e09) + units 1083/1076 x2 TRUE-scalar 0FAIL noSKIP +
  smoke 1232/0 x2. T2-alone FULL 12784/0 vs stack; S4 FULL 12784/0 vs T2.
- PGO closer decision MOOT (source clears +5 clean; PGO-stack unmeasured,
  unneeded). dbits re-run MOOT (bar cleared without it; patch stays banked
  in r14tl1stack).

## 1. MECHANISM (each exact by construction, bytes-proven)

- STACK: H5 + g1-hist-4lane verbatim rebase (R14 LANE-R14-TL1STACK sec1).
  zero port drift R13->R14 land (enc md5 992a8804 both) => clean apply.
- T2-FUSE (ANSWER-r15-tl1-1 PRELIM sec-c, coded verbatim): hoist bitc[8]=0
  + dslot=0 before T-loop; NEW leg post-split_nc `bitc[dslot%8]+=sb;
  dslot++` (sb == sb_of(dist) by split_nc:802); delete T2; keep
  distc check on dslot. verified first-hand: no bitc/need writes between
  T-loop and T2 both sites; S3 exits return 0 / S6 goto out need==0
  (need set only success path); S3 REP-leg `slot` shadow => dslot name.
  S1/S4/S5 left stock (S1 no adjacent T-loop, S4 HUF-subpath, S5 not T2).
- S4-THREAD (ANSWER-r15-tl1-1-ADD1, coded to spec): probe out-param
  bitc_out[8] published at streams-complete (sok-gated); mblk.bitc[8]
  save (loop1, sok-gated) / restore (loop2 memo); S4 memo_bitc param
  (NULL = stock): bitc += memo (stream bits already in), sufbits = memo
  (identical += from 0), sbb[j] = dsym[j]>>3 (di order == slot order),
  malloc-fail shape == stock (NULL, continue, emit falls back).
  takes-immutable assumption NOT new (emit already mixes memo lanes +
  takes). re-probe + rescue paths keep stock loop.
- fold-check (rule 4): T2 asm -172 lines REAL (77094->76922); S4 +114
  (branch+loops, 77036); net -58 vs stack. no 0-delta KILL.
- trigger proof: instrumented temp bin (NVME-only, uncommitted) hits
  S4MEMO on text 5/5 + mixed 3/3 (e01,e05,e09). memo path live.
- banked KILLs respected: no backext/E6/D3/K5/STALEBRK/hide-split/treewalk
  (R13), no probe-hoist (R12), no skip store-side (S29), no
  memset/ycon/flood/query-mult (R14 mL9), no parse-point fusion (R15 memo).

## 2. GATES (all first-hand, final binary c5ed7082)

- build: clang 21 local + Air, warn 0/0 (bench pair, port_cli pair,
  units default+scalar, Air pair). Air bins 2d588534/5cf9a390.
- FULL/HOLD/FRESH vs tip: 12784/0 + 3008/0 + 3008/0, e00,e01,e05,e09.
- 57904-direct (77 seeds, off 0): 57904/0 NEW=0.
- units: default 1083/1076 rc=0 0FAIL 6XFAIL m19-cli-cap 16 (no SKIP)
  + TRUE-scalar 1083/1076 rc=0 0FAIL (clean rebuild LZMESH_SCALAR=1,
  scalar cc lines present). PASS-lines IDENTICAL R14. canonical BOTH.
- smoke: 1232/0 PASS x2 (default + scalar, oracle_probe).
- emit-spot: Air TSV out-sizes IDENT base/new all SEP cells (sizeDIV=0).
- local35: EGATED (load1 207 >> 2x8). no claim, by design (R14 precedent).
- Air prescreen n=6 (pid 40650): tL1e +8.2 SEP (127.98->138.43) + tL5e
  +3.7 SEP + tL9e +2.3 SEP, 0 slower. base in-band (127.98 vs 128.70).
- Air ab1 n=35 (pid 40854): tL1e +7.9 SEP (128.93->139.12, 35/35) +
  tL5e +4.3 SEP (35/35) + tL9e +2.9 SEP (35/35), 21 OV, 0 SEP-slower.
  GATE 12/12, load 1.38-1.51 flat, rows 168/168 x10, pin uniform,
  cmp local recompute EXACT, base in-band (+0.2% vs matrix tip).
- gap-pp (opt median vs R15 apple 324.89/244.98/226.45, matrix a7c0790be):
  tL1e -60.3->-57.2 (+3.1pp); tL5e -58.4->-56.6 (+1.8pp);
  tL9e -64.6->-63.6 (+1.0pp).

## 3. VERDICT (brief bar: 0 SEP-slower + >=5 rel-pts SEP flagship)

- rel% (within-run A/B, ab1): tL1e +7.9 / tL5e +4.3 / tL9e +2.9 (all SEP,
  35/35 reps). rest 21 OV (L0s +0.0, dec OV, mixed enc -0.1..+1.0 OV,
  zeros floor). 0 SEP-slower (grep SEPARATED(base faster) = 0).
- SHIP stack+T2+S4 (c5ed7082): +7.9 >= 5 with 0 slower. exact (all bytes
  green incl d77) + trigger-proven + recompute-exact.
- attribution (cross-run approx, bases in-band R14 128.80 vs R15 128.93):
  T2+S4 ~= +3.2 (7.9 - 4.7 stack), far above priced +0.3-0.5 RANGE.
  superadditive/fetch-interaction suspected (S3 fusion -61 probe lines in
  stream code? sb-reuse chain break? layout?). memo model-update OWED
  (N5-style datum: dynamic-cut pricing missed 6-10x again, H5-analog).
- NO run2: best measured +7.9 SEP clears bar 1st try; 2nd run gambles
  serial time for attribution slices while mL9/matrix wait. closer
  decisions (PGO-stack, dbits) MOOT, documented above.

## 4. FILES (this branch; worktree-local + force-added evidence)

- port/src/lzmesh_enc.c (c5ed7082) + this LANE.
- port/bench/air/r15tl1/ (enc-base/enc-new/r15ab.sh; Air evidence).
- tmp/r15tl1/{prescreen_full.py,full/hold/fresh/direct77-{stack,t2,s4}[vstip],
  units-{stack,s4}-{default,scalar}.log,build-all-*.log,
  smoke-{stack,s4}-{default,scalar}.log,smoke-{default,scalar,s4-*}/,
  air/{prescreen,ab1}/ab}.
- excluded-regen: NVME waves/r15-tl1/ (CLIs/benches/objs/vectors/asm),
  oracle_probe, port/*.o/*.a (make clean pre-commit), port/results/.
- Q + drops live in MAIN checkout (tmp/queries, tmp/hints/drops);
  land collects (R12 precedent).

## 5. CITATIONS (used/ignored-with-reason)

- ANSWER-r15-tl1-1 PRELIM: USED (parse-KILL obeyed; S3/S6 spec verbatim;
  price STANDS noted; dbits RE-RUN mooted by SHIP).
- ANSWER-r15-tl1-1-ADD1 FINAL: USED (sites S3+S4 live confirmed; fusion
  byte-proof cross-checks mine; S4-thread spec coded verbatim).
- DROP-r15-memo-t2fuse: USED (census + spec short-form; -61 probe asm
  vs my -172 file consistent).
- DROP-r14-memo-tl1stack: USED (stack math base +4.3-4.8; span KILL
  carried; g1 spec intact).
- DROP-r14-memo-model: USED (fetch model; rule-4 fold check complied;
  pricing-miss datum owed back).
- DROP-r14-matrix-1-matrix: USED (R14 tip lanes as base-check; superseded
  by R15 matrix a7c0790be for gap-pp).
- DROP-r14-matrix-2-pgo: NOTED (PGO-stack closer mooted; unmeasured).
- DROP-tl1-air1/bytes1: USED (H5 +3.5 base price; bytes precedent).
- DROP-r15-mL9-bytes1: NOTED (sibling disjoint; no double-bed).
- r15-matrix RANKING a7c0790be: USED (R15 apple refs for gap-pp).

## 6. CARRIES (land/owner)

1. SHIP c5ed7082 (this branch): merges 1 file (enc.c) + evidence.
2. model datum: T2+S4 realized ~+3.2 vs priced +0.3-0.5 (memo owes
   fetch/dynamic-cut autopsy; H5-analog 2nd miss).
3. dbits-4acc patch (r14tl1stack, bytes-green, Air-unproven): stays
   banked; re-run only if a future text leg needs it.
4. S1/S5 T2 sites: stock (S1 no adjacent loop, S5 verify-only).
