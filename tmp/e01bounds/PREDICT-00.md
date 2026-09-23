# E01BOUNDS predictions deck — COMMITTED BEFORE PROBES
time: 2026-09-17T00:54:50Z (mkdir stamp, no probe run yet)
role: e01bounds, next cells after e00huff E00=huffman-literals-only
sources allowed only: KICKOFF, 03 full, 02 lines1-1001, 10 w133/166 once, E00HUFF.md
wall: no search on LZMESH docs, no other reads, writes only tmp/e01bounds/

## model (from 02/S5 + E00HUFF, no new info)
- E00: literals-only, 1 tok 0xC0/blk, dist0, litc==D. lit mode REPEAT/HUFFMAN/RAW-fallback.
- E01 (L1): fast match (rep0-2B + 1 hash, no lazy). else same container/Huffman/budget.
- S5.5 chooser: c0->RAW, 1val->REPEAT, c<=10->RAW, huffbits>=8c->RAW, else HUFF.
- S5.4 budget: 16384->32768->62448cap. D1=16385 D2=32768 D3+=62448 tail.
- per-blk raw if COMP>=raw. whole-input raw if total>input -> single n+6.
- stored/compressed threshold pure-run: n<=21 stored, n>=22 compressed (03/7.8).
- degenerate: 0->ff, 1->7B R+FF, 2->8B R+FF (02/S2.7).
- decode: one generic decoder, all selectors round-trip exact, deterministic.

## (a) huffman-vs-raw chooser predictions
- P-a1: litc<=10 -> RAW (any content, any n). crisp at 10/11.
- P-a2: single-value lit -> REPEAT (any n>=22 where COMP pays).
- P-a3: random-256: HUFF never pays -> per-blk RAW, whole-input single R n+6 (any n).
- P-a4: text/period: HUFF pays when n>=~22 (COMP beats raw). below -> RAW.
- P-a5: binary-random-2: HUFF pays? alphabet2 L=1 each, header ~10B+. predict COMP at n>=~50, RAW below.
- P-a6: threshold is RATIO (huffbits vs 8c) + c<=10 floor, not raw n. n matters via header amortization.
- P-a7: E01 litc smaller (matches consume input) -> more RAW-via-c<=10 at E01 than E00 on same n.

## (b) E01 sub-variant predictions (estimator score boundaries)
defs (own, measurable):
- e01M: E01 COMP with matches (tok>1 or dist>0 or token!=0xC0).
- e01L: E01 COMP litonly (tok=1/dist=0/0xC0, same shape as E00).
- e01U: E01 RAW (per-blk or whole-input single R).
- e00p: E00 COMP pays (COMP emitted). e00U: E00 RAW.
pred boundaries:
- P-b1: zeros/period/dup/text-long: E01=e01M (finds matches), E00=e00p litonly. E01 out < E00 out.
- P-b2: random-256 any n: E01=e01U, E00=e00U. out equal n+6 single R.
- P-b3: dup32k (rand32Kx2): E00=e00U single R (E00HUFF meas), E01=e01M (2nd half matches). KEY divergence.
- P-b4: small n<=21: both U (single R). no M.
- P-b5: n=22..~100 compressible: E01=e01M or e01L? fast hash needs >=? predict M when period<=64 or run>=9, else L.
- P-b6: E01 out <= E00 out always (E01 superset). if E01> E00 anywhere -> estimator/overhead finding.
- P-b7: text64k: E01 M with tok>>1, dist>0, lit HUFFMAN (litc large). E00 L tok=1.
- P-b8: E01 lit mode follows S5.5 on reduced litc: small-match-dense blks -> lit RAW (c<=10) possible.

## (c) boundary fuzz predictions (+/-32B crisp)
- P-c1: 21/22 stored/COMP crisp +/-1B on pure-run (zeros). +/-32B sweep shows single step.
- P-c2: 10/11 litc RAW/HUFF crisp (via n=10/11 text w/ distinct bytes). +/-32 not needed (tiny n) but sweep 8..43.
- P-c3: D1 16385: n=16385 1C, n=16386 2C (16385+1tail). tail D=1 -> RAW 1B? predict 2nd blk RAW (COMP cannot beat 1B).
- P-c4: D1+D2=49153: n=49153 2C exact, n=49154 3C. crisp.
- P-c5: D1+D2+D3=111601: n=111601 3C, n=111602 4C. crisp.
- P-c6: len extra 255: D=257 (extra254)->1B len, D=258 (extra255)->5B redundant. E00 litonly blks. E01 w/ matches: len shape differs, boundary still at value 255 per 02/S3.10.b.
- P-c7: no hysteresis: prefix-causal, same prefix -> same leading blks (02/S2.9.b). fuzz both sides identical prefix bytes.

## (d) decode+MOK predictions
- P-d1: every cell decodes under BOTH 0xE05 + 0xE01 + 0xE00 (one decoder). ret==n exact.
- P-d2: round-trip byte-exact all cells. empty ret0 correct.
- P-d3: determinism: re-encode byte-identical (spot-check 2 cells).
- P-d4: no MOK failures (MOK=match-OK round-trip + block-walk sum D==n + FF lands last).

## cells (>=50). verdict = block-kind E00 vs E01. sizes + alphabet.
key: R=raw blk, C=COMP blk, H=HUFFMAN lit, RP=REPEAT lit, RW=RAW lit, M=matches(tok>1/dist>0), L=litonly(tok1/dist0)
E00 pred always L when C. E01 pred M/L/U per (b).

### group A degenerate (A1-A4)
- A1 n0 empty alph0: E00 `ff` 1B. E01 `ff` 1B. U/U.
- A2 n1 `A` alph1: E00 R1+FF 7B. E01 R1+FF 7B. U/U.
- A3 n2 `AB` alph2: E00 R2+FF 8B. E01 R2+FF 8B. U/U.
- A4 n10 zeros alph1: E00 R10+FF 16B (stored, n<=21). E01 same. U/U. (c<=10 also RAW if COMP tried, but COMP won't pay.)

### group B tiny threshold 21/22 (B1-B6)
- B1 n21 zeros alph1: E00 R+FF 27B (stored). E01 same. U/U.
- B2 n22 zeros alph1: E00 C1 RP (COMP pays, 1val REPEAT). E01 C1 M? zeros run: fast rep0-2B hits -> M (tok>1, tiny). E01 out < E00? predict yes (matches shorter than lit-run escape? maybe equal small). verdict C(RP,L) vs C(M).
- B3 n21 random256: E00 R+FF. E01 R+FF. U/U.
- B4 n22 random256: E00 R+FF (HUFF no pay). E01 R+FF. U/U.
- B5 n21 text-prefix alph~20: E00 R+FF. E01 R+FF. U/U.
- B6 n22 text-prefix: E00 C? H? n22 text HUFF header ~?+ 22 syms. COMP = 9hdr+bytereg+bitstream+10foot. raw=22. COMP likely >22 -> predict R+FF still (U). E01 same U. verdict U/U (text needs larger n to pay). if C then H lit.

### group C count<=10 RAW threshold (C1-C4)
- C1 n10 text10distinct alph10: E00 R+FF (U). E01 same. (if COMP forced: lit RW c10.)
- C2 n11 text11distinct alph11: E00 R+FF (U, still too small). E01 same.
- C3 n12 `ABAB..` n12 alph2: E00 R+FF? or C? period2 n12: HUFF alph2 L1 each, bitstream ~? header 33b+32b+16syms*1b=~81b=11B + lanes/index ~? + hdr/foot 19B + bytereg 2B (tok+len) = ~32B >12 raw -> U. predict U/U.
- C4 n43 text (10..43 sweep anchor): E00 ? predict R+FF until ~50+. E01 same. U/U.

### group D alphabet sweep n100 (D1-D9)
- D1 n100 zeros alph1: E00 C1 RP L. E01 C1 M (rep matches). E01<C00 bytes.
- D2 n100 AB alph2: E00 C1 H L (ab100->51B per E00HUFF). E01 C1 M (period2 matches, even smaller). E01<E00.
- D3 n100 period4 alph4: E00 C1 H L. E01 C1 M. E01<E00.
- D4 n100 period8 alph8: E00 C1 H L. E01 C1 M. E01<E00.
- D5 n100 period16 alph16: E00 C1 H L. E01 C1 M? hash finds period16? predict M (dist16 matches). E01<E00.
- D6 n100 period32 alph32: E00 C1 H L. E01 M? predict M (dist32). E01<E00.
- D7 n100 period64 alph64: E00 C1 H L. E01 M? predict M (dist64 within fast hash?). E01<E00.
- D8 n100 text alph~25: E00 C or R? 100B text (E00HUFF: 100B text->R+FF 106B). predict U (R+FF). E01? text100 short, few matches, fast hash maybe 0-1 match. predict U as well (COMP still >=raw). U/U.
- D9 n100 random256: E00 U R+FF 106B. E01 U same. U/U.

### group E alphabet sweep n4096 (E1-E9)
- E1 n4096 zeros alph1: E00 C1 RP L. E01 C1 M. E01<E00.
- E2 n4096 AB alph2: E00 C1 H L. E01 C1 M. E01<E00.
- E3 n4096 period4: E00 C1 H L. E01 C1 M. E01<E00.
- E4 n4096 period8: E00 C1 H L. E01 C1 M. E01<E00.
- E5 n4096 period16: E00 C1 H L. E01 C1 M. E01<E00.
- E6 n4096 period32: E00 C1 H L. E01 C1 M. E01<E00.
- E7 n4096 period64: E00 C1 H L. E01 C1 M. E01<E00.
- E8 n4096 text (repeat 256B text x16) alph~30: E00 C1 H L. E01 C1 M (repeats across 256B boundary, dist256). E01<E00.
- E9 n4096 random256: E00 U R+FF 4102B. E01 U same. U/U.

### group F size sweep text (F1-F9)
text src: 1MB text (repeat ipsum-ish, alph~30). prefixes.
- F1 n50 text: E00 U R+FF 56B. E01 U same. (too small to pay.)
- F2 n200 text: E00 C1 H L? predict C (pays by 200). E01 C1 M? short text few matches, maybe L still. predict E01 L or M (1-2 matches). E01<=E00.
- F3 n500 text: E00 C1 H L. E01 C1 M. E01<E00.
- F4 n1000 text: E00 C1 H L. E01 C1 M. E01<E00.
- F5 n4096 text: same as E8. E00 C H L. E01 C M.
- F6 n8192 text: E00 C1 H L (single blk, D<16385). E01 C1? budget same? E01 tok spend differs (matches spend budget faster? S5.4.b +5/dist). predict E01 still 1C (budget 16384 est bytes, text compresses well). M.
- F7 n16384 text: E00 C1 (D=16384 <D1? D1=16385 cap, so 1C). H L. E01 ? budget may cut earlier due to match tokens? predict 1C M (still fits).
- F8 n16385 text: E00 C1 exact D1. H L. E01 ? predict 1C or 2C? if E01 budget spend differs, may cut at different raw pos. predict 1C M (same cut, budget in est-encoded bytes, E01 est smaller per raw? actually matches spend +5 but cover many raw bytes -> E01 covers MORE raw per budget -> cut LATER or equal. so 1C.) M.
- F9 n16386 text: E00 2C (16385+1tailRAW). C+R. E01 ? predict 2C as well (cut same or later; tail tiny -> RAW). verdict 2blk both.

### group G zeros size sweep (G1-G4)
- G1 n100 zeros: same as D1. C RP L vs C M.
- G2 n4096 zeros: same as E1.
- G3 n65536 zeros: E00 3C (16385,32768,16383 per E00HUFF). RP L all. E01 ? zeros matches huge: budget? matches cover many raw per token -> fewer tokens -> budget lasts longer? but D caps 62448. predict E01 2C or 3C? E01 should cover MORE raw per blk (match run-length). predict 2C (e.g., 62448+309... no, first blk budget 16384 est: zeros match tokens tiny est -> first blk may cover MORE than 16385 raw? S5.4 stop at literal_position+remaining_budget, recomputed per token. zeros: lit ~1, tok ~few, len few -> budget spend tiny -> block extends far. but E00 first blk D1=16385 fixed by lit accumulation. E01 first blk may be LARGER (matches). predict E01 blk0 D >16385 (KEY budget divergence). M.
- G4 n1M zeros: E00 19C per E00HUFF (16385,32768,62448x16,255). E01 ? predict fewer blks (larger D per blk due to matches), all M, total out <<491B (E00 491B already tiny; E01 maybe ~100B? predict smaller).

### group H random size sweep (H1-H4)
- H1 n100 rand: U/U (D9).
- H2 n4096 rand: U/U (E9, 4102B).
- H3 n65536 rand: E00 U single R 65542B. E01 U same. U/U.
- H4 n1M rand: E00 U single R 1048582B. E01 U same. U/U.

### group I match content (I1-I6)
- I1 n1K period2 (`AB`x512): E00 C H L. E01 C M. E01<E00.
- I2 n1K period8: E00 C H L. E01 C M. E01<E00.
- I3 n1K period64: E00 C H L. E01 C M. E01<E00.
- I4 dup32k rand32Kx2 (65536B): E00 U single R 65542B (E00HUFF). E01 M (2nd half matches, dist32768). predict E01 2C? or 1C? budget: first 32K random incompressible -> first blk? E01 parse on random prefix: no matches, lit accumulate. budget 16384 est -> cut at ~16385 raw (random, est~=raw). blk0 random -> COMP won't pay -> RAW. blk1 continues random -> RAW? then 2nd half matches 1st half -> COMP pays. predict E01 mixed R+C (e.g., R16385+R16383?+C...). KEY: E01 not single-R, total <65542. verdict U vs mixed-M.
- I5 zeros1M: same as G4.
- I6 text64K (64KB text): E00 3C (16385,32768,16383) H L (E00HUFF text64k 37716B 3C). E01 ? matches -> may cut differently (larger D). predict 2-3C M, out <37716.

### group J boundary fuzz +/-32B (J1-J8)
- J1 n257 zeros (D=257, extra254 -> len1B): E00 C1 RP L len1B. E01 C1 M (len shape differs, but lit-run escape still? E01 with matches: tokens>1, len bytes multiple. predict len total >1B.) verdict len1B vs multi.
- J2 n258 zeros (extra255 -> len5B redundant): E00 C1 RP L len5B `ff ff000000`. E01 C1 M. KEY 257/258 pair.
- J3 n16385 text (D1 exact): see F8. fuzz n16353..16417 (D1+/-32): predict E00: n<=16385 1C, n>=16386 2C. crisp at 16385/16386. E01: cut may differ (later). measure cut pos per n, report divergence.
- J4 n49153 text (D1+D2 exact): predict E00 2C exact (16385+32768). fuzz 49121..49185: n<=49153 2C, n>=49154 3C. E01: cut differs? measure.
- J5 n49153 zeros: same shape but RP. E00 2C. E01 ? larger blks -> maybe 1C (zeros matches cover 49K in 1 blk? budget cap 62448 est, zeros est tiny -> 1 blk possible). KEY.
- J6 n111601 text (D1+D2+D3): E00 3C exact. fuzz +/-32: 3C vs 4C crisp. E01: measure.
- J7 n22 zeros fuzz 0..54 (stored/COMP step): predict step at 21/22 only, no other steps. E01 same step? or earlier/later due to matches? zeros n<22: matches too short to pay? predict same 21/22 step.
- J8 n100 text fuzz 68..132: E00 U throughout (100B text U). predict no step (still U). E01 same. if step appears -> threshold found.

total cells: A4+B6+C4+D9+E9+F9+G4+H4+I6+J8 = 63 cells (>=50 OK).

## transcripts/logs to produce (after this commit)
- enc_e00_e01.log (n, E00 bytes, E01 bytes, blk counts)
- blockdump_all.log (per-blk tag/D/bo/fo/flags/tok/len/lit/dist)
- dec_roundtrip.log (E00+E01 streams x E00/E01/E05 decode, ret+match)
- huff_raw_verdict.log (per-COMP lit mode H/RP/RW + Kraft where H)
- fuzz_J*.log (per-n bytes+blks for J3-J8 sweeps)
- E01BOUNDS.md (pred=meas per cell + evidence lines)
harness: own e01bounds_probe.c (dlopen /usr/lib/libcompression.dylib). parsers own. no other libs.
