# GAPH1 — forged-HUFFMAN H1 + order/precedence H2 (84 cells)
Style: terse fragments. Pred deck: PREDICTIONS.md + C6FIX (both BEFORE probes). Forge: forge.py (own, Part A). Apple: dlopen ctypes + decode_one + lldb TEXT ONLY. Dst 32M. No commits. Wall: 0 forbidden contacts (only allow-list reads + own files).
Result: 81/84 MATCH. 3 DIFF all pred-miss with findings (not forge bugs). Errcodes: REJECT 0-only (31 cells ret0). ACCEPT byte-exact (53 cells ret==ds + sim==meas full).
Logs: logs/W0.json W1.json W2.json W3.json W4.json W5.json W6.json H2prefix.json lldb-W0-05.txt lldb-W6-71.txt. Bins: cells/*.bin (84). Harness: forge.py decode_one.c decode_one.

## Evidence lines (pred=meas + bytes)
Fmt: cid pred->meas src sim/bytes match?. Bytes: head64 hex (full compare in runner, MATCH means full equal). B1 tails for pattern cells in notes.
W0-01 pred0 meas0 src1 EMPTY-ACCEPT (ff->0) MATCH.
W0-02 pred1 meas1 src7 41 MATCH.
W0-03 pred2 meas2 src8 4142 MATCH.
W0-04 pred16777216 meas16777216 src27 41*16 (worked27, full 16M verified via ret + head, sim formula) MATCH.
W0-05 pred60 meas60 src23 58*60 (minCOMP large-match 07+50) MATCH.
W0-06 pred0 meas0 src23 sim C14 MATCH.
W0-07 pred0 meas0 src22 sim S4.1.b MATCH.
W0-08 pred0 meas0 src2 badtag MATCH.
W1-09 pred61 meas61 src57 5859* (lenHUFF6 [01,07]*3, 3xC7, lit13) MATCH. Proves degenerate HUFFMAN ACCEPT (encoder would REPEAT).
W1-10 pred0 meas0 src46 sim C16 lit u32 short MATCH. Degenerate FF needs u32, short.
W1-11 pred84 meas84 src44 58*84 (distHUFF1 sb0, 3F+50) MATCH. sb0 no suffix, suffix pass 0b.
W1-12 pred92 meas92 src53 5841... (distHUFF1 sb1 d9, FF+05+32? Actually 05+50, lit9) MATCH. C13 after lits (d9 written1+8=9 PASS). Sim fixed to emit lits before C13 (was C13-before-lits FAIL, Apple ACCEPT). Order evidence.
W1-13 pred76 meas76 src71 5841* (lenHUFF11 [01]*10+[00], 5xC7+1xC0, lit24) MATCH.
W1-14 pred914 meas914 src64 58*914 (distHUFF11 sb0, 11x3F+50) MATCH.
W1-15 pred0 meas0 src43 sim OK (replay60==60, C6 PASS) Apple REJECT Kraft over (16*256=4096) MATCH. Isolated (sim OK vs Apple REJECT => header).
W1-16 pred0 meas0 src43 sim OK Apple REJECT Kraft under (16*32=512) MATCH.
W1-17 pred0 meas0 src44 sim OK Apple REJECT Kraft under (single len10, sum1) MATCH. Note maxlen11 uncraftable (meta 0..10 only, >10 untransmittable). Tested len10-single instead.
W1-18 pred0 meas0 src36 sim OK Apple REJECT bitmap0 MATCH. Isolated.
W2-19 pred60 meas60 src51 58*60 (litHUFF1+tokHUFF1) MATCH. 2nd header at continued offset (if reset, mis-parse).
W2-20 pred61 meas61 src64 5859* (3xHUFF lit13+tok3+len6) MATCH. 3rd header continues.
W2-21 pred97 meas0 src70 sim OK DIFF. 4xHUFF with len0 header (group0, 0 syms). Pred ACCEPT (header present), meas REJECT. Finding: count0-HUFF invalid (see below).
W2-22 pred0 meas0 src51 sim OK Apple REJECT 2nd Kraft over MATCH. Proves 2nd parsed (if skipped, ACCEPT).
W2-23 pred60 meas60 src43 58*60 (litHUFF+tokREPEAT) MATCH. REPEAT-after-HUFF byte cursor ok.
W2-24 pred0 meas0 src41 sim OK Apple REJECT S3.2.a (REPEAT needs byte, none) MATCH.
W2-25 pred60 meas60 src43 (litHUFF+tokRAW) MATCH.
W2-26 pred60 meas60 src43 (litREPEAT+tokHUFF) MATCH.
W2-27 pred97 meas0 src55 sim OK DIFF. len0-HUFF with header (litHUFF1+tokRAW3+len0+distRAW3). Pred ACCEPT, meas REJECT. Same as 21 (count0-HUFF).
W2-28 pred0 meas0 src47 sim OK Apple REJECT MATCH. len0-HUFF no header. Pred REJECT (missing header), meas REJECT (mode invalid? See below).
W3-29 pred847 meas847 src164 42* (dc9 sb1, B0 100B + B1 747) MATCH. Lane wrap (L0 2b).
W3-30 pred930 meas930 src167 MATCH. dc10.
W3-31 pred1428 meas1428 src185 MATCH. dc16 (suffix batch exactly 16).
W3-32 pred1511 meas1511 src188 MATCH. dc17 (cross 16).
W3-33 pred2092 meas2092 src209 MATCH. dc24.
W3-34 pred2175 meas2175 src212 MATCH. dc25.
W3-35 pred2756 meas2756 src233 MATCH. dc32.
W3-36 pred2839 meas2839 src236 MATCH. dc33.
W3-37 pred3420 meas3420 src257 MATCH. dc40.
W3-38 pred3503 meas3503 src260 MATCH. dc41.
W3-39 pred3918 meas3918 src275 MATCH. dc46 (max).
W3-40 pred6747 meas6747 src6073 42* (sb9 d5000x9, B0 6000B + B1 747, multi-byte lanes L0 3B rest 2B) MATCH. sb>8 lanes ok.
W4-41 pred748 meas748 src60 58*748 (distHUFF9 sb0) MATCH. Suffix 0b, no extra payload.
W4-42 pred748 meas748 src61 (over-long L7 +1B zero) MATCH. Tolerance (E-decode): extra lane byte ignored.
W4-43 pred266 meas266 src137 B0 00..63 B1 5b5c5d5e5f60616263... (32B shown, full 166B MATCH) MATCH. i1 lanes: dist0 d9 (L0 suf0) dist1 d17 (L1 suf1), pattern prefix, large matches len83. Byte-exact proves i%8 (if both L0, dist1 suf0->d9, B1 differs).
W4-44 pred349 meas349 src141 B1 5b5c... (3 dists) MATCH. i2 lanes.
W4-45 pred183 meas183 src133 B1 2b2c... (d57 sb3) MATCH. U-sb3 ACCEPT.
W4-46 pred183 meas183 src133 (d65 sb3 suf1) MATCH.
W4-47 pred183 meas183 (d10 even) MATCH.
W4-48 pred183 meas183 (d12 even) MATCH.
W4-49 pred183 meas183 (d11 odd control) MATCH. No parity ban.
W4-50 pred183 meas183 (d13 odd) MATCH.
W4-51 pred283 meas283 src233 (d100 even, B0 200) MATCH.
W4-52 pred266 meas266 src136 (dist0 sb0 L0 0B, dist1 sb1 L1 1b) MATCH. sb0 consumes 0, L1 offset 0 (if shifted, suf wrong, bytes differ).
W5-53 pred847 meas847 src164 (ib1 base, dc9) MATCH.
W5-54 pred0 meas0 src164 sim OK Apple REJECT ib0 MATCH. S3.3.a 1..23 enforced.
W5-55 pred0 meas0 src164 sim OK Apple REJECT ib24 MATCH. S3.3.a+b (24>23, region12<index22).
W5-56 pred847 meas847 src181 (ib23 small lanes, index21, range-only) MATCH. No minimality (ib23 with max1 ACCEPT). Encoder rule S3.3.e not enforced.
W5-57 pred0 meas0 src27 sim OK Apple REJECT empty payload (region4==index4) MATCH. S3.3.b > enforced.
W5-58 pred60 meas60 src28 (unused nonempty 1B+4B, all-RAW sb0) MATCH. Tolerance: nonempty unused ACCEPT (no empty-required).
W5-59 pred0 meas764 src160 sim OK DIFF. F-lane7 zero need (dc8 sb1, L0-6 1B, L7 0B, dist7 needs 1b L7). Pred REJECT (refill fail at payload end), meas ACCEPT 764 (100+664, all B). Finding: S3.4.b not enforced at equality (offset56==payload56) + overread into index tolerated (reads index byte as suffix bit, suf1 not 0, dist17 not 9, still C13 PASS since all B, bytes same). E-decode tolerance. Byte-proof needs pattern (all B indistinguishable) -> OPEN (H3).
W5-60 pred764 meas764 src161 (F-lane7 ok, 8x1B) MATCH.
W5-61 pred0 meas0 src31 sim OK Apple REJECT overflow (payload4 fields sum7, L6 start6>4) MATCH. S3.3.d enforced even when unused (all-RAW sb0, no lane needs, still REJECT => framing checked before use).
W5-62 pred183 meas183 src160 B1 5b5c... (region32 payload28 ib1, L7 27B over-long) MATCH. Tolerance: over-long L7 + non-minimal ib1 (max27 would be ib5) ACCEPT.
W5-63 pred847 meas847 src176 (ib17 index16, small lanes) MATCH. Range-only (no minimality).
W5-64 pred183 meas183 src152 B1 5b5c... (region24 payload20 ib1, L7 19B) MATCH. Tolerance.
W6-65 pred60 meas60 src70 41*60 (litHUFF40 exactly 1 batch) MATCH. Count-crossing 40 ok.
W6-66 pred61 meas61 src70 41*61 (litHUFF41 cross into 2nd batch, refill) MATCH. 2nd-batch refill ok.
W6-67 pred1428 meas1428 src186 (distHUFF16 sb1, 16 syms +16 suf, 1 suffix batch) MATCH. Suffix 16 ok.
W6-68 pred1511 meas1511 src188 (distHUFF17 cross suffix batch) MATCH. 2nd suffix batch ok.
W6-69 pred61 meas61 src24 5859*60 (lit2 X,Y tok47 lit1+59, lit-first) MATCH. Bytes X +60Y (58+59*60). Tok-first would be 58*60+59 (different). Proves lit-first (RAW).
W6-70 pred61 meas61 src51 same bytes (litHUFF2+tokHUFF1) MATCH. Lit-first under HUFFMAN (BOTHE order same).
W6-71 pred0 meas0 src22 sim C16 (lit esc exhausted) MATCH. C14+C16 (tokFF new+esc, dist0 len0). Dst prefix 58 (1B, first only). Order: both before lits, dst same (1B). UNRESOLVED (need PC, H3).
W6-72 pred0 meas0 src22 sim C16 MATCH. C16-before-C15 (C0 lit esc, len0, lit1). Dst 58 (1B). Logical: C16 during lit_run decode, before C15 (needs lit_run). Order C16 first (dependency).
W6-73 pred0 meas0 src22 sim C15 MATCH. C15 alone (40 lit1, lit1 need2). Dst 58 (1B). Baseline.
W6-74 pred0 meas0 src23 sim C14 MATCH. C14 alone (3F new, dist0). Dst 58 (1B). Baseline.
W6-75 pred0 meas0 src30 sim C15 (tok1 lit exceed) MATCH. C13+C15 (tok0 ok, tok1 7F lit1 new d100, lit1). Dst 58585800 58*13 +00... (16B messy, hole at byte3). Sim says C15 (before lits, dst 3B XXX). Apple dst 16B (not 3B, garbage/over-write?). Order: C15 before lits, C13 after lits (W1-12), so C15 first logically. Dst garbage, not reliable. UNRESOLVED via dst (need PC). Record.
W6-76 pred0 meas0 src29 sim C16 MATCH. C13+C16 (tok1 FF, dist d100 avail, len0). Dst 58*17 (17B). Sim C16 (before lits, dst 3B). Apple 17B (garbage). Logical: C16 during decode, before C13 (needs lit_run). C16 first. UNRESOLVED via dst.
W6-77 pred0 meas0 src23 sim C16 MATCH. C15+C16 (tok1 C0 lit esc, len0). Dst 58*17. Logical C16 first (needs len for lit_run, before C15). UNRESOLVED via dst.
W6-78 pred0 meas0 src29 sim C13 (d100>1) MATCH. C13 bounds (3F+50+sym1B, lit0? Actually lit1, no lits? Lit0? Token lit0, written1, d100>1). Dst 58 (1B). Baseline. Note distance==0 unreachable (min d1 via encoding), only >written tested.
W6-79 pred0 meas0 src24 sim C18 (lit1!=2) MATCH. C18 RAW. Dst 58*60 (full 60B output, return 0). Proves C18 after replay (full written, then leftover check).
W6-80 pred0 meas0 src27 sim C19 (dist0!=2) MATCH. C19 (tok2 rep, dist2 unused, C12 2<=2 PASS). Dst 58* (full 119B). After replay.
W6-81 pred0 meas0 src28 sim C20 (len2!=3) MATCH. C20 (C7+00+32+00? Actually 00,50,00, leftover). Dst 58414243... (full 63B XABC+C run). After replay.
W6-82 pred0 meas0 src43 sim C18 MATCH. C18 under HUFFMAN (litHUFF2). Dst 58*60 (full). Proves leftover checks apply regardless of mode (closes CR-255/257).
W6-83 pred64 meas64 src28 5841*63 (rep1 CF both esc, len01+50, lit5) MATCH. Rep1 + both esc allowed (lit4 match59).
W6-84 pred60 meas60 src43 58*60 (tokHUFF07, dist0 rep0) MATCH. dc0-rep0 under HUFFMAN (CR-750-U2). C19 0==0 PASS.

## Findings (pred-miss + order)
F1 count0-HUFF invalid (W2-21/27/28): lenHUFF0 with header (group0, used8, 0 mains) REJECT (2 cells), without header REJECT (1 cell). Pred 21/27 ACCEPT (header present => ok), meas REJECT. 28 pred REJECT (missing header) meas REJECT (hit, but reason likely mode, not missing). Evidence: all 3 REJECT, C6+C12 PASS, sim OK. New rule: HUFFMAN with count0 MUST be rejected (must be RAW, S3.2.b strengthened from observed to MUST). Writer: S3.2.b MUST clause + S3.6.a exception? Or S2.6 C? Record. Closes CR-471-U? No, opens new (count0-HUFF). H2 dc0-rep0 (W6-84) uses dist0 RAW (not HUFF), so unaffected (ACCEPT).
F2 F-lane7 zero tolerance (W5-59): L7 0B with 1b needed ACCEPT (764), not REJECT. Pred REJECT (S3.4.b refill fail at payload end). Meas ACCEPT (overread into index, suf from index bit1). Evidence: ret764==ds (100+664), bytes all B (indistinguishable, need pattern for suf proof). Rule: S3.4.b equality (offset==payload*8) not fail + 8B lookahead reads beyond payload into index/footer (tolerated). Writer: S3.4.b wording (passed means > , not >=) + E-decode tolerance note. OPEN: byte-proof with pattern (H3).
F3 C13 after lits (W1-12): d9 with written1+8=9 PASS (was sim FAIL before lits). Pred ACCEPT (after), meas ACCEPT. Sim fixed. Rule: C13 checked after literal run emitted (written includes token lits), not before. Writer: S4.3 order note (C15 before lits, C13 after lits). Evidence: W1-12 ret92 + bytes 5841... (full MATCH).
F4 lit-first (W6-69/70): bytes 58+59*60 (X+60Y), not tok-first 58*60+59. RAW + HUFFMAN same order. Rule: token emits lit_run then match (S3.9/S4.3 order). Writer: S4.3 replay order clause. Evidence: both MATCH.
F5 Kraft/bitmap enforced (W1-15..18, W2-22): over (4096), under (512,1), bitmap0 all REJECT (sim OK, Apple 0). Isolated (C6+C17 PASS). Rule: S3.7.c exact 1024 + S3.8.a non-zero enforced, even for 2nd-HUFF (W2-22). Evidence: 5 cells MATCH.
F6 ib range + no minimality (W5-54/55/56/63): ib0/24 REJECT, ib23/17 with small lanes ACCEPT. Rule: S3.3.a 1..23 enforced, S3.3.e encoder minimality not enforced (any ib in range ok). Evidence: 4 cells MATCH.
F7 framing checked before use (W5-61): overflow (payload4 sum7) REJECT even with all-RAW sb0 (no lane needs). Rule: S3.3.d validated regardless of use. Evidence: MATCH.
F8 tolerance (W4-42, W5-58/62/64): over-long L7 (+1B, +27B, +19B), unused nonempty (1B+4B) all ACCEPT. Rule: E-decode (extra lane bytes ignored). Evidence: 4 cells MATCH.
F9 leftover after replay (W6-79..82): C18/19/20 leave full output in dst (60B/119B/63B/60B) with ret0. RAW + HUFFMAN same. Rule: S4.3 C18-20 after last token (when not truncated). Evidence: dst prefixes full, MATCH. Closes CR-255/257 (HUFFMAN leftover).
F10 rep1 both-esc + dc0-rep0 (W6-83/84): rep1 CF (lit esc+len esc) ACCEPT 64B, dc0-rep0 HUFF ACCEPT 60B. Rules: rep1-3 both esc allowed, dc0 with rep ok (C19 0==0). Evidence: MATCH. Closes CR-750-U2? dc0-rep0 yes (HUFFMAN).
F11 exhaustion baselines (W6-72/73/74/78): C16 (lit esc exhausted) -> dst 1B (first only). C15 (lit exceed) -> 1B. C14 (dist exhausted) -> 1B. C13 (d100>1, lit0) -> 1B. All ret0. Order: C16 during decode (before lits), C15 before lits (needs lit_run), C14 before lits? (needs new_dist flag, no lens), C13 after lits (W1-12) or before match (lit0 => written1). Dependencies force most orders (see unresolved).
F12 i>=1 lanes (W4-43/44/52): pattern prefix + large matches, byte-exact (B1 5b5c...). Rules: suffix dist i from lane i%8 (S3.11/S3.5.b), sb0 consumes 0 (L1 offset 0). Evidence: full MATCH (166B/249B/166B). Method CR-201 (hold lanes fixed? Actually distinct suffix per lane, pattern distinguishes). Closes CR-541? lane>0 yes.
F13 sb>8 + dc9..46 wrap (W3): dc9..46 sb1 + sb9 multi-byte all ACCEPT, byte-exact (all B). Rules: suffix lane wrap i%8 (S3.5.b), batches 16 (S3.5.b) cross ok (17,25,33,41), sb9 9b lanes (L0 3B rest 2B) ok. Evidence: 12 cells MATCH. Closes CR-536 wrap? Yes (all-RAW wrap, dc>=9).
F14 count-crossing (W6-65..68): lit40/41 (symbol batch 40) + dist16/17 (suffix batch 16) all ACCEPT. Rules: batches 40/16 refill ok (S3.5). Evidence: MATCH.
F15 U-sb3 + even-d (W4-45..51): sb3 d57/d65 + even d10/d12/d100 + odd d11/d13 all ACCEPT, byte-exact (B1 2b2c... etc). Rules: no parity ban, sb3 ok (S3.11). Evidence: MATCH. U-sb3 ACCEPT cell done.

## lldb TEXT ONLY (transcripts in logs/)
L1 dispatcher (lldb-W0-05.txt): libcompression 0x196303000, compression_decode_buffer 0x1963095a4 (off 0x65a4), x5=0xE05, x3=0x17 (23, W0-05 src), x1=0x2000000 (32M), x4=0 (NULL scratch). Dis 992B: pacibsp, stp, eor/cmp/csel alg mapping (0xD00/0xD05,0xA00/0xA18,0xB00/0xB02,0x200/0x205,0x500/0x505), bl scratch_size, cmp/csel, b.gt/le/lo/hs (0x890,0x5ff,0x600,0x700...). Stepped 30x to +120 (csel). TEXT ONLY (no DATA).
L2 reject (lldb-W6-71.txt): x5=0xE05, run W6-71 (src22), continue -> ret=0 (decode_one stderr). TEXT ONLY.
No Msh symbols on host (54 exports, as expected per 03). No PC census (needs H3 CEILS-site breaks + sim offset map, out of gaph1). Order via dst + dependencies (see unresolved).

## Errcode census (MOK?)
All REJECT (pred0): meas0 (31 cells: W0-01 empty? 0 (ACCEPT-empty, not REJECT), W0-06/07/08, W1-10/15/16/17/18, W2-22/24/28, W5-54/55/57/61, W6-71..82 (12 cells) + W2-21/27 (pred ACCEPT but meas0, actually REJECT) = 3+1+5+3+4+12+2 =30? Count: W0 3 (06,07,08) + W1 5 (10,15,16,17,18) + W2 3 (22,24,28) + W5 4 (54,55,57,61) + W6 12 (71-82) + W2-21/27 (2, pred ACCEPT meas REJECT) =29. Plus W0-01 (0, empty) =30 zeros. No other codes (no 1, no errno, no partial). ACCEPT (pred!=0 meas!=0): 53 cells, all ret==ds + bytes exact. W5-59 pred0 meas764 (pred-miss ACCEPT, not REJECT). So 0-only for true REJECTs. H4 selector sweep (E00/E01/E09) out of gaph1 (left to H4 lane).

## Unresolved list
U1 C14 vs C16 order (W6-71): tokFF new+esc, dist0 len0, both exhausted. Dst 58 (1B, first only, both before lits). Sim says C16 (lit decode first), but C14 (dist flag, no lens) could be first. Return 0-only, dst same (1B). Need H3 PC census (break on C14/C16 sites, compare to baselines 72/74 PCs). OPEN.
U2 C13 vs C15 order (W6-75): tok1 7F lit1 new d100, lit1 (C15) + d100>4 (C13). Sim C15 (before lits), logical C15 first (C13 after lits, W1-12). Dst messy 16B (hole + 13x58, not 3B XXX, garbage/over-write?). Dst unreliable (ret0 dst garbage). Need PC (baselines 73/78). OPEN.
U3 C13 vs C16 order (W6-76): tok1 FF, dist avail (C13 after lits) + len0 (C16 during decode). Sim C16, logical C16 first (needs len for lit_run, before C13). Dst 17B (not 3B, garbage). Need PC. OPEN.
U4 C15 vs C16 order (W6-77, also 72): tok1 C0 lit esc, len0 (C16) + lit exceed (C15, lit1 need4). Sim C16, logical C16 first (needs len for lit_run, before C15). Dst 17B (garbage). 72 single-token C16 (1B clean) vs 77 multi-token (17B messy) suggests dst garbage after tok0? Need PC. OPEN (but logical C16 first strong).
U5 count0-HUFF mode rule wording (F1): len0-HUFF REJECT both with/without header (3 cells). Is it all substreams (lit0/tok0/len0/dist0 HUFF with 0 => REJECT)? Tested len0 only. Lit0-HUFF confounded with S4.1.b (first COMP lit0 REJECT anyway). Tok0-HUFF confounded with C8 (tok0 REJECT). Dist0-HUFF untested (dist0 RAW in all gaph1, except len0-HUFF cells). Need dist0-HUFF cell (dist0 HUFF with/without header) to confirm general rule (H3? Or H2 follow-up). OPEN.
U6 F-lane7 byte-proof (F2, W5-59): ACCEPT with L7 0B (overread into index). Suffix bit from index (1, not 0) inferred (dist17 not 9), but all-B bytes indistinguishable (both copy B). Need pattern prefix (as W4-43) with L7 0B to prove suf from index (bytes differ). OPEN (H3 E-decode).
U7 maxlen11 uncraftable (W1-17 note): meta 0..10 only, so lengths >10 untransmittable via header. S3.7.a >10 REJECT may be unreachable (dead check) unless ...? Tested len10-single (Kraft under) instead. Is there a path to len11 (e.g., meta length 7 + ...? No, meta values 0..10, max 10). Record as Eastern? Actually S3.8 meta 11x3b (values 0..7, not 0..10? Wait 3b max 7, but meta alphabet 0..10 (11 values). Meta lengths 3b (0..7) for 11 symbols. Main lengths values 0..10 (11 values). Meta codes for 0..10. Main len11 would be value 11, not in 0..10, unencodable. So >10 unreachable. S3.7.a >10 check dead? Or defensive? Record OPEN (wording: MAY be unreachable, check still required? Or SHOULD?).
U8 distance==0 unreachable (W6-78 note): min d1 via (8<<sb)+low3+8*suf-7 (sb0 low0 suf0 =>1). Recent init 1, updates >=1, so 0 never. C13 distance==0 check dead? Or defensive (e.g., corrupt recent? No, recent always >=1). Record OPEN (same as U7).
U9 ib23/17 non-minimal ACCEPT (F6): ib23/17 with small lanes (max1) ACCEPT (2 cells). No minimality. But what about ib small with large lanes (ib1 with max27, W5-62/64)? ACCEPT (2 cells). So any ib 1..23 ok regardless of lanes (as long as fields describe L0-6 correctly and L7 implicit)? What about ib mismatch where fields overflow (e.g., ib1 with L0=2, needs 2b, 1b cannot encode 2)? Fields 1b max 1, L0=2 would be truncated to 0/1? Our 62/64 L0-6 are 0/1 (fit 1b), L7 large implicit (no field). Need cell with L0=2 + ib1 (field truncation) to test (does decoder use truncated field (wrong lane) or reject?). OPEN (H3 framing).
U10 H4 selector/errcode (out of gaph1): H1/H2 cells under E00/E01/E09 + census (0-only?). Gaph1 uses E05 only. Left to H4 lane. OPEN (P2 per GAPTABLE).
U11 second-build (GAP-03): all gaph1 on host27 only (single build). XBLD3 rows (sim27, Pal26.5) out of gaph1. OPEN (P1 XBLD3 lane).

## Files
PREDICTIONS.md (84 cells, BEFORE probes) + PREDICTIONS-C6FIX.md (C6 ds fix, BEFORE W1+ probes, no Apple data used, framing calcs only). forge.py (forge+sim+ctypes). decode_one.c/.decode_one (lldb harness). cells/*.bin (84 src). logs/W*.json (7 waves) + H2prefix.json (dst on REJECT) + lldb-*.txt (2 transcripts) + W1b.json W5b.json (reruns).
Counts: 84 cells (W0 8, W1 10, W2 10, W3 12, W4 12, W5 12, W6 20). MATCH 81, DIFF 3 (21,27,59). Waves run order W0->W1->W2->W3->W4->W5->W6 (stop on W0 fail? No fail, all pass). Checkpoints after each wave (logs).
Wall: READ-ALLOW only (KICKOFF, 03 full, 02 1-1001, 10 §10.2 one window 133-166, GAPTABLE, own files). No search/grep on LZMESH docs. No Part B (02 >1001). No other track. WRITE-ALLOW tmp/gaph1 only. No commits. lldb TEXT ONLY (disasm+regs+lookup, no Apple DATA). Apple decode via dlopen (ctypes + C harness, black-box). Decompiler output: none (no Ghidra/IDA, only lldb disasm in logs/, tmp/, deleted at track end? Gaph1 tmp kept for parent, track-end delete per 03? Note for coordinator).

