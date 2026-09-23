# POISON2 — second-poison scratch disambiguation (U2 settle)

Role: cleanroom-re, own probe + lldb, 3 poisons. Tags per finding.
Wall: reads per brief only. Part A = UNPROVEN hypotheses, not used as ground truth.
Method re-derived per VERDICT3 + 03 §7.6 (pre at decode entry, post after first output).

## 0. Baseline [MEASURED own probe]
- 65536 dec_scratch, 1388428 enc_scratch. Match 1 all.
- A64k enc 27. rand64k enc 65542. pat4k(ABCDx4K) enc 32. alpha4-like(64K, 4-sym xorshift seed 9E3779B9) enc 19879.
- VERDICT3 ref: 27, 65542, 36, 19909. Ours: pat4k -4, alpha4 -30 (0.15%). Same class.
- Poison runs native: A5/5A/00 all enc 19879 dec 65536 match 1. Poison inert.

## 1. Capture [MEASURED + SYMBOL]
- Own harness: poison2_probe.c. Explicit 64K scratch memset poison, passed as x4.
- lldb: br compression_decode_buffer, dump pre 64K @entry($scratch), watch dst[0] 8B, continue, dump post 64K @$scratch after hit.
- Slide 0x4BBC000. File compression_decode_buffer 0x19174D5A4, runtime 0x1963095A4. Same boot as sibling.
- Entry: x0=g_dec x1=0x10000 x2=g_enc x3=0x4DA7=19879 x4=g_scratch x5=0xE05. All 3 runs identical.
- Stop: msh_decode_buffer+2448, frame1 compression_decode_buffer+524, watch new 0x42. All 3 identical. [SYMBOL names from Apple binary]
- Determinism: A5 re-run post md5 identical, cmp identical.

## 2. Bins [MEASURED]
- pre_A5 ee85d8ca0adf99e8be5ce2ce681908de bad 0 (64KxA5). VERDICT3 ee85.. match prefix.
- pre_5A f2a06f458682911ec85f54e9dcad6b72 bad 0. pre_00 fcd6bcb56c1689fcef28b57c22475bad bad 0.
- post_A5 7d06763d1968521e1e120303d994528b. post_5A c28b9bbc4ef49c1eaa14d8a72196d14d. post_00 ce268c95b648127c91d678027fc247c2.
- Own post differs from VERDICT3 3cfad19c (corpus -30B, layout shift +20, head differs). Expected alpha4-like, not identical.

## 3. Per-poison extents [MEASURED]
- A5: nchanged 17919 extent [0..19023] span 19024 nruns 15 ngaps 14.
  W-runs: [0..1243]1244 [1245..1259]15 [1261..5299]4039 [5301..7007]1707 [7009..7091]83 [7093..9387]2295 [9389..9951]563 [9953..10615]663 [10624..13277]2654 [13280..13282]3 [13312..13712]401 [13728..16444]2717 [16448..17471]1024 [18512..18932]421 [18934..19023]90.
  Gaps: [1244]1 [1260]1 [5300]1 [7008]1 [7092]1 [9388]1 [9952]1 [10616..10623]8 [13278..13279]2 [13283..13311]29 [13713..13727]15 [16445..16447]3 [17472..18511]1040 [18933]1.
- 5A: nchanged 17913 extent [0..19023] nruns 21 ngaps 20.
  W-runs: [0..503]504 [505..887]383 [889..2379]1491 [2381..3567]1187 [3569..4535]967 [4537..4591]55 [4593..5279]687 [5281..5959]679 [5961..5987]27 [5989..8043]2055 [8045..8371]327 [8373..8495]123 [8497..9147]651 [9149..10615]1467 [10624..13277]2654 [13280..13282]3 [13312..13712]401 [13728..16444]2717 [16448..17471]1024 [18512..18857]346 [18859..19023]165.
  Gaps: [504]1 [888]1 [2380]1 [3568]1 [4536]1 [4592]1 [5280]1 [5960]1 [5988]1 [8044]1 [8372]1 [8496]1 [9148]1 [10616..10623]8 [13278..13279]2 [13283..13311]29 [13713..13727]15 [16445..16447]3 [17472..18511]1040 [18858]1.
- 00: nchanged 11850 extent [0..19023] nruns 2663. Fragmented (0x00 collides with common written zeros). Full list in pdiff.log, omitted here. Extent endpoints match A5/5A exactly.

## 4. True layout (cross-poison) [MEASURED + INFERRED]
- Rule: vary-with-poison (A5/5A/00) = untouched U; const-across-poisons = written W. [INFERRED chain: poison-only difference across runs; vary implies never stored; const implies stored value independent of initial fill]
- FULL-64K: U 47609 W 17927 M 0. Zero mixed. Clean split, deterministic.
- True-W 7 runs extent [0..19023]: [0..10615]10616 [10624..13277]2654 [13280..13282]3 [13312..13712]401 [13728..16444]2717 [16448..17471]1024 [18512..19023]512.
- True-U gaps inside extent 6: [10616..10623]8 [13278..13279]2 [13283..13311]29 [13713..13727]15 [16445..16447]3 [17472..18511]1040.
- Single-poison run counts (15/21/2663) inflated by written-poison coincidences. True runs 7.

## 5. U2 verdict: gap bytes [MEASURED + INFERRED]
- OWN-GAP [17472..18511] 1040B: U 1040 W 0 M 0. All vary. [MEASURED]
  17472: A5 17473: A5 17500: A5 18000: A5 18400: A5 18510: A5 18511: A5; 5A-run same offsets 0x5A; 00-run 0x00. Samples verified.
  Edges: 17471 W const 0x0B (block end), 17472 U, 18511 U, 18512 W const 0x00 (tail start). Sharp W-U-W transitions.
  Verdict: truly untouched, never written. [INFERRED strong: 1040/1040 vary, 0 const, 0 mixed]
- V-GAP [17452..18491] 1040B (VERDICT3 coords on our bins): U 1020 W 20 M 0. [MEASURED]
  W-20 = [17452..17471] (our block tail, written const e.g. 17452 0x06, 17471 0x0B). U-1020 = [17472..18491] (overlap with own gap).
  Shift +20 vs VERDICT3 (our block ends 17471 vs 17451, gap/tail +20, extent ends 19023 vs 19003). Length 1040 identical. Mechanism holds; coords shifted by corpus diff.
- Small gaps all untouched: [10616..10623]8 U8, [13278..13279]2 U2, [13283..13311]29 U29, [13713..13727]15 U15, [16445..16447]3 U3. [MEASURED] Verdict untouched. [INFERRED]
- Single-byte false gaps all written-poison: [MEASURED]
  A5 8x: 1244,1260,5300,7008,7092,9388,9952,18933 all A5=5A=00=0xA5 W. Written-A5 proof.
  5A 14x: 504,888,2380,3568,4536,4592,5280,5960,5988,8044,8372,8496,9148,18858 all 0x5A W. Written-5A proof.
  Verdict: these are written, not untouched. Single-poison diff alone cannot separate; second poison required. U2 mechanism demonstrated both directions. [INFERRED]

## 6. Edges [MEASURED]
- HEAD [0..11]: U 0 W 12. u32 head 15,13,25,19,7,14,6,39 (offs 0,4,8,12,16,20,24,28). VERDICT3 reports [0..11] untouched + head 6,7,23,28,15,18,31,11. Discrepancy, see unresolved.
- OWN-TAIL [18512..19023] 512B: U 0 W 512. All written. Head 32 hex 0000090909090908080808090808080807080708070808070807080707070707 (length-like 0..9).
- V-TAIL [18492..19003] on ours: U 20 W 492 (U-20 = [18492..18511] our gap overhang).
- MID [19024..20479] 1456B: U 1456. HIGH [20480..65535] 45056B: U 45056 (100% poison). Matches VERDICT3 high-poison.

## 7. Unresolved
1. HEAD [0..11] written (ours) vs untouched (VERDICT3/sibling). Values firm (W12). Cause open: corpus-diff layout vs stop-timing (1st vs 2nd +2448 hit). Needs store-trace or sibling-corpus rerun (forbidden to read sibling probe; would need fresh brief).
2. +20 shift (block end/tail/extent) vs VERDICT3. Lengths preserved (gap 1040, tail 512). Attributed to corpus -30B diff, not proven. Same experiment as (1) would settle.
3. Head u32 values differ (15,13,25.. vs 6,7,23..). Firm both sides. Same root as (1)(2).
4. Tail perm @18812 (0..23) not relocated at +20 (@18832 shows 86,7,8.. not 0..23). Perm search not run (outside U2 brief). Open, not blocking U2.
5. 00-poison fragmentation (2663 runs) expected, not a finding. 00 is bad poison (collides with zeros). A5/5A are good poisons.

## Artifacts (this dir only)
poison2_probe.c/.probe/baseline.log, scratch_A5/5A/00.lldb/.log, pre/post_A5/5A/00.bin, post_A5_run1.bin, pdiff.py/.log, pverdict.py/.log, ptrue.py/.log, POISON2.md.
