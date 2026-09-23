# GRAMMAR.md — token-grammar black-box derivation (clean-room RE)

Scope: Part A S3.9–S3.12 claims = hypotheses. Tested vs live host codec.
Host: macOS 27.0 26A428 arm64, Xcode 27.0, COMPRESSION_LZMESH 0xE05 buffer API.
Scratch: this dir only. Harness: mesh_enc.c mesh_dec.c mesh_dump.c (own C, -lcompression).
Tags: MEASURED (encoder/decoder bytes), INFERRED+chain, APPLE-DOC, SYMBOL.
No WEB. No forbidden reads. Framing walk verified first (own code, 38 cases).

## 0. Framing walk (own verification, prerequisite)

38 inputs: runs 0–1M, periods 2–16, rand alpha 2/4/16/256, text60k, urandom200k, selectors e00/e01/e05/e09.
Walk: 00→5+u32, 01→u16[7]+10, FF→END, else reject. All PASS.
- Sum decoded_size == input len. END on final byte, zero trailing. RAW payload byte-identical.
- Degenerates MEASURED: empty→`ff` (1B). "A"→`00 01 00 00 00 41 ff` (7B). "AB"→`00 02 00 00 00 41 42 ff` (8B).
- Run threshold MEASURED: n≤21 stored (enc=n+6), n≥22 compressed (n=22..256→23B, n≥300→27B).
- Scratch MEASURED: dec 65536 all selectors. enc e00 323468, e01 1372044, e05 1388428, e09 8728460.
- Footer/byte-region parse (hypothesized S2.5/S3.2) used to extract tokens/lens/dists. Byte-use ≤ byte-len on all readable blocks (100+ blocks). Bitstream empty iff all suffix sb=0 (see §3).

Verdict: framing walk CONFIRM (MEASURED, 38/38).

## 1. S3.9 Token grammar

### S3.9 header: bit layout + widening

Claim: [7:6] lit_short 0–2/3esc; [5] new_dist; new0: [4:3] rep 0–3, [2:0] len 0–6/7esc; new1: [4:0] len 0–30/31esc. len_limit 31/7.

MEASURED CONFIRM. Single-token streams, RAW/REPEAT toks, bitstream empty unless suffix>0.

- lit0/new0/rep0/len-esc: run64 `07` (00000111). lit0, new0, rep0, len7esc. len `36`=54. mc=7+54=61. ml=63. 1+63=64. ds64. [t64.lz]
- lit1/new1/len-direct20: period2 N24 `74` (01110100). lit1, new1, len20. len_c0. mc20. ml22. 1+1+22=24. ds24.
- lit1/new1/len30-direct (last direct): period2 N34 `7e` (01111110). len30. len_c0. mc30. ml32. 1+1+32=34.
- lit1/new1/len31-esc (first esc): period2 N35 `7f` (01111111). len31esc. len `00`. mc=31+0=31. ml33. 1+1+33=35.
- lit1/new1/len32: N36 `7f`, len `01`. mc=31+1=32. ml34. 1+1+34=36.
- lit2/new1: period3 N200 `bf` (10111111). lit2, new1, len31esc. len `a4`=164. mc=31+164=195. ml197. 1+2+197=200.
- lit3-esc/new1: period4 N200 `ff` (11111111). lit3esc, new1, len31esc. len `00 a3`: lit 3+0=3, match 31+163=194. ml196. 1+3+196=200. Order lit-extra first, match-extra second. MEASURED.
- lit0/new0/rep0/len0-direct (terminator): A100+B5 tok1 `c0` (11000000). lit3esc, new0, rep0, len0. len `5a 02`: tok0 match 90, tok1 lit 3+2=5. tok1 ml=0+2=2. Replay 1+99+5+2=107 vs ds105 → OVER+2 (terminator match beyond ds, decoder truncates; see S3.9.b).
- rep1: 0x4f (01001111) lit1/new0/rep1/len7esc. VWXYZ-hunt trial3/5/6. mc50/27/38. Replay OK.
- rep2: 0x17 (00010111) lit0/new0/rep2/len7esc. 3dist-reuse tok3 (see §4). mc88. ml90. Replay OK.
- rep3: forged 0x1f (00011111) as first token run64 → dec64 all-A (see §4). Legal. Encoder-emitted rep3: 0 found in 300+ hunts. Format legal, encoder-rare.
- new-direct 4: level1 AB50+CD+AB6 tok1 `a4` (10100100) lit2/new1/len4. mc4. ml6. Replay OVER+2 (terminator at end), tok1 counted.
- new-direct 8: level1 AB50+CD+AB8 tok2 `28` (00101000) lit0/new1/len8. mc8. ml10. Replay OK.
- rep-direct 6 (last direct): AB50+CD+AB5 tok1 `c6` (11000110) lit3esc/new0/rep0/len6. len `41 01`: tok0 match 65, tok1 lit 3+1=4. tok1 mc6. ml8. 100+4+8=112. ds112. OK.
- rep-esc7 (first esc): AB50+CD+AB6 tok1 `c7` (11000111) len6→7esc. len `41 01 01`: lit4, match 7+1=8. ml10. 100+4+10=114. OK.
- rep-direct 3: trial274 `13` (00010011) lit0/new0/rep2/len3. mc3. ml5. Replay OK (counted).
- Widening: new0 len 3b [2:0] + rep 2b [4:3] (07/c0/c6/c7/0f/17/4f); new1 len 5b [4:0] no rep (74/7e/7f/bf/ff/a4/28). Same physical bits [4:0] reinterpreted. MEASURED.

Verdict: bit positions + widening + len_limit CONFIRM (MEASURED, 20+ tokens).

Missing directs (encoder-rare, INFERRED by field width + boundaries):
- rep 1,2,4,5 direct counted: 0 found in 2000 hunts. INFERRED 0–6 direct (0,3,6 MEASURED counted/terminator; 7 esc MEASURED).
- new 0,1,2 direct counted: 0 found. INFERRED 0–30 direct (4,8,20,26,28,29,30 MEASURED; 31 esc MEASURED).

### S3.9.a Decoded values

Claim: literal_run=decode_len(lit,3); match_code=decode_len(len,len_limit); match_length=match_code+2.

MEASURED CONFIRM. 50+ replays: total = (first?1:0) + Σlit_run + Σmatch_len == ds, or ds+2 iff last token terminator len0 (see S3.9.b).
Examples: run64 1+0+63=64. period2 N34 1+1+32=34. per4 N200 1+3+196=200. A100+B100 1+0+99 +1+99=200. AB50+CD+AB5 1+1+98 +4+8=112.

Length-cursor order MEASURED: per token, lit-extra then match-extra; tokens in order. Per4 `00 a3` (lit0, match163). Run100+lit10+run100 `5a 08 5a` (tok0 match90, tok1 lit8, tok1 match90).

Verdict: CONFIRM (MEASURED).

### S3.9.b FORMAT min match 2

Claim: mc0 legal, decoder MUST accept, occurs as block-terminating token (length-2 at rep0).

MEASURED CONFIRM.
- A100+B1..B9: last tok len0 (40/80/c0), ml2, OVER+2 (lits fill ds, match2 beyond). E.g., tail1 `07 40` len `5a`: 1+99+1+2=103 vs ds101. tail5 `07 c0` len `5a 02`: 1+99+5+2=107 vs ds105. Decoder returns ds (correct len, correct content = prefix, match truncated). Terminator pattern.
- Level0: 3 COMP blocks, all tok `c0` (lit-esc/rep0/len0), dist0. Block0 ds16385: 1+16384+2=16387 vs 16385 (OVER+2). Block1 ds32768: 32768+2 (OVER+2). All decode OK.
- S5.3.a terminator (artificial length-2 rep0) corroborated: short tails (<9) use lits+terminator, not short match. Tail9→terminator, tail10→real match9 (see S3.9.c).

Decoder accepts mc0 (returns ds, truncates match to ds). Verdict: CONFIRM (MEASURED).
Note: truncation to ds (C17/clamp) is S4.3/S4.4 behavior, observed here as OVER+2 accepted.

### S3.9.c ENCODER min useful 9

Claim: parser property, hash 8B words, 9B lookahead, never fresh match <9. Sharp step at L=9 (no gain ≤8, −3B at 9).

PARTIAL. Behavior threshold MEASURED, mechanism UNRESOLVED.
- Tail sweep A100+Btail: tail1–9 → lits+terminator (no real match). tail10 → `07 47` len `5a 00`: tok1 lit1/rep0/mc7 (esc+0). ml9. 1+99+1+9=110. ds110. OK (real match9). Threshold 9/10 CONFIRMED (tail9 terminator, tail10 match9).
- AB50+CD+ABk: k≤4 (tail≤10? AB4=8B +CD2=10? Actually AB4 tail10 → terminator; AB5 tail12 → real match8 (rep mc6, ml8 <9!). Counterpoint: rep match8 taken (AB5 ml8). So min9 applies to fresh/new? AB5 rep8 <9 taken. New matches <9? Level1 new4 (ml6), new8 (ml10) taken. So min9 is not absolute; parser-dependent (level, rep vs new, lazy). S3.9.c "never fresh <9" vs level1 new6 (ml6) MEASURED (AB50+CD+AB6 e01 tok1 new4 ml6). CONTRADICTS "never <9" at level1. At e05, new <9 unobserved (smallest counted new: 20? Actually e05 new-direct smallest counted: period2 N24 mc20 ml22. New6/10 only at e01). So min9 holds at e05 for new? But rep8 (AB5 e05) <9 taken. So "fresh-distance <9 never" holds at e05 (rep exempt). Level1 violates (new6).
- Hash 8B / lookahead 9 mechanism: NOT observable black-box (no bytes). UNRESOLVED.

Verdict: threshold 9/10 at e05 CONFIRM (MEASURED, tail9 vs tail10). "Never fresh <9" CONFIRM at e05 (MEASURED, no e05 new <9 in hunts; smallest e05 new counted mc20), CORRECT: fails at e01 (new4 ml6 MEASURED). Hash/lookahead UNRESOLVED (mechanism, no bytes).

### S3.9.d Do not conflate

Claim: decoder enforcing 9 rejects legal streams (every block terminator).

MEASURED CONFIRM (by S3.9.b): terminators ml2 in all short-tail/level0 blocks. Decoder enforcing ≥9 would return 0 on A100+B5 (ds105, terminator ml2) but Apple returns 105. Correct.

## 2. S3.10 Length escape

### S3.10 header: decode_len

Claim: short!=esc→short; else extra=*c++; if extra==255 extra=u32le(c),c+=4; return esc+extra.

MEASURED CONFIRM.
- Rep esc7: N33 mc30 extra23 (`17`). 7+23=30. N34 mc31? No N34 mc31? N34 mc31? N=mc+3. N34 mc31 extra24 (`18`). 7+24=31. N35 mc32 extra25 (`19`). Single-byte extras 0–254.
- Extra 253/254 single: N263 `fd`=253. 7+253=260. mc260. ml262. 1+262=263. N264 `fe`=254. 7+254=261. 1+263? 261+2=263. ml263? 261+2=263. 1+263=264. OK.
- Extra 255 → u32 (5B): N265 `ff ff 00 00 00`. First ff, u32 255. mc=7+255=262. ml264. 1+264=265. len_c5, mode RAW. CONFIRMS 255→u32 + 5B redundancy (value==255 as 5B, not 1B).
- Extra 256: N266 `ff 00 01 00 00`. u32 256. mc=7+256=263. ml265. 1+265=266.
- Extra 257: N267 `ff 01 01 00 00`. u32 257.
- Extra 300: N310 `ff 2c 01 00 00`. u32 0x12c=300. mc=7+300=307. ml309. 1+309=310.
- 64K: N65536 `ff f6 ff 00 00`. u32 0xfff6=65526. mc=7+65526=65533. ml65535. 1+65535=65536.
- 1M: N1000000 `ff 36 42 0f 00`. u32 0xf4236=999990. mc=7+999990=999997. ml999999. 1+999999=1000000.
- New esc31: N35 (period2) extra0 (`00`). 31+0=31. N36 extra1 (`01`). 31+1=32. N60 extra25 (`19`). 31+25=56.
- Lit esc3: per4 extra0 (`00`). 3+0=3. per5 extra1 (`01`). 3+1=4. per10 extra6 (`06`). 3+6=9. tail3 extra0, tail9 extra6. All single-byte.
- Lit+match both esc: per4 `00 a3` (lit0, match163). Order lit-first MEASURED.

Boundary ladder (task): 3 (lit esc, per4), 4 (lit 3+1, per5), 7 (rep esc, AB6 mc8? Actually 7 as mc7 escape+0: tail10 extra0 →mc7. Also rep esc value 7), 8 (rep mc8 escape+1: AB6), 31 (new esc, N35), 32 (new 31+1, N36), 255 (extra255 5B, N265), 256 (extra256, N266), 300 (extra300, N310), 64K (N65536). All MEASURED.

Verdict: decode_len + esc values 3/7/31 + 255→u32 CONFIRM (MEASURED, 20+ points).

### S3.10.a Cursor bounds

Claim: cursor must not pass end; 4B read must have 4B. Decoder MUST reject otherwise.

UNRESOLVED (not tested). Requires malformed streams (truncated length_bytes, e.g., ff without u32). No forging performed (would need footer/bo edits). No evidence for/against.

### S3.10.b Encoder inverse + 255 redundancy

Claim: writes min(value,255) + (if value≥255) full u32le value. value==255 as 5B `ff ff 00 00 00`.

CORRECT (wording) + CONFIRM (bytes).
- Bytes CONFIRM: N265 extra255 → `ff ff 00 00 00` (5B, len_c5). N264 extra254 → `fe` (1B). N266 extra256 → `ff 00 01 00 00` (5B). Redundanc
...[truncated 9459 chars]