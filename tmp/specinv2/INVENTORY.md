# SPECINV2 — 02 Part A clause inventory (02 lines 1-1004 ONLY)
Source: docs/02-format-spec.md windows of 250 lines. Part A = UNPROVEN hypotheses.
Status: NEEDS-MEASURED | NEEDS-SYMBOL | NEEDS-INFERRED | TBC-OPEN
03 refs = docs/03-clean-room-re.md sections.

## Window 1 — lines 1-250

| ID | Claim | Evidence cited in 02 | Status |
|---|---|---|---|
| S1.3-stream | stream = one encode call output | none (def) | NEEDS-INFERRED |
| S1.3-block | block = raw/compressed/end | none (def) | NEEDS-INFERRED |
| S1.3-decoded_size | decoded_size = original bytes block reconstructs | none (def) | NEEDS-INFERRED |
| S1.3-byte_region | byte_region = un-entropy-coded substream payloads | none (def) | NEEDS-MEASURED |
| S1.3-bitstream/lane | bitstream = 8-lane Huffman region, 8 indep readers | none (def) | NEEDS-SYMBOL |
| S1.3-footer | footer = 10B trailer flags+counts | none (def) | NEEDS-MEASURED |
| S1.3-substream | 4 substreams: lit/token/lenbyte/dist | none (def) | NEEDS-MEASURED |
| S1.3-token | token byte = litrun+matchlen+distselector | none (def) | NEEDS-MEASURED |
| S1.3-recent_distance | 4 remembered distances usable w/o recoding | none (def) | NEEDS-SYMBOL |
| S1.3-window/scratch | window vs scratch distinct (see S4.2.d) | fwd-ref S4.2.d | NEEDS-MEASURED |
| S1.5-le | all container+footer ints LE; u16le/u32le | none (convention) | NEEDS-MEASURED |
| S1.5-lsb | bits LSB-first from LE 64b window; Huff codes bit-reversed | fwd-ref S3.7 | NEEDS-SYMBOL |
| S1.5-bitnum | bit0=LSB; token[7:6]=bits7,6 | none | NEEDS-INFERRED |
| S1.5-offsets | compressed-block offsets from block byte0 (tag) | none | NEEDS-MEASURED |
| S1.6-MAX_SIZE | MAX_SIZE=0x7fffffff; max in/out/decoded block | TBC OF-02 | TBC-OPEN |
| S1.6-DECODE_SCRATCH | DECODE_SCRATCH=65536 = Apple 64KB | APPLE-DOC claim | NEEDS-MEASURED |
| S1.6-HUFFMAN_SCRATCH | HUFFMAN_SCRATCH=2576 reserved portion | none | NEEDS-SYMBOL |
| S1.6-RAW_HEADER | RAW_HEADER=5 | S2.2 table | NEEDS-MEASURED |
| S1.6-COMP_HEADER | COMP_HEADER=9 | S2.3 table | NEEDS-MEASURED |
| S1.6-FOOTER | FOOTER=10 | S2.5 table | NEEDS-MEASURED |
| S1.6-4GB | Apple doc: block up to 4GB; u32le ceiling vs MAX_SIZE reject | APPLE-DOC + ref-impl | TBC-OPEN (OF-02) |
| S2.1-grammar | stream:=block* END; END=0xFF; no magic/ver/len/checksum | G1.NO-MAGIC G1.NO-CHECKSUM | NEEDS-MEASURED |
| S2.1.a-mixed | raw+compressed freely interleaved; observed mixed | G1.MIXED-BLOCKS | NEEDS-MEASURED |
| S2.1.b-badtag | tags 0x02-0xFE invalid; decoder MUST return 0 | G1.BADTAG-ZERO | NEEDS-MEASURED |
| S2.2-raw | raw: tag0x00 + u32le decoded_size(!=0) + data; len 5+size | G1.RAW-AT-5 | NEEDS-MEASURED |
| S2.2.a-verbatim | data[] byte-identical to input; 17 sizes 64B-33554432B | G1.RAW-AT-5 | NEEDS-MEASURED |
| S2.2.b-overhead6 | single raw + END = size+6; worst-case const +6 | G1.OVERHEAD-6 | NEEDS-MEASURED |
| S2.3-comp | comp: tag0x01+u32le size+u16le bitstream_off+u16le footer_off+regions; len footer_off+10 | none (S2.4+S3.12 cited) | NEEDS-MEASURED |
| S2.3.a-correction | off5/7 = section offsets not substream lens; prior sA/sB wrong | ref-C + S2.4 + S3.12 | NEEDS-MEASURED |
| C1 | remaining>=9 header present | none | NEEDS-MEASURED |
| C2 | decoded_size!=0 | none | NEEDS-MEASURED |
| C3 | decoded_size<=MAX_SIZE (OF-02) | OF-02 | TBC-OPEN |
| C4 | bitstream_offset>=9 | none | NEEDS-MEASURED |
| C5 | bitstream_offset<=footer_offset | none | NEEDS-MEASURED |
| C6 | footer_offset<decoded_size; comp strictly smaller | none | NEEDS-MEASURED |
| C7 | footer_offset+10<remaining; ≥1 byte follows | none | NEEDS-MEASURED |
| S2.4.a-rawfallback | encoder emits raw when comp>=raw (C6 cause) | C6 | NEEDS-MEASURED |
| S2.4.b-strictlt | C7 strict <: never last; 8B lookahead landing (S3.4) | fwd S3.4 | NEEDS-SYMBOL |
| S2.4.c-65545 | comp total ≤65545 (u16le ceiling) | C7 arith | NEEDS-MEASURED |
| S2.5-footer | footer 10B: flags,tok_cnt,len_cnt,lit_cnt,dist_cnt (order!) | none | NEEDS-MEASURED |
| S2.5-decodeorder | decode order lit,tok,len,dist ≠ footer order | fwd S3.6 | NEEDS-MEASURED |
| S2.5-flags | flags[2:0..11:9] per-stream modes 0RAW 1REPEAT 2HUFF 3-7 rsvd | none | NEEDS-MEASURED |
| S2.5-flags-resv | flags[15:12] zero observed; TBC | observed Apple out | TBC-OPEN (OF-03) |
| S2.5.a-ap pledoc | footer resv bits = flags[15:12]; header resv = decoded_size bit31 (believed) | APPLE-DOC quote | TBC-OPEN (OF-02/03) |
| S2.5.b-resvmode | MUST reject modes 3-7; flags[15:12] reject/ignore TBC; ref ignores | ref-impl behavior | TBC-OPEN (OF-03) |
| C8 | token_count!=0 | none | NEEDS-MEASURED |
| C9 | token_count<=decoded_size | none | NEEDS-MEASURED |
| C10 | length_count<=decoded_size | none | NEEDS-MEASURED |
| C11 | literal_count<=decoded_size | none | NEEDS-MEASURED |
| C12 | distance_count<=token_count (≤1 dist/token) | grammar | NEEDS-MEASURED |
| S2.7-degenerate | empty→`ff`; "A"→7B `00 01..41 ff`; "AB"→8B ... (table cont. w2) | none | NEEDS-MEASURED |

### Window1 TBC/OF → settling experiment (03 cites)
- OF-02 MAX_SIZE/bit31/4GB: TBC-OPEN. Settle: §7.3 probe + §7.8 differential: craft blocks decoded_size 0x7fffffff/0x80000000/0xffffffff feed decode, record accept/reject + encode-side max block split (§7.8 corpora sweep); §5 symbol read maxDistance-adjacent bound checks + §7.4 dispatch/step bound constant (§9 Stage3/4).
- OF-03 flags[15:12]: TBC-OPEN. Settle: §7.8 differential: flip each bit 12-15 in footer of valid Apple stream, decode, record accept/ignore/reject + output equality (§9 Stage4); §7.4 confirm decoder never loads bits (breakpoint on footer parse) (§9 Stage3).
- S1.6-HUFFMAN_SCRATCH 2576: NEEDS-SYMBOL. Settle: §7.6 scratch pre/post diff extent + §5 table attribution of built-table region (§9 Stage1/3); corroborate §6.4 LUT geometry in scratch-post (§9 Stage2).
- S1.3 8-lane claim + S1.5 LSB/bit-reversed: NEEDS-SYMBOL. Settle: §7.5 input-cursor direction (forward=Huff) + output-site count (copy-loop inventory) (§9 Stage3); §6.4 Kraft/LUT-runs/permutation over __const + scratch-post (§9 Stage2); R3.28 requires dynamic corroboration.

### Window1 constants → confirm targets
- 0xE05 selector; 0x00/0x01/0xFF tags; 0x02-0xFE invalid; 5/9/10 header/footer; 65536; 2576; 0x7fffffff; 65545 (derived); 8 lanes; 64-bit window; 8B lookahead; modes 0/1/2, rsvd 3-7; flags bits 2:0/5:3/8:6/11:9/15:12; +6 overhead; 17-size raw check 64B-33554432B.

## Window 2 — lines 251-500

| ID | Claim | Evidence cited in 02 | Status |
|---|---|---|---|
| S2.7-degenerate2 | G1.DEGENERATE-HEX exact bytes | G1.DEGENERATE-HEX | NEEDS-MEASURED |
| S2.7.a-empty | empty input → END alone; encoder special-cases 0 | none | NEEDS-MEASURED |
| S2.7.b-minoverhead | min overhead 6B non-empty, 1B empty | none | NEEDS-MEASURED |
| S2.8-walk | walk: FF end; 00 +=5+u32; 01 +=u16@7+10; else reject | none (algo) | NEEDS-MEASURED |
| S2.8.a-walkexact | 5 corpora: sum decoded_size=inlen; FF final byte, 0 trailing | G1.WALK-EXACT | NEEDS-MEASURED |
| S2.8.b-cheaptest | walk = stage1 conformance, no entropy decode | fwd 04 | NEEDS-INFERRED |
| S2.9.a-nofixed | no fixed block size; smooth linear, no step 64K/128K/256K/1M | G1.NO-FIXED-BLOCK | NEEDS-MEASURED |
| S2.9.b-causal | boundaries causal fn of input prefix; byte-ident leading blocks | G1.PREFIX-CAUSAL | NEEDS-MEASURED |
| S2.9.c-53K | steady ≈53000B/block raw, warmup ≈9500,22000; encoder budget | G1.BLOCK-53K + fwd S5.4 | NEEDS-MEASURED |
| S3-frame | LZ77 + length-limited Huff + lazy parser (Apple frame) | APPLE-DOC quote | NEEDS-INFERRED |
| S3-TBC38 | TBC strength: ref-impl byte-ident 38/38 corpus×selector | ref-impl (NOT evidence) | TBC-OPEN |
| S3.1-4streams | 4 substreams: lit u8 / token u8 / lenbyte u8 / dist sym+suffix | none (struct) | NEEDS-MEASURED |
| S3.1-name | name reading: 4 streams × 8 lanes (plausible, non-normative) | none | NEEDS-INFERRED |
| S3.2-modes | per-stream mode: 0 RAW count bytes; 1 REPEAT 1B×count; 2 HUFF count syms | S2.5 flags | NEEDS-MEASURED |
| S3.2.a-bytecursor | RAW/REPEAT from byte_region[9..bitstream_off), cursor order 0-3, MUST NOT pass | none | NEEDS-MEASURED |
| S3.2.b-emptyraw | count==0 → mode RAW consumes 0B observed | observed Apple out | NEEDS-MEASURED |
| S3.2.c-huffnonempty | HUFFMAN requires non-empty bitstream; bitstream==footer + HUFF → reject | none | NEEDS-MEASURED |
| S3.2.d-repeatfill | REPEAT = const fill, no table/state reuse; every HUFF sends own table | fwd S3.8 | NEEDS-MEASURED |
| S3.2.e-nostate | only recent_dist[4]+output cross blocks; lanes/tables/cursors reset | fwd S3.12.b S4.2.c | NEEDS-MEASURED |
| S3.3-layout | region = payload(lane0..7 concat) + index(7 packed lens + index_bits top5) | none | NEEDS-SYMBOL |
| S3.3-formula | index_bits=last>>3; index_size=max(4,(7*ib+12)/8); payload=region-index | none | NEEDS-SYMBOL |
| S3.3.a-indexbits | index_bits MUST 1..23; upper 23 TBC | none | TBC-OPEN (OF-04) |
| S3.3.b-reggt | region_size MUST > index_size | none | NEEDS-MEASURED |
| S3.3.c-indexpack | 7 fields index_bits each LSB-first contig; field i = lane i bytelen; lane7 implicit | none | NEEDS-SYMBOL |
| S3.3.d-lanestart | lane i start = sum fields 0..i-1; lane0=0; MUST ≤payload | none | NEEDS-SYMBOL |
| S3.3.e-encchoice | encoder index_bits=floor(log2(maxlane))+1; ≥5 spare bits self-describing | none | NEEDS-MEASURED |
| S3.3.f-u32load | field read = u32le@(payload+(i*ib)/8)>>(i*ib)%8 mask; MUST 4B avail | none | NEEDS-SYMBOL |
| S3.4-window | 64b window + sentinel refill: reload 8B>>intrabyte, bit63=1; read n = low n | none (technique) | NEEDS-SYMBOL |
| S3.4.a-lookahead | refill MUST 8B readable in whole remaining src; else reject (C7 strict cause) | S2.4 C7 | NEEDS-MEASURED |
| S3.4.b-paybound | refill MUST fail if lane bitoff > payload*8 | none | NEEDS-MEASURED |
| S3.4.c-57bits | ≥57 usable bits/refill → batching 40 syms ≤10b ×8 lanes | S3.5 | NEEDS-SYMBOL |
| S3.5.a-batch40 | Huff decode batches 40; all-8 refill/batch; sym i → lane i%8; end when short | none | NEEDS-SYMBOL |
| S3.5.b-batch16 | dist suffix batches 16, same refill + i%8 | none | NEEDS-SYMBOL |
| S3.5.c-laneassign | batch sizes load-bearing; per-sym refill OK; lane assign MUST i%8 | none | NEEDS-SYMBOL |
| S3.6-order | decode order lit,tok,lenbyte,dist(syms then suffix); lanes stateful shared | none | NEEDS-MEASURED |
| S3.6.a-hdr0 | each HUFF substream own header from lane0 (S3.8), round-robin cont., no realign | fwd S3.8 | NEEDS-SYMBOL |
| S3.6.b-suffixpass | dist suffix separate pass after 4 streams, at leftover bitpos | fwd S3.10 | NEEDS-SYMBOL |
| S3.7.a-max10 | codelens ≤10 else reject | none | NEEDS-SYMBOL |
| S3.7.b-canon | canonical ascending recurrence code=(code+cnt[len-1])<<1 | none | NEEDS-SYMBOL |
| S3.7.c-kraft1024 | sum 2^(10-len)==1024 else reject; empty table reject; only malformed defense | none | NEEDS-SYMBOL |
| S3.7.d-bitrev | table fill bit-reversed: idx=rev(C,L) stride 2^L over 2^maxlen; entry=(sym<<8)\|L | S1.5 | NEEDS-SYMBOL |
| S3.7.e-1sym | decode: mask low maxlen, index, consume entry&0xFF, emit >>8; maxlen actual | none | NEEDS-SYMBOL |
| S3.8-hdr | HUFF hdr: refill0, 11×3b meta_len[0..10], refill0, 32b group_bitmap lane0 only | none | NEEDS-SYMBOL |
| S3.8-steps | build meta(Kraft) → used=8*popcount → decode used lens RR → scatter groups → build256 → decode count | S3.5 S3.7.c | NEEDS-SYMBOL |
| S3.8.a-nonzero | group_bitmap MUST !=0 | none | NEEDS-MEASURED |
| S3.8.b-meta11 | meta alphabet 0-10; 3b caps meta lens 7; encoder limits 5 | none | NEEDS-SYMBOL |

### Window2 TBC/OF → settling experiment (03 cites)
- OF-04 index_bits ≤23: TBC-OPEN. Settle: §7.8 differential: craft/forged blocks with index_bits 0,1,23,24,31 decode → accept/reject boundary (§9 Stage4); §7.4/§7.6 static+dynamic: bound constant in lane-index parse + scratch bitstream parse (§9 Stage3); §5 attribute owning fn (§9 Stage1).
- S3-frame/S3-TBC38 38/38: TBC-OPEN (ref-impl ≠ evidence). Settle: §7.8 re-derive each S3 clause on host encoder oracle + §9 Stage5 second-build diff; R3.39 static=hypothesis until differential confirms.
- S3.3-3.5 lane/bitreader/batch claims: NEEDS-SYMBOL. Settle: §7.5 cursor watchpoints (output-site count + input monotonic) (§9 Stage3); §7.6 scratch-post LUT geometry + §6.4 runs-hist (§9 Stage2/3); §7.4 step dispatch→msh_decode inner loop refill idiom (counts 8B/64b/sentinel) (§9 Stage3).
- S3.7-3.8 Huff construct/header: NEEDS-SYMBOL. Settle: §6.4 Kraft(Fraction)/len-limit/LUT-runs-hist/permutation scans over __const + scratch-post (§9 Stage2); §7.6 built-table dump diff (§9 Stage3); R3.28 dynamic corroboration required.
- S2.9.c 53K budget: NEEDS-MEASURED. Settle: §7.8 alphabet-size sweep block-split measurement (§9 Stage4); encoder-side (S5) not decoder; §7.3 probe n-sweep.

### Window2 constants → confirm targets
- 6/1 overhead; walk +5/+10 arith; 5 corpora; 64K/128K/256K/1M no-step; ≈53000/9500/22000; 38/38; 4 substreams; modes 0/1/2; orders 0,1,2,3 vs lit,tok,len,dist; 8 lanes; index 7 fields, top5 bits >>3, max(4,(7ib+12)/8); ib 1..23; u32le load 4B; 64b window bit63 sentinel; 8B lookahead; payload*8 bound; ≥57 bits; batches 40/16; i%8; maxlen 10; Kraft 1024=2^10; table (sym<<8)\|L; 11×3b meta; 32b bitmap; used=8*popcount; 256 syms; meta cap 7, enc limit 5.

## Window 3 — lines 501-750

| ID | Claim | Evidence cited in 02 | Status |
|---|---|---|---|
| S3.8.c-groups8 | unit = 8-sym group; 0x41,42 transmit 0x40-47; explains TABLE-FLAT | G1.TABLE-FLAT | NEEDS-SYMBOL |
| S3.8.c-supersede | no-transmitted-table/adaptive verdict SUPERSEDED; size-curve wrong family | 11-risks note | NEEDS-INFERRED |
| S3.8.d-degenmeta | 1-value meta: 1b codes to used + sym0 (or sym1); decoder no special case | none | NEEDS-SYMBOL |
| S3.9-token | token: lit[7:6] 0-2/3esc; new[5]; rep[4:3] iff !new; len[2:0] iff !new else [4:0]; limit 31/7 | none | NEEDS-SYMBOL |
| S3.9.a-decode | lit_run=decode_len(lit,3); code=decode_len(len,limit); match_len=code+2 | S3.10 | NEEDS-SYMBOL |
| S3.9.b-min2 | FORMAT min match=2; code0 legal MUST accept; 1x/block terminator | S5.3.a | NEEDS-MEASURED |
| S3.9.c-min9 | ENCODER min useful=9; hash 8B words, 9B lookahead; step L=9 -3B | G1.MINMATCH9 | NEEDS-MEASURED |
| S3.9.d-noconflate | decoder enforcing 9 rejects legal streams incl terminators | S3.9.b/c | NEEDS-MEASURED |
| S3.10-escape | decode_len: short!=esc short; extra=*c++; 255 to u32le; ret esc+extra | none | NEEDS-SYMBOL |
| S3.10.a-curbound | cursor MUST NOT pass lenbytes end; 4B read MUST 4B avail | none | NEEDS-MEASURED |
| S3.10.b-enc255 | enc writes min(v,255); v>=255 also full u32le; v==255 5B ff ff000000 | none | NEEDS-MEASURED |
| S3.10.c-added | escapes added: run300 = 3+297 | S3.10 | NEEDS-MEASURED |
| S3.11-dist | dist sym(7:3 sb,2:0 low3)+suffix lane i%8; d=(8<<sb)+low3+8*suf-7 | none | NEEDS-SYMBOL |
| S3.11.a-encinv | enc: v=d+7; sb=floor(log2 v)-3; low3=v&7; suffix=low sb of v>>3; lead1 implicit | none | NEEDS-SYMBOL |
| S3.11.b-bias7 | +7/-7 so d=1 representable sb=0 | S3.11 | NEEDS-SYMBOL |
| S3.11.c-maxdist | 5b range huge; eff max via C13 + MAX_SIZE; true enforced max TBC | S4.3 C13 | TBC-OPEN (OF-05) |
| S3.11.d-suffixpass | suffix separate pass after 4 streams, batch16, substream order; no interleave | S3.6.b S3.5.b | NEEDS-SYMBOL |
| S3.12-init1111 | recent[4] init 1,1,1,1 at STREAM start | none | NEEDS-SYMBOL |
| S3.12.a-mtf | per-token sel=new?4:rep; d=next/recent[sel]; shift min(sel,3)..1; recent[0]=d | none | NEEDS-SYMBOL |
| S3.12.b-persist | recents persist across blocks; stream state; sequential reason 2 | S4.2 | NEEDS-MEASURED |
| S3.12.c-encsave | enc saves recents pre-block, restores if raw fallback; else silent diverge | none | NEEDS-MEASURED |
| S3.13-worked27 | A x16777216 to 27B exact hex + field table | G1.RUN-27 | NEEDS-MEASURED |
| S3.13-replay | flags 0x0009 (1,1,0,0); consume 41/07/fff6ffff00; tok0x07 rep0 esc len16777215; tot 16777216 | S4.1 S4.4 | NEEDS-MEASURED |
| S3.13.a-smoke | worked example = best smoke test; implement first | none | NEEDS-INFERRED |
| S4.1.a-firstbyte | global outoff==0: emit lit[0], adv out+lit, before tokens | none | NEEDS-MEASURED |
| S4.1.b-firstlit0 | first block comp + literal_count==0 MUST reject | none | NEEDS-MEASURED |
| S4.1.c-once | fires 1x/stream on global off, not per-block; else 1B shift | none | NEEDS-MEASURED |
| S4.2.a-crossblock | matches cross blocks; token matched off 800000 about 17 blocks back | G1.CROSS-BLOCK | NEEDS-MEASURED |
| S4.2.b-sequential | blocks not indep decodable; no parallelism; perf elsewhere | S4.2.a, 09 | NEEDS-INFERRED |
| S4.2.c-outwin | window = output buffer; flat gain 256B-16777216B no falloff; refs dst | G1.WINDOW-16M | NEEDS-MEASURED |
| S4.2.d-scratch64k | scratch 64K = working (4 substreams + Huff); NOT window; early 64K-window wrong | Apple doc + S4.2.c | NEEDS-MEASURED |
| S4.2.e-layout | layout consec 32B-round: dist u32 4xcnt, distsyms, lenbytes, lits, toks; +2576 le 65536 else reject; OF-10 | OF-10 | NEEDS-SYMBOL |
| C13 | reject dist==0 or dist>bytes_written_so_far | none | NEEDS-MEASURED |
| C14 | reject new_dist set but dist substream exhausted | none | NEEDS-MEASURED |
| C15 | reject literal copy exceeding literal_count | none | NEEDS-MEASURED |
| C16 | reject length cursor passing length_bytes end | none | NEEDS-MEASURED |
| C17 | after last token (untruncated): bytes_written==block_start+decoded_size | none | NEEDS-MEASURED |
| C18 | literal_offset==literal_count | none | NEEDS-MEASURED |
| C19 | distance_offset==distance_count | none | NEEDS-MEASURED |
| C20 | length_cursor==length_end exactly | none | NEEDS-MEASURED |

### Window3 TBC/OF to settling experiment (03 cites)
- OF-05 true max distance: TBC-OPEN. Settle: 7.8 sweep D 1..2^24+ crafted/forged dist syms (Stage4); 5 read MshFilterMatch.maxDistance (Stage1) + 6.5 magnitude buckets to 2^24 (Stage2); corroborate G1.WINDOW-16M.
- S3.9.b min2 vs S3.9.c min9: NEEDS-MEASURED. Settle: 7.8 L-sweep 1..600 fixed D + forged len2 decode (Stage4); 6.5 length-bucket first-entry==9 cross-check (Stage2); 7.5 output-site inventory (Stage3).
- S3.9/S3.10/S3.11 token/len/dist arith: NEEDS-SYMBOL. Settle: 7.4 step msh_decode token/len/dist parse + 7.5 loops (Stage3); 6.5 bucket_scan w=1,2,4 full const (Stage2, R3.27); 7.6 scratch-post extents (Stage3).
- S3.12 recents 1,1,1,1+MTF+persist: NEEDS-SYMBOL. Settle: 5 dump rep_distance/4/8 + Pal/Msh diff (Stage1/5); 7.8 cross-block crafted matches (Stage4); 7.4 update idiom (Stage3).
- S3.13 27B worked vector: NEEDS-MEASURED. Settle: 7.3 probe A x16777216 reproduce exact 27B host (Stage3/4); Stage5 second-build re-encode.
- S4.1 first-byte rule: NEEDS-MEASURED. Settle: 7.8 first-block-comp vs raw minimal inputs + lit0 forged reject (Stage4).
- S4.2.e scratch layout/32B/le65536: NEEDS-SYMBOL. Settle: 7.6 scratch pre/post diff + 32B-rounding (Stage3); 5 ownership table-build region (Stage1); OF-10 over-alloc check.

### Window3 constants to confirm targets
- groups 8; 0x40-47; 1b degen; token bits 7:6/5/4:3/2:0/4:0; esc 3/7/31; limit 31/7; +2; min 2 vs 9; 8B hash; 9B lookahead; -3B L=9; extra 255 to u32le; 5B 255 case; 300=3+297; dist 7:3/2:0; sb 0-31; d=(8<<sb)+low3+8*suf-7; v=d+7; sb=log2-3; bias 7; batch16; recents 1x4 slots sel0-4; 27B; 16777216/16777206/16777213/16777215; flags 0x0009 modes 1,1,0,0; counts 1/5/1/0; tok 0x07; 800000 cross; 17 blocks; 256B-16MiB flat; 64K; 32B round; order dist-syms-len-lit-tok; 4xcnt; 2576; le65536.

## Window 4 — lines 751-1004 (HARD STOP 1004; Part B header only)

| ID | Claim | Evidence cited in 02 | Status |
|---|---|---|---|
| C21 | block filled exactly but tokens remain, reject | none | NEEDS-MEASURED |
| S4.3.a-weakcheck | C18-20 self-checking counts, NOT integrity (S4.6) | S4.6 | NEEDS-INFERRED |
| S4.4.a-overlap | match copy byte-by-byte forward; dist1 len100 = 100x; no memcpy | none | NEEDS-MEASURED |
| S4.4.b-clamp | lit+match copies clamped to remaining capacity; mid-match prefix legal | none | NEEDS-MEASURED |
| S4.5-errtable | trunc to 0 (8 cuts); undersize to capacity nosig; badtag 0; foreign 0; corrupt may silent; forgedsize 0 exc true+1 | G1.TRUNC-ZERO PARTIAL-NOSIG BADTAG-ZERO FOREIGN-REJECT SILENT-CORRUPT FORGED-SIZE | NEEDS-MEASURED |
| S4.5.a-walkfirst | caller MUST walk framing S2.8 sum raw_size to FF; first-block-only under-allocs; silent trunc | S2.8 S2.1 S4.5 | NEEDS-INFERRED |
| S4.6.a-nocheck | no checksum anywhere block/stream | none | NEEDS-MEASURED |
| S4.6.b-1bit | 1-bit flip can return correct len wrong content; off 256/998/1024 in 1996B to 4096B first 2861/3592/1760 ok | G1.SILENT-CORRUPT | NEEDS-MEASURED |
| S4.6.c-novalidate | port MUST NOT present decode as validating; apps layer digest; doc all APIs | S4.6.b | NEEDS-INFERRED |
| S4.6.d-oftencaught | corruption often 0 via Kraft S3.7.c + counts S4.3, never reliable; Huff payload flip passes | S3.7.c S4.3 | NEEDS-MEASURED |
| S4.7.a-zlibfalse | Apple raw-deflate false-accepts LZMESH: 1991B garbage not 0; LZFSE same on ZLIB | G1.ZLIB-FALSE-ACCEPT | NEEDS-MEASURED |
| S4.7.b-nosniff | dispatcher MUST NOT try ZLIB before LZMESH; better no sniff; no magic; carry alg out-of-band | S2.1 | NEEDS-INFERRED |
| S4.8.a-termloop | loop while written<cap and pos<size; ret written at END; src-out w/o END: ret written iff ==cap else 0 | none | NEEDS-MEASURED |
| S4.8.b-truncfit | truncated stream in exactly-sized buf can look success | S4.5.a | NEEDS-MEASURED |
| S5.1.a-38 | clean C byte-ident 38/38 corpus x selector (empty/1B/text/bin/incomp/zero/boundary x4 sel); determ 10x 1MiB ident, scratch NULL==supplied | G1.BYTE-IDENTICAL-38 G1.DETERMINISTIC | NEEDS-MEASURED |
| S5.1.b-std | byte-identity adopted as encoder conformance std, not decode-equal | 11-risks | NEEDS-INFERRED |
| S5.2.a-lazycontract | lazy-parse heuristics + tie-breaks part of observable contract; any change new bytes still valid | none | NEEDS-MEASURED |
| S5.2.b-bytegate | lazy bug invisible unless byte-compare Apple; roundtrip/fuzz/ratio pass; byte-ident primary gate 04 | 04 | NEEDS-INFERRED |
| S5.2.c-arbitrary | heuristics arbitrary, not re-derivable; transcribe clause-by-clause validated | none | NEEDS-INFERRED |
| S5.3-steps | enc: 0 to ff; init rec 1x4 first byte lit pos1; block loop parse-budget try-comp else restore+raw; whole>input to single raw+ff; else ff | none | NEEDS-MEASURED |
| S5.3.a-term2 | block terminator: leftover lits + len2 match rep0; = S3.9.b structural | S3.9.b | NEEDS-MEASURED |
| S5.3.b-2fallback | step4 whole-input fallback distinct from step3 per-block; both observed | observed Apple out | NEEDS-MEASURED |
| S5.4.a-budget | budget est-enc-bytes: start 0x4000=16384, double/block, cap 0xf3f0=62448 | G1.BLOCK-53K | NEEDS-MEASURED |
| S5.4.b-spend | per token spend litcnt+lenbytes+1, +5 if new dist | none | NEEDS-MEASURED |
| S5.4.c-stop | stop at litpos+budget recomputed/token while tokcnt<0x4000 and lencnt<0x4000 (64K scratch caps) | S4.2.e | NEEDS-MEASURED |
| S5.4.d-reject | pre-reject if (len+lit+tok+5xdist)/16 > 0xf40; mirror S4.2.e | S4.2.e | NEEDS-MEASURED |
| S5.4.e-9503 | explains 9503/22028/48503 then ~53000 = doubling 16384/32768/62448 raw-vs-est | G1.BLOCK-53K | NEEDS-MEASURED |
| S5.5-modesel | per stream: 0 to RAW; 1 distinct to REPEAT; cnt<=10 RAW; huffbits>=8cnt RAW rollback; else HUFF | none | NEEDS-MEASURED |
| S5.5.a-73 | test3 as 8n<=n+73 red n<=10; 73 approx hdr bits; reproduce comparison | none | NEEDS-MEASURED |
| S5.5.b-rollback | test4 speculative write+measure+rollback bitcounts only, stale bytes overwritten; verify ident | none | NEEDS-SYMBOL |
| S5.6.a-writerr | sym i to lane i%8; hdr (11x3b+32b) lane0 only; packed lens RR from lane0 | S3.5 S3.8 | NEEDS-SYMBOL |
| S5.6.b-pad0 | lane flush ceil(bits/8); pad bits ZERO; byte-ident req; writer must verify | none | NEEDS-MEASURED |
| S5.6.c-concat | lanes concat 0..7 + index S3.3 + index_bits OR top5 final byte | S3.3 | NEEDS-SYMBOL |
| S5.7.a-4sel | 4 selectors macOS27: 0xE00/0xE01/0xE05/0xE09; only E05 named; low byte level 0/1/5/9 | G1.SELECTORS-4 | NEEDS-MEASURED |
| S5.7.b-parseonly | levels change parse effort only, no grammar; no level field S2/S3; ratios monotone same decoder | G1.LEVEL-RATIOS | NEEDS-MEASURED |
| S5.7.c-levels | L0 no matches lit-only budget-cut ratio .53 text; L1 rep0 2B else 1 hash no lazy; L5 full (3rep+3hash)+lazy tab to 2^18; L9 + full +1 search tab to 2^21 | none | NEEDS-MEASURED |
| S5.7.d-hashbits | hash_bits=floor(log2(size+1))+5 clamp 18 (L1/5) / 21 (L9); size-dependent bytes; prefix-causal single-size only; OF-08 | S2.9.b | TBC-OPEN (OF-08) |
| S5.8-lazy8 | lazy shape 8 steps: nomatch/rep take; backext<=7 take; >39 take; dist-cost; +1 rep0 compare; +1 hashed compare; +2 rep0 penalty; else orig | fwd S6 extract | NEEDS-MEASURED |
| S5.8.a-consts | consts 7/39/+5/4x/+4/+8 byte-ident reqs; each own clause+evidence (S6.4); no paraphrase | fwd S6.4 | NEEDS-MEASURED |
| S5.9.a-anymay | non-byte-ident port MAY any parse if S2/S3/S4 hold; decodes everywhere | S2 S3 S4 | NEEDS-INFERRED |
| S5.9.b-label | such port MUST be labelled, MUST NOT serve 04 encoder gate | 04 | NEEDS-INFERRED |
| PARTB-barrier | line 1003-1004 Part B header; STOP, do not read 1005+ | none | NEEDS-INFERRED |

### Window4 TBC/OF to settling experiment (03 cites)
- OF-08 hashbits size-dependence: TBC-OPEN (caution). Settle: 7.8 encode same prefix at varying total sizes levels 1/5/9, diff bytes at hash_bits steps (Stage4); 7.4 trace hash_bits arith + clamp 18/21 in msh_encode (Stage3); record discriminating sizes.
- OF-10 (from S4.2.e, full row in Part B FORBIDDEN, not read): referenced only. Settle via 7.6 scratch bound + 7.8 over-scratch forged blocks (Stage3/4). Full OF-10 text NOT inventoried (beyond wall).
- S4.5/S4.6/S4.8 error/term: NEEDS-MEASURED. Settle: 7.3 probe truncations 8 cuts, undersize caps, bad tags, foreign payloads, 1-bit flips at 256/998/1024, forged sizes true+1 (Stage4); R3.39 oracle confirms.
- S4.7 zlib false-accept: NEEDS-MEASURED. Settle: 7.8 cross-codec matrix: feed LZMESH bytes to ZLIB/LZFSE decoders + reverse, record 1991B garbage (Stage4).
- S5.1 38/38 + determinism: NEEDS-MEASURED. Settle: 7.3/7.8 re-run corpus x selector byte-compare + 10x 1MiB determinism + NULL-vs-supplied scratch on host oracle AND Stage5 second build; R3.38 probe 0xE00-0xE0F accept set.
- S5.3/S5.4 block loop/budget: NEEDS-MEASURED. Settle: 7.8 budget sweep: inputs crossing 16384/32768/62448 + token/len 0x4000 caps + (len+lit+tok+5d)/16>0xf40 forged (Stage4); 7.4 step encoder budget update idiom (Stage3).
- S5.5/S5.6 mode/bitwrite: NEEDS-MEASURED/SYMBOL. Settle: 7.8 cnt<=10 boundary (10 vs 11), 1-distinct, huffbits>=8cnt rollback, pad-zero byte check (Stage4); 7.5/7.6 lane assign i%8 + hdr lane0 (Stage3).
- S5.7 levels/parse: NEEDS-MEASURED. Settle: R3.38 selector sweep 0xE00-0xE0F encode+decode + cross-decode under E05 (Stage3/4); 7.8 ratio monotonicity + L0/L1/L5/L9 behavior probes (no-match/lit-only, rep0-2B, lazy presence) (Stage4).
- S5.8 lazy consts 7/39/+5/4x/+4/+8: NEEDS-MEASURED. Settle: 7.8 discriminating crafted pairs per constant (backext 7 vs 8, len 39 vs 40, cost ties, penalties) byte-compared (Stage4); each own clause per S5.8.a.

### Window4 constants to confirm targets
- C21; 8 trunc cuts; 0/1/1991B; true+1 forged; 256/998/1024 flips; 1996B stream; 4096B out; 2861/3592/1760 prefixes; written<cap pos<size; 38/38; 10x 1MiB; 4 selectors 0xE00/0xE01/0xE05/0xE09 levels 0/1/5/9; init 1,1,1,1 pos1; len2 rep0 terminator; budget 0x4000=16384 double cap 0xf3f0=62448; spend lit+len+1 +5 newdist; caps tok/len 0x4000; (len+lit+tok+5d)/16>0xf40; 9503/22028/48503/~53000; 32768; mode tests 0/1distinct/<=10/huffbits>=8cnt; 8n<=n+73, 73 hdr; lane i%8; 11x3b+32b hdr; ceil(bits/8) pad0; concat 0..7 + index top5; ratio .53; L1 rep0-2B 1hash; L5 3rep+3hash tab 2^18; L9 +1 full tab 2^21; hash_bits=floor(log2(size+1))+5 clamp 18/21; lazy 7/39/+5/4x/+4/+8; steps +1/+2.

## Totals + unresolved
- CLAUSES=179 table rows (w1 51 / w2 46 / w3 40 / w4 42). Statuses in table rows: TBC-OPEN 10, rest NEEDS-* (bullets carry extra mentions; file-wide grep: 121 MEASURED / 48 SYMBOL / 21 INFERRED / 17 TBC incl. bullets).
- TBC=10 clause rows: S1.6-MAX_SIZE, S1.6-4GB, C3 (all OF-02); S2.5-flags-resv, S2.5.a, S2.5.b (OF-02/03); S3-TBC38 (blanket ref-impl); S3.3.a (OF-04); S3.11.c (OF-05); S5.7.d (OF-08). Distinct OF rows in scope: OF-02, OF-03, OF-04, OF-05, OF-08. OF-10 referenced (S4.2.e) but full row lives in forbidden Part B — NOT inventoried.
- CONSTANTS=111 confirm-target items (w1 15 / w2 27 / w3 36 / w4 33, semicolon-split).
- C-constraints inventoried: C1-C21 all present (C1-C12 w1, C13-C20 w3, C21 w4).
- S-ID coverage: S1.3, S1.5, S1.6, S2.1-S2.9, S3.1-S3.13, S4.1-S4.8, S5.1-S5.9. No S6+ in lines 1-1004 (S6/S9/S10 refs are forward, forbidden side).
- Unresolved: ALL 179 (zero settled; Part A = hypotheses). Highest-leverage settles per 03: Stage0/1 targets+table-inventory (rep_distance x3, maxDistance) → Stage3 cursor watchpoints + scratch diff → Stage2 signature sweep → Stage4 differentials per OF row → Stage5 second-build diff.
- Wall intact: read ONLY KICKOFF-CLEANROOM.md, 03 full, 02 lines 1-1004, 10 lines 133-298, own file. No 02 line 1005+, no other chapters, no binary work, no web.
