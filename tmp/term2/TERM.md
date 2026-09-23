# TERM — decoder termination / loop-exit matrix (clean-room, second attempt)

Scope: S4.5 / S4.8 UNPROVEN — test only. Live host codec via own harness.
Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC only.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/term2/ only.

## Harness provenance
- probe.c: own C, <compression.h>, COMPRESSION_LZMESH=0xE05 if missing. No other inputs.
- Block walk for cut points: tag 0x00 raw (5+u32le), 0x01 compressed (u16le@7+10), 0xFF END.
  Source: KICKOFF-CLEANROOM established facts + 02 S2.8 (lines 1-1001, allowed).
- Capacities: exact=FULL decoded len; +1/-1; half=exact/2; double=exact*2; huge=exact*4+1024 (capped).
- For truncated cuts: also cap_prefix = sum decoded_size of complete blocks before cut (0 if none).
- Decode trial: dst prefilled 0xAA; record ret; prefix_ok = (dst[0:ret]==input[0:ret]) when ret>0;
  match_len = longest leading match vs input (even when ret==0) to infer silent writes.
- Host: filled by run (sw_vers + dec_scratch).

## Conventions
- full = whole stream incl FF. missFF = full minus final FF byte.
- blkN = cut at end of block N (before next block/END). midB = mid first block payload.
  midF = mid first compressed footer (footer_off+5). midH = 2-byte cut (header fragment).
- ret = compression_decode_buffer return. cap = dst capacity. exact = input len.

## Run log
- R1: probe.c 140 trials. Host macOS 27.0 26A428 MacBookPro18,4. dec_scratch=65536 enc_scratch=1388428 [MEASURED].
  A1: inlen=1 enclen=7 1 raw block. B1K-run: inlen=1000 enclen=27 1 compressed block.
  C100K-pat: inlen=100000 enclen=32 1 compressed block. All walks OK (dec_sum==inlen, END final).
  No multi-block stream yet — all single-block. R1.txt kept.
- R3: probe2.c 216 trials on M1-rand4 (8 cmp), M2-words (6 cmp), R100K-raw, CRAFT-3raw. R3.txt kept.
- R4: probe3.c 28 trials (+1B/+8B gates, avail-cap, decodable-prefix, C+R and R+C splices). R4.txt kept.
- R5: probe4.c 13 trials (second-block header/payload granularity). R5.txt kept.

## Matrix (flush per row-group)

### R1-A1 raw 1B (enclen 7, `00 01 00 00 00 41 ff`) [MEASURED]
- full(7): exact(1)→ret1 mlen1 pokY; plus1(2)→1 Y; minus1(0)→0; half(0)→0; double(2)→1 Y; huge(1028)→1 Y; prefix(1)→1 Y.
- missFF(6)=blk0end(6): exact(1)→ret1 Y; plus1(2)→ret0 mlen1 (wrote byte, returned 0); double(2)→0 mlen1; huge→0 mlen1; prefix(1)→1 Y; minus1/half(0)→0.
- midB0(3),midH2(2),cut0(0): all 7 caps → ret0 mlen0.
- NOTE: raw missing-FF + cap==written(1) → returns 1 (success-looking). cap>written → 0 WITH silent 1-byte write. Matches S4.8.a shape for raw.

### R1-B1K compressed (inlen 1000, enclen 27, 1 block) [MEASURED]
- full(27): exact→1000 Y; plus1→1000 Y; minus1(999)→999 Y; half(500)→500 Y; double→1000 Y; huge→1000 Y; prefix(1000)→1000 Y.
- missFF(26)=blk0end(26): ALL 7 caps → ret0 mlen0. Incl exact(1000)→0 mlen0, minus1(999)→0 mlen0, half(500)→0 mlen0.
- midB0(13),midF0(21),midH2(2),cut0: all caps → ret0 mlen0.
- NOTE: compressed missing-FF → 0 + ZERO writes at every capacity. Exact-buffer quirk does NOT fire here. Undersized-full → ret==cap correct prefix, no error signal (3 cases: 999,500 + C cases below).

### R1-C100K compressed (inlen 100000, enclen 32, 1 block) [MEASURED]
- full(32): exact→100000 Y; plus1→100000 Y; minus1→99999 Y; half(50000)→50000 Y; double→100000 Y; huge(401024)→100000 Y.
- missFF(31)=blk0end(31),midB0(15),midF0(26),midH2(2),cut0: all caps → ret0 mlen0.
- Same shape as B1K. Single-block compressed streams never yield partial writes on truncation.

### R2scan — block-shape survey, own synthetic inputs [MEASURED]
- rand4-500K: 500000→146969, 8 cmp blocks (dec 16772,39746,77708,77705,77919,77667,77659,54824). WALKOK.
- rand16-500K: 500000→296999, 15 cmp blocks. WALKOK.
- rand256-100K: 100000→100006, 1 raw block (fallback). WALKOK.
- words-500K: 499995→104501, 6 cmp blocks. WALKOK.
- mixed-200K: 200000→100209, 3 cmp blocks, bo≈enc-10 (RAW-mode byte regions). WALKOK.
- per64-300K: 300000→97, 1 cmp block. counter-500K: 500000→39362, 3 blocks. rand4-2M: 28 blocks. words-2M: 19 blocks. All WALKOK.
- Encoder never emitted multi-block with raw blocks here; raw-multi must be hand-crafted. R2scan.txt kept.

### R3-M1 rand4-500K, 8 cmp blocks, dec 16772/39746/77708/77705/77919/77667/77659/54824 [MEASURED]
- full(146969): exact→500000 Y; plus1→500000; minus1→499999 Y; half(250000)→250000 Y; double/huge→500000. Undersized-full → ret==cap correct prefix.
- missFF(146968): exact/plus1/minus1/double/huge/prefix → ret0 mlen=445176 (=sum blocks 0..6, all-but-last). half(250000)→250000 Y (cap filled before failing block).
- blk0end(5366,pre16772): all 7 caps → ret0 mlen0. Even prefix(16772)→0.
- blk3end(62615,pre211931): all caps → ret0 mlen=134226 (=sum blocks 0..2). prefix(211931)→0 (last complete block contributes 0).
- midB0(2683),midF0(5361),midH2(2),cut0: all → ret0 mlen0.
- midB3(51228,pre134226),midF3(62610,pre134226): big caps → ret0 mlen134226; prefix(134226)→134226 Y. QUIRK FIRES mid-block+mid-footer with cap==decodable-prefix.
- fullPlus00/fullPlusFF (extra trailing byte): exact+huge → 500000 Y. Trailing byte after END ignored.
- R3.txt kept.

### R3-M2 words-500K, 6 cmp blocks, dec 26749/57857/110121/110970/109968/84330 [MEASURED]
- full: exact→499995 Y; minus1→499994 Y; half(249997)→249997 Y; others→499995.
- missFF: →0 mlen=415665 (=sum first 5); half→249997 Y.
- blk0end: all →0/0. blk2end(pre194727): all →0 mlen84606 (=first 2); prefix→0.
- midB2(pre84606): big→0 mlen84606; prefix(84606)→84606 Y. midF0: all 0/0.
- Same shape as M1. Two corpora agree.

### R3-R100K single raw 100KB (encoder fallback) [MEASURED]
- full: exact→100000 Y; minus1→99999 Y; half→50000 Y.
- missFF=blk0end(100005): exact→100000 Y; prefix→100000 Y; minus1→99999 Y; half→50000 Y; plus1/double/huge→0 mlen100000 (silent full write, ret 0). QUIRK FIRES incl big raw.
- midB0(50002): all big caps →0 mlen=49997 (=cut-5, available payload copied); prefix(0)→0/0.
- midH2,cut0: all 0/0.

### R3-CRAFT 3 raw (1000 H + 2000 W + 500 rnd, own bytes, WALKOK) [MEASURED]
- full(3516): exact→3500 Y; minus1→3499 Y; half→1750 Y. Crafted multi-raw decodes; format understood.
- missFF=blk2end: exact→3500 Y; minus1→3499 Y; half→1750 Y; plus1/double/huge→0 mlen3500.
- blk0end(pre1000): big→0 mlen1000; prefix(1000)→1000 Y. blk1end(pre3000): big→0 mlen3000; half(1750)→1750 Y; prefix(3000)→3000 Y.
- midB1(2007, 1 complete + 997 avail): big→0 mlen1997 (=1000+997, raw partial contributes); half→1750 Y; prefix(1000)→1000 Y.
- fullPlus00: exact+huge→3500 Y. midH2,cut0: 0/0.
- Raw rule: byte-granular; source-out-no-END → written iff written==capacity else 0. Failing partial raw block still contributes available bytes.

### R4 mechanism micro-probe, 28 trials [MEASURED]
- B+1B (empty-bitstream block + 1 trailing 0x00): exact(1000)→1000 Y; plus1→0 mlen1000; half→500 Y; huge→0 mlen1000. B+8B: identical 4/4.
- M1b0+1B (nonempty-bitstream block0 + 1B): dec0(16772)→16772 Y; +1→0 mlen16772; half0→8386 Y; huge→0 mlen16772. M1b0+8B: identical 4/4.
- Gate for a COMPLETE trailing compressed block = 1 following byte (C7 shape); 1B vs 8B no difference. [INFERRED: look-ahead satisfiable from block's own footer bytes; C7 is the binding gate here. Chain: complete-block+1B decodes full bytes in both bitstream-empty and bitstream-nonempty cases.]
- Rmid midB0(50002)+avail(49997)→49997 Y; avail-1(49996)→49996 Y. Raw byte-granular rule closed.
- M1b3e blk3end+decpre(134226)→134226 Y. Boundary-cut quirk with decodable-prefix (all-but-last).
- CR-splice (B1K block + raw Z*10 + FF, own splice, full→1010 Y half→505 Y): missFF(41)+exact(1010)→1010 Y; +huge→0 mlen1010. Compressed prefix C7-passing → all bytes decode → quirk fires across mixed stream.
- CR blk0end(26, raw excl by cut): exact/prefix/half → 0 mlen0. Same bytes as B1K-missFF; consistent.
- RC-splice (raw H*100 + B1K block + FF) full: exact+huge → 0 mlen100. Raw prefix written, compressed rejected. [INFERRED: replay offset-sensitive (first-byte/C18); chain: mlen==100 exactly. Out of scope to fully explain; termination shape (written≠cap→0) still fits.]
- R4.txt kept.

### R5 second-header granularity, 13 trials [MEASURED]
- CR2 rawTag(27)/rawHpart(30)/rawHfull(31): cap1000→1000 Y; exact(1010)/huge→0 mlen1000. Compressed decoded (trailing present), raw header incomplete/empty adds 0.
- CR2 rawPpart(36, 5 payload avail): cap1000→1000 Y; cap1005→1005 Y; exact/huge→0 mlen1005.
- R5.txt kept.

## Totals
- 397 decode trials (R1 140 + R3 216 + R4 28 + R5 13) + 9-encode survey (R2scan). 0 pok=N, 0 ret>cap anomalies.
- Streams: 1B raw, 1KB/100KB single-compressed, 500KB 8-block + 6-block multi-compressed, 100KB single raw, crafted 3-raw, C+R splice, R+C splice. All encoder streams WALKOK.

## Verdicts
- Loop-exit rule: CONFIRMED with refinement [MEASURED]. END→written; trailing bytes after END ignored (fullPlus00/FF→exact Y, 6 trials). Source-out-no-END→written iff written==capacity else 0, where written:=decodable-prefix bytes: complete raw blocks fully + complete compressed blocks EXCEPT trailing one lacking a following byte + available bytes of trailing partial raw block; partial compressed contributes 0 (block-atomic). ret==0 with written>0 always leaves silent correct prefix (mlen==written every time).
- Exact-buffer quirk S4.8.b: CONFIRMED refined [MEASURED]. Truncated + cap==written → success-looking correct prefix (fires: raw all cuts; compressed mid-block/mid-footer/multi-missFF/boundary with cap==decodable-prefix e.g. 134226/84606/1010/49997/1005/3500/100000/1). NOT firing: single-compressed missFF + nominal-exact (1000→0 mlen0) since written==0. Naive "full-exact always succeeds" reading is FALSE; "cap==decodable" reading TRUE.
- Undersized destination: CONFIRMED [MEASURED]. ret==capacity + correct prefix + zero error signal, on full streams (minus1/half all Y) and truncated streams whenever cap≤written (250000/1750/500/8386/49996/1000/505 etc. all Y). Indistinguishable from exact-fit success in every trial.
- Complete-trailing-compressed-block gate: 1 following byte suffices (C7 shape); empty- and nonempty-bitstream blocks identical; 1B vs 8B no difference (16 trials) [MEASURED]. [INFERRED: C7 binding here, not look-ahead; chain in R4.]

## Unresolved
- U1: mid-bitstream fail mechanism (header/footer validation vs lane look-ahead order) not separated. Needs validation-matrix probing; out of scope.
- U2: RC-splice reject cause (first-byte/C18 suspected, mlen==100 chain) — replay semantics, out of scope; termination shape fits rule.
- U3: single Apple build only (macOS 27.0 26A428 host). No second-build cross-check (R3.41).
- U4: empty-input stream (`ff`) + cap 0 untested (ret 0 ambiguous by construction).
- U5: trails longer than 1 byte / valid blocks after END untested (first-END-stop assumed).
- U6: bad-tag mid-stream termination shape untested (corruption turf).
