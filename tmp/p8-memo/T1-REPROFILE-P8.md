# T1 sym-loop re-profile (P8-memo) — load-robust % + asm audit

STYLE: caveman. numbers-first. base 26339400. zero port/ edits (memo lane).
SCOPE: P7-H1/T1 only (lz_u6h_substream + inlined decode_sym_fast, dec:1470-1483).
P7 ref: tmp/p7-reprofile/HOTSPOTS-P7.md (base 4d107cc0; port/ diff 4d107cc0..26339400 = 0).

## 0. verdict

- T1 CONFIRMED: 95.1 / 94.3 / 84.4 self% (3 alphabet decodes) + 13.7 (match-rich).
  P7 cross-check within 1.5 pts on all 4 (P7: 94.8/95.4/85.9/13.7).
- LOAD-ROBUST: MB/s swings 1.5-3.5x run-to-run (load 100-965), T1% bands <=2.9 pts.
  P7-quiet (load 30-50) vs P8-loaded agreement = independent 2nd proof.
- ASM (P7 open Q "check asm fuse first"): NOT fused — 3x ldrb stay 3x ldrb.
  hot/sym = 8 loads + 2 stores + 6 branches + ~14 ALU, serial bpos->peek->tab->len->bpos.
- P9 order: (1) u32 peek, (2) cold-guard hoist/merge, (3) x8 lane-unroll w/ reg state,
  (4) 2-sym table study. details sec6 + HUFFMAN-SURVEY.md.

## 1. method

- harness + corpus/enc = tmp/p1-profile/ verbatim. pins 7/7 green at 26339400
  (mkenc.py --check), rt OK e09+e05 s21. decode inputs byte-identical to P7.
- build: ship flags `cc -O2 -std=c11 -Wall -Wextra -Iinclude` (0 warn);
  twin `-g -O2`; lines twin full-DWARF lib (scratch dbg/, NOT committed).
- tool: macOS sample(1), 14s @ 1ms, 10.2-10.8k samples/config (12 twin + 4 lines).
- matrix: 4 dec configs x 3 twin runs (run1-3) + 1 lines pass (sec3).
  iters = P7 verbatim. driver run_p8.py (run_p7.py subset) + sample_kill.py
  (bounded capture: sample-then-SIGKILL, .sample final, no .log timing) for
  lines e01/g4 after box slowed to 245s/config.
- load log: samples/{run1,run2,run3,lines}/loadavg.txt (1-min 100-965 all runs;
  run2/run3 per-config lines partially overwritten by split invocations — file
  rewrite wart, bracketed values in sec2; does not affect % claims).
- asm: `cc -S -g -O2` of OUR lzmesh_dec.c (compiler output, wall-clean; no
  disassembly of anything else). hot loop LBB27_43 @ dec:1470-1483.

## 2. T1 self% (3-run medians; load-robustness proof)

| config | r1 | r2 | r3 | med (range) | P7 | MB/s r1/r2/r3 (swing) |
|---|---|---|---|---|---|---|
| e09-s21 alphabet | 95.4 | 92.5 | 95.1 | 95.1 (92.5-95.4) | 94.8 | 305.9/131.9/232.5 (2.3x) |
| e05-s21 alphabet | 93.8 | 94.3 | 95.7 | 94.3 (93.8-95.7) | 95.4 | 220.0/91.8/320.9 (3.5x) |
| e01-s22 alphabet | 84.4 | 85.1 | 84.0 | 84.4 (84.0-85.1) | 85.9 | 176.3/131.0/118.1 (1.5x) |
| e09-g4 textlike | 13.5 | 14.1 | 13.7 | 13.7 (13.5-14.1) | 13.7 | 141.5/102.5/59.8 (2.4x) |

- % bands <=2.9 pts while MB/s swings to 3.5x. T1% is load-invariant; MB/s is not.
- cross-wave: P8-loaded vs P7-quiet delta <=1.5 pts (2nd method, different day/load).
- raw: samples/run{1..3} + samples/lines = 16 .sample + 14 .log (13 with timing;
  lines-e05 .log empty by kill, lines-e01/g4 timing n/a by design — both .samples
  complete) + variance.tsv. totals 10216-10830/config.

## 3. intra-T1 line split (lines pass, 1 run/config, 10.2-10.8k samples)

| config | :1473 call+inlined body | :1470 loop/cursor | T1 line sum | P7 lines |
|---|---|---|---|---|
| e09-s21 | 77.3 | 16.6 | 93.9 | 63-72 / 22-25 |
| e05-s21 | 73.7 | 20.6 | 94.3 | same band |
| e01-s22 | 62.9 | 20.7 | 83.6 | same band |
| e09-g4 | 9.8 | 3.4 | 13.2 | n/a (match-rich) |

- meta-loop :1427 = 0.1-0.8 (lengths phase, negligible). header/build rest <1.
- e09-s21 :1473 77.3 sits 5 pts above P7's 63-72 band: single-pass noise (P7 band
  is 1 pass too; function-level medians sec2 are the stable claim, agree).
- NEGATIVE: zero 13xx inner-body attribution in any config (full dump via
  t1_lines.py). sample(1)+clang DWARF collapses the inlined decode_sym_fast body
  to the :1473 call site on this toolchain. dynamic inner split unobtainable by
  sampling; sec4 static audit is the inner breakdown (structural, exact).

## 4. asm audit (hot path only, steady-state alphabet; LBB27_43->45->46->53->54->55->56->57)

per-sym, in order:
1. lane-state loads x4 (stack): lp[li] ldr x17, cap_bits ldr x15, bpos ldr x16,
   cap_bytes ldr x2. all indexed [base, w12, uxtw #3].
2. cold guard: cmp x17,#0 + ccmp x16,x15 + b.lo (1 branch, never taken hot).
3. byte_off: lsr x1,x16,#3; fast/slow: add+cmp+b.hs (1 branch, not-taken hot).
4. F1: 3x ldrb (b0=[x1], b1=[x1,#1], b2=[x17,x3]) — NOT fused to u32 ldr.
   P7 "check asm fuse first" CLOSED: fuse did not happen.
5. peek: lsl+orr+orr+lsr+and (5 ALU) + sh `and w3,w16,#7`.
6. F2: cbz x17 (p-NULL re-check, line 1326) — vacuous after step-2 guard, still
   1 branch/sym. mergeable into the cold guard.
7. tab: ldrh w17,[x19,x1,lsl#1] (main_tab, 2KB, L1-hot).
8. len check: sub+cmn+b.lo (range len in 1..10 folded to 2 ALU + 1 branch).
9. cap check: add x16,x16,x17,lsr#8 + cmp + b.hi (1 branch).
10. writeback: str x16 (bpos spill, forced: &bpos[li] address-taken).
11. li++/wrap: add+cmp+csinc — BRANCHLESS already (nothing here).
12. out: strb w17,[x21],#1 — post-increment already (nothing here).
13. loop: subs+b.ne (1 branch).

totals/sym: 8 loads (4 stack + 3 bitstream + 1 tab), 2 stores, 6 branches,
~14 ALU. serial chain bpos->off->b012->peek->tab->len->bpos (ldrh ~4c on
critical path). measured ~10.5c/sym @ 305 MB/s / 3.2 GHz (e09-s21 r1).

## 5. what is NOT the problem (guard against P9 misfires)

- li wrap: branchless (csinc). out store: optimal (strb post-inc).
- tab load: single ldrh, L1-resident 2KB table. NOT a cache problem.
- len check: already 2-ALU+branch; poison-entry tricks buy ~0.
- slow path (bb.47-52): fully out of hot flow (1 b.hs gate). zero hot cost.
- meta phase (:1427) + builds: <1% combined on alphabet. u6h_build 7-8% on e01
  only (small-block amortization, separate target, not T1).

## 6. P9 hooks (ranked; survey maps each to prior art)

1. u32 peek (F1): replace 3x ldrb + orr-tree with 1x `ldr w, [p+off]` + lsr/and.
   saves 2 loads + ~3 ALU/sym off the serial chain. guard: needs 4-byte
   readability (pad lanes or gate last-4B — same shape as zlib-ng MIN_HAVE).
2. cold-guard hoist/merge (F2): fold p-NULL + pos>=cap + pos+len>cap into ONE
   pre-loop provable-cold check per lane (8 lanes x 1 check vs count x 3).
   saves 2-3 branches/sym. needs count-bounded proof per substream.
3. x8 lane-unroll (F3/F4): unroll main loop x8 (== lane count: exactly 1 sym per
   lane per iter). keeps each lane's (p, cap_bits, cap_bytes, bpos) in registers
   across the iter: kills 4 stack loads + bpos spill (5 mem/sym), exposes
   8 independent chains to OoO. analog: zstd 4X interleave (survey sec3).
4. 2-sym table study (F5): 10-bit maxlen -> 20-bit peek infeasible direct (1M
   entries x len/sym/sym = 4MB, L1-hostile); 2-level (6+4?) or X2-analog needs
   a length histogram first (are short codes dominant? gather beds). survey sec4.
5. do NOT: touch li/out (optimal), tab entry repack alone (ldrh fine), slow-path
   surgery (cold), meta/build (sub-1%).

## 7. repro (fresh worktree @ lanes/p8-memo)

```
cd tmp/p8-memo
cc -O2 -std=c11 -Wall -Wextra -I../../port/include -c -o bin/lzmesh_dec.o ../../port/src/lzmesh_dec.c   # x2 + ar (see sec1)
cc -O2 ... -o bin/prof_harness ../p1-profile/prof_harness.c bin/liblzmesh.a
cc -g -O2 ... -o bin/prof_harness_g ../p1-profile/prof_harness.c bin/liblzmesh.a
(cd ../p1-profile && python3 mkenc.py --check)   # 7/7
SAMPLE_OUT=samples/runN python3 run_p8.py [tags...]        # twin pass
PROF_BIN=$PWD/dbg/prof_harness_g2 SAMPLE_OUT=samples/lines python3 run_p8.py   # lines pass (dbg/ per HOTSPOTS-P7 sec9)
(cd ../p1-profile && SAMPLE_OUT=../p8-memo/samples/runN python3 parse_sample.py <tag>)  # tables
python3 t1_lines.py samples/lines                        # full T1 line dump
cc -S -g -O2 -I../../port/include -o bin/lzmesh_dec_g.s ../../port/src/lzmesh_dec.c  # audit src (NOT committed)
```

- committed: run_p8.py, sample_kill.py, t1_lines.py, samples/{run1,run2,run3,lines}/
  (16 .sample + 14 .log + loadavg.txt x4 + variance.tsv), T1-REPROFILE-P8.md,
  HUFFMAN-SURVEY.md. binaries (*.o, *.a, prof_harness*, dbg/, *.s) NOT committed.
- loadavg.txt rewrite wart (sec1): split invocations overwrite; values quoted in
  sec2 bracketed from surviving files + run transcripts.

## 8. provenance

- date: 2026-09-28 (3 twin passes + 1 lines pass, back-to-back, 4 dec configs).
- host: Apple M1 Max, 10 cores; macOS 27.0. loadavg(1m) 100-965 all runs.
- toolchain: Apple clang 21.0.0; CFLAGS `-O2 -std=c11 -Wall -Wextra -Iinclude`.
- lane: lanes/p8-memo @ 26339400; `git diff HEAD -- port/` clean (0 port edits).
- corpus sha256: P1 sec2 pins (regen --check 7/7 at this base).

## 9. APPLIED-HINTS

- none (black-box profile + own-source asm audit; no memo/hint consumed).
- survey (HUFFMAN-SURVEY.md) consumes only public open-source third-party
  decoders (zlib-ng, zstd) + our source. no Apple/wall artifacts touched.
