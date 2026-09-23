# R3DE draft — writer E6f95. terse fragments.
# Src: tmp/rep3dead/REP3DEAD.md (DEAD). Tail max CR-958. New CR-959..963.

### Rep3dead evidence (R3DE)
- Src: tmp/rep3dead/REP3DEAD.md (DEAD verdict, 65 cells +5 static, 68/68 black-box, pred-deck PREDICTIONS.md pre-probe, own dlopen harness + parser). Transcripts run.log/parse.log/cells-evidence.txt same dir.

#### CR-959 — design (65 cells +5 static, pred-first, own parser S2/S3.7-8)
- 65 bins cells/R3D-001..065 + R3D-065 level variants e00/e01/e09 = 68 outputs. Deck pred 65 cells +5 static, all pred_rep3=0, pred_mok=1, pred_det=1, pred_scratch65536.
- Pred-first timestamps: PREDICTIONS.md 2026-09-16T21:12:43Z; run.log/parse.log 21:14:55Z; static logs 21:16:43Z+. Delta +132s probe-after-pred.
- Harness: harness.c dlopen /usr/lib/libcompression.dylib, dlsym enc/dec/scratch. Build xcrun clang -g -O0 -o harness harness.c -ldl. Gen gen.py deterministic xorshift.
- Parser: parser.py own S2 container walk + S3.7-8 full Huffman + token class. All 68 ok=True, tok_none=0, errs=[], total_ds==in_n, terminator at end, trail 0. parse.log 160 lines.
- Rep3 def per 02 S3.9: rep3 := new==0 AND rep==3; sel := new?4:rep; sel==3 <=> rep3; token=(lit<<6)|(sel<<3)|len. 32 values 0x18-1F/58-5F/98-9F/D8-DF. MOK := dec==in_n AND memcmp==0.
- Static 5 logs: static-msh_encode(.log,-new.log), static-MshEncoderAppendStream.log, static-MshEncoderFlush.log, static-msh_decode.log. Census census.py bp sel_cb auto-continue; allsites.py strb sweep; bytes.py dumps.

#### CR-960 — DEAD verdict (68/68, rep3=0/289266 toks, pos-ctrl live)
- Black-box 68/68 pass, pred=meas all: mok 68/68, det 68/68, scratch dec65536 all 68, enc1388428 all e05 (e00 323468, e01 1372044, e09 8728460). run.log in=/enc=/dec= + enc_hex 64B each.
- TOTAL pred_rep3=0 meas_rep3=0 toks=289266. parse.log TOTAL line. Per-output rep3=0 all 68 (cells-evidence.txt 68 lines). Raw outputs 9 files (R3D-034,041-048) toks=0 vacuous. Token-bearing 59/68 (56 e05 +3 levels).
- Pos-ctrl rep0/1/2 live, rep3 dead: R3D-001 toks63 new46 r0_5 r1_7 r2_5 r3_0; R3D-026 toks1033 new887 r0_28 r1_65 r2_53 r3_0; R3D-061 toks1449 new1409 r0_28 r1_5 r2_7 r3_0; R3D-025 multi toks18125 r3_0 all 3 blocks.
- Run/levels: R3D-064 toks1 r0_1 r3_0, 27B terminator rep0 per S5.3.a. R3D-065 e00 toks1 r0_1; e01 toks204 new92 r0_112; e09 toks2159 new2125 r0_34; e05 toks2310 new2275 r0_35; all r3_0.
- Static: 3 token sites, sel never 3. Site A e05 msh_encode+1776..1808 (__text 47728..47760); B e09 +5252..5284; C e01 +7572..7604. Bytes 08671a53, 080d1c0b(A/B w28)/080d1b0b(C w27), 08010a0b, 28010039. Pattern lsl lit<<6 + add sel<<3 + add len + strb.
- Census 28388 hits sel3=0 all: e.g. R3D-056 4618 sel{0:68,4:4550}; R3D-001 126 sel{0:10,4:92,1:14,2:10}; R3D-026 2064; R3D-061 2896; R3D-054 4620; R3D-060 4592; R3D-063 130; R3D-065 e00 0 / e01 406 C / e09 4316 B / e05 4618 A. sel0/1/2/4 >0 across set. Level map A=e05 B=e09 C=e01 none=e00.

#### CR-961 — cross-confirm minlen no-sel3
- L-sweeps R3D-051..060 (L3..64, 4-dist cycle) all rep3=0, toks ~2300 each. Key LIVE candidates R3D-054 L9, R3D-056 L16, R3D-060 L64 all rep3=0 black-box + sel3=0 census (4620/4618/4592 hits).
- d=3 chains R3D-041..050 (L3..64) all rep3=0 (8 raw, 2 comp 2 toks r3_0). Min-match threshold L9 crossed with zero sel3: encoder min-useful-9 (S3.9.c) selects no rep3 at first-eligible length.
- Format-min-2 vs encoder-min-9 split intact: only len-2 match observed = block terminator rep0 (R3D-064, S5.3.a/S3.9.b). No len-2 rep3, no short-match rep3 anywhere.
- Static corroborates: no cmp #3 in msh_encode; cmp #0x9 x2 (minmatch), #0x27 x3 (S5.8 step3 >39 take), #0x5/#0x4 (cost/penalty), #0x4000 (token cap). Rep bound not via looped cmp#3 (unrolled/masked, U-01). Dynamic proves unreachable regardless: 289266 toks + 28388 site hits, 0 rep3/sel3.
- largeD R3D-062 15 blocks 123013 toks rep3=0; interleave R3D-063 65 toks rep3=0. Distance/size extremes add no sel3.

#### CR-962 — ruled-out
- rep3-live dead: 68/68 outputs r3_0 incl all 4 levels; 3 sites sel3_0 over 28388 hits; e00 separate path 1 token rep0 (U-03), not rep3.
- Hidden token site dead: all-strb sweep R3D-056 e05 +556:2 +1044:286 +1484:4550 +1596:62 +1708:2 +1808:4618 +7960:2 total 9522. All token via Site A for e05. 2 rep0 terminator toks via micro-path (U-02, sel0 deficit sel4 exact), proven non-rep3 via parser.
- Level-specific rep3 dead: per-level census A=e05 B=e09 C=e01 + e00 parser rep0; R3D-065 all-4-levels r3_0.
- Adversarial-reachable rep3 dead: d=3 chains, L3..64 sweeps, 4-dist cycle, largeD 15blk, interleave — all r3_0.
- cmp#3-bound dead: no cmp #3 in msh_encode. Bound shape unresolved (U-01) but outcome settled: sel==3 never passed.
- Site exists but unreachable: sel<<3 encoding admits 3 (32 token values decode-legal per S3.9 grammar), encoder never passes sel==3. Falsifier absent: no cell meas_rep3>=1.

#### CR-963 — port-harness MUSTs (R3DE)
- MUST NOT emit rep3: encoder token sel MUST be in {0,1,2,4}, never 3. Rep field MUST be 0-2 when new==0. Token build (lit<<6)|(sel<<3)|len with sel=new?4:rep.
- MUST still accept rep3 on decode: 32 values 0x18-1F/58-5F/98-9F/D8-DF grammar-legal per S3.9 (rep_index 0-3). Encoder-forbidden != decoder-reject. No C-gate on rep==3.
- MUST carry regression: pos-ctrl R3D-001/026/061 (r1/r2 live, r3_0); key R3D-054/056/060 (L9/L16/L64 r3_0); largeD R3D-062 (123013 toks r3_0); 4-level R3D-065; terminator R3D-064 (27B rep0).
- MUST assert rep3=0 over full-corpus parse + sel3=0 over A/B/C site census on re-probe. MOK/DET/scratch gates stay: 68/68, dec65536, enc per-level sizes.
- MUST keep level map: token site A=e05 B=e09 C=e01; e00 literals-only + terminator path. MUST NOT route e00 through A/B/C census (0 hits expected).
- OPEN carried: U-01 rep-bound insn; U-02 2 rep0 micro-path toks; U-03 e00 site; U-04 suffix/u32 paths uncensused; U-05 2nd Apple build; U-06 r2 unused lldb-TEXT-only.
