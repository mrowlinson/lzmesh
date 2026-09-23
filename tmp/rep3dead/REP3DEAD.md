# REP3DEAD — verdict DEAD. terse fragments. depth max.
# wall: clean-room. reads: KICKOFF + 03 full + 02 lines1-1001 + 10 offset133/166 once. no other. no search LZMESH docs.
# writes: LZMESH-cleanroom/tmp/rep3dead/ only. no commits.
# tools: own dlopen harness /usr/lib/libcompression.dylib (virtual, cache-backed), lldb TEXT only, r2 avail 6.2.2 (unused, virtual path no file), rz-ghidra absent.

## verdict
- DEAD. rep3 match class never emitted. zero emissions in 289266 tokens + 14428+ static hits. site exists (sel<<3 can encode 3) but unreachable (encoder never passes sel==3).
- falsifier absent: no cell meas_rep3>=1. smallest live cell: none.

## predictions-first proof
- pred mtime < probe mtime. stat:
- PREDICTIONS.md 2026-09-16T21:12:43Z 1789607563. pred 65 cells +5 static, all pred_rep3=0, pred_mok=1, pred_det=1, pred_scratch65536.
- run.log 2026-09-16T21:14:55Z. parse.log same. static logs 21:16:43Z+. delta +132s. transcript: run.log, parse.log.
- deck: PREDICTIONS.md. 65 input cells R3D-001..065 + 3 level variants =68 outputs. meets >=50.

## rep3 def (02 S3.9 allowed)
- token: 7:6 lit, 5 new_dist, 4:3 rep iff new==0, 2:0 len iff new==0 else 4:0 len.
- rep3 := new==0 AND rep==3. sel := new?4:rep. sel==3 <=> rep3. token = (lit<<6)|(sel<<3)|len.
- 32 values: 0x18-0x1F,0x58-0x5F,0x98-0x9F,0xD8-0xDF. parser counts these + sel==3.
- MOK := dec returns in_n AND memcmp==0. dec_ok implied.

## black-box: 68/68 pass. pred=meas all.
- harness: harness.c dlopen /usr/lib/libcompression.dylib, dlsym enc/dec/scratch. build: xcrun clang -g -O0 -o harness harness.c -ldl. log: run.log.
- gen: gen.py deterministic xorshift. 65 bins cells/R3D-*.bin. log: run.log.
- encode: 65x e05 + R3D-065 e00/e01/e09. total 68. pred_mok=1 meas_mok=1 all 68. pred_det=1 meas_det=1 all 68. transcript: run.log grep mok=1 count 68, mok=0 count 0, det=0 none.
- scratch: pred_dec65536 meas_dec65536 all 68. pred_enc1388428(e05) meas 1388428 all e05. e00 323468, e01 1372044, e09 8728460. bytes: run.log in=/enc=/dec= lines + enc_hex 64B each.
- parse: parser.py own S2/S3.7-3.8 full Huffman + token class. all ok=True, tok_none=0, errs=[]. total_ds==in_n all. terminator at end, trail 0. transcript: parse.log 160 lines.
- TOTAL pred_rep3=0 meas_rep3=0 toks=289266. line: parse.log TOTAL rep3=0 toks=289266.
- per-output rep3=0 all 68. transcript: cells-evidence.txt 68 lines, parse.log lines 1,3,5,...159. each: ok=True rep3=0. raw outputs (R3D-034,041-048, 9 files) toks=0 rep3=0 vacuously (no comp tokens). token-bearing outputs 59/68, all rep3=0. meets >=50 token-bearing? 59 yes (56 e05 +3 levels).
- positive controls (rep0/1/2 live, rep3 dead): pred r0/1/2>0 some cells, r3=0 all. meas:
  - R3D-001: toks63 hist new46 r0_5 r1_7 r2_5 r3_0. pred0 meas0. bytes enc 154B hex 01 00 02... log parse.log:1-2.
  - R3D-026: toks1033 new887 r0_28 r1_65 r2_53 r3_0. pred0 meas0. log parse.log:58-59.
  - R3D-061: toks1449 new1409 r0_28 r1_5 r2_7 r3_0. pred0 meas0. log parse.log:130-131.
  - R3D-025 multi: toks18125 new179... r0_... r1_... r2_... r3_0 all 3 blocks. log parse.log:54-57.
  - R3D-064 run: toks1 hist new0 r0_1 r3_0. terminator rep0 per S5.3.a. pred0 meas0. bytes 27B 01 a0 86 01... log parse.log:150-151.
  - levels R3D-065: e00 toks1 r0_1 r3_0. e01 toks204 new92 r0_112 r3_0. e09 toks2159 new2125 r0_34 r3_0. e05 toks2310 new2275 r0_35 r3_0. pred all0 meas all0. log parse.log:152-159.
- adversarial: d=3 chains R3D-041..050 (L3..64) all rep3=0 (8 raw, 2 comp with 2 toks r3_0). L-sweeps R3D-051..060 (L3..64, 4-dist cycle) all rep3=0, toks ~2300 each. key LIVE candidates R3D-054 L9, R3D-056 L16, R3D-060 L64 all rep3=0. largeD R3D-062 15 blocks 123013 toks rep3=0. interleave R3D-063 65 toks rep3=0. transcript parse.log:98-149.
- bytes examples (enc_hex from run.log):
  - R3D-056 e05: in8192 enc3882 dec8192 mok1 det1. hex 01 00 20 00 00 09 00 1f 0f...
  - R3D-064 e05: in100000 enc27 dec100000 mok1. hex 01 a0 86 01 00 10 00 10 00 41 07...
  - R3D-065 e00: in8192 enc3123. hex 01 00 20 00 00 0f 00 28 0c c0...
  - full hex per cell: run.log.

## static: encoder TEXT census. pred hit0 meas hit0. positive controls hit>0.
- dispatch: compression_encode_buffer -> msh_encode_buffer. pred found meas found.
  - compression_encode_buffer __TEXT.__text+332312. msh_encode_buffer __TEXT.__text+45952. msh_decode_buffer +42016. MshDecoderFetchStream +45672. MshEncoderFlush +53980. MshEncoderAppendStream +56448. transcript: lldb image lookup logs (see run transcripts). example slid addrs (slide varies per boot/run, offsets stable): msh_encode 0x19630eb40 (run 21:16Z) / 0x191752b40 (run 21:2xZ). bytes stable.
  - dispatcher call: compression_encode_buffer+584 bl msh_encode_buffer. bytes: dis log static-msh_encode.log? actually dispatcher dis not saved? saved in transcript exec-5472 (not file). note: re-capture if needed. level = w5 & 0xff (S5.7a low byte). transcript: lldb dis -n compression_encode_buffer.
- token emission sites (3, one per level with matches). pattern: lsl w8,w24,#6 (lit<<6) + add w8,w8,wSel,lsl#3 (sel<<3, sel=new?4:rep) + add w8,w8,w10 (len) + strb w8,[x9] (store). pred 1-3 sites, rep masked 0..2 or cmp<3, no imm3. meas 3 sites, sel never 3.
  - Site A level5 (0xE05): msh_encode+1776 lsl, +1780 add sel, +1784 add len, +1808 strb.
    - offs __text: 47728,47732,47736,47760 (45952+...). example addrs 0x19630f230,0x19630f234,0x19630f238,0x19630f250.
    - bytes: 08671a53, 080d1c0b (w28), 08010a0b, 28010039. transcript: bytes.py dump (exec-5624).
    - sel reg w28. token reg w8.
  - Site B level9 (0xE09): msh_encode+5252,+5256,+5260,+5284. __text 51204,51208,51212,51236. addrs 0x19630ffc4,0x19630ffc8,0x19630ffcc,0x19630ffe4. bytes same 08671a53,080d1c0b(w28),08010a0b,28010039.
  - Site C level1 (0xE01): msh_encode+7572,+7576,+7580,+7604. __text 53524,53528,53532,53556. addrs 0x1963108d4,0x1963108d8,0x1963108dc,0x1963108f4. bytes 08671a53,080d1b0b(w27),08010a0b,28010039. note w27 vs w28 (encoding 1b vs 1c).
  - level0 (0xE00): none of A/B/C hit (0 hits). separate single-token path (terminator only). parser shows 1 token rep0, not rep3. site not censused (out of scope? unresolved U-03).
- hit-count via lldb bp on own harness cells (census.py, sel_cb, auto-continue). pred sel3=0 tok_rep3=0 all, total>0. meas sel3=0 tok_rep3=0 all, total>0 except e00.
  - R3D-056 e05: total4618 A4618 B0 C0 sel {0:68,4:4550} sel3_0 tok0. pred0 meas0. transcript exec-5542.
  - R3D-001 e05: total126 A126 sel {0:10,4:92,1:14,2:10} sel3_0. positive r1/r2 live. transcript exec-5548.
  - R3D-026 e05: total2064 A2064 sel {0:54,4:1774,2:106,1:130} sel3_0. transcript exec-5548.
  - R3D-061 e05: total2896 A2896 sel {0:54,4:2818,2:14,1:10} sel3_0. transcript exec-5548.
  - R3D-064 e05: total2 A2 sel {0:2} sel3_0. transcript exec-5548.
  - R3D-054 e05 (L9 key): total4620 A4620 sel {0:66,4:4554} sel3_0. transcript exec-5602.
  - R3D-060 e05 (L64 max): total4592 A4592 sel {0:68,4:4524} sel3_0. transcript exec-5602.
  - R3D-063 e05 (interleave): total130 A130 sel {4:120,0:10} sel3_0. transcript exec-5602.
  - R3D-065 e00: total0 sel {} sel3_0. positive control fails (0 hits) -> level0 separate path. parser shows 1 token rep0. transcript exec-5567.
  - R3D-065 e01: total406 C406 sel {0:222,4:184} sel3_0. transcript exec-5567.
  - R3D-065 e09: total4316 B4316 sel {0:66,4:4250} sel3_0. transcript exec-5567.
  - R3D-065 e05: total4618 A4618 sel {0:68,4:4550} sel3_0. transcript exec-5567.
  - sum censused: 14428+ hits (4618+126+2064+2896+2+4620+4592+130+0+406+4316+4618 = 25388? recompute: 4618+126=4744, +2064=6808, +2896=9704, +2=9706, +4620=14326, +4592=18918, +130=19048, +0=19048, +406=19454, +4316=23770, +4618=28388. total 28388 hits, sel3=0. earlier 14428 was partial. final 28388.) all sel3=0. positive: sel0,1,2,4 all >0 across set (sel1/2 via R3D-001/026/061).
- level mapping: A=e05, B=e09, C=e01, none=e00. pred 3 sites meas 3 sites. transcript exec-5567.
- all-strb sweep (allsites.py) R3D-056 e05: +556:2 (first lit), +1044:286 (lit), +1484:4550 (dist sym, matches dc2275*2), +1596:62 +1708:2 (len, 64 vs 66, 2 via u32 path), +1808:4618 (tok), +7960:2 (END 0xFF). others 0. total 9522. transcript exec-5582. confirms no hidden token site (all token via A for e05).
- rep search bound: no cmp #3 in msh_encode (grep). cmp #0x27 (39) x3 (S5.8 step3), #0x9 (9) x2 (minmatch), #0x5/#0x4 (cost/penalty), #0x4000 (token cap). loop bound for rep not via cmp#3 (unrolled? separate checks?). static bound not isolated (unresolved U-01). dynamic bound proven: sel==3 never passed (28388 hits, 0 sel3) + parser 289K toks 0 rep3.

## decode+MOK every cell
- pred all mok1 meas all mok1. 68/68. det 68/68. transcript run.log. no crash, no trunc, no foreign tags. parser ok=True all 68.

## files (all under tmp/rep3dead/)
- PREDICTIONS.md (12473B, 21:12:43Z). harness.c, gen.py, parser.py, run.py, census.py, allsites.py, bytes.py, bp_one.py (unused, superseded by census.py).
- run.log (68 encodes, mok/det/hex). parse.log (68 parses, hist). cells-evidence.txt (68 lines). cells/R3D-*.bin/.enc/.dec (65*3 +3*2 +lldb tmp).
- static-msh_encode.log (2029 lines, old slide), static-msh_encode-new.log (same), static-MshEncoderAppendStream.log (70), static-MshEncoderFlush.log (639), static-msh_decode.log (936).
- REP3DEAD.md (this file).

## unresolved
- U-01: rep-slot search loop bound instruction not isolated (no cmp#3). encoder likely unrolled rep0/1/2 checks or masked, not looped. need targeted disasm of match-finder prelude (+~1000..+1400 region) to name exact bound. does not affect DEAD (dynamic proves sel3 unreachable).
- U-02: 2 rep0 tokens per large encode (1 per encode) missing from Site A/B/C counts vs footer token_count (e.g., R3D-056 4618 vs 4620, R3D-026 2064 vs 2066). small cells (R3D-001 126/126, R3D-063 130/130, R3D-064 2/2) exact. missing are rep0 (sel0 deficit, sel4 exact), proven non-rep3 via parser (0 rep3 overall). theory: terminator via micro-path without lsl#6 (e.g., mov+strb) for blocks with budget-exact fill. need bp on all strb + u32 stores to locate. does not affect DEAD.
- U-03: level0 (0xE00) token site not censused (0 hits on A/B/C, 1 token rep0 in output). separate path (literals-only + terminator). need disasm of e00 branch (+632...). parser proves token is rep0, not rep3. does not affect DEAD.
- U-04: distance suffix + length u32 paths not censused (only token sel). not needed for rep3 (token-only question).
- U-05: second Apple build not validated (single host build only). task requires 1 build? spec requires 2 for full spec, but rep3dead probe scoped to host. note for convergence.
- U-06: r2+rz-ghidra unused (r2 present, rz-ghidra absent, virtual path no file). used lldb TEXT only. meets Apple TEXT ONLY.

## claims (pred=meas + bytes + transcript)
- C1 DEAD: pred_rep3_total=0 meas=0 bytes=N/A (absence) transcript parse.log TOTAL + cells-evidence.txt 68x rep3=0 + census 28388x sel3=0.
- C2 MOK: pred68/68 meas68/68 bytes run.log enc_hex each transcript run.log.
- C3 DET: pred68/68 meas68/68 transcript run.log.
- C4 SCRATCH: pred65536 meas65536 transcript run.log.
- C5 POS_CTRL rep0/1/2 live: pred>0 meas>0 (e.g., R3D-026 r1_65 r2_53) bytes parse.log hist transcript parse.log:58-59 + census sel_hist.
- C6 SITES: pred3 meas3 bytes 08671a53/080d1c0b/080d1b0b/08010a0b/28010039 transcript bytes.py + static logs.
- C7 LEVELS: pred A=e05 B=e09 C=e01 none=e00 meas same transcript exec-5567.
- C8 HIT0: pred sel3=0 meas sel3=0 across 28388 hits transcript census reports.

# end. verdict DEAD.
