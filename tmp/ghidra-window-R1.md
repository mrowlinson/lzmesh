# ghidra-window-R1 — window / match-length caps per level (27.0 addrs)

- status: PARTIAL-FLUSH (budget-forced). no fresh Ghidra runs: LZMESH-ghidra/ project does
  not exist, tmp/ghidra-lazy-R1.md does not exist (searched cleanroom tmp/), no dylib on
  hand, ~8 min budget. all claims below re-derived READ-ONLY from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (decomp line nos = D:nnn) and
  13-enclist-270.txt. no evidence dirs touched, no .c port sources read, no main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc; entries L0=25d2a15f4 L1=25d2a1210 L5=25d2a1608
  L9=25d2a2394 (prior E3, trusted, not re-verified this run).
- maxDistance table `_ZL14MshFilterMatchjj_maxDistance` @0x25d3003a4 =
  u32 {0,0,0,0x1000,0x10000,0x100000,0x80000000,0} (prior E7, trusted).

## 1. Chooser caps table (per level)

| level | finder | min len | max len | window / dist cap | chain depth |
|---|---|---|---|---|---|
| L0 | none (literals-only) | — | — | — | — |
| L1 | rep0 2B-head + single M1-variant probe, 6B head | 2 (rep0) / 6 (hash) | unbounded (input-bounded, ff+u32 escape) | UNBOUNDED, no maxDistance use, no dist compare | 1 (single table read D:1570) |
| L5 | 3 rep probes + 3-hash probe (7B/5B/3B heads), lazy | 3 (filter kills <3) | unbounded (input-bounded, ff+u32 escape) | graduated: len3<4KB, len4<64KB, len5<1MB, len≥6 unbounded (<2GB) | 1 per hash (3 single reads D:542-544; lazy 1 read D:649-651) |
| L9 | same shape as L5 + lazy does full 3-hash probe w/ backfill | 3 | unbounded (same escape) | same graduated table as L5 | 1 per hash (3 single reads D:1104-1106 lazy; main mirrors L5) |

## 2. Evidence (all 27.0, imagebase 25d29f000)

- W1 len-filter shape (L5 5B-path): D:862-870 extend → D:864-866 `if (5 < len) len = 6`
  → D:867 `table[len]` → D:870 accept iff `dist < table[len]`. 3B-path mirrors D:893-900.
  use sites = adrp 0x25d300000 @18b0/1b50 (L5) + @2630/28d0/2af4/2bd8 (L9); decomp refs
  D:867,898 (L5) D:1199,1231 (L9-lazy) D:1427,1458 (L9-main). ZERO sites in L1 span
  (@1210–@15f4): L1 unfiltered.
- W2 7B-path unfiltered (L5 main D:572-594; L5-lazy D:652-686; L9-lazy D:1136-1168):
  head-match → extend → take, no table lookup. so any len≥7 match unbounded at L5/L9;
  5B/3B paths with len≥6 hit table[6]=0x80000000 = unbounded in practice (u32 pos).
- W3 no other window machinery anywhere in encoder span: enclist grep for
  #0xfffff/#0x1fffff/#0x100000/#0x200000/#0x400000/#0x800000 = only F1 scratch-size
  orr-materializations (@0ebc/#0x100000, @0ec0/#0x800000); no dist mask, no age-out,
  no per-block hashtable clear (bzero only at init D:251/254). tables store absolute
  u32 positions → effective window = whole input, gated ONLY by W1/W2.
- W4 max match len = remaining input: all extend loops bound by uVar11−pos (srclen);
  no len clamp insn in any finder. format: matchlen−2 stored u8, 0xfe→0xff+u32 escape
  (L5 D:804-822; L1 D:1723-1741 identical). litlen−3 same escape (L5 D:786-802).
- W5 dist format unbounded: sym byte = low3 | suffixbits<<3, suffixbits = 0x1c−clz(d+7)
  (L5 D:775-777; L1 D:1694-1696) → d up to 2^32 encodable. no format cap.
- W6 chain depth 1, all levels: every probe = single indexed u32 load, values never
  followed as chain links. L1: 1 read D:1570. L5-main: 3 reads D:542-544. L5-lazy:
  1 read D:649-651. L9-lazy: 3 reads D:1104-1106. only loops = backfill (write-only,
  L5 D:551-564, L9 D:1113-1128, L1 D:1577-1584) + 8B-compare extend loops.
- W7 L1 specifics: rep0 2B-head probe @1210 D:454-480 (extend from 2, backward-extend
  D:1632-1640); hash probe M1-variant 0x5d97cb4c1db10000 D:1569, 6B-head mask
  0xffffffffffff D:1588, extend from 6 D:1591. min hash match 6, min rep match 2.
- W8 L5/L9 rep probes need 2B/4B/4B heads (D:284/308/335 L5; D:371+ L9) but final
  accept still passes len≥3 via filter only on hash paths — rep-path len<3: rep0-2B
  with len 2 → uVar12=2 → goto 172c → `if (uVar12 != 0) goto 1738` take (D:535-536):
  len-2 rep matches TAKEN at L5/L9 (no filter on rep path). min rep len 2 all levels.

## 3. Gaps / not done

- G1 no fresh headless runs (no project, no binary, no lazy-R1 — see status). W1–W8 rest
  on prior-pass transcripts, not independent re-decompilation.
- G2 26.5 mirrors not re-grepped (prior E-report claims identical table + sites; trusted).
- G3 L9-main 7B/5B/3B paths (D:~1380-1470) spot-checked via D:1427/1458 only, not full-read.
- G4 block-budget interaction: budget ≤ 0xf3f0 (≈62K) bounds block span (prior E20), so
  in-block dists < 62K; cross-block reach via persistent hashtable assumed, not traced.
- G5 lazy-R1 claims (chooser addrs, L0/L1/L5 rules) NOT verified — report absent.
