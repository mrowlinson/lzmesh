# GAP07B6 — overshoot suite (origin + content/trigger + predictor fit)
Style: terse fragments. 312 cells, all Decode+MOK. Tools: own dlopen harness + own block parser.
Pred decks: PREDICTIONS.md (Phase1, pre) + POST-PREDICTIONS.md (Phase2, pre-Phase2). No edits after runs.
Logs: cells.log (108) + cells2.log (204) + full.log + full2.log + work/*.enc. Counts verified wc+grep.

## 1. Counts / gates
- Phase1: E58+O20+C20+P10=108. Phase2: S58+Z58+T58+Q20+R10=204. Total 312.
- MOK: 312/312 mokP=1, mokH=1. perr=ok 312/312. sumds==n 312/312. FF final, no trailing.
- Determinism: C07==E20 (sha 21518e5a), Q19==O06 (0fb551b1), Q20==C12 (27ac270f). G1 PASS.
- Selectors: E00 primary, E01/E05 ctrls. Decode same-sel, fallback 0 (fb=0 all 312).

## 2. Predictor fit (E00 budget/split) — POST fit, replaces H1/H2/H3
- Meas (compressible TEXT/ZERO/C0/PER8): FB.ds=16385=BASE+1. SB.ds=32768=B2. B3/B4.ds=62448=Bcap.
- O_raw_c(FB)=+1 constant (19/19 compressible 16K cells). O_raw(SB)=0 (R05/R01/R09/R02). Bcap overshoot 0.
- E00 footer (all large comp): tok=1 ln=5 lit=ds dis=0. Flags: lit REPEAT (runs) 0009 / lit HUFFMAN (text/per/mixed) 000a. tok REPEAT, len RAW, dis RAW.
- E00 small runs (Z22..59, C17/C18): tok=1 ln=1 lit=ds dis=0 fl=0049 (lit/tok/len REPEAT). El=22 constant.
- E00 lit==ds always (all comp cells: lit field == ds). Strong rule.
- H1 pred C0=16377/81: FAIL. Meas 16385. K=+1 (first-byte S5.3: 1+16384). H2 SB pred 32761/65: FAIL. Meas 32768. H3 content-blind ds: PASS for compressible (ZERO/TEXT/PER8/C0 same ds), N/A for incompressible (no split).
- Single-block max (TEXT): n<=16393 NB=1 (T02..T08+R07/R08). Split at n>=16394 (T09+). Tolerance +8 beyond C0c (16385+8=16393). T02..T08 el 9301/9303 osc (HUFFMAN pad, non-mono).
- SB tolerance: R05 n=49153 NB=2 [16385,32768] exact. R06 n=49154 NB=2 [16385,32769] (SB +1 absorbed, no 3rd). SB max unknown (≥+1). Unresolved U1.
- Incompressible (PRNG): never splits. NB=1 raw any n (16K..200K: E02..59, C12/C14, P03/P04/P09/P10, R10, Q18). enc=n+6. S5.3-step4 fallback. O_raw def N/A (report d trivially).

## 3. Origin forensics (src-tail3/c0/n-4 + 9B)
Phase1 PRNG base (incompressible, single-raw): O01..O04 tail3 (00/FF/41/C0) all NB=1 raw ds=n, sha differ only tail bytes. O07/O08 n±4 same (ds=n). O09/O10/O11 9/8/10B-at-8K all raw ds=n, sha dbccfb74/cc9e2790/ca900ee3. O12 9B-tail raw. Pred FB-identical: PASS (trivially, single block). E00 match-blind for ds: PASS. O13/O14 E05 9/8B ctrls: both raw, sha==O09/O10 (E05 also raw, single 9B insufficient). Pred O13 ds larger: FAIL (both raw).
Phase2 TEXT base (compressible, split): Q01/Q02/Q03 tail3 + Q08 9B-tail: FB bytes identical to O16 base (verified memcmp first 9300B True, sha FB 04df250b for T-series; Q01..Q03 FB==O16 True). SB raw ds=19 bytes differ tail. Pred PASS.
Q05/Q06 9/8B-at-8K (inside FB): ds=16385 same, el=9300 same, but FB bytes differ massive: diff 9191/9300 (Q05), 9221/9300 (Q06) vs O16. Q07 10B: el=9299 (-1), diff 9259/9300. E00 ds-blind but HUFFMAN-bytes-sensitive. Pred "differ slightly": UNDERSTATEMENT (99% bytes differ). Record.
Q04 head1K-C0: ds same, el=9408 (+108). Q15 shift7: el=9301 (+1). Q17 PRNG-head: el=10612 (+1312). All ds=16385. Pred PASS.
Q11 ZERO-tail: FB 0009 el=26, SB raw. Q12 ZERO-headPRNG: FB 000a el=3144, SB comp 19/22 (tail pure zeros). Q13 PER8-tail: FB 6195 same. Q14 C0-tail: FB 26, SB raw. All ds=16385. Pred PASS.
c0 conclusion: ds origin = budget+1, content-blind. Bytes origin = HUFFMAN/lit-modes, content-sensitive. Tail beyond FB: zero FB influence (Q01..Q03/Q08 FB identical). Head/inside-FB: massive byte influence, zero ds influence.

## 4. Content + trigger sweeps
- Small: S02..59 (PRNG 2..59) all raw enc=n+6. Pred PASS 58/58.
- Z02..59 (RUN): Z02..21 raw (enc=n+6), Z22..59 comp (el=22 enc=23 fl=0049 tok=1 ln=1 lit=n). Threshold exactly 21/22. Pred PASS 58/58. Bytes: Z21 `00 15 00 00 00 41*21 ff` (27B). Z22 `01 16 00 00 00 0c 00 0c 00 41 c0 12 49 00 01 00 01 00 16 00 00 00 ff` (23B).
- 16K: PRNG→raw single (E/O/C/P). TEXT/PER8/ZERO/C0→comp split FB 16385. Trigger = per-block comp<el vs raw<el + whole-input fallback (S5.3 step3+4). Evidence: O06 (1K C0+15K PRNG) comp FB el=16109 vs raw_el 16390 margin +281 win → NB=2. Q18 (1K TEXT+15K PRNG) raw single NB=1 (comp would lose) → fallback. Q19==O06 determinism. Margin quantifies trigger.
- E00 vs E05 16K TEXT/PER8/ZERO: E00 NB=2 split, E05 NB=1 single (C02/C04/C06/C10/Q09/Q10/Q16). E05 lit small (1/42/8/45) via matches; E00 lit=ds. E05 tok 1..6, dis 0..4. PRNG: E00==E05 byte-identical raw (C08 sha==C07, Q20==C12, O13==O09, O14==O10). No matches found in PRNG at any level.
- E01: PRNG 16K raw same as E00 (O20 sha==E20). TEXT 16K comp single el=77 (Q16, like E05 el=78/79). E01 ≈E00 on incompressible, ≈E05 on compressible. Pred Q16 NB=1 60%: PASS.
- Multi: C11 ZERO 50K ds [16385,32768,847] el [26,26,?]. C13 TEXT 50K same ds el [9300,18539,?]. R01 TEXT 100K [16385,32768,50847] el [9300,18539,28734]. R02 TEXT 200K [16385,32768,62448,62448,25951] el [9300,18539,35274,35275,14694]. R03/R04 ZERO same ds el 26. Content-blind ds PASS. B3/B4 same ds el differ 1B (HUFFMAN slice variance). Heads: B3 `01 f0 f3 00 00 0f 00 c0 89...` B4 `01 f0 f3 00 00 0f 00 c1 89...` (fo 35264 vs 35265).

## 5. E00-only +2..59 censuses (4x, all E00)
- E02..E59 (BASE+2..59 PRNG): 58/58 NB=1 raw ds=n enc=n+6 sha distinct (a5334327..c00cd325). Pred NB=2 FAIL (fallback, no split). O_raw=d trivial. Transcript cells.log:1..58.
- S02..S59 (2..59 PRNG): 58/58 NB=1 raw enc=n+6 (8..65B). Pred PASS. cells2.log:1..58.
- Z02..Z59 (2..59 RUN): 20 raw (2..21) + 38 comp (22..59, enc=23). Pred PASS. cells2.log:59..116.
- T02..T59 (C0c+2..59 TEXT, n=16387..16444): T02..T08 NB=1 (ds=n 16387..16393 el 9301/9303) + T09..T59 NB=2 (FB 16385 el 9300 identical sha 04df250b, SB raw ds=d-? SB ds=n-16385=9..59 el=ds+5). Split at d>=9 (n>=16394). Pred NB=2 all FAIL for T02..T08 (7/58). Overshoot tolerance +8. cells2.log:117..174.
All Decode+MOK. Bytes+transcript per cell in full.log/full2.log + work/*.enc.

## 6. Pred=meas scorecard (major)
- G1 determinism PASS (3/3 identical). G2 sumds/FF PASS 312/312. G3 MOK PASS 312/312.
- G4 E00 ds content-blind: PASS compressible (FB 16385 across 6 contents), N/A incompressible (no split). Partial.
- G5 FB≈16370..84: FAIL (meas 16385 for compressible; N/A incompressible).
- E-census NB=2/C0 const: FAIL (NB=1 raw). Root: S5.3-step4 fallback for incompressible (not in pred).
- O09..O11 identical: PASS (ds=n all). O13 larger: FAIL (raw same). O14 near: PASS (trivially raw). O20 near: PASS (identical raw).
- C02/C04 NB=1: PASS (55%/45% for C02, meas NB=1). C06 ds>C0: N/A (NB=1, no FB). C11/C12 same ds: FAIL (C11 split, C12 single — content affects NB via fallback, ds-blind only when split). C16 raw PASS. C17 comp PASS. C18 comp PASS. C19 comp FAIL (meas raw, threshold). C20 NB flip: FAIL (C0 wrong, NB=1).
- P01/P02/P07/P08 ds==C0: FAIL as stated (PRNG single, TEXT split 16385 — C0 redefined). P03/P04/P09/P10 multi: FAIL (PRNG single). P05/P06 boundary: FAIL (PRNG, no boundary).
- POST S58 PASS. Z58 PASS. T58: 51/58 PASS (T02..08 FAIL). Q20: 19/20 PASS (Q07 el -1 minor, Q18 raw vs 55/45 borderline PASS). R10: 8/10 PASS (R06/R08 split preds FAIL, tolerance found).
Overall: 312 cells meas, preds refined. Overshoot = +1 (FB) + tolerance +8 (single-block max) + SB +1 observed.

## 7. Evidence lines (values + bytes + transcript refs)
- E20: sel E00 n=16404 enc=16410 NB=1 R ds=16404 el=16409 sha=21518e5a mok=1. cells.log:19. work/E20.enc.
- O05: E00 n=16404 enc=49 NB=2 C ds=16385 el=26 bo=16 fo=16 fl=0009 tok=1 ln=5 lit=16385 dis=0 + C 19/22/0049. O_raw=+1. cells.log:63.
- O06: E00 comp FB el=16109 (margin 281 vs raw 16390) + R 19/24. sha=0fb551b1==Q19. cells.log:64.
- O16: E00 TEXT FB C 16385/9300/000a + R 19/24. sha=f013d8d1. cells.log:74. FB bytes base for Q01..Q08.
- C02: E05 ZERO NB=1 C ds=16404 el=26 fl=0009 lit=1 (vs E00 lit=16385). sha=64d24aeb. cells.log:80.
- C06: E05 TEXT NB=1 C 16404/78/0000 tok=2 ln=7 lit=42 dis=2. sha=80459d63. cells.log:84.
- Z21: raw 27B `00 15 00 00 00 41*21 ff` sha=080664af. Z22: comp 23B `01 16 00 00 00 0c 00 0c 00 41 c0 12 49 00 01 00 01 00 16 00 00 00 ff` sha=67bf664a. cells2.log:77..78.
- T08: NB=1 C ds=16393 el=9303 head `01 09 40 00 00 0f 00 4d 24...` len 9304. T09: NB=2 FB C ds=16385 el=9300 head `01 01 40 00 00 0f 00 4a 24...` foot `0a 00 01 00 05 00 01 40 00 00` + R 9/14. Split threshold n=16394. cells2.log:124..125.
- T09..T59 FB9300 identical True sha=04df250b (python memcmp). Transcript bash exec-6807.
- Q05 diff 9191/9300 vs O16, el same 9300. Q06 9221/9300. Q07 el=9299 diff 9259/9300. ds all 16385. Transcript exec-6807.
- R02: [16385/9300,32768/18539,62448/35274,62448/35275,25951/14694] foot lit==ds each. B3/B4 fo 35264/35265. Transcript exec-6808. cells2.log R02.
- R05: [16385/9300,32768/18539] exact. R06: [16385/9300,32769/18540] SB +1 absorbed (foot lit 0x8001). R07: [16385/9300] single. R08: [16386/9300] single (+1 tolerance). cells2.log R05..R08.
- Q18: raw single 16410 tag 0 (1K TEXT+15K PRNG). Q19: comp 16134 tag 1 (1K C0+15K PRNG). Trigger pair. Transcript exec-6808.
- All 312: mokP=1, perr=ok (grep counts exec-6806). Full bytes work/*.enc + full.log/full2.log hex heads.

## 8. Unresolved (explicit)
- U1: SB+ overshoot max. R06 shows +1 absorbed (32769). Max? Need bisection 32769..32776+ (TEXT) to find SB split threshold (analogous T-series for B2). Not run.
- U2: Bcap overshoot max. B3/B4 exact 62448 observed full, no +d test. Need 62448+d census (TEXT) for cap tolerance.
- U3: Comp-vs-raw exact margin rule. Q18 raw vs Q19 comp (margin 281B) brackets trigger, but exact threshold (头 compressibility vs tail) unfitted. Need head-size sweep (0..2K C0/TEXT head + PRNG rest) to fit margin==0 boundary. Not run.
- U4: T02..T08 el oscillation 9301/9303 non-mono. Cause HUFFMAN pad? Verified bytes differ, el pattern 9301,9301,9303,9303,9301,9303,9303 for n=16387..16393. No fit. Record only.
- U5: Q07 10B el=9299 (-1 vs 9/8B 9300). Why 10B saves 1B? HUFFMAN table edge? Single cell, no sweep. Record.
- U6: R02 B3/B4 el differ 1B same ds (slice variance). Expected HUFFMAN content variance, no predictor. Record.
- U7: E01 TEXT single-block el=77 vs E05 el=78/79 (Q16 vs C06). Level parse diff minimal on TEXT 16K. No fit (E01-slice belongs GAP-07-B8).
- U8: O05 SB comp (C0 tail 19B) vs O15 SB raw (ZERO+ABC tail 19B) vs T SB raw (TEXT tail). SB comp iff tail run-pure? Threshold for SB tail comp (19B run comp wins, 21B whole-input run raw loses due to whole-input fallback — different rules per-block vs whole-input). SB tail-size sweep (tail 2..60 run vs mixed) not run. Partially covered T (TEXT tails raw) + Z (whole-input runs), but SB-run-tail threshold open.

## 9. Files
- PREDICTIONS.md (pre-Phase1), POST-PREDICTIONS.md (pre-Phase2), harness.c, harness, driver.py, driver2.py, cells.log, cells2.log, full.log, full2.log, work/ (312×3 files), GAP07B6.md (this).
- Repro: `cc -O2 -o harness harness.c && python3 driver.py && python3 driver2.py` (cwd tmp/gap07b6). No other inputs. dlopen /usr/lib/libcompression.dylib only.
- Wall: 0 forbidden contacts. Reads: KICKOFF, 03 full, 02 lines 1..1001, 10 offset133/166 once, GAPTABLE, own files. No search/grep on LZMESH docs. No commits.
