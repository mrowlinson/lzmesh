# LEVELPARSE — L1/L5/L9 parse-decision probing (clean-room)

Wall: KICKOFF-CLEANROOM + 03-full + 02:1-1001 + 10:133-298 only. No search/grep LZMESH docs. No LZMESH writes. WEB none.
Dir: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse/ only. All source here, own code.
Style: terse fragments, numbers first. Tags: MEASURED / INFERRED+chain / APPLE-DOC. SYMBOL none (no binary reads).

## 0. Method (own tools)

- enc_probe.c: own C harness, compression_encode_buffer/decode_buffer, selectors 0xE00/0xE01/0xE05/0xE09. Framing walk own impl (tag 00->5+u32, 01->u16[7]+10, FF end, else reject). Prints footer (flags/modes/counts), byte_region, bitstream len. Build: xcrun clang -O2 -lcompression. [MEASURED]
- parse_raw.py: own parser, RAW(0)/REPEAT(1) only, HUFFMAN->skip. Token grammar S3.9, decode_len S3.10, dist S3.11, recent S3.12, first-byte S4.1 (all from allowed 02 window). Replay byte-by-byte, recent MTF, clamped to dec_size (terminator truncation). [MEASURED]
- suffix_reader.py: own lane-index S3.3 + suffix S3.11/S3.5.b for RAW-only + bitstream>0. Lane payload = suffix LSB-first + stop-bit 1 + zero pad (measured, not S5.6.b zero-pad). Overread-safe field loads (tiny bitstreams). [MEASURED]
- trap scripts: trap_gen.py, paired.py, batch_traps.py, rep_test.py, rep0_short.py, rep1_short.py, short_test.py, hash_test.py, fuzz_miss.py, fuzz_l9.py, fuzz_l9_short.py, rep0_vs_hash.py, plus1_trap.py, far_test.py, large_fuzz.py, prefix_size.py. All deterministic seeds. [MEASURED]

## 1. Framing walk verify (own)

- 44/44 exact: 11 inputs x 4 selectors. sum_raw==in, END trailing 0, decode match=1. Log: framing_verify.txt. [MEASURED]
- Inputs: empty 0, a1 1, a2 2, run21 21, run22 22, run100 100, text1k 1000, zeros64k 65536, rand4k 4096, per8_10k 10000, mixed20k 16000.
- Degenerate exact: 0->`ff` len1; `A`->`00 01 00 00 00 41 ff` len7; `AB` len8. Matches S2.7. [MEASURED]
- Run threshold: 21 stored (RAW), 22 compressed (COMP). Matches 03 §7.8 prediction 21/22. [MEASURED]
- dec_scratch 65536 all levels. enc_scratch: E00 323468, E01 1372044, E05 1388428, E09 8728460. [MEASURED]
- E09-E05 = 7340032 = (2^21-2^18)*4 = (2097152-262144)*4. Hash tables 2^18 vs 2^21 x u32. [INFERRED: scratch diff + S5.7.c table sizes; chain: diff exact, entry width 4 from u32 distances]
- E05-E01 = 16384 = 2^14. Extra L5 state vs L1 (2 hash tables? lazy state?). Unresolved, see §6. [MEASURED diff, INFERRED cause OPEN]
- E00 323468 small (no hash, literals-only). Consistent L0 no-match. [INFERRED+chain]

## 2. Parser verify (own replay exact)

- run100 E05: tc1 lc1 litc1 dc0 m1110 bs0. toks `07`. t0 lit0 mlen99 dist1 rep0. out 1->100. VERIFY equal True. [MEASURED]
- per8_10k E01: tc1 lc6 litc8 dc1 m0101 bs0. tok `ff`, lens `04 ff e7 26 00 00`, dsym `07`. t0 lit7 mlen9992 dist8 new. out 1->10000. VERIFY True. [MEASURED]
- text1k E05: tc2 lc7 litc42 dc2 m0000 bs6. toks `e1 ff`, dsyms `16 14`, dists [31,45]. t0 lit31 mlen3 dist31; t1 lit10 mlen955 dist45. VERIFY True. Lanes: bs `04 06 03 00 00 08`, idxbits1, fields [1,1,0..], lane0 `04` suffix0 stop1, lane1 `06` suffix2 stop1. [MEASURED]
- text1k E01: tc1 lc6 litc45 dc1 m0101 bs5. tok `ff`, dsym `14`, dist 45. VERIFY True. [MEASURED]
- mixed20k E05: tc3 lc16 litc5013 dc1 m0001 bs5. toks `ff 4f c0`, dists [12]. t0 lit11 mlen5988 dist12 new; t1 lit1 mlen4999 dist1 rep1; t2 lit5000 mlen2 dist1 rep0 trunc0/2. VERIFY True. [MEASURED]
- mixed20k E01: tc3 lc16 litc5013 dc2 m0000 bs5. toks `ff 7f c0`, dsyms `0b 00`, dists [12,1]. t1 new (dist1) vs E05 rep1. Same lit/mlen/dist value, different coding. First rep-slot evidence, see §4. [MEASURED]
- Terminator: last token c0 lit5000 mlen2 rep0 trunc0/2 (match clamped to dec_size). Rule: block copies clamped to block_start+dec_size, not only caller cap (S4.4.b underspecified). Without clamp: 16002 vs dec16000. With clamp: exact. Applies e00 too (15999+2->16000). [MEASURED, INFERRED clamp rule]
- Stop-bit: lanes 0x02 (sb1 suffix0), 0x04/0x06 (sb2 suffix0/2) all have bit[sb]=1, rest 0. Payload = suffix + 1 + zeros. S5.6.b zero-pad FALSE for suffix lanes. Verified 0x79/`18` 12-bit case: suffix2169 dist50120, bit12=1 rest0. [MEASURED]
- C13 after literals (not before): per8 dist8 outlen1->8, check post-lit. [MEASURED]

## 3. Task1 L1 no-lazy (p 9@far vs q 60@near)

Hypothesis S5.7.c: L1 no lazy (takes p), L5 lazy (defers to p+1). [APPLE-DOC lazy parser exists (kickoff/02 S3 frame); S5.7.c split L1/L5 UNPROVEN, tested here]

Trap shape (paired, common prefix to p+9):
- anchor300 (`ANCHOR123456`x) + prefix200 rand + F9 (X+pat[:8]) + gap1 + N60 (pat) + gap2 + T (X+pat[:qlen]) + suffix40.
- p at len(base), Pp. Fpos 500, Npos 500+9+gap1. p-F dist, q-N dist. p 9@far, q qlen@near.
- Ctrl: T_ctrl = X+pat[:8]+div (q limited 8, p best). Trap: T=X+pat[:qlen] (q long).
- 13/15 clean: L1 takes p (9@far) + remainder (qlen-8@near), L5/L9 defer (1 extra lit, qlen@near). L1 ctrl takes p (proves L1 finds p; trap defer absence = no-lazy, not miss). All RAW-only, VERIFY True. Log: batch_traps.log.

13 clean (L1 trap p9 + rem, L5 trap q, all ctrl p9):
1. T1-s10 q60 gap20-20 p609: L1 [(11,288,12),(229,8,28),(72,9,109),(0,52,81),(40,2,81)] L5 [(11,288,12),(229,8,28),(73,60,81),(40,2,81)] enc400/398. Ctrl all [(72,9,109),(92,2,109)] enc448. [MEASURED]
2. T1-s11 same numbers, different bytes. [MEASURED]
3. T1-s12 same. [MEASURED]
4. T1-s13 same. [MEASURED]
5. T1-s14 same. [MEASURED]
6. T1-s15 same. [MEASURED]
7. T1-s16 same. [MEASURED]
8. T1-s17 same. [MEASURED]
9. T1-s18 same. [MEASURED]
10. T1-s19 same. [MEASURED]
11. T2-qlen20-s30: L1 [(72,9,109),(0,12,81)] L5 [(73,20,81)] enc399/397. q20 (11 longer) still defers L5. Threshold low. [MEASURED]
12. T2-qlen100-s32 plen100 p649: L1 [(112,9,149),(0,92,121)] L5 [(113,100,121)] enc440/438. [MEASURED]
13. T3-gap10-50-s41: L1 [(102,9,129),(0,52,111)] L5 [(103,60,111)] enc420/418. [MEASURED]

2 OPEN (not clean):
- T2-qlen40-s31: all take (72,41,81) trap (p extended 41@81, not 9@109). Cause: gap1 last byte == X (1/256 accident), p matches gap1_last+N[:40] len41. Trap invalid (p best, no lazy expected). [MEASURED, INFERRED accident]
- T3-gap50-10-s40 (+4 seeds 50-53 same): all take p9+52 (L5 no defer). gap1=50 gap2=10 geometry systematic, not random (5/5 same). Boundary mapped seed60: gap1 40,42,44,45,46,47 defer True; 48 False; 49 True; 50 False. Non-monotonic (48F/49T/50F). Not distance-cost (p129 sb4 vs 139 sb4 same; q71/81 sb3 same). Not backward-ext (bytes before differ). Hypothesis: hash collision at p+1 (single probe returns short, full should return long but L5 also takes p -> L5 +1 probe misses q? Or L5 main misses q? Unresolved). See §6. [MEASURED, OPEN]

Verdict Task1: L1 no-lazy CONFIRMED (13 paired traps, L1 takes p 9@far while L5 defers to 20-100@near, L1 finds p in ctrl). L5 lazy CONFIRMED (defers, +1 lit). L9 same as L5 in all 15 (no +1 diff here). [MEASURED]

## 4. Task2 L1 fast path (rep0 2B? single hash?)

### 4a. Rep0 2-byte check

- rep0_short 2..8 @20: L1 and L5 both find all as rep0 (new0 rep0). 2@20 tok `c0`, 3 `c1`, 4 `c2`, 5 `c3`, 6 `c4`, 7 `c5`, 8 `c6`. E.g., mlen2: L1/L5 [(13,286,14),(20,20,20),(30,2,20 rep0),(50,2,20 term)]. Log: rep0_short.log. [MEASURED]
- rep0_vs_hash (rep0 2@24 vs hash 20@50, 3 seeds): all take rep0 2 first, then 18@50 remainder. E.g., s800: [(70,2,24 rep0),(0,18,50 new)]. Rep-first priority both levels. Consistent S5.8 step1 rep taken as-is. [MEASURED]
- Verdict: L1 checks rep0 2-byte CONFIRMED (takes 2@20 rep0). Not L1-specific (L5 same). No evidence L1 prioritizes rep0 differently from L5 (both rep-first). [MEASURED]

### 4b. Single-hash limitation (which matches L1 misses)

Hash (new) min length:
- short_test dist60: mlen2 neither; 3,4,5 L1 miss / L5 find (3@60 tok `e1`? actually `225`? log: 3@60 `225`? 4 `226`,5 `227`); 6+ both find (6 `228`,7 `229`,8 `230`,9 `231`,10 `232`,12 `234`). Dist30 same: 4,5 miss/find; 6+ both. Log: short_thresh.log. [MEASURED]
- Fuzz wild: s1018 L5 5@481 (L1 88 lits term); s1021 L5 4@178 (L1 445 lits vs 441+4); s1022 L5 5@545 + 2@545 rep0 (L1 547 lits). Log: fuzz_miss.log. [MEASURED]
- Verdict: L1 hash min 6, L5 hash min 3. L1 misses 3,4,5-byte hash matches L5 finds. Characterize: short (3-5) new-distance matches. [MEASURED]
- Contradiction note: S3.9.c claims encoder min useful 9, never fresh <9, hashes 8B words, sharp step L9. Our data: both take 6,7,8 fresh (short_test 6,7,8@60/30); trap1 8@28 fresh. Either S3.9.c distance-cost-dependent (near cheap 6+ pays, far expensive needs 9+) or FALSE. OPEN, see §6. L5 3-byte also contradicts 8B-word-only (three hashes include short, e.g., 3/4B?). [MEASURED vs S3.9.c, INFERRED cost-dependence OPEN]

Rep slots:
- REP0 (12@12 rep0): both rep0. [(30,12,12 rep0)]. [MEASURED]
- REP1 (15@30): L1 new (dc6, dists [..,30 new]), L5 rep1 (dc5, `cf`? actually `207`? tok `cf`? log: L1 `237` new vs L5 `207` rep1). Recent before [12,30,50,70]? Actually [12,30,50,70]? After t0-4 [12,30,50,70]? Target rep1=30. L1 codes new, L5 rep1. Log: rep_slots.log. [MEASURED]
- REP2 (15@50): L1 (30,8,38 new)+(0,7,50 new) split (misses 15, finds 8 accidental +7 remainder); L5 (30,15,50 rep2 `d7`? `215`?). L1 not only miscodes but misses length (8+7 vs 15). [MEASURED]
- REP3 (4,8,15,25,40 @70): both new at all lengths (4 `226` new, 8 `230`, 15 `237`, 25 `247`, 40 `255`). Neither finds rep3 as rep, even 40-byte. mlen4: L1 misses (no 4@70), L5 finds as new (hash, not rep). [MEASURED]
- rep1_short 2..12 @40: mlen2 both miss; 3 L1 miss / L5 new (hash, 3@40 new `225`); 4,5 L1 miss / L5 rep1 (4 `ca`? `202` rep1, 5 `203`); 6+ L1 new / L5 rep1 (6 `228` new vs `204` rep1, 8 `230` vs `206`, 12 `234` vs `207`). So rep1 as rep min 4 (L5); 3 via hash. L1 rep1 never as rep (6+ via hash new). Log: rep1_short.log. [MEASURED]
- Verdict: L1 checks rep0 only (2+ rep). L5 checks rep0 (2+ rep), rep1/2 (4+ rep, 3 via hash new), not rep3 (even 40 new). "Three rep slots" = 0,1,2 (not 0-3). Neither checks rep3. [MEASURED, INFERRED slot count 3=0/1/2]
- mixed20k confirm: L1 tok1 `7f` new dist1 vs L5 `4f` rep1 dist1 (same lit1 mlen4999 dist1 value, different coding). Recent [12,1,1,1], d1 in rep1. [MEASURED]

Candidate selection (same p, recent short vs far long, same 8B prefix):
- Controlled hash_test (10@25 recent vs 30@120 far, same 8B): all take recent 10@25 + remainder 20@120. No L1/L5 diff (both most-recent). 5 tests same. Log: hash_cand.log. [MEASURED]
- Wild s1025: L1 (84,6,90)+(0,16,451) vs L5 (84,22,451). Same p, L1 recent short 6@90, L5 far long 22@451. Single (most-recent) vs triple (best?) differ once. Not reproduced controlled. OPEN, see §6. [MEASURED]

Verdict Task2: rep0 2B CONFIRMED (both). Single-hash limitation CONFIRMED: L1 hash min6 vs L5 min3 (misses 3-5 new); L1 rep0-only vs L5 rep0/1/2 (misses rep1/2 as rep, codes 6+ as new or splits; rep3 neither). Exact "three hashes" count unproven (only >1, min3 vs min6). [MEASURED, count 3 OPEN]

## 5. Task3 L9 vs L5 (+1 full? table size?)

### 5a. +1 full-search (L9 full at p+1 vs L5 single probe)

- fuzz_l9 60 seeds 800B random+copies 9-30: 0/60 bytes-diff (all SAME). Log: fuzz_l9.log. [MEASURED]
- fuzz_l9_short 80 seeds 700B copies 3-10: 0/80 diff (no output, DIFFS []). Log: fuzz_l9_short.log (11B). [MEASURED]
- large long-copy 20/50/100KB 5x2000: 0/6 diff (all same bytes; HUFFMAN lengths in most, parse skip). Log: large_fuzz.log (partial). [MEASURED]
- far-match 50KB-5MB (120-500B pat at 50K-5M dist): 0/10+ diff (all same; both find 117-459@50K-5M up to 5MB, both miss 120@600K once? Actually 600K both miss raw; 350K both miss raw once, non-monotonic block economics, not level). Logs: far_table.log + §5b. [MEASURED]
- plus1 targeted p9@2000 vs q5@30 (3 seeds), p9 vs q4, p8 vs q5, p6 vs q5 (3 seeds): L5/L9 identical in all (take p 9/8/6@far, not q 5/4@near; q shorter never beats p by penalty). E.g., s9000 L5/L9 [(2071,5,1970 N-F),(24,9,2000 p)] (5@1970 is N-F, not q-N). Log: plus1.log. [MEASURED]
- Lazy traps §3: L9 same as L5 in all 15 (13 defer, 2 take p). No +1 diff. [MEASURED]
- Verdict: +1 full-search NO EVIDENCE. 0 decision diffs in 150+ fuzz + 9 targeted. Either +1 single suffices (short q 3-5 never beats p by +4 penalty, so full finds but still takes p) or clause unproven. OPEN. [MEASURED absence, INFERRED penalty explanation OPEN]

### 5b. Hash-table-size (2^18 vs 2^21, hash_bits steps)

- enc_scratch: E05 1388428, E09 8728460, diff 7340032 = (2^21-2^18)*4 exact. Table entries u32, sizes 262144 vs 2097152. [MEASURED sizes, INFERRED table geometry]
- Prefix-causality breaking (rand alpha8, same prefix, total+1):
  - L9-only steps (L5 clamp18 stable, L9 18->19/19->20/20->21):
    - 16382->16383: L5 first SAME (9458, 4526B identical, enc7808/7808). L9 first DIFF (9983 vs 9993 dec, 4720 vs 4725B, enc7738 vs 7704 diff34). 1B suffix changes first block 9KB earlier. [MEASURED]
    - 32766->32767: L5 SAME (9458). L9 DIFF (9993 vs 9996 dec, same len4725 bytes differ at1: 09 vs 0c, enc15199 vs 15206). [MEASURED]
    - 65534->65535: L5 SAME (9458). L9 DIFF (dec same 9996, len4725 vs 4726 content diff, enc29781 vs 29756 diff25). [MEASURED]
  - Controls within-step (neither changes):
    - 16384->16385: L5 SAME, L9 SAME (9993). [MEASURED]
    - 40000->40001: L5 SAME, L9 SAME. [MEASURED]
  - L1 (clamp18 like L5): 16382/16383 SAME, 32766/32767 SAME (True). [MEASURED]
  - L0 (no hash): 16382/16383 single-block trivial diff (size field), 32766/32767 SAME. No hash effect. [MEASURED]
  - Logs: prefix_size.log + §5b scans. [MEASURED]
- Formula S5.7.d hash_bits=floor(log2(size+1))+5 clamp18/21: matches 3 L9-only steps (18->19 at 16383, 19->20 at 32767, 20->21 at 65535) + 2 within-step stabilities + L1/L5 stability. 8190->8191 both-change step single-block trivial (dec differs, cannot test content). Larger >131070 both clamped stable (40000 stable; 1-5MB far same). [MEASURED 5 steps, INFERRED formula holds]
- Far-match retention to 5MB: both find 279@1M, 293@2M, 459@5M (partial 279/293/459 of 300/500 pat? 1M 279/300, 2M 293/300, 5M 459/500; suffix/trunc? VERIFY True, so 279/293/459 correct lengths? Pat 300/500 but found 279/293/459 short? Possibly pat internal divergence? Both same, no level diff). No table-size miss (both find despite 5M hashes in 262K table avg chain19). Larger table = speed, not correctness (chains searched deeply). [MEASURED]
- Verdict: hash-table-size behavioral difference CONFIRMED via size-dependent bytes (L9 breaks prefix-causality at hash steps, L5 stable). Table sizes 2^18/2^21 CONFIRMED via scratch math. hash_bits formula SUPPORTED (3 steps + controls). No miss/find divergence (both find to 5M). S5.7.d caution CONFIRMED (L9 prefix bytes depend on total size). [MEASURED + INFERRED]

## 6. Unresolved (OPEN with data)

1. Gap1 48F/49T/50F non-monotonic L5 defer (Task1 T3). 5/5 gap50-10 no-defer (all levels take p9), gap40/42/44/45/46/47 defer, 48 no, 49 yes, 50 no. Same p9/q60 shape, p129-139 sb4, q71/81 sb3. Not cost, not backward-ext, not random (systematic per geometry). Hypothesis: hash collision at p+1 (q hash chain returns short recent vs far long depending on gap bytes?). Data: batch_traps.log T3 + gap scans §3. Need hash-function RE (outside parse-decision scope). OPEN. [MEASURED]
2. S3.9.c min9 vs measured min6/3. S3.9.c (allowed 02): min useful 9, never fresh <9, hashes 8B, sharp step L9. Measured: L1 fresh 6,7,8@30/60; L5 fresh 3,4,5@30/60; trap1 8@28 fresh. Hypothesis: cost-dependent (near cheap 3/6+ pays, far expensive needs 9+). S3.9.c test distance unknown (likely far). Need far short-test (dist 5K+ lengths 3-9) to map threshold vs dist. OPEN. [MEASURED contradiction, INFERRED cost-dependence]
3. L1/L5 same-p candidate selection (seed1025 6@90 vs 22@451). 1 wild diff (L1 recent short, L5 far long same p), controlled hash_test (10@25 vs 30@120 same 8B) 0/5 diff (both recent). When does triple return best vs most-recent? Need more wild + controlled with 6B prefix (L1 min) vs 8B. OPEN. [MEASURED]
4. +1 full-search zero evidence (Task3a). 0/150+ diffs. Either penalty (+4) makes short q (3-5, where single misses) never beat p, or L5 +1 probe also full (S5.7.c wrong), or trap geometry wrong (need q 6-8 where single returns short recent vs full far long? But main also most-recent, so +1 same). Need S5.8 cost/penalty mapping to design winning short q, or accept clause unproven. OPEN. [MEASURED absence]
5. E05-E01 16384 (2^14) extra state. L5 vs L1 scratch diff 16KB. Two extra hash tables? 2x8KB = 2x2^13? Hash tables 2^18 x? No (2^18*4=1MB, not 8KB). Lazy state? Rep chains? Need scratch layout (outside black-box). OPEN. [MEASURED diff]
6. Rep3 never rep (even 40@70 new both). Four recents exist (S3.12), three checked (0,1,2). Why maintain 4th if never coded as rep? Possibly 4th used for +1/+2 rep0 lookahead after shifts? Or rep3 checked with longer min (>40? Test 100+?). Tested to 40, all new. Need 100+ rep3 test. OPEN. [MEASURED to 40]
7. L0 ratio 0.53 English (S5.7.c L0 row) not measured (no English corpus test). L0 literals-only confirmed (mixed/run), ratio untested. Trivial to test (English text file, E00 ratio). OPEN (not run). [APPLE-DOC? No, S5.7.c UNPROVEN, OPEN]
8. Exact "three hashes" count (L5) / "single hash" (L1 + L5+1). Proved >1 vs 1 via min lengths (3 vs 6) and rep coverage, but count 3 not proven (could be 2). Need hash-function RE (different lengths? seeds?) to count. OPEN. [MEASURED >1, count INFERRED OPEN]
9. Far 350K both-miss raw vs 400K both-find (non-monotonic block economics, not level). 350K pat200+filler+pat+suffix single raw (no COMP), 400K COMP 197@400K. Same shape, different totals, both levels same. Cause: block splitting/budget (first block boundaries) vs hash miss? Both levels same, so not level diff, but block-economics understanding incomplete. Data: §5b scans. OPEN (block-split scope, not parse-decision). [MEASURED]

## 7. Verdicts S5.7.c (UNPROVEN -> tested)

- L0 no-match, literals-only, budget-cut: SUPPORTED (e00 mixed tc1 litc16000, run tc1 litc100 REPEAT, per8 tc1 litc10000; no matches found where L1/5/9 find). Ratio 0.53 OPEN (§6.7). [MEASURED]
- L1 fast rep0-2B + single hash, no lazy: CONFIRMED. rep0-2B takes 2@20 (also L5). Single hash min6 (misses 3-5 new L5 finds) + rep0-only (misses rep1/2 as rep). No lazy 13 paired traps (takes p9@far vs L5 q20-100@near). [MEASURED]
- L5 full 3rep+3hash + lazy, table 2^18: CONFIRMED except count 3. Rep 0/1/2 (not 3). Hash min3 (finds 3-5 L1 misses). Lazy defers 13 traps. Table 2^18 via scratch (E05 1388428) + stability at L9 steps. Count "3 hashes" OPEN (§6.8, only >1 proven). [MEASURED]
- L9 as L5 + full at +1 + table 2^21: SPLIT. +1 full NO EVIDENCE (0/150+, OPEN §6.4). Table 2^21 CONFIRMED (scratch 8728460 diff exact + prefix breaking 3 steps + controls). hash_bits formula SUPPORTED (S5.7.d). [MEASURED]
- S5.7.d size-dependence caution: CONFIRMED for L9 (first block differs by 1B suffix 9KB earlier at 3 steps), HOLDS (stable) for L1/L5 at those steps and within-step for all. Prefix-causality S2.9.b HOLDS within hash step, BREAKS across steps for L9 (and presumably L1/L5 at their steps <16K, single-block trivial, token-level untested). [MEASURED]

## 8. Files (this dir only)

- enc_probe.c, enc_probe (own harness). framing_verify.txt (44/44). [MEASURED]
- parse_raw.py, suffix_reader.py, probe_index.py (own parser). [MEASURED]
- batch_traps.log (13 clean +2 OPEN), paired.py, batch_traps.py, trap_gen.py. [MEASURED]
- rep_slots.log, rep0_short.log, rep1_short.log, rep0_vs_hash.log, short_thresh.log, hash_cand.log, fuzz_miss.log. [MEASURED]
- fuzz_l9.log (0/60), fuzz_l9_short.log (0/80), large_fuzz.log, far_table.log, prefix_size.log, plus1.log. [MEASURED]
- LEVELPARSE.md (this file). No LZMESH writes. No forbidden reads. WEB none.

Provenance: all clauses MEASURED (live host codec 27.0 26A428 arm64, own harness/scripts) except INFERRED+chain noted (table geometry, clamp rule, cost-dependence, slot count) and APPLE-DOC lazy-parser phrase (kickoff). SYMBOL none.
