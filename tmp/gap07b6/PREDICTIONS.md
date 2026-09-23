# GAP07B6 PREDICTIONS deck — committed BEFORE probes
Style: terse fragments. Depth max. All preds falsifiable.
Wall: clean-room, own dlopen harness + own block parser only.
Date: 2026-09-17. Selector hex: E00=0xE00 E01=0xE01 E05=0xE05 E09=0xE09.

## 0. Definitions (measurable, no lldb)
- BASE=16384 (0x4000, S5.4.a first budget). B2=32768. Bcap=62448 (0xF3F0).
- Block parse per S2.8: tag 00→5+u32le; 01→u16le@7+10; FF end. Footer per S2.5.
- O_raw = first_comp_or_raw_decoded - BASE. Only for inputs > BASE. Single-block inputs: N/A (decoded==input).
- O_enc = first_block_enclen - BASE. Enclen: raw=5+ds; comp=fo+10.
- NB = num blocks (excl FF). FB = first block (tag, ds, enclen, fo/bo if comp, flags/counts if comp).
- MOK = Apple decode returns input_len AND memcmp==0. Decode with same selector; fallback E05 logged.
- PRNG: python random.Random(seed).randbytes — deterministic, incompressible-ish.
- TEXT: b"The quick brown fox jumps over the lazy dog. "*rep, truncated.
- ZERO: b"\x00"*n. ONES: b"\x41"*n. PER8: b"ABCDEFGH"*ceil. C0FILL: b"\xC0"*n.
- TAIL3 variants: base content + last 3 bytes overridden.
- 9B variants: insert 9/8/10B repeat at fixed offset to test E00 match-blindness.

## 1. Global preds (all cells)
- G1: Encode deterministic: same input+selector twice → byte-identical. Spot-check 5 cells.
- G2: Sum ds == input_len. FF lands final byte. No trailing. All cells.
- G3: Decode+MOK pass all cells. No 0 returns on Apple output with adequate dst.
- G4: E00 never emits match-dependent split: same len different content → same FB.ds (within ±0). Strong.
- G5: First E00 FB.ds for large incompressible ≈ BASE - overhead (predict 16370..16384, O_raw -14..0).

## 2. E-census: E00-only BASE+2..+59 (58 cells, IDs E02..E59)
- Input: n=BASE+d, d=2..59. Content PRNG seed 1. Selector E00.
- Pred per cell:
  - NB=2. FB tag 01 (comp) — E00 still attempts comp; fallback only if comp>=raw (S5.3). Incompressible PRNG → comp may lose → FB could be 00 raw. Split pred: P2a: FB comp (60% conf). P2b alt: FB raw (40%). Record tag, decide.
  - If FB comp: FB.ds constant C0 across all 58 (prefix-causal S2.9.b). Predict C0=16378±6. O_raw=C0-BASE ≈ -6±6.
  - FB bytes identical across all 58 (prefix-causal). Second block ds = n-C0, varies linearly d. Second block tag 00 (raw, small tail) or 01 if tail compressible — predict 00 for PRNG tails <100B.
  - Enclen FB ≈ ds+overhead if raw; ≈ ds*~1.0+footer if comp with HUFFMAN-ineffective → RAW modes. Predict flags modes all RAW (0) for PRNG (HUFFMAN test4 fails).
  - MOK pass. Enc deterministic.
- Census table pred: C0 same, SB.ds = BASE+d-C0. O_raw same. O_enc same (FB only).
- Edge: d=2..59 all >0 so NB=2, never 1. If C0>BASE+2 then smallest d could be 1 block — predict NOT (C0<=BASE).
- Transcript per cell: n, enc_len, NB, FB(tag,ds,enclen,flags/counts), SB(tag,ds,enclen), dec_len, MOK, O_raw/O_enc, sha256 enc[:32].

## 3. Origin forensics (20 cells, IDs O01..O20)
Base n=BASE+20=16404 unless noted. Selector E00 unless noted. PRNG seed 1 base.

- O01 src-tail3-00: tail3=00 00 00. Pred: FB identical to E20 (same n, PRNG base tail differs only last3 → FB same, SB differs tail only). O_raw same as census.
- O02 src-tail3-FF: tail3=FF FF FF. Pred: FB identical to E20/O01. No tail influence on FB.
- O03 src-tail3-41: tail3=41 41 41. Pred: FB identical. Same.
- O04 src-tail3-C0: tail3=C0 C0 C0. Pred: FB identical. C0 content irrelevant to split.
- O05 c0-fill-full: full input C0FILL n=BASE+20. Pred: FB.ds == census C0 (content-blind). FB tag may differ (C0 run highly compressible → comp with REPEAT lit) but ds same. Modes: lit REPEAT. Enclen tiny. O_raw same.
- O06 c0-head-1K: first 1K C0, rest PRNG. Pred: FB.ds==C0. FB bytes differ (head content) but ds same.
- O07 n-4-minus: n=BASE+16 (i.e., E20 minus 4). Pred: FB identical to E20 FB (prefix-causal). SB.ds 4 less.
- O08 n-4-plus: n=BASE+24. Pred: FB identical. SB.ds 4 more.
- O09 9B-repeat-at-8K: PRNG base, copy 9B from offset 100 to offset 8192 (9B match, E05 would take, E00 blind). Pred E00: FB identical to E20 (no match finding). O_raw same.
- O10 8B-repeat-at-8K: same with 8B. Pred: FB identical to E20/O09. No diff 8v9 at E00.
- O11 10B-repeat-at-8K: 10B. Pred: FB identical. 8/9/10 indistinguishable at E00.
- O12 9B-repeat-at-tail: 9B copy ending at n-1 (tail match). Pred: FB identical (tail beyond FB). SB may differ but FB same.
- O13 9B-E05-ctrl: same input as O09 but selector E05. Pred: FB.ds differs from E00 C0 (E05 finds match, different parse/budget spend). Direction: E05 FB.ds >= E00 C0? Compressing better covers more raw per budget → larger ds. Predict E05 ds = C0+50..+2000. Proves 9B trigger matters at E05 not E00.
- O14 8B-E05-ctrl: same as O10 but E05. Pred: E05 ds == O13? No: 8B below min-useful 9 (S3.9.c) → E05 ignores 8B → ds == E00? Or E05 still differs due to other matches in PRNG? PRNG random → few matches → E05≈E00. Predict O14 ds within ±20 of C0, O13 ds larger by ≥9. 8v9 split at E05.
- O15 zero-tail3: ZERO base n=BASE+20, tail3=41 42 43. Pred: FB.ds==C0 (content-blind ds) but FB tag/comp bytes differ (ZERO compressible). O_raw same.
- O16 text-tail3: TEXT base n=BASE+20. Pred: FB.ds==C0. Same ds, different bytes.
- O17 per8-tail3: PER8 base. Pred: FB.ds==C0.
- O18 prng-seed2: PRNG seed 2 n=BASE+20. Pred: FB.ds==C0, FB bytes differ from seed1 but ds same.
- O19 prng-seed3: seed3. Pred: same.
- O20 E00-vs-E01-tail: PRNG seed1 n=BASE+20, selector E01. Pred: E01 FB.ds within ±30 of C0 (L1 fast path, single hash, minimal lazy → near-E00). Between E00 and E05.

All O: MOK pass. Sum ds==n. Pred FB.ds==C0 except O13 (larger), O14/O20 (near).

## 4. Content + trigger sweeps (20 cells, IDs C01..C20)
- C01 ZERO E00 n=BASE+20. Pred: ds==C0, tag 01, lit REPEAT, tiny enclen (~30B FB?). MOK.
- C02 ZERO E05 n=BASE+20. Pred: ds>>C0? Zero run compresses huge → one token covers all? Actually n only BASE+20, single block? Budget huge vs raw? Wait n=16404 ≈BASE. E05 zero may fit single block with ds=n (no split) because compressed tiny, budget spend small? S5.4.b spend=lit+len+1... lit huge (16K) spends huge → still splits? Predict NB=1 or 2? Pred NB=1 (single comp block ds=n) 55% / NB=2 45%. Log decides. If NB=1, O_raw N/A.
- C03 ONES E00 n=BASE+20. Pred: same as C01 (run).
- C04 ONES E05 n=BASE+20. Pred: same as C02.
- C05 TEXT E00 n=BASE+20. Pred: ds==C0, NB=2.
- C06 TEXT E05 n=BASE+20. Pred: ds>C0 (text compressible → larger raw per budget). NB=1 or 2? Predict NB=2 but FB.ds=C0+500..+3000.
- C07 PRNG E00 n=BASE+20 (dup E20, reproducibility). Pred: byte-identical to E20.
- C08 PRNG E05 n=BASE+20. Pred: ds≈C0±100 (incompressible → similar to E00).
- C09 PER8 E00 n=BASE+20. Pred: ds==C0.
- C10 PER8 E05 n=BASE+20. Pred: ds>C0 (periodic easily matched, but E05 min9? period 8 <9 → fresh matches ignored? rep? May still ≈C0. Predict ds=C0+0..+500, small gain).
- C11 ZERO E00 n=50000 (multi-block, 3 blocks? budgets 16K,32K,62K...). Pred: NB=3? FB.ds==C0, SB.ds≈32768±100 (B2), TB remainder. O_raw2=SB.ds-B2 ≈ -10..0.
- C12 PRNG E00 n=50000. Pred: same split as C11 (content-blind ds): FB C0, SB ≈B2, TB rest. FB/SB ds identical C11 vs C12.
- C13 TEXT E00 n=50000. Pred: same ds split as C11/C12.
- C14 PRNG E00 n=100000. Pred: FB C0, SB≈B2, rest in 3rd/4th (Bcap). NB=3? 16K+32K=48K, remainder 52K fits Bcap 62K → NB=3. FB/SB constant.
- C15 PRNG E05 n=100000. Pred: NB<=3 (better compression → fewer blocks? Actually raw per budget larger → fewer blocks? Or same? Predict NB=3 but FB.ds larger than C0).
- C16 small-100-PRNG E00 n=100. Pred: NB=1, tag 00 raw? Or 01 comp? Small incompressible → comp loses → raw fallback (S5.3 step3) + step4 whole-input raw if total>input. Predict single raw block ds=100, enclen 105, total 106 (100+6). MOK.
- C17 small-100-ZERO E00 n=100. Pred: NB=1, tag 01 comp (run compresses, comp wins). Ds=100, enclen ~20? Modes REPEAT.
- C18 small-22-ONES E00 n=22 (near stored/comp threshold 21/22 per 03 §7.8 for pure run? That threshold measured at E05? Predict E00 similar). Pred: NB=1 comp? Or raw? Pure run 22B → comp wins (tiny). Predict comp.
- C19 small-21-ONES E00 n=21. Pred: comp (same). Threshold may be E05-specific; E00 may differ. Log.
- C20 trigger-bisection E00 PRNG n=C0 (predicted single vs double boundary). If C0=16378, n=16378 → NB=1 (fits). n=C0+1 → NB=2. Pred: NB=1 at n=C0, NB=2 at n=C0+1. Use measured C0 from E-census to set n (adaptive; pred NB flips at C0+1).

## 5. Predictor fit (10 cells, IDs P01..P10)
Hypothesis H1: E00 FB.ds = BASE - K, K = 1 (first-byte S5.3) + lenbytes_escape (1 or 5) + 1 (token) ≈ 3 or 7. So C0 = 16381 or 16377. Predict C0 in {16377,16381} ±2.
H2: SB.ds (second budget) = B2 - K2, same K. So SB.ds = 32765 or 32761.
H3: Content-blind: ds independent of bytes, only n. Residual 0.
- P01 n=BASE+20 PRNG seed9 E00. Pred ds==C0 (H3). Fit residual 0.
- P02 n=BASE+20 TEXT seed? TEXT deterministic. Pred ds==C0.
- P03 n=B2+BASE+20=49172 PRNG E00 (FB+SB full + tail). Pred FB==C0, SB==B2-K (32761/65). Residual 0.
- P04 n=BASE*2=32768 PRNG E00. Pred FB==C0, SB=32768-C0≈16390 (not full B2, tail). NB=2.
- P05 n=C0+1 (adaptive). Pred NB=2, FB==C0, SB.ds=1. Tests exact boundary.
- P06 n=C0 (adaptive). Pred NB=1, FB.ds=n. Tests fit.
- P07 n=BASE+20 ZERO E00 (compressible). Pred ds==C0 (H3 holds even compressible). Strong.
- P08 n=BASE+20 PRNG E00 seed99. Pred ds==C0.
- P09 n=70000 PRNG E00. Pred FB C0, SB B2-K, TB=70000-C0-(B2-K)≈70000-16378-32765=20857. NB=3.
- P10 n=200000 PRNG E00 (multi-cap). Budgets: 16K,32K,62K,62K... Cumulative: 16K→16K, +32K→48K, +62K→111K, +62K→173K, remainder 27K → NB=5. Pred FB C0, SB B2-K, B3/B4 Bcap-K (62448-K≈62441/45), B5 remainder. Tests cap.

All P: MOK. Pred residuals 0 for ds. Enclen varies by content, ds not.

## 6. Cell count
E 58 + O 20 + C 20 + P 10 = 108 cells. Requirement >=60 satisfied. All Decode+MOK.
Adaptive cells (C20,P05,P06) use measured C0; preds conditional, logged.

## 7. Falsification criteria
- If E00 FB.ds varies >±5 across E02..E59 → G4 dead, H3 dead. Report range + trigger.
- If O09/O10/O11 differ → E00 not match-blind. Report.
- If O13≈E00 → E05 9B trigger absent at this pos/content. Report.
- If C11/C12/C13 ds differ → content affects split. Report.
- If C0 outside 16370..16384 → G5 wrong. Refit K.
- If NB=1 for E-census (no split) → BASE wrong or E00 budget larger. Refit BASE from data (find split point via bisection P05/P06 sweep).

## 8. Logging (per cell)
One line: ID sel n enc_len NB FB(tag ds enclen [fo bo flags counts]) SB... dec_len MOK Y/N O_raw O_enc sha8.
Full bytes: enc hex (first 64B + footer) in per-cell log. Transcript: cmd + stdout.
Fail: any MOK N, sum ds!=n, trailing bytes, tag invalid → STOP cell, log, continue (no wall break).

## 9. Commit
This file written BEFORE any encode/decode probe runs. Harness + parser written next, then run.
No predictions edited after first probe stdout. Amendments go in GAP07B6.md as POST, not here.
