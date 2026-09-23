# XCODEC — cross-codec + forged-size probing (cleanroom, live host codec)

- Host: macOS 27.0 26A428 arm64, Xcode clang 21.0.0. [MEASURED `sw_vers`, `scratch.txt`]
- Harness: own C, this dir only. `xcodec.c` (xmatrix/forge/levels), `xmulti.c` (xmulti/forgemulti),
  `survey.c`, `firstblock.c`, `sweep.c`, `zanalyze.c`, `f1analyze.c`, `extra.c`, `finalx.c`, `zl.c`.
  Build: `xcrun clang -O2 -o <t> <t>.c -lcompression`. No project reads. [MEASURED]
- API semantics: encode 0 = dst-too-small/error; decode returns dst_size on truncation (partial, no error),
  0 on error. [APPLE-DOC `/SDK/usr/include/compression.h:197-265`]
- Walk: tag 00 raw +5+u32le, 01 comp +u16le(+7)+10, FF end. Part A S2.8 (allow-list). Own `bwalk()`.
- Buffers: cross-decode cap 4 MiB (retry 16 MiB if ret==cap; never hit). Forge cap LARGE = min(8 MiB, 2×sn+64 KiB);
  EXACT = sn where noted. Sentinel 0xEE fill. Hash FNV-1a64 first ≤4096 B. [MEASURED]
- LZMESH self-check: 100% round-trip ok every stream (selfok=1, ret==sn, memcmp 0). [MEASURED]

## 0. Scratch sizes [MEASURED `scratch.txt`]

- 0xE05 enc 1388428 dec 65536. Matches kickoff/03 prediction (65536/1388428). Positive control pass.
- 0xE00 enc 323468 dec 65536. 0xE01 enc 1372044 dec 65536. 0xE09 enc 8728460 dec 65536.
- ZLIB 270336/131072. LZFSE 684288/47376. LZ4 32768/0. LZ4_RAW 32768/0. LZMA 0/30080.
  LZBITMAP 545755/8320. LZRAVEN 10907568/35424. BROTLI 0/0.

## 1. Matrix A single-block: LZMESH(0xE05) → ZLIB/LZFSE/LZ4/LZMA [MEASURED `xmatrix.txt`]

- 5 shapes × 2 sizes = 10 streams, all nblocks=1, walk valid=1, sum==sn. 40 decodes.
- LZFSE/LZ4/LZMA: 30/30 return 0 (10 streams ×3). No garbage, no partial. [MEASURED]
- ZLIB: 5/10 false-accept (all sn=4096 comp), 5/10 reject (4× sn=262144 comp + RAND single raw).
  - RUN_A 4096: en=27. ZLIB 22, h=bf752b4adcda6eb6, prefix 0. First32 =
    `10 00 10 00 41 07 ff f6 0f 00 00 09 00 01 00 05 00 01 00 00 00 ff`. LZFSE/LZ4/LZMA 0.
  - RUN_A 262144: en=27. ZLIB/LZFSE/LZ4/LZMA all 0.
  - TEXT 4096: en=116. ZLIB 111, h=9a49bbed892932bb, prefix 0. First32 =
    `21 00 69 00 e1 e1 e1 c0 21 e1 ff 1c 09 01 04 07 01 ff 89 0f 00 00 16 17 14 12 1b 1d 01 48 0d 00`.
    Others 0.
  - TEXT 262144: en=116. All 0.
  - RAND 4096: en=4102 (raw, tag 00). All 0.
  - RAND 262144: en=262150 (raw). All 0.
  - PERIOD16 4096: en=49. ZLIB 44, h=ca6099c086f2cc61, prefix 0. First32 =
    `21 00 26 00 41 42 63 64 31 32 33 34 21 40 23 24 78 59 7a 39 ff 0c ff cf 0f 00 00 0f 02 01 00 00`.
    Others 0.
  - PERIOD16 262144: en=49. All 0.
  - SEQ256 4096: en=289. ZLIB 284, h=d31439924387e87b, prefix 0. First32 =
    `11 01 16 01 00 01 02 03 04 05 06 07 08 09 0a 0b 0c 0d 0e 0f 10 11 12 13 14 15 16 17 18 19 1a 1b`.
    Others 0.
  - SEQ256 262144: en=289. All 0.
- Rule single comp small: ZLIB ret = en−5 exactly (27→22, 116→111, 49→44, 289→284). [MEASURED]
  Output == LZMESH[5..] byte-for-byte, match-run 100% (22/22, 111/111). [MEASURED `zanalyze.txt`]
- Rule single comp large (ds0=262144, low16=0): ZLIB 0. [MEASURED]
- Rule single raw: ZLIB 0. [MEASURED]

## 2. Matrix A multi-block: LZMESH → others [MEASURED `xmulti.txt`, `firstblock.txt`]

- 6 streams, all walk valid, sum==sn, selfok=1. 24 decodes.
- LZFSE/LZ4/LZMA: 18/18 return 0 (6 streams ×3). [MEASURED]
- ZLIB: 6/6 false-accept, prefix 0 except F1 (see below).
  - ALPHA8-256K: sn=262144 en=118937 nb=7 ds0=9536. ZLIB 9536.
    h=0b1a125dfa1aeed4. First32 `09 00 b3 11 01 02 00 00 02 00 00 00 d6 0f e7 19 …`.
  - ALPHA16-256K: en=154709 nb=9 ds0=9916. ZLIB 9916, h=a8949b9b65330658. First32
    `09 00 6e 16 01 10 00 00 06 00 00 00 d6 76 41 eb …`.
  - ALPHA32-256K: en=170593 nb=7 ds0=13379. ZLIB 13379, h=dbd8f5df80ec3881.
  - ALPHA64-256K: en=198210 nb=6 ds0=16139. ZLIB 16139, h=aee05a7293b948a7.
  - MIXED-256K: en=131424 nb=4 ds0=49075. ZLIB 49075, h=530bfb3277bde39d. First32
    `04 40 0b 40 54 68 65 20 71 75 69 63 6b 20 62 72 …` (starts with LZMESH header bytes, not text).
  - F1-RAW-FIRST-320K: sn=327680 en=222458 nb=10 tag0=00 ds0=16385.
    Blocks: raw 16385, raw 32768, comp 43641/36935/37730/37941/38109/38459/38555/7157.
    ZLIB 92794 = 16385+32768+43641, h=f687adbf21f7e9b9, prefix=49153 (=16385+32768, first two raw datas verbatim).
- Rule multi comp-first: ZLIB ret = ds0 exactly (9536/9916/13379/16139/49075). [MEASURED]
  Output == LZMESH[5..5+ds0), match 100% (9916/9916, 9536/9536). [MEASURED `zanalyze.txt`]
- Rule multi raw-first (F1): staged copy, 3 stages, each 100% match. [MEASURED `f1analyze.txt`]
  - out[0..16385) == enc[5..16390) 16385/16385. out[16385..49153) == enc[16395..49163) 32768/32768.
  - out[49153..92794) == enc[49168..92809) 43641/43641 (= blk2 ds). Crosses LZMESH blk2→blk3 boundary.
  - Next byte 92809 = 0x65 (BFINAL=1 BTYPE=10 dynamic). Prior blk2 tag 01 = BFINAL=1 stored → stop, ignore 129649 trailing. [INFERRED+chain §8]

## 3. Matrix B reverse: foreign → LZMESH(0xE05) [MEASURED `xmatrix.txt` + `xmulti.txt`]

- 46/46 return 0. Zero false-accepts. [MEASURED]
- Single shapes (5 shapes × 2 sizes × 4 srcalgs = 40):
  - ZLIB→LZMESH 10/10 zero. En sizes: RUN 22/272, TEXT 101/983, RAND 4101/262224, PERIOD 47/546, SEQ 309/1342. Selfok=1 all.
  - LZFSE→LZMESH 10/10 zero. En: RUN 147/300, TEXT 234/381, RAND 4328/264880, PERIOD 182/336, SEQ 502/655.
  - LZ4→LZMESH 10/10 zero. En: RUN 161/1596, TEXT 250/1687, RAND 4108/262180, PERIOD 178/1613, SEQ 417/1852.
  - LZMA→LZMESH 10/10 zero. En: RUN 88/168, TEXT 168/248, RAND 4152/262212, PERIOD 104/188, SEQ 320/400.
- Multi shapes (6): ALPHA16-256K via ZLIB en=149688 /LZFSE 147670 /LZ4 252975 /LZMA 136332 → LZMESH 0 all.
  F1-320K via ZLIB en=215250 /LZFSE 217513 → 0. [MEASURED `xmulti.txt`]
- Why: foreign first bytes invalid LZMESH tags. TEXT4K: ZLIB `ed cc c1 01…` tag ed, LZFSE `62 76 78 32…` (bvx2) tag 62,
  LZ4 `62 76 34 31…` tag 62, LZMA `fd 37 7a 58…` tag fd. All 0x02..0xFE → reject per S2.1.b. [MEASURED `extra.txt`]
  [INFERRED: tag check explains 46/46; chain: tag byte → S2.1.b → 0. No magic-number collision observed.]

## 4. Levels [MEASURED `levels.txt`]

- TEXT 4K: E00 en=2404 ZLIB 2399 (=en−5), E01 en=107 ZLIB 102, E05 en=116 ZLIB 111, E09 en=116 ZLIB 111. LZFSE 0 all.
  Self 0xE05 decodes all levels, ret=4096 ok=1. [MEASURED]
- TEXT 256K: E00 en=150495 nb=6 ZLIB 16385 (multi, ds0 rule), E01 en=107 ZLIB 0, E05 en=116 ZLIB 0, E09 en=116 ZLIB 0.
  Self 0xE05 ret=262144 ok=1 all. [MEASURED]
- Verdict: one decoder handles all levels. En−5 / ds0 / 0 rules hold across levels, determined by framing not level.
  [INFERRED+chain: selfok=1 ×8 + ZLIB pattern match.]

## 5. Forged decoded_size, single-block [MEASURED `forge.txt`, `sweep.txt`, `extra.txt`]

- Setup: RUN4K/TEXT4K/PERIOD4K comp (tag 01, ds0=4096, en 27/116/49), RAND4K raw (tag 00, ds0=4096, en=4102),
  plus 512K “multi” actually single (TEXT/RUN/PERIOD ds0=524288, RAND ds0=524288). Walk valid, selfok=1. [MEASURED]
- COMPRESSED single, required 7 values (LARGE dst, cap 1 MiB; ret 0 or forged):
  - minus2 (4094): ret 4094, ncorr 4094/4096, correct prefix. Same for 524286/524288. [MEASURED]
  - minus1 (4095): ret 4095, ncorr 4095. [MEASURED]
  - plus1 (4097): ret 0. [MEASURED]
  - plus2 (4098): ret 0. [MEASURED]
  - x2 (8192): ret 0. [MEASURED]
  - zero (0): ret 0. [MEASURED]
  - MAX u32 (4294967295): ret 0. [MEASURED]
  - Extras: 0x7FFFFFFF 0, 0x80000000 0. [MEASURED]
  - Holds for RUN4K/TEXT4K/PERIOD4K/TEXT512K/RUN512K/PERIOD512K (6/6 comp streams). [MEASURED]
- RAW single, all 7: ret 0 every value (minus2/minus1/plus1/plus2/x2/0/MAX). RAND4K + RAND512K. [MEASURED]
- Sweep wide vs narrow [MEASURED `sweep.txt` + `extra.txt`]:
  - RUN4K (tc=1): −10/−5/−3/−2/−1 all ret=forged (4086/4091/4093/4094/4095). +1/+2/+3/+5/+10 all 0. Wide minus.
  - TEXT4K (tc=7): same wide minus, plus reject.
  - PERIOD4K (tc=1): same wide minus, plus reject.
  - MIXED-8K single (ds0=8192, tc=3, en=95): −1000..−1 all ret=forged (7192/8092/8182/8187/8188/8189/8190/8191),
    ncorr=forged, correct prefix (tail ASCII text). +1..+1000 all 0. Wide minus. [MEASURED]
  - ALPHA16-8K single (ds0=8192, tc=1699, en=4756, flags 0x0492): −1000..−1 all 0. +1 ret 8193 ncorr 8192 extra `0f`,
    +2 ret 8194 ncorr 8192 extra `0f 08`. +3..+1000 0. Narrow plus [+1,+2]. [MEASURED]
  - Determinism: ALPHA16-8K +1 extra `0f` ×3 reps identical. [MEASURED `extra.txt`]
  - RUN4K −10: ret 4086 ncorr 4086/4096 correct prefix. [MEASURED `finalx.txt`]

## 6. Forged decoded_size, true multi-block [MEASURED `forgemulti.txt`, `sweep.txt`]

- Streams (all walk valid, selfok=1):
  - M-COMP-ALPHA16-256K: sn=262144 en=154709 nb=9 ds0=9916 tag 01.
  - M-COMP-ALPHA32-256K: en=170593 nb=7 ds0=13379.
  - M-COMP-ALPHA8-256K: en=118937 nb=7 ds0=9536.
  - M-RAW-FIRST-F1-320K: sn=327680 en=222458 nb=10 ds0=16385 tag 00.
  - M-MIXED-256K: sn=262144 en=131424 nb=4 ds0=49075 tag 01.
- COMP-first uniform (ALPHA16/32/8), LARGE dst (cap 1 MiB):
  - minus2: ret sn−2 (262142), ncorr=forged (9914/13377/9534). is_prefix=0 (diverges after first block).
    Boundary dump minus2: out[9906..]=`03 04 02 0b 08 03 0b 0c 0a 03 09…` vs src `…0c 07 06 0a…` (first 8 match, then diverge). [MEASURED]
  - minus1: ret sn−1 (262143), ncorr=forged. [MEASURED]
  - plus1/plus2/x2/zero/MAX/MAXSIZE/BIT31: all 0. [MEASURED]
  - EXACT dst (cap=sn): minus1 ret sn−1, plus1 0 — same as LARGE. [MEASURED]
  - Sweep ALPHA16-256K first block (bo=9 fo=5742 tc=2110 lc=432 lic=3407 dc=2088): −1000/−100/−10/−5/−4/−3 all 0;
    −2/−1 accepted; +1..+1000 all 0. Narrow minus [−2,−1] only. [MEASURED `sweep.txt`]
  - Second-block forge (extra, blk1 ds1=19076): −2 ret sn−2 ncorr 28990 (=ds0+forged blk1), −1 ret sn−1 ncorr 28991,
    +1/+2 0. Same narrow minus per-block. [MEASURED `finalx.txt`]
- RAW-first (F1), LARGE + EXACT: all 9 values (minus2/minus1/plus1/plus2/x2/zero/MAX/MAXSIZE/BIT31) ret 0. [MEASURED]
- MIXED-256K first block (bo=16388 fo=16395 flags 0x0000 all-RAW tc=4 lc=13 lic=16359 dc=3): INVERTED.
  - minus2/minus1: 0. [MEASURED]
  - plus1: LARGE ret sn+1 (262145) ncorr 49075 (=true ds0), is_prefix=0. EXACT (cap=sn) ret sn (262144, truncation, no error). [MEASURED]
  - plus2: LARGE ret sn+2 (262146). [MEASURED]
  - x2/zero/MAX/MAXSIZE/BIT31: 0. [MEASURED]
  - Sweep: −1000..−1 all 0; +1/+2 accepted; +3..+1000 0. Narrow plus [+1,+2]. Tail extra: +1 `84`, +2 `f2 84`.
    Deterministic ×3 reps (extra `84`). [MEASURED `sweep.txt` + `extra.txt`]
- Walk after forge: comp forgeries keep nb + framing valid (w1valid=1, nb1==nb0) — block length independent of ds.
  Raw forgeries break framing (next tag misaligned) → 0. [INFERRED+chain: C-length formula vs 5+ds.]

## 7. ZLIB mechanism [INFERRED+chain, arithmetic exact]

- Model: Apple ZLIB (0x205) = raw deflate, stored-block copy, NLEN ignored, truncated LEN allowed,
  trailing after BFINAL=1 ignored, invalid BTYPE after BFINAL=0 → 0, LEN=0 → 0.
- Evidence:
  - 6/6 false-accept outputs == LZMESH[5..] verbatim, 100% match-run (22/22, 111/111, 9916/9916, 9536/9536,
    16385+32768+43641 staged). [MEASURED `zanalyze.txt` + `f1analyze.txt`]
  - Stored-parse: byte0 tag 01 → BFINAL=1 BTYPE=00; tag 00 → BFINAL=0 BTYPE=00. LEN = bytes1-2 LE = ds0 & 0xFFFF.
    NLEN bytes3-4 never complement (e.g. LEN 4096 NLEN 0 xor 1000; LEN 9916 NLEN 0; LEN 0 NLEN 4) yet accepted → NLEN unchecked. [MEASURED]
  - Predictions exact: LEN=ds0_low16, ret=min(LEN, avail-after-5) chained while BFINAL=0, stop at BFINAL=1.
    RUN4K LEN 4096 avail 22 → 22. TEXT4K 4096/111 → 111. ALPHA16 9916/154704 → 9916. RUN256K LEN 0 → 0.
    F1: 16385 (BFINAL 0) +32768 (0) +43641 (1, stop) = 92794. RAND single: 4096 (0) then 0xFF (BTYPE 11 invalid) → 0. [MEASURED all rets match]
  - No zlib wrapper: CMF 0x01 invalid yet accepted; no Adler. Raw deflate. [INFERRED]
- LZFSE/LZ4/LZMA strict: magic-checked, 48/48 zero on LZMESH (30 single + 18 multi). Total LZMESH→others 64 decodes (40+24). [MEASURED]
- Non-LZMESH cross (extra, TEXT4K): ZLIB→LZFSE/LZ4/LZMA 0; LZFSE→ZLIB 341 garbage (ncorr 0, first8 `03 40 e4 40 e4 40 e4 40`);
  LZFSE→LZ4/LZMA 0; LZ4→others 0; LZMA→others 0. [MEASURED `finalx.txt`]
  ZLIB→others across 5 shapes (RUN/TEXT/RAND/ALPHA16/TEXT256K): LZFSE/LZ4/LZMA 0/15. [MEASURED `zl.txt`]

## 8. Verdicts on Part A S4.5 / S4.7 (UNPROVEN → tested)

- S4.5 FOREIGN-REJECT (“foreign → 0 every case”): PARTIAL. True for LZMESH-decodes-foreign (46/46 zero) and for
  LZFSE/LZ4/LZMA-decode-LZMESH (48/48 zero: 30 single + 18 multi). FALSE for ZLIB-decodes-LZMESH (11/16 false-accept).
  Also false for ZLIB-decodes-LZFSE (341 garbage, 1/1). [MEASURED]
- S4.7.a “ZLIB false-accepts LZMESH, 1991 garbage”: CONFIRMED as instance of general rule, NUMBER NOT UNIVERSAL.
  Observed rets: 22/111/44/284 (single small), 9536/9916/13379/16139/49075 (multi ds0), 92794 (F1 staged),
  2399/102/111 (levels). None 1991; 1991 = one corpus instance of LEN/ds0/en−5 rule. [MEASURED + INFERRED]
- S4.7.a second clause “LZFSE false-accepts ZLIB”: NOT REPRODUCED. ZLIB→LZFSE 0/6 shapes (TEXT4K×2 variants/RUN/RAND/ALPHA16/TEXT256K).
  [MEASURED `finalx.txt` + `zl.txt`] Needs G1 corpus shape or retract.
- S4.7.b dispatch warning (“never try ZLIB before LZMESH”): CONFIRMED, strengthen. ZLIB accepts LZMESH prefix as stored deflate
  and returns garbage with no error; LZMESH has no magic. Carry algorithm out-of-band. [MEASURED + APPLE-DOC no-magic]
- S4.5 FORGED-SIZE (“any wrong → 0 except true+1 → true+1”): REFUTED as universal. Observed 4 regimes, all deterministic:
  - Raw first (single + multi): all wrong → 0 (7/7 ×4 streams). No +1 quirk. [MEASURED]
  - Comp few-token single (RUN/TEXT/PERIOD/MIXED-8K, tc 1–7): wide minus (all −1000..−1 → forged, correct prefix), plus → 0. Opposite of claim. [MEASURED]
  - Comp many-token ALPHA single (tc 1699): narrow plus [+1,+2] → forged (true correct + deterministic extra `0f`/`0f 08`), minus → 0. Matches claim direction but window is +1 AND +2, not +1 only. [MEASURED]
  - Comp multi uniform (ALPHA nb 7–9): narrow minus [−2,−1] → sn+delta (first forged correct, tail divergent), plus → 0. Opposite. [MEASURED]
  - Comp multi MIXED (tc 4, all-RAW flags): narrow plus [+1,+2] → sn+delta, minus → 0. Matches direction, window +1/+2. [MEASURED]
  - x2/0/MAX/MAXSIZE/BIT31: 0 in all 13 streams ×5 values (65/65). No size+1 quirk at extremes. [MEASURED]
  - EXACT dst: minus1 same as LARGE; plus1 MIXED EXACT returns cap (silent truncation per API), LARGE returns sn+1. [MEASURED]
  - Claim “true+1 → true+1” holds only for plus-regime blocks (2/9 comp streams tested at sweep depth), and there +2 also holds. [MEASURED]

## 9. Unresolved

- 1. Window determinant: what block interior property selects wide-minus vs narrow-minus vs narrow-plus? tc alone fails
  (MIXED tc 3 wide-minus vs tc 4 narrow-plus; ALPHA flags/tc matched but opposite). Suspects: last-token type (terminator length-2 match vs literals),
  literal/match tail, recent-distance state. Needs token-level dump (out of role).
- 2. Plus extra bytes source: deterministic (`0f`, `84`, `f2 84`) but origin unknown (extended match over-read? literal overrun? footer bytes?).
  First-block-true correct, tail divergent; not simple append. Needs replay trace.
- 3. Minus multi tail divergence: out[forged..] ≠ src[true..] (shift+perturb, not clean concat). Cross-block match/window perturbation vs recent-state?
  Needs block-2 output diff.
- 4. S4.7 1991-byte instance: which corpus/shape yields 1991? Likely ds0=1991 or en=1996 single. Reproduce from G1 corpus (not in allow-list).
- 5. LZFSE-on-ZLIB claim: 0/6 here. Shape that triggers? Or retract clause.
- 6. ZLIB truncated-stored allowance + NLEN-ignore: confirmed behaviorally; static anchor (which function skips NLEN/Adler) needs SYMBOL track (out of role).
- 7. F1 dynamic tail at 92809 (0x65 BFINAL=1 BTYPE=10): ignored due to prior BFINAL=1 stored stop. If BFINAL chain differed, would dynamic decode garbage?
  Crafted LZMESH with BFINAL=0-only prefix could probe. Not attempted.
- 8. Second-block forgeMatches first-block window (1/1 tested). Full per-block sweep (all blocks × all deltas) not run.
- 9. Empty-input (`ff` alone) and 1-byte streams cross-codec not probed (role shapes ≥3 satisfied; edges open).

## 10. Evidence index (all in this dir)

- `scratch.txt` — 12 scratch sizes. `xmatrix.txt` — 80 cross decodes single. `xmulti.txt` — 30 cross multi.
  `forge.txt` — 72 forged single. `forgemulti.txt` — 55 forged multi + walks/bounds. `sweep.txt` — 64 delta sweep + headers.
  `levels.txt` — 8 level cross. `survey.txt` — 36 alpha/size block counts. `firstblock.txt` — raw-first control.
  `zanalyze.txt` — 6 stored-parses + 100% verbatim matches. `f1analyze.txt` — 3-stage 100% matches + next-byte 0x65.
  `extra.txt` — foreign tags, determinism ×3, RUN/TEXT/PERIOD sweeps. `finalx.txt` — blk1 forge, RUN−10 content, 12 non-LZMESH cross.
  `zl.txt` — 15 ZLIB→others. Sources: `xcodec.c`, `xmulti.c`, `survey.c`, `firstblock.c`, `sweep.c`, `zanalyze.c`,
  `f1analyze.c`, `extra.c`, `finalx.c`, `zl.c`. Binaries same basenames (rebuilt from source).
