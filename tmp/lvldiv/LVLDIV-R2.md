# LVLDIV-R2 — level-divergence root-cause verdict
date: 2026-09-17T02:30Z. track: cleanroom lvldiv-relaunch. wall: intact (see §0).
style: terse fragments. predictions: PREDICTIONS-R2.md (frozen 22:08:34, before runs 22:12:05).

## §0 wall / method / counts
- reads: KICKOFF; docs/03 full; docs/02 1-1001; docs/10 o133 l166 once; LVLPARITY.md only. no search/grep LZMESH. read_file offset+limit only there. prior tmp/lvldiv/* NOT read (names seen via ls only, no content).
- tool R2: own divprobe2.c (dlopen /usr/lib/libcompression.dylib, NULL scratch) + divparse2.py (S2/S3 block/token) + lldb own-harness Apple-TEXT-only. black-box + lldb dispatch. no disasm beyond lldb dis.
- cells: 46 (42 predicted + 4 post-hoc RP search hits). levels E00/E01/E05/E09 only. runs2.log: 184 data rows (46x4) + 3 GENFAIL history (CH fix, see §6). MOK 184/184 via E05 decode.
- search: 216 geometries x2 levels = 432 enc (SEARCH2.txt), 72 hits E01!=E05.
- lldb: 8 sessions (U01/U05 dispatch, D01/D05 mask, F01/F05 msh entry, M01/M05 level cmps). transcripts lldb2/LLDB2-*.txt.
- decode: every cell via 0xE05. MOK = declen==inlen && memcmp==0.

## §1 VERDICT — per-pair DIVERGENCE RULES (each: pred=meas + bytes + transcript)
### R01-FINDER E01-vs-E05 rep1+ reuse (pred P-R01-i ✓, mechanism pinned)
- rule: L1 single-hash + rep0-only misses recent[1..3]. L5 full 3rep+3hash reuses. triggers on multi-D cycles with distinct chunk content (≥3 chunks, ≥2 D, chunk ≤32, D ≥2x chunk). L1 recodes new-dist, L5 reuses rep1.
- RP-ALT-1 (256B, base128+8x16 alt D64/D128): E01 166 5887af53 tc4 dc4 (t2=2e new14) vs E05=E09 163 24613687 tc4 dc2 (t2=0f rep1 ESC). first-diff t2. -3B. runs2.log RP-ALT-1. DIVERGE2 RP-ALT-1 + §3.
- RP-ALT-2 (256B, alt D16/D64): E01 177 7a48f019 tc8 dc8 (all new) vs E05 163 e23a35b3 tc4 dc2 (t2..t3 rep1). first-diff t2. -14B. segment + reuse. runs2.log.
- RP-ALT-3 (192B, 4 chunks): E01 165 dd8acc29 vs E05 163 8d705b51. 3-way persists. runs2.log.
- minimal: 3 chunks/176B diverge (162 5aba9d93 vs 161 eccecd73, search2/min3.*), 2 chunks/160B identical (159 4a256370 both, RP-ALT-4). flip at nchunks 2→3. transcript runs2.log RP-ALT-4 + min3 one-off.
- lldb: msh_encode_buffer+368 cmp w5,#0x1 (E01 fast vs E05 full). +592 cmp #1 second site. LLDB2-M05.txt. dispatcher mask 0x223 {0,1,5,9} at +320..348 (LLDB2-D01/D05). shared msh entry 0x19630eb40, w5=level byte (1 vs 5). P-LL-1 distinct-addrs ✗ (shared entry, internal branch) — correction logged.
- pred: P-R01-i predicted rep1+ split on multi-D cycles ✓ (phenomenon), but FD-REP*/RD-R* geometries collapsed (periodic single-D, see §6). RP family (post-hoc search) pins trigger: D≥64 + chunk16, not D16/32+chunk32.

### R01-LAZY E01-vs-E05 p→p+1 switch (pred P-R01-ii ✓, cost bracket refined)
- rule: L1 keep-p always. L5 switches to p+1 when rival longer + cheaper (nearer D). lit+1, tc-1, dc-1/2. triggers on fork cells (rival +1..+6 longer, nearer D100 vs far D200/300). first-diff t1 (or t2 for terminator-merge).
- SH-T03-1 (400B, p20 D200 vs q25 D100 +5 nearer): E01 392 b5b15439 tc4 dc3 (t1=f2 new18) vs E05 389 6fdebdab tc3 dc1 (t1=c7 rep0 ESC). lit 355→356 (+1). -3B. runs2.log. DIVERGE2.
- SH-T03-3 (300B isolated p39 D120 vs q45 D80): E01 255 ec7c6b23 tc4 dc3 (t2=25 new5) vs E05 253 74f6f4ad tc3 dc2 (t2=c0 terminator). -2B. lldb primary (deterministic under lldb: f.E01 ec7c6b23 == enc2, f.E05 74f6f4ad == enc2). LLDB2-F01/F05.
- SH-C06-0 / CH-20-20 (tie 20v20 diff-D): E01 t1=f2 new18 vs E05 t1=c7 rep0. switch on tie (nearer wins). CH-20-20: 395 11b0e435 vs 394 9fc0e0bb. -1B. pred keep-p ✗ (tie switches when nearer).
- CH-20-21 (+1 nearer 20v21): 395 b21185f7 vs 393 739921ca. -2B. switch on +1 (pred keep ✗).
- CH-20-26 (+6 nearer 20v26): E01 495 7c6c4860 tc4 (t1=f2 new18, t2=25 new5) vs E05 493 eb38bf5b tc3 (t1=f8 new24). new→new switch (not rep). -2B.
- keep: CH-20-25 (+5 far 20v25 D100→D300): 496 identical both (far cost blocks). SH-T03-4 (>39 50v60): 429 identical (rule3 take-p). pred ✓.
- surprises: CH-20-28 (+8 nearer) identical 491 both (pred switch ✗). RD-T03 (39v45 D256/D100) identical 581 both (pred switch ✗, same lens as SH-T03-3 but different D/base — geometry confound, U2).
- lldb: same msh cmp #1 sites (+368/+592) gate lazy (fast skips +1/+2 eval). dispatcher w5=1 vs 5. LLDB2-U01/U05 (x5 0xe01/0xe05), LLDB2-D01/D05 (w26 0xe01/0xe05, w8 1/5 after sub #0xe00).

### R59 E05-vs-E09 dense-short-match (pred P-R59 ✓-with-extension to alpha-8)
- rule: identical except low-alpha random with dense short matches (alpha ≤8, len ≥512). L9 +1 full hashed search finds different short-match parse (fewer tokens, more lits, different dc). hash size same (<18 clamp), so search-depth, not table-size.
- RD-LIT08 (alpha-4 1024): E05 427 693b27cf tc243 dc229 lit56 vs E09 424 cfab86df tc221 dc208 lit86. -3B. first-diff off7 (foot). L9DIFF2.txt. 4-way with E00 304 / E01 370.
- SH-LIT-1 (a4 512): 250 fb2074a5 tc124 vs 251 320294a7 tc114. +1B worse. off5.
- SH-LIT-2 (a2 512): 170 45a80d88 tc67 dc56 vs 170 b8de3021 tc66 dc59. same len, diff bytes. off18.
- SH-LIT-3 (a8 1024): 551 609a6f8c tc242 vs 552 72cd7738 tc237. +1B. pred E05==E09 ✗ (extends to alpha-8).
- L9-A4-2048: 783 14200920 tc454 vs 772 c512cbad tc421. -11B.
- L9-A2-1024: 262 fb948b14 tc127 dc112 vs 265 847062d5 tc127 dc113. +3B worse, same tc diff dc.
- all other 40 cells E05==E09. headline 40/46.
- lldb: msh +608 cmp w5,#0x5 / +616 cmp #0x9 / +580 cmp #0x4 (L9 branch). LLDB2-M05.txt. ess 1388428 vs 8728460 (distinct tables), dss 65536 shared decoder.

### R00 E00-vs-rest literals-only (pred P-R00 ✓)
- rule: E00 no match finding (CMP tc=1 dc=0 litc==dec, else RAW). differs iff rest codes ≥1 real match. 40/46 differ (all except 6 all-RAW).
- e.g. RP-ALT-1: E00 262 RAW vs rest CMP. RD-LIT08: E00 304 tc1 vs rest multi-tc. SH-T03-1: E00 406 RAW vs rest CMP 392/389.
- lldb: msh +388 cmp w5,#0x0 (L0 branch). LLDB2-M05.txt. ess 323468 vs 1372044/1388428/8728460.
- all-RAW 6: L0-CTRL 70, RD-C06 646, SH-C06-1/2 306, SH-R05-0 206, SH-T03-2 406 (enc=in+6). MATRIX2.txt.

### R-GATE raw-fallback (pred P-GATE ~)
- single-short-match stays RAW when savings < overhead. 6 all-RAW above.
- SH-R05-1 (single 32B D32, in 200): E00 RAW 206 vs rest CMP 198 (saves 8B). pred all-RAW ✗ (flip ≤32 here, vs LVLPARITY (32,36] on larger dict — size-dependent, U).
- SH-C06-2 (single 20B): all-RAW 306 (20B insufficient). SH-R05-2 (4 gaps): CMP 311 (multi-match pays).

### R-MIN no 9-floor (pred P-MIN ✓)
- fresh mlen 6: SH-T03-1 E01 t2=24 new len4 → mlen6. fresh mlen 7: CH-20-26 E01 t2=25 new5 → mlen7. fresh mlen 5: SH-T03-3 E01 t2=25 new5 → mlen7? (len5 → mlen7). all <9 coded. DIVERGE2.txt.
- S3.9.c "never <9" falsified as universal (block-fallback confound, not parser floor).

### R-MONO ratio inversion (pred implicitly, meas ✓)
- low-alpha: E00 smallest (Huffman-only wins, matches cost). RD-LIT08 304<370<424<427. SH-LIT-1 175<204<250<251. L9-A4 561<685<772<783.
- structured: E00 largest (RAW or lit-only loses). RP-ALT-1 262>166>163. SH-T03-1 406>392>389.

## §2 replication scorecard (7 RD vs LVLPARITY anchors; inputs reconstructed, hex mismatch expected, cluster must match)
- RD-C06 pred 3-way, meas 1-way all-RAW 646. ✗ (fork too weak, raw gate). ref LVLP E01 630 / E05 626 CMP (ours RAW).
- RD-R02 pred 3-way, meas 2-way (E00 459 vs rest 97). ✗ (periodic collapse, single-D suffices, tc small). ref 464 dc9 vs 461 dc3 (ours 97 both, no split).
- RD-R03 pred 3-way, meas 2-way (412 vs 97). ✗ same.
- RD-R05 pred 3-way, meas 2-way (590 RAW vs 379 CMP). ✗ (all-D32 gaps, rep0 suffices).
- RD-R10 pred 3-way, meas 2-way (1419 vs 528). ✗.
- RD-T03 pred 3-way, meas 2-way (628 RAW vs 581 CMP identical). ✗ (kept p, no switch; same 39v45 as SH-T03-3 but D256/D100 vs D120/D80 — distance-cost confound).
- RD-LIT08 pred 4-way, meas 4-way (304/370/427/424). ✓ (only replicate hit; counts differ from ref 304/372/419/417 due to seed, but 4-way + E00 smallest + E05≠E09 holds).
- verdict: 1/7 exact-cluster. wall cause: generators not readable (LVLPARITY.md only), reconstructions guessed geometries. phenomena replicated via new families (RP fork/rep, SH/CH forks, LIT) — 15/46 E01≠E05, 6/46 E05≠E09.

## §3 block-parse ledger (first-diff + token decision; RAW/REPEAT shorts, HUFFMAN counts)
| cell | E01 len/fnv8/counts | E05 len/fnv8/counts | E09 | first-diff | decision |
|---|---|---|---|---|---|
| RP-ALT-1 | 166/5887af53 tc4 dc4 | 163/24613687 tc4 dc2 | == | t2: 2e new14 vs 0f rep1 ESC | finder rep1 reuse |
| RP-ALT-2 | 177/7a48f019 tc8 dc8 | 163/e23a35b3 tc4 dc2 | == | t2: 2f new15 vs 0f rep1 | finder + reseg (8→4 toks) |
| RP-ALT-3 | 165/dd8acc29 | 163/8d705b51 | == | (same family, t2 rep) | finder persists 4 chunks |
| SH-T03-1 | 392/b5b15439 tc4 dc3 | 389/6fdebdab tc3 dc1 | == | t1: f2 new18 vs c7 rep0 | lazy p→p+1 (lit+1, -1 tok) |
| SH-T03-3 | 255/ec7c6b23 tc4 dc3 | 253/74f6f4ad tc3 dc2 | == | t2: 25 new5 vs c0 term | lazy merge (skip short) |
| SH-C06-0 | 295/65ace6a8 tc3 dc2 | 294/d5750877 tc3 dc1 | == | t1: f2 new vs c7 rep0 | lazy tie-switch (nearer) |
| CH-20-20 | 395/11b0e435 tc3 dc2 | 394/9fc0e0bb tc3 dc1 | == | t1 f2→c7 | lazy tie-switch |
| CH-20-21 | 395/b21185f7 | 393/739921ca | == | t1 f2→c7 | lazy +1 switch |
| CH-20-26 | 495/7c6c4860 tc4 dc3 | 493/eb38bf5b tc3 dc2 | == | t1 f2(18)→f8(24) | lazy new→new (longer) |
| RD-LIT08 | 370/c047b521 tc82 | 427/693b27cf tc243 | !=424/cfab86df tc221 | off7 hdr | L9 dense-short (HUF, counts) |
| SH-LIT-1 | 204/f7afccc1 tc27 | 250/fb2074a5 tc124 | !=251 tc114 | off5 | L9 |
| L9-A4-2048 | 685/a5440fe7 tc200 | 783/14200920 tc454 | !=772 tc421 | off7 | L9 |
- full: DIVERGE2.txt (10 cells E01/E05), L9DIFF2.txt (6 cells E05/E09), MATRIX2.txt.
- E00 parses: CMP tc=1 dc=0 litc==dec where CMP (e.g. RD-LIT08 E00 304 tc1), else RAW. transcript runs2.log + divparse2.py.

## §4 minimal-shrink (smallest still-diverging per pair per family)
- finder alt (D64/D128, chunk16, base128): 2 chunks/160B identical (RP-ALT-4 159 both) → 3 chunks/176B diverge (162 vs 161, min3) → 4 chunks/192B diverge (RP-ALT-3 165 vs 163). minimal = 3 chunks / 176B.
- lazy fork (20v25 +5 nearer): SH-T03-1 400B diverge. shorter? SH-C06-1 300B (10v16) RAW (gate, no test). CH-20-21 400B diverge (+1). minimal unpinned below 400B (U).
- lazy tie (20v20 diff-D): CH-20-20 400B diverge, SH-C06-0 300B diverge. minimal ≤300B.
- lazy long (39v45): SH-T03-3 300B diverge (isolated). RD-T03 622B identical (distance confound — longer but no switch, so size not monotonic).
- L9 low-alpha: SH-LIT-1 a4 512B diverge (250 vs 251). smaller? not tested below 512 (U). alpha-8 1024B diverge (SH-LIT-3), so alpha threshold >8 (U).
- gate: single 20B RAW (SH-C06-2 300B all-RAW), single 32B CMP (SH-R05-1 200B 198 vs 206). flip ∈ (20,32] for small inputs (vs LVLPARITY (32,36] large — size-dependent).

## §5 lldb deciding site (own harness, Apple TEXT only)
- dispatcher: compression_encode_buffer 0x1963549d8 (this boot). x5 = level (0xe01 / 0xe05 at entry, LLDB2-U01/U05). w26 = level copy.
- mask: +320 sub w8,w26,#0xe00; +324 cmp w8,#0x9; +328..340 lsl+and #0x223 (=547, bits 0,1,5,9); +344 ccmp; +348 b.ne +560 (accept → msh). rejects 2,3,4,6,7,8 (enc 0). LLDB2-D01/D05. explains selector acceptance (LVLPARITY §2).
- msh entry: +560 and w5,w26,#0xff (level byte); +584 bl msh_encode_buffer 0x19630eb40 (shared E01/E05/E09, level param). LLDB2-F01/F05. P-LL-1 distinct-addrs falsified (shared, internal branches).
- level branches inside msh (LLDB2-M05, dis 400): +368 cmp w5,#0x1 (E01 fast vs lazy; csel hi); +388 cmp #0x0 (E00 lit-only); +580 cmp #0x4, +592 cmp #0x1, +608 cmp #0x5, +616 cmp #0x9 (L5 vs L9 paths, hash/search). E01-vs-E05 flips at +368/+592. E05-vs-E09 at +608/+616. E00 at +388.
- determinism under lldb: f.E01 ec7c6b23 == runs2.log SH-T03-3.E01, f.E05 74f6f4ad == runs2.log E05. d.E01 255 / d.E05 253 match. LLDB2-F01/F05 + runs2.log.
-образ: no ANS/backward cursor tested (P-LL-4 unrun — out of scope for lvldiv, carry LVLPARITY forward-Huffman inference from block-parse).

## §6 predictions scorecard (42 predicted; RP 4 post-hoc excluded)
- exact-cluster 17/42: RD-LIT08, SH-R02-0, SH-R03-0, SH-R10-0, SH-T03-1/3/4, SH-R05-0, SH-LIT-1/2, FD-REP0, FD-NEW, CH-20-25/26, L9-A4/A2, L0-CTRL.
- partial 2/42: SH-T03-2 (pred 2-way, meas 1-way all-RAW — rest-identical holds, gate), SH-C06-2 (same).
- fail 23/42 systematic: rep periodic collapse (RD-R02/03, SH-R02-1/2, SH-R03-1/2, SH-R10-1/2, FD-REP1/2/3 — chunk32/base64 alt collapses to single-D, need chunk16/D≥64 per SEARCH2); raw-swallowing (RD-C06, SH-C06-1 — fork too weak); chooser (SH-C06-0/CH-20-20/21 tie/+1 switched not keep; CH-20-28 +8 kept not switch; RD-T03 kept); SH-LIT-3 alpha-8 L9 split (pred none); SH-R05-1 single-32 CMP (pred RAW); SH-R05-2 multi-gap identical (all-D32 rep0).
- rule-level: P-R01 finder ✓ (phenomenon, new geometry), P-R01 lazy ✓ (bracket refined: switch +1/+5/+6 nearer + tie-nearer, keep +5 far + >39), P-R59 ✓-with-extension (alpha-8 too), P-R00 ✓, P-GATE ~ (threshold size-dependent), P-MIN ✓, P-BE untested (no BE cells R2 — carry LVLP X-BE7/8 identical).
- GENFAIL history: CH-20-25/26/28 p_src/q_src neg (D300 > p260). fixed base300 total500 (divrun2.py FIX R2). runs2.log retains 3 GENFAIL + 12 fixed rows. inlen 400→500 for those 3 (fork same).

## §7 decode/MOK
- 184/184 MOK (46x4, E05 decode). runs2.log col6 all 1 (excl header/GENFAIL). fnv_in==fnv_dec all rows.
- empty: none (all cells non-empty, smallest L0-CTRL 64B). no cap artifact.
- rejected levels: none tested R2 (E02-04 etc. carried from LVLPARITY 384/384 zeros + lldb mask 0x223).

## §8 evidence transcripts (all under tmp/lvldiv/)
- T-PRED: PREDICTIONS-R2.md (8993B, 22:08:34, before runs 22:12:05 — stat in §0 method + runs2.console.log).
- T-RUNS: runs2.log (184 data + 3 GENFAIL + header, 22:12:05..22:14). runs2.console.log (stdout). MATRIX2.txt (46 clusters). SEARCH2.txt (216 trials, 72 hits). search2/HIT-*.bin (72 inputs) + min3.* (minimal 3-chunk).
- T-PARSE: DIVERGE2.txt (10 cells E01/E05 full parses + tokens), L9DIFF2.txt (6 cells E05/E09 counts + first-diff), divparse2.py (tool).
- T-LLDB: lldb2/LLDB2-U01/U05 (entry x5, dis), LLDB2-D01/D05 (mask w26/w8), LLDB2-F01/F05 (msh entry, determinism fnv), LLDB2-M01/M05 (level cmps), lldb2/*.cmds (scripts), lldb2/*.enc/*.dec (outputs, fnv match).
- T-SCRATCH: ess/dss via divprobe2 scratch (E00 323468/65536, E01 1372044/65536, E05 1388428/65536, E09 8728460/65536, E02 0/0) — console log 22:11:53 + CHECKPOINT-R2-runs1.done.
- T-TOOLS: divprobe2.c/.2 (harness src/bin, rebuilt 22:11:53), divrun2.py (42 gens + FIX), divrun2_rp.py (4 RP), divsearch2.py, divparse2.py.
- T-CHECK: CHECKPOINT-R2-runs1.done, CHECKPOINT-R2-lldb.done.
- headline rows (runs2.log verbatim fnv16, mok1, fnv_in==fnv_dec):
  - RP-ALT-1: E01 166 5887af53… / E05 163 24613687… (3-way)
  - SH-T03-3: E01 255 ec7c6b23e4f860f1 / E05 253 74f6f4ad75122f19
  - CH-20-26: E01 495 7c6c4860057b9db3 / E05 493 eb38bf5bce0bf7c3
  - RD-LIT08: E00 304 4b74e5fe… / E01 370 c047b521… / E05 427 693b27cf… / E09 424 cfab86df…
  - L9-A4-2048: E05 783 14200920… / E09 772 c512cbad…

## §9 unresolved
- U1 L9 alpha/len boundary: alpha-8 1024 diverges (new). alpha-16? len floor below 512? short-match density metric? needs sweep (alpha 8/16/32 x len 256/512/1024).
- U2 lazy flip inconsistency: RD-T03 (39v45 D256/D100, 622B) keeps, SH-T03-3 (39v45 D120/D80, 300B) switches. CH-20-28 (+8 nearer) keeps, CH-20-26 (+6) switches. cost model (+5,4x,+4,+8 per S5.8.a) unpinned; distance-cost + length interaction confounded. needs same-D fork ladder (+1..+8, fixed D100) + same-lens distance ladder (D50..D500).
- U3 S3.9.c −3B-at-9 cell: still unreproduced (our single-32 CMP, no step). their geometry unknown.
- U4 backext cap-7: not retested R2 (no BE cells). carry LVLPARITY X-BE7/8 identical (7/8 absorbed).
- U5 R-03 lazy-loses (+2B worse on E05): not replicated (our RD-R03 identical). cost-model quirk, single LVLP case.
- U6 hash_bits size-dependence (S5.7.d): untested (all ≤2048B, same hash_bits). needs large-file (≥256KB, hash_bits steps) L5-vs-L9 differential.
- U7 multi-block splits: all R2 cells single-block (largest 1568B in, 1419B enc). split parity untested (carry LVLPARITY D-07 same-split single case).
- U8 HUFFMAN token content: shorts unavailable for HUF token streams (RD-LIT08 etc., no lane reader). counts + first-diff only. need lane reader for full token diff on L9 cells.
- U9 periodic-collapse rule: chunk32/base64/D16-32 alts collapse (single-D). exact condition (chunk vs D vs base distinctness) unpinned. SEARCH2 grid suggests chunk16 + D≥64 robust, but boundary not swept.
- U10 CH GENFAIL inlen change: 3 cells 400→500B (fix). fork same, but size differs from pred (minor).

## §10 spec-contrast notes (for spec-side, not claims)
- S5.7 selector set {0,1,5,9}: CONFIRMED + MECHANISM (lldb mask 0x223 bits 0,1,5,9 at dispatcher +320..348).
- S5.7.b grammar-shared: CONFIRMED (184/184 E05 decode all levels).
- S5.7.c L0-lit-only / L1-nolazy-fast / L5-lazy / L9-+1search: BEHAVIORALLY CONSISTENT + LDBGROUNDED (msh cmp w5 #0 +388, #1 +368/+592, #5/#9 +608/+616; shared msh_encode_buffer 0x19630eb40, w5 param — refines "distinct paths" to "shared entry, internal branches").
- S5.7.d hash_bits size-dependence: UNTESTED (U6).
- S5.8 shape (rep-take, >39 take, backext, +1/+2 eval): rule3 CONFIRMED (SH-T03-4 identical 429 both); rep-take PARTIAL (C-06-style reseg not replicated, but RP rep1+ confirms finder part); backext UNCONFIRMED R2 (U4); +1 eval CONFIRMED (lazy switches) but constants unpinned (U2); L9 +1-full-search CONSISTENT (L9 splits, hash same).
- S3.9.c encoder-min-9: MECHANISM FALSIFIED (fresh 6/7 coded, §1 R-MIN).
- KICKOFF monotonic ratios: HOLDS structured, INVERTS low-alpha (R-MONO, E00 smallest).
