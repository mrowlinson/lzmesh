# GAP-09 VERDICTS — ib23/24 + encoder horizon + MAX mechanics

Style: terse fragments. Deck: PREDICTIONS.md (committed pre-probe, kept).
Decode: Apple via dlopen. lldb: Apple TEXT only. No commits.
Prior run did V1 + V2-main + V2follow + V3small + V308. This run: V2-11/12/20, V3-huge, V3-19/19B.

## Verdicts

- V1 ib23/24 isolation: 24/24 PASS. V1-05 ACCEPT/100 + V1-06 REJECT/0 on identical
  zeros except ib → behavioral boundary 23/24 CONFIRMED → S3.3.a behavioral clause.
  S3.3.b isolated by V1-11 (ib-legal + region>index → REJECT).
- V2 L9 horizon: deck horizon 42-44M REFUTED. Measured: full-HIT plateau to 48M
  (all seeds), decay band 52-64M (MID gains, seed-sensitive), flat MISS 96M+.
  Not lottery (seeds agree except 64M edge). E01 window > E05 window (inverted
  vs deck): E01 HIT at 24M, E05 MISS from 16M.
- V3 MAX: per-block C3 CONFIRMED at MAX/MAX+1 (V3-02 ACCEPT + V3-03 REJECT).
  No total cap (V3-09/10/11: totals MAX+1, 3G all ACCEPT-PARTIAL exact).
  MAX-full 1×2G ACCEPT (V3-12). Raw-huge to 1G ACCEPT (V3-13/14/15).
  V3-19 mechanism: SIGNED fused lower-bound, NOT explicit-unsigned:
  `ldur w11,[x26,#1]; cmp w11,#1; b.lt REJECT` (C2+C3 one compare, no 0x7fffffff
  const). Prologue-≤200 HOLDS (guard = 56th insn). Entry gate: bit31 of
  src_len|dst_cap → REJECT (V3-19B behavioral confirm).
- V3-08 true+1: FAIL as predicted-alternative. No config returned true+1 as
  over-read; comp returns ⊆ {0, min(cap,true)}. G1.FORGED-SIZE not reproduced
  on forged blocks; raw-cap-exact edge open (U3).

## V1 per-cell (transcript: v1.log)

- V1-01 ib0 pred REJECT/0 meas REJECT/0 srclen46 PASS
- V1-02 ib1 pred ACCEPT/100 meas ACCEPT/100 allA PASS
- V1-03 ib2 pred ACCEPT/100 meas ACCEPT/100 PASS
- V1-04 ib22 pred ACCEPT/100 meas ACCEPT/100 PASS
- V1-05 ib23 pred ACCEPT/100 meas ACCEPT/100 PASS ← boundary incl
- V1-06 ib24 pred REJECT/0 meas REJECT/0 PASS ← boundary excl, behavioral
- V1-07 ib25 REJECT/0=REJECT/0 PASS; V1-08 ib31 REJECT/0=REJECT/0 PASS
- V1-09 r5ib1 ACCEPT/100=ACCEPT/100 srclen28 PASS
- V1-10 r5ib0 REJECT/0 PASS; V1-11 r5ib4 REJECT/0 PASS (S3.3.b-only);
  V1-12 r5ib24 REJECT/0 PASS
- V1-13 Apple4K orig pred ACCEPT/4096 meas ACCEPT/4096 match PASS (carrier ib1)
- V1-14 ib22 REJECT/0 PASS; V1-15 ib23 REJECT/0 PASS; V1-16 ib24 REJECT/0 PASS
  (confound: legal ib + index shift → lane-mismatch REJECT)
- V1-17 0xFF ib23 REJECT/0 PASS; V1-18 0xFF ib24 REJECT/0 PASS
- V1-19 empty-RAW pred ACCEPT/100 meas ACCEPT/100 srclen23 PASS
- V1-20 empty-litHUFF pred REJECT/0 meas REJECT/0 PASS (S3.2.c)
- V1-21 tc0 REJECT/0 PASS (C8); V1-22 foff200 REJECT/0 PASS (C6)
- V1-24a cap50 pred ACCEPT/50 meas ACCEPT/50 allA PASS
- V1-24b cap50 ib24 pred REJECT/0 meas REJECT/0 PASS
- V1-23 census: 16 reject cells, 0 nonzero → 0-only PASS
- SUMMARY pass24 fail0 (v1_results.txt)

## V2 per-cell (transcript: v2.log; HIT>4000 MISS<500 else MID)

- V2-01 32M L9 s1 pred HIT meas HIT gain4930 eH33557700 eM33562630 PASS
- V2-02 40M L9 s1 pred HIT meas HIT gain4612 PASS
- V2-03 42M L9 s1 pred HIT meas HIT gain4552 PASS
- V2-04 44M L9 s1 pred MISS meas HIT gain4459 FAIL (deck)
- V2-05 48M L9 s1 pred MISS meas HIT gain4119 FAIL (deck)
- V2-06 64M L9 s1 pred MISS meas MISS gain0 PASS
- V2-07 96M MISS/68 PASS; V2-08 128M MISS/0 PASS; V2-09 192M MISS/0 PASS;
  V2-10 256M MISS/0 PASS (eH==eM exact, far match fully ignored)
- V2-11 512M L9 s1 pred MISS meas MISS gain0 eH536879110 eM536879110 PASS (resume)
- V2-12 1G L9 s1 pred MISS meas MISS gain0 eH1073750022 eM1073750022 PASS (resume)
- V2-13 42M s2 HIT/4602 PASS; V2-14 42M s3 HIT/4547 PASS
- V2-15 44M s2 pred MISS meas HIT/4458 FAIL (deck)
- V2-16 44M s3 pred MISS meas HIT/4453 FAIL (deck)
- V2-17 32M E01 s1 pred HIT meas MISS/0 FAIL (deck)
- V2-18 40M E01 s1 pred MISS meas MISS/0 PASS
- V2-19 32M E05 s1 pred HIT meas MISS/0 FAIL (deck)
- V2-20 1.5G zeros L9 pred ACCEPT/enc<1M+decode meas enclen27 dret1610612736
  allzero tE0.6 tD0.4 PASS (resume; 27B run shape)
- Follow (post-deck preds, shape-mapping): B52 52M MID/3782; B56 56M MID/2861;
  B60 60M MID/2689; B62 62M MID/2943; 48M s2 HIT/4122, s3 HIT/4113;
  64M s2 MID/2354, s3 MID/1972 (vs s1 gain0 — seed variance);
  E05 8M HIT/7416, 16M MISS/0, 24M MISS, 28M MISS;
  E01 8M HIT/7392, 16M HIT/6532, 24M HIT/6020; L9 8M HIT/7416, 16M HIT/6736
- Shape: plateau HIT ≤48M all-seeds; decay band 52-64M (3782→~2000, non-monotonic,
  seed-sensitive at 64M); floor MISS ≥96M (gain ≤68). Cliff between 48-52M (U6).

## V3 per-cell (transcripts: v3small.log, v308.log, v3huge.log, v319b_*)

- SAN-1x100 ACCEPT/100 PASS; SAN-2x100 ACCEPT/200 PASS; SAN-1G-cap1M PARTIAL/1M PASS
- V3-01 MAX-1 cap1M pred PARTIAL/1048576 meas 1048576 allA srclen27 PASS
- V3-02 MAX cap1M pred PARTIAL/1048576 meas 1048576 PASS
- V3-03 MAX+1 REJECT/0 PASS (C3); V3-04 0x80000001 REJECT/0 PASS;
  V3-05 0xFFFFFFFF REJECT/0 PASS
- V3-06 ds0 REJECT/0 PASS (C2)
- V3-07 raw ds1 ACCEPT/1 PASS
- V3-08 ds100→101 cap128 pred PLUS1/101 meas REJECT/0 FAIL (phenomenon absent)
- V3-09 2×1G cap2M PARTIAL/2097152 srclen53 PASS (total MAX+1, no total cap)
- V3-10 2×1G cap10M PARTIAL/10485760 PASS
- V3-11 3×1G cap2M PARTIAL/2097152 srclen79 PASS (total 3G)
- V3-12 1×MAX full pred 2147483647 meas ACCEPT/2147483647 endsA tD1.3s PASS (resume)
- V3-13 raw64M ACCEPT/67108864 3spot PASS (resume)
- V3-14 raw256M ACCEPT/268435456 PASS (resume)
- V3-15 raw1G ACCEPT/1073741824 tD0.3s PASS (resume)
- V3-16 enc256M-zeros L9: enclen27, decode 268435456 ends PASS (resume)
- V3-17 census: 4 reject cells 0-only PASS
- V3-18 2×raw64M ACCEPT/134217728 seam(Z/Q) PASS (resume)
- V3-19 lldb: impl=compression_decode_buffer+0x463C=0x19630dbe0 (x5=5 in).
  Guard: `ldur w11,[x26,#1] / cmp w11,#1 / b.lt 0x19630e978(=ret0)`.
  Kind=signed-fused (C2+C3 one compare); NO 0x7fffffff materialization in 900
  insns; tbnz-bit31 sites present test substream returns, not ds.
  Pred explicit-unsigned: FAIL on kind. Prologue-≤200: HOLDS (56th insn).
  Entry gate: `orr x8,x3(src_len),x1(cap); lsr x8,#31; cbnz ret0` (insns 14-16).
  Reject epilogues: 0xe978 w7=0, 0xe9c0 w8=0→x7; success 0xe980 x7=x25.
  Dispatcher E-path: (1<<(alg-0xe00))&0x223 bitmask → E00/E01/E05/E09 (dump
  v319_dis.txt lines 66-76). Transcript: v319b_trace.txt + v319b_dis.txt.
- V3-19B (post-lldb bonus): raw1 cap0x80000000 pred REJECT/0 meas 0 PASS;
  raw1 capMAX pred ACCEPT/1 meas 1 content41 PASS → entry gate behavioral.
- V3-20 census: huge-wave rejects none; small-wave 0-only; partials exact (cap).
  PASS. No errno/crash observed anywhere.
- V308 scope (true+1): A-comp fds99/100→min(cap,99/100); fds101/102 cap100→100,
  cap≥101→0. B-empty f101 same shape. C-raw fds17 cap17→17 (cap-exact edge),
  else clamp-or-0. D-Apple d+1 cap1024→1024 (clamp), cap≥1025→0; d-1→1023 always.
  Rule: comp returns ⊆ {0, min(cap,true)}; no true+1 over-read anywhere (U3).

## Unresolved

- U1 L9 decay-band mechanism (52-64M MIDs, 64M seed1=0 vs s2/s3~2K). Mapped, unexplained.
- U2 E01 window (≥24M) > E05 window (<16M). Measured, unexplained. Deck gap inverted.
- U3 raw-cap-exact edge (C-raw fds17 cap17→17): clamp semantics or phenomenon residue.
- U4 entry-gate srclen half (src>MAX with small blocks): unprobed, needs >2G input.
- U5 64M-seed1 gain-0 outlier inside MID band: single sample, needs rerun.
- U6 exact cliff 48-52M: not bisected (49/50/51M).

## Counts

V1 24/24. V2 deck 14/20 (6 deck-FAILs = horizon/gap refutations, all seeds
consistent); follow 17 shape cells. V3 deck 18/19 + census + V3-19 mechanism
(kind FAIL, locality HOLD) + 2 bonus PASS. Zero OOMs (32G host). Zero crashes.
