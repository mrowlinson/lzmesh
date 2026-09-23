# LANEPAD — AM3C U6 gap-close: lane-pad bit1=1, stale vs writer-quirk

Style: terse fragments. Wall: clean-room. Black-box Apple codec only.
Harness: tmp/lanepad/harness.c (dlopen TARGET_DYLIB, CLI enc/dec/encfill/info).
TARGET_DYLIB: /usr/lib/libcompression.dylib (dyld cache). Host macOS 27.0 26A428 arm64.
Scratch sizes: E00 323468, E01 1372044, E05 1388428, E09 8728460; dec 65536 x4 (info.log).
LZMESH docs read: KICKOFF full; 03 L1-1200; 02 L1-1001; 10 L133-298 (all via read_file offset+limit).
Sibling: CONSISTENCY*.md heads only (A, B L1-160, B1a, B1b, B2a, B2b, B2c, B2d L1-80). No other sibling reads. No LZMESH-doc search.

## Method
- Parse: block walk + lane index per 02 S2/S3.3 (lib.py). Pad extent k per lane via flip-test (flip.py):
  flip final-byte bits 0..7 one at a time, decode at exact dstcap, k = low contig read-bits.
- Classify at exact cap: ret==0 REJECT; ret==true+bytes-ident ACCEPT-SAME (pad ignored);
  ret==true+bytes-differ ACCEPT-DIFFER (pad read); else ACCEPT-OTHER.
- 125 lanes flip-tested in survey (20 inputs E05) + 48 E00 dc0 + repro/patch extras. contig 100% (LSB data, MSB pad).

## (c) Survey: 20 diverse encodes E05 (survey.log, survey_stats.txt)
- lanes_total=125, with_pad(k<8)=103, FULL=22, empty skipped.
- abs bit1=1 (any k)=53. pad-position bit1 (k<=1 and bit1=1)=15. pad_nonzero=88.
- Per lane idx (pads/bit1pad/nonzero): L0 18/5/17, L1 14/3/14, L2 11/0/10, L3 11/1/8,
  L4 13/2/11, L5 12/0/9, L6 13/1/10, L7 11/3/9.
- ALL 15 pad-bit1 cases: k=1, fb=02/03, pad=0x1 (single-1), disc>0 blocks. Zero symbol-zero violations.
- ALL 88 nonzero pads: value exactly 0x1 (first pad bit 1, rest 0). Zero multi-bit garbage in 103 pads.
- ALL 15 zero pads (pad=0x0): symbol-only lanes (non-suffix lanes of disc=2 blocks; dc0 block).
- Pattern: last-writer-per-lane wins. Suffix-touched -> single-1. Symbol-only -> zero. FULL -> no pad.
- L0 bias (5/15): L0 takes first suffix + header spill, hits k=1 most. L2/L5 zero bit1pad here = k!=1 draws, not exclusion (both show single-1 at other k).

## (a) Reproduce near 2 known shapes (repro.log)
- Shape A tiny-suffix (period P, disc1, ib1, lane0 len1):
  P=8 -> empty bs (sb0, no lane). P=9/15/16 fb=02 k1 bit1=1; P=17 fb=03 k1 bit1=1;
  P=25/32 fb=04 k2; P=64 fb=08 k3; P=100 fb=0d k3; P=256 fb=20 k5. N=1024/4096 identical.
  Trigger bit1=1: sb=1 single suffix (P 9..17). 8/8 bit1 reproduce at P=9,15,16,17 x2 sizes.
- Shape B HUFFMAN+suffix lane0 (phrase text, tok2/dis2, ib4/5):
  N=2k/4k/8k/12k/20k ALL fb=02 k1 bit1=1, enclen=81 identical. 5/5 reproduce.
- Shape B2 +1B mutants @0/100/1000 -> fb=04 k2 bit1=0; @4000/7999 -> fb=02 k1 bit1=1.
  Bit1 tracks content deterministically (early muts change suffix width 1b->2b).
- Determinism (determinism.log): 5 inputs x5 separate-process encodes, distinct_sha=1 each. DET 5/5.
- Scratch-fill (scratchfill.log): NULL/zero/ff/a5/rand identical bytes 3/3 inputs. FILL-INVARIANT.
  Per16/text8k shas match survey (7c271e74..., 6bb83e44...) across sessions.

## (b) Hand-patch bit1 0<->1, 6 streams (patch.log). Decode at exact cap.
| cell | bytes | patch | verdict | ctl bit0 |
|---|---|---|---|---|
| B1 per16 E05 blk0 lane0 | fb 02->00 (k1 suffix) | 1->0 ACCEPT-SAME ret=4096 | REJECT |
| B2 text8k E05 blk0 lane0 | fb 02->00 (k1 suffix) | 1->0 ACCEPT-SAME ret=8000 | REJECT |
| B3 randA2 E05 blk0 lane3 | fb 03->01 (k1 suffix) | 1->0 ACCEPT-SAME ret=4096 | ACCEPT-DIFFER fd=4086 |
| B4 text8k E05 blk0 lane4 | fb 00->02 (k1 symbol) | 0->1 ACCEPT-SAME ret=8000 | ACCEPT-DIFFER fd=40 |
| B5 e00randA64 blk1 lane0 | fb 01->03 (k1 symbol dc0) | 0->1 ACCEPT-SAME ret=20000 | ACCEPT-DIFFER fd=19993 |
| B6 e00alpha4 blk0 lane2 | fb 00->02 (k1 symbol dc0) | 0->1 ACCEPT-SAME ret=50000 | ACCEPT-DIFFER fd=16378 |
- 6/6 bit1 flips: ACCEPT, bytes SAME (pad ignored). 6/6 bit0 controls: output affected (2 REJECT, 4 DIFFER).
- Proves k split exact: bit1=pad, bit0=data. Pad contents never affect decode.

## dc0 hunt (dc0hunt.log): symbol-zero holds, no anomaly reproduced
- E00 (dist0 always): 48 pads across text20k/randA64/alpha4k-50k, ALL pad=0x0. 14x k1 pads all fb00/01 bit1=0.
- E05 dc0 (randA64 blk0): 1 pad k7 fb3f pad0. Total symbol-only pads 60/60 zero (survey 12 + E00 48).
- PADDING 13 NZ dc0 (C0/C1 pad96, k2 varied, k7 single1) NOT reproduced. See unresolved U1.

## (d) Verdict: WRITER-QUIRK (systematic), stale-data FALSIFIED
- Writer-quirk evidence:
  W1 determinism 5/5 byte-ident incl pads across processes (malloc garbage would vary).
  W2 fill-invariant 3x4 (user-scratch stale falsified directly).
  W3 values exact: 88/88 suffix pads =0x1, 60/60 symbol pads =0x0, 0 garbage in 163+ pads.
  W4 k1 alphabet only {00,01} symbol / {02,03} suffix; never 04..FF.
  W5 content-tracking: P-sweep + mutants flip k1<->k2 deterministically, pad stays single-1.
  W6 decoder ignores pads 6/6 both directions; data-bit controls 6/6 affect output.
  W7 position rule: suffix-touched lanes single-1 (all idx, all k 1..7); symbol-only zero.
- Stale-data evidence: NONE. Nondet-stale falsified (W1). Scratch-stale falsified (W2).
  Garbage-values predicted, observed exact 0x0/0x1 (W3/W4).
- Surviving stale variant: deterministic intra-encode leftover (rollback S5.5.b). Disfavored:
  speculative bytes would look random, not exact single-1/zero; symbol 60/60 exact-zero rules out leftover.
  Even if rollback-shaped, deterministic encoder-side leftover = writer-quirk per task definition, not uninitialized memory.
- Mechanism (INFERRED, needs static lane): two flush fills. Symbol writer zero-fills (S5.6.b HOLDS for symbols).
  Suffix writer ORs terminator-1 at bitcount then zeros (S5.6.b REFUTED for suffix, matches PADDING B3).
  Last-writer-per-lane wins. Bit1=1 = k=1 suffix terminator at absolute bit1. Suffix sb=1 inputs trigger it.

## Verdict matrix (every cell: bytes + verdict)
- S-survey 103 pads: fbytes in survey.log; 88x pad0x1 SUFFIX-EXPECTED, 15x pad0x0 SYMBOL-EXPECTED, 0 ANOMALY.
- R-shapeA 18 runs: 8x fb02/03 k1 bit1=1 REPRODUCED (P9/15/16/17); 8x k>=2 single-1 EXPECTED; 2x P8 empty EXPECTED (sb0).
- R-shapeB 5 runs: 5x fb02 k1 bit1=1 REPRODUCED. R-B2 5 muts: 2x REPRODUCED, 3x k2-shift EXPECTED (suffix-width change).
- D-determinism 5: DET 5/5. F-fill 12: INVARIANT 12/12 (3 inputs x4 fills + NULL baseline).
- B-patches 6: B1..B6 ACCEPT-SAME 6/6, controls affected 6/6. PAD-IGNORED.
- Z-dc0 49: 49/49 zero EXPECTED (48 E00 + 1 E05). 0 ANOMALY.
- Totals: 0 unexplained bit1=1. All 15+13 survey+repro bit1=1 = suffix terminator, systematic.

## Unresolved
- U1 PADDING 13 NZ dc0 not reproduced (60/60 zero here). Need trigger inputs from owner lane; cannot read PADDING.md (wall).
- U2 AM3C U6 exact 2 cells not read (adjudicate/ out of scope). Shapes here cover phenomenon; re-brief with triggers if different cells meant.
- U3 Static routine for suffix terminator-1 (writer identity). Needs disassembly lane.
- U4 Second Apple build (R3.41). Single-build only: host 27.0 26A428.
- U5 ib 2/3/14-23, maxlen-10, batch 40/16: untouched, not this lane.

## Files
- harness.c, harness (build: xcrun clang -g -O0 -o harness harness.c), info.log
- lib.py, flip.py, survey.py, repro.py, patch.py
- survey.log, survey_stats.txt, survey_run.log, determinism.log, scratchfill.log, dc0hunt.log
- repro.log, repro_run.log, patch.log, patch_run.log, b56probe.log, smoke.log, smoke2/3/4.log
