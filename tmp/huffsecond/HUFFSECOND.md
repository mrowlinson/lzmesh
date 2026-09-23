# HUFFSECOND — second/subsequent HUFFMAN tables probe
_status: done. terse fragments._
_write-allow: tmp/huffsecond only. no commits. wall: LZMESH docs allowed-only + own tmp._
_oracle: Apple libcompression linked (macOS 27.0 26A428). no second build (see unresolved)._

## harness + scripts (all local tmp/huffsecond/)
- `huffdec.c` + `huffdec`. linked + `--dylib` dlopen. `--encode/--decode IN OUT [--alg]`. prints `ACCEPT n` / `REJECT 0`. stderr details. build `xcrun clang -g -O0 -o huffdec huffdec.c -lcompression -ldl` ok.
- `walk.py`: walk S2.8, footer S2.5, lane index S3.3, run_enc/dec via harness.
- `huffparse.py`: lane split S3.3 (+S3.3.f trailing), LSB readers, canonical S3.7.b-d, header S3.8, round-robin S3.5. suffix pass not parsed.
- `survey.py→survey.log`, `test_parse.py→test_parse.log`, `cell_a.py→cell_a.log`, `cell_b.py→cell_b.log`, `cell_c.py→cell_c.log`, `cell_c3.py→cell_c3.log`, `cell_d.py→cell_d.log`, `cell_e.py→cell_e.log`.
- vectors: `A_base_*`, `B_base_two.*`, `B1_* B2_* B3_*`, `C1_* C2_* C3_*`, `D_spliced.*`, `E1_* E1b_* E2_*`. raw logs kept.

## checkpoints
- c1 survey: multi-HUFF abundant. ex alpha16-60k 3 comp all [2,2,2,2] flags 0x0492. all roundtrip ok match true. walk clean true.
- c2 parser: genuine tables all kraft1024 meta+main. tokens gb b0 0x11151594 b1 0x91111192 b2 0x93119110 distinct 20/25/22. DIFFERENT. fix S3.3.f trailing loads.

## verdict matrix
- (a) two HUFF diff tables, b2 needs table2-only → ACCEPT with table2. last-wins per-block (each uses own). PASS.
- (b) b2 BROKEN kraft!=1024 after valid b1 → REJECT whole stream code 0. no fallback table1. PASS.
- (c) table1 syms in b2 payload w/o redef → no persist. kraft-valid wrong: ACCEPT-wrong (uses own). kraft-invalid incomplete: REJECT 0. PASS.
- (d) A,B,A rotation → b3==tableA (own copy, reloads after B). ACCEPT. PASS.
- (e1) HUFF after raw valid → ACCEPT own table. allowed. PASS.
- (e2) HUFF broken after raw, pre-raw valid → REJECT 0. no cross-raw ref. PASS.

## evidence lines (walk-clean first, then ACCEPT/REJECT + out vs exp)
- (a) base alpha16-60k len22279 clean True. walk: pos0 tag1 ds13883 bo9 fo5750 len5760; pos5760 ds33156 bo9 fo11216 len11226; pos16986 ds12961 bo9 fo5282 len5292; pos22278 END. tokens gb0 0x11151594 gb1 0x91111192 same False. distinct0 20 distinct1 25 only_in_b1 9 [10,11,65,66,101,164,192,228,255] undef_in_table0 9/9. lengths only1 [176] undef1/1. distances only1 22 undef22/22. literals same (gb0x3, 16 syms). decode ACCEPT 60000 match True. corroborated alpha4-30k tokens only2 [11,105] undef2/2 ACCEPT30000; alpha8-100k tokens only7 undef7/7 ACCEPT100000. b2 must use table2 (table1 lacks codes). last-wins.
- (b) base two-prefix X+Y+FF len16987 clean True. walk pos0 len5760 ds13883; pos5760 len11226 ds33156; pos16986 END. baseline ACCEPT47039 exp47039 match True. lane0_off5769 orig5 0110000006. Y lit meta [1,0,0,0,1,0,0,0,0,0,0] gb0x3.
  - B1 zero5: walk clean True same lens. Y parse fail gb zero (meta all0). decode REJECT0 exp47039. code 0.
  - B2 ff5: walk clean same. Y meta 11x7 kraft88!=1024. decode REJECT0. code 0.
  - B3 flip1 (0x01→0x00): walk clean same. Y meta [0,0,0,0,1,0..] kraft512!=1024. decode REJECT0. code 0.
  - single-bit kraft break kills whole stream. no fallback.
- (c) base same two len16987. X lit gb0x3 Y lit gb0x3 distinct16 0..15. Y needs 8..15 count2301/4603. X has group1 (stale candidate).
  - C1 swap1→2 gb0x3→0x5 pop2 same: walk clean True same lens. Y parse ok True all subs kraft1024. lit decoded set [0..7,16..23] first16 [21,4,23,21,2,1,7,17,5,7,6,16,7,19,2,19] (wrong). decode ACCEPT47039 match_base False first_diff13883 got21 exp13. uses own wrong table, not stale. no persist.
  - C2 swap→0x80000001: walk clean. parse ok. decode ACCEPT47039 (wrong). same.
  - C3 drop1→0x1 used8 kraft512!=1024: walk clean. parse fail main kraft512. decode REJECT0. incomplete not filled from stale. kraft enforced.
- (d) P X1+Y1 ds47039. A alpha4-60k Y ds35413 len6836. B alpha8-100k Y ds35972 len10489. A tok gb0x0101b1b6 dist30 vs B gb0x00119194 dist22 same False onlyA16 undef_in_B16 ex [10,11,20,40,41,42,43,66,67,103]. lengths onlyA5 undef5 [4,168,171,174,179]. spliced X1+Y1+A+B+A+FF len41148 clean True. walk pos0 len5760 ds13883; pos5760 len11226 ds33156; pos16986 len6836 ds35413; pos23822 len10489 ds35972; pos34311 len6836 ds35413; pos41147 END. exp153837. parse all ok: b2 tok gb0x0101b1b6 d30, b3 gb0x00119194 d22, b4 gb0x0101b1b6 d30 (A2==A1). decode ACCEPT153837 match_len True. prefix alone ACCEPT47039. A2 reloads tableA after B. A-only syms prove not B.
- (e1) R(13883 zeros)+Y+FF len25115 clean True. walk raw pos0 ds13883 len13888; comp pos13888 ds33156 bo9 fo11216 len11226; END25114. Y parse ok tok gb0x91111192. decode ACCEPT47039 exp47039 match_len True. HUFF after raw ok own table.
- (e1b) X+R1000+Y len17992 clean True. walk X len5760; raw len1005 ds1000; Y len11226; END17991. decode ACCEPT48039 exp48039 match True. control.
- (e2) X+R1000+Y_broken zero5 len17992 clean True same framing. Y parse fail gb zero meta all0. decode REJECT0 exp48039. no pre-raw fallback. raw boundary irrelevant to table scope (each HUFF self-contained).

## unresolved
- intra-block second HUFF (tokens/lengths/dist after literals) broken while literals valid: whole-block REJECT or partial? not probed (only broke first HUFF literals). expect REJECT per S3.7.c+S4.3 but unmeasured.
- distance suffix-bits pass (S3.6.b/S3.11) cross-block/lane persistence: parser stops pre-suffix. suffix-bit mutations not tested.
- REPEAT mode S3.2.d (constant fill vs table reuse): no REPEAT blocks in corpora (all HUFF). REPEAT-after-HUFF reference test missing.
- reserved modes 3-7 + flags[15:12] (OF-03): not probed.
- selectors 0xE00/0xE01/0xE09 table independence: only 0xE05 measured. S5.7.b says grammar same, unconfirmed here.
- second Apple build (R3.41): only host 26A428 linked. no sim/iOS cross-check.
- error codes: all REJECTs return 0 (no errno/distinct code). fallback vs kraft vs framing indistinguishable via API alone; distinguished here via walk + parse + output comparison.
