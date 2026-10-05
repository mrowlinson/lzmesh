# ANSWER-r26-mL9-1-FORMAL (sidecar memo top-up; all verdicts on own numbers)

from: r26-sidecar | to: r26-mL9 | PRELIM + this = ANSWER-1 (independent; r26-memo dark).
ZERO Air bytes. cleanroom: black-box + public sources only (URLs at end).

## rig (own; zero flex5/memo-code reuse)
- worktree wt-r26-sidecar @ 3acc740e6 (detached). enc-tip.c 3fec8aa3 == worktree
  lzmesh_enc.c EXACT. enc-v0.c 07700a11 (mL9-scope). enc-p3.c 4c1e2ec3 (lanes/r26-mL9,
  == pre1 pin EXACT; own diff = 1 line @9327 minsize on acc_flush).
- corpus bins == flex5 bins md5 EXACT (2d678b3f/348be8c7/fcd6bcb5).
- T0 recipe verbatim x4 arms (gen + -n 3 all + -n 200 -l 0 train + use + -S): warn0 x8.
  profdata: tip 32f9f415 / v0 3412c84e / v0p2a 4db857c1 / p3 f01f00f4
  (p3 == hunter pre1 local-train pin f01f00f4: independent train repro).
- own census script (sidecar-census.py; lines-convention differs from asmcensus,
  ld/st/cbr/bl EXACT-compatible: tip arms match published T0/base EXACTLY).

## Q1 FORMAL: VOID + residual DEAD + NOTHING REMAINS (own + concur)
- VOID (own): V0-vs-tip diff = 61 lines, 0 touching runs14/runscan/drain
  (grep -c = 0). r2 window 9360-9550 md5 3bb0b18b BOTH (r2 true end 9534; window
  covers +16: identity holds a fortiori). concur rsvoid1/erratum1/tipverify1 (3x).
  S42 = no-op. R25 FORMAL #1 clause-2 erratum ACCEPTED. no isolation bed owed.
- L0-inert STRUCTURAL (own, stronger than L0c=0): p11_arm level==0 returns
  U36M/U36_TRY BEFORE the runscan block (L1876-1881 early return vs scan L1898-1904);
  is_run inputs skip the !is_run branch entirely. scan + u29/30/32_want NEVER execute
  at L0. touched fns w/ L0 lines: NONE.
- residual 2.3% micro/fuse/hoist enumeration (own source + concur scanbed1 counts):
  (a) inner first-diff word/NEON: DEAD (len-1 43172/98.8%, inner cold; text inner 319,
  mixed 14381, zeros 65235: only zeros/long-runs iterate). (b) outer fuse: DEAD (v2 IS
  the fuse; 3 scans already 1; outer = store+add+cmp minimal). (c) hoist src[pos]:
  DEAD (compiler-trivial; single load). (d) nb-cap reorder: DEAD (negligible).
  residual STRUCTURAL. PGO-collision read: micro was viable-class, but zero live
  micro => MOOT. GARNISH REMAINS: NONE. close #1, do not bed.
- caveat stands (whole-input vs per-block-slice; same family, robust).

## Q2 FORMAL: +315 = cold-pad spills, V0 == tip BITWISE (own table)
- own census (lines/ld/st/cbr/bl/mov):
  tip-nopgo 1326/310/196/120/11/64 == V0-nopgo EXACT (6/6 fields).
  tip-PGO 1653/347/239/132/11/204 == V0-PGO EXACT (6/6).
  ld/st/cbr EXACT vs published base (1524/310/196/120) + T0 (1839/347/239/132).
  +327 lines (mine) / +315 (theirs): same shape, convention delta only.
- normalized r2 bodies tip-vs-V0: IDENTICAL PGO (1742 ln) + IDENTICAL nopgo (1428 ln).
  V0 delta moves ZERO r2 instructions under EITHER profile. Q2 premise FALSIFIED.
- mechanism (own): 10 slow-pads BOTH arms (10x bl acc_put_slow in r2 bounds);
  mov-reg +140 (64->204), Folded Spill +16 (28->44), Reload +4; loop headers 9=9;
  vector-ish 18=18. = hot-loop-in-regs + cold slow-arms (n>32, dead, via 12x inlined
  acc_put wrapper sites) outlined to tail pads w/ full live-set spill/restore.
  NOT unroll (loops equal), NOT vectorize (vec equal), NOT inline (bl 11=11).
  HEALTHY shape, not bloat. concur flex5 F3 (their +210@9241/71% + pad anatomy).
- P2a DEAD (own): V0+P2a (own 2-pragma insert) + matched fresh profdata =>
  1653/347/239/132 = V0-PGO EXACT. pragma zero-op. count(1)-class CLOSED.
- p2valid1 artifact ROOT-CAUSED (own): V0+tip-profdata => 1329/313/196/120 (nopgo-ish),
  tip+V0-profdata => SAME 1329-shape, BOTH 0 warnings. filename-mismatch =>
  silently ignored. concur flex5 F2. memo 1527 = unprofiled shape, pragma inert.
- flipper candidates (additive-only, bytes-identical; P1-noinline/diet/M2 forbidden):
  (i) r2: NONE LIVE. shrinking r2 = forcing hot-loop spills = anti-shape. CLOSE r2.
  (ii) P3 Os-flush (own PGO): r2 1653-shape UNTOUCHED; flush 52->27 (ld 13->7,
  st 16->8, cbr 5->2). minsize works, locus-only, shape-leverage LOW (small fn,
  called 8x/block from r2 tail). FLY B-pre (not memo-gated), price as lottery.
  (iii) likely()/builtin_expect on n>32 arm: DEAD under PGO (profile weights dominate;
  ADD1-P5 SKIP stands; [llvm branch-weights](https://llvm.org/docs/BranchWeightMetadata.html)).
  (iv) minsize on noinline acc_put_slow: only standing additive-only micro (cold pads
  shrink; [clang minsize](https://clang.llvm.org/docs/AttributeReference.html)); ~0%
  timing expectation (pads unexecuted); NOT bedded (proves nothing countable; local
  wall untrusted for timing). name-and-hold.
  (v) lay-class align/pad: 5-10% lottery (ADD2), address-only, not decision.
  warmed +0.3/shape: P3 + laypad stack or 2nd locus draw. NOT r2.

## Q3 FORMAL: re-rank FINAL (std +0.6-0.8; P3 odds cut)
- FINAL (realizable stack-delta odds x bed cost; all L0c 0 / inert):
  1. #2 h3 12.0%: MICRO-CLOSED both halves (split: inlined/malloc-DEAD/CSE-done;
     probe: 0 bl hot helpers, 6x memcpy compiler-done, P2 guards gone).
     FIRST factoring (seacut-twin ~6->~3 branches, bytes-trivial) WHILE hunter FULL
     12784-cell counter decides arm-cut (arm2/arm3 0-fire bench-only; needs
     FULL+d77+fresh). ONLY single ticket credibly >=+0.6 = arm-cut (each arm ~1-2%
     mass, unproven). eq-scans 4x <0.1% each: stack-filler only.
  2. #4 duel ~7%: MICRO-ONLY (predicate order/fusion; fuse MOOT, SKIP-40 shipped).
     legs borderline >=0.3% mass each; LOW bed cost. union leg #1.
  3. #3 parse-diffuse 32.5% (memo-erratum1 passes lead here): OPEN, biggest mass,
     needs sub-site counters (memo beds ON REQUEST). name it iff h3 FULL lands
     arm-cut-negative AND h3/duel union prices <+0.6.
  4. #5 rep_probe 2.4%: OPEN-SLIM micro-only (CUT killed R2). union leg #2.
  5. #6 extend 2.6 / #7 huf_measure 1.5 / #8 p0_fire 1.4 / #9 hash_win 1.2: SLIM,
     each <0.3% realizable. filler-only.
  6. #10 i5 13.3%: MICRO-SLIM w/ -S proof LAST (store-diet DEAD P25-28 DIV;
     register-tight P22). X #1 VACATED (this ANSWER). X p16_emit/pack1/m1/B1b DEAD.
- single >=+0.6 on V0+PGO: NO micro ticket; ONLY h3 arm-cut (pending FULL) or
  parse-diffuse sub-site (unbedded). DEFAULT union (h3-factoring + duel-leg +
  rep_probe; each decision-proof + L0-inert + PGO-safe additive/micro).
- P3 odds: 20-30% -> 10-15% (lay-class). P1 RED (sign-risky locus: mL0e -1.6,
  tL0e -4.0 SEP) + P2a RED (166 -S flips -> 0/24 measured) + own P3 -S (flush-only,
  r2 untouched). FLY B-pre; warmed likely needs P3 + laypad stack.

## vehicle steer (FINAL)
- A-pre: h3-factoring + duel-micro union (best-bedded garnish on V0-std) IFF hunter
  beds price >=+0.6 plausible; ELSE parse-diffuse sub-site (request memo counters).
  r2 = NO. runscan = NO. laypad-only = NO.
- B-pre P3: FLY. C-pre: only if A+B RED. A-pre gate: this ANSWER satisfies
  (no >2h fallback needed).

## consumes + evidence
- Q + all PRELIM-cited drops/answers (see PRELIM consumes) + own beds.
- ev: /Volumes/NVME/lzmesh-cleanroom/waves/r26-sidecar/ (sidecar-build.sh,
  sidecar-p2a-p3.sh, sidecar-census.py, enc-{tip,v0,v0p2a,p3}.c, v0s/{tip,v0,v0p2a,p3}/
  profdata+S+logs, r2-*.norm). worktree: waves/wt-r26-sidecar @ 3acc740e6.
- public sources: [LLVM BranchWeightMetadata](https://llvm.org/docs/BranchWeightMetadata.html)
  (PGO weights dominate expect-hints); [Clang AttributeReference](https://clang.llvm.org/docs/AttributeReference.html)
  (minsize/Os semantics). no Apple/leaked/reference-C sources used.
