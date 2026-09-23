# APISWEEP — libcompression API-surface census (LZMESH coverage)

Host: Darwin 27.0.0 arm64, clang 21.0.0. Lib base 0x196303000 (lldb module 82).
Wall: KICKOFF + 03(full) + 02(1-1001) + 10(133+166 once). No searches. No compression.h.
Sibling evidence dirs unreadable (READ-FORBID) — exercised verdicts = allowed docs + this dir.
Disassembly scope: stream-API calling conventions + dispatcher id sets ONLY. No flow, no codec guts.

## (a) Export census

nm/otool DEAD: /usr/lib/libcompression.dylib absent on disk (nm-exports.err, otool-L.txt).
Substitute: lldb symtab of loaded image. 740 rows (lldb-symtab.log).
True exports: 54 (flags 0x000f0000, X-marked, 0 Undefined). Full rows: true-exports-full.txt.
dlsym: 54/54 resolve, 31/31 local-negatives NULL (h2.log bad=0).

compression_* 14:
- compression_encode_buffer 0x1963549d8
- compression_decode_buffer 0x1963095a4 (sz 0x3e4)
- compression_encode_scratch_buffer_size 0x1963547b4
- compression_decode_scratch_buffer_size 0x1963093d0
- compression_stream_init 0x1963037c0/0x80
- compression_stream_process 0x196303f80/0x134
- compression_stream_destroy 0x196306f8c/0x7c
- compression_stream_reinit 0x19630a080/0x60
- compression_stream_init_with_state_buffer 0x196330dac/0x40
- compression_stream_get_state_size 0x196330e94/0x50
- compression_stream_get_encode_state_size 0x196330ee4/0x50
- compression_stream_get_decode_state_size 0x196330f34/0x50
- compression_stream_identify_algorithm 0x196330dec/0xa8
- compression_stream_is_state_valid 0x196330f84/0x30
No stream_finish/end. No other compression_*.
Other 40: cosl_* 10, cosmix_* 10, touchpad* 5, yzip_* 13, zero_coder_* 2 (names: true-exports.txt).

LZMESH-relevant locals (all NON-exported, dlsym NULL):
- msh_decode_buffer 0x19630dbe0/0xe48, msh_encode_buffer 0x19630eb40/0x1f5c
- msh_decode_scratch_size 0x19630dbd8/0x8, msh_encode_scratch_size 0x19630eb0c/0x34
- MshDecoderFetchStream 0x19630ea28/0xe4, MshEncoderAppendStream 0x196311440/0xc0
- MshEncoderFlush 0x196310a9c/0x9a4
- rep_distance 16B @0x196368bbc, rep_distance4 16B @0x196368bcc
- rep_distance8 72B @0x196368bdc, maxDistance 28B @0x196368c24
Zero hits: msh_stream_*, MshStream*, Pal/pal_*, mesh/LZMESH symbols, msh identify hook.
Siblings: rav_* 6 (buffer+scratch+cost_lut+identify, no stream trio), lzbitmap 22 locals
(identify only), cosmix 10 / cosl 11 rows. 4th rep_distance = RavCopyMatchUnsafe (shared table).
Per-codec stream trios exist ONLY for lz4/lzfse/lzma/lzvn/zlib/brotli (all local).

## (c) Algorithm-id sweep (h3, 0x0000-0xFFFF, 65536 rows, 0 crashes)

Responders: 565. Max 0x0E09. Above: none. Match failures: 0.
LZMESH bytes (01 40..) from exactly 4 ids. Verdict per family:

| hi | ids | scratch (ess/dss) | enc | verdict |
|---|---|---|---|---|
| 01 | 0100,0101 | 32768/0 | 76B,66B | OUT (other codec) |
| 02 | 0200-0209 | 270336/131072 | 69B then 6B | OUT |
| 03 | 0306 | 0/30080 | 60B XZ-magic | OUT |
| 04 | 0407 | 0/526320 | NO (decode-only) | OUT, curiosity M9 |
| 05 | 0500-0509 | 270336/131072 | 75B/12B zlib-hdr | OUT |
| 06 | 0600-0602 | 16384-65536/0 | 79B | OUT |
| 07 | 0700-0702 | 78811-545755/8320 | 80B 5A424D | OUT |
| 08 | 0801,0802,0891,08A1 | varies/47376-7944 | 32B bvxn | OUT (stream ref) |
| 09 | 0900,0901 | 524288-65536/0 | 16B | OUT |
| 0A | 0A00-0AFF ess-only 279532; enc only 0A01-0A1F (43B) | | OUT |
| 0B | 0B00-0B09 scratchless (0/0), enc ok | | OUT, note M10 |
| 0C | 0C00,0C10,0C20 sparse | | OUT |
| 0D | 0D00-0DFF ALL 256: 10907568/35424, 60B identical | | OUT (sibling; low byte ignored) |
| 0E | E00,E01,E05,E09 (below); rest zero | | COVERED |

Wide ids (h5, 12 cells): -1,-256,0x10000,0x1E05,0x10E05,0x100E05,0x80000E05,
0x7FFFFFFF,0x80000000,0xF05,0x1E00,0xE000 -> ALL zero. Full-int match, no masking.

## (d) Streaming vs LZMESH (129 cells: h4b 11 + h4c 45 + h4d 31 + h4e 42)

Signatures derived black-box + narrow dis, validated behaviorally:
(stream,op,alg), op {0 enc,1 dec}, struct {dst,ndst,src,nsrc,state@32},
init zeroes 32B -> fields set AFTER init. Status: 0 ok, 1 end, -1 err.
Dispatcher accepts EXACTLY {0x100,0x205,0x306,0x801,0x802,0x891,0x900,0x901,0xB02}
(behavior h4e cells 11-19 + dis agree). reinit: minus {0x306,0xB02}.
Positive control: 0801 stream == one-shot bytes both directions (h4e cells 1-2 ident=1).
is_valid(state)=1 (cell 10). gss(live)=2257368=ges(0801).
LZMESH: init -1 both ops all 4 levels (h4d cells 8-23, h4e cell 23, h4c/h4b),
sib -1 (h4d 27), reinit -1 (h4e 42), ges=gds=0 (h4c 25-34),
identify(E05bytes)=-1 (h4e 38) + NO msh arm in identify (dis),
init_with_state_buffer -1. STREAMING CANNOT CARRY LZMESH. Byte-identity N/A (0 bytes).
Note: ges=0 alone not decisive (0205-enc,0306,0B02 ges=0 yet init works); init -1 is.
Loose: 0205/0900 one-shot bytes unidentified (M5).

## (e) Scratch sizes E00-E0F exact (sweep E0x.csv + h3)

| id | ess | dss | enc64 |
|---|---|---|---|
| E00 | 323468 | 65536 | 23B |
| E01 | 1372044 | 65536 | 23B |
| E05 | 1388428 | 65536 | 23B |
| E09 | 8728460 | 65536 | 23B |
| E02,E03,E04,E06,E07,E08,E0A-E0F | 0 | 0 | rejected |
NULL vs supplied-ess scratch: byte-identical all levels (h5 cells 13-16, 4KB: E00 2564B,
E01/E05/E09 69B). Undersized ENC scratch (64B): SIGSEGV (cell 17). Undersized DEC
scratch (100B): full 4096 decode, tolerated (cell 22). Tiny dst: silent prefix (cell 23).
Edges: enc0=1 ff, dec0=0, enc1=7B 000100000041FF, trunc=0, NULL bufs=SIGSEGV (cells 24-31).

## (b) Per-symbol exercised? (evidence dir = this dir; + allowed-doc cites)

YES (behavioral, own transcripts):
- compression_encode_buffer: h1/h3/h5 (65k+ encodes, all levels, scratch variants, edges)
- compression_decode_buffer: h1/h3/h5 (round-trips, trunc, tiny-dst, edges)
- compression_encode_scratch_buffer_size: h1/h3 full-range + h5 wide ids
- compression_decode_scratch_buffer_size: same
- 10 stream fns (init/process/destroy/reinit/init_with_state_buffer/get_state_size/
  get_encode_state_size/get_decode_state_size/identify/is_state_valid): h4b-h4e,
  129 cells, E05-reject + 0801 byte-identical control
- Allowed-doc corroboration: 03 7.3 mesh_probe (4 buffer fns), 02 Part A (buffer
  behavior, 64K scratch), KICKOFF (encode_buffer, decode_scratch, buffer-only).

NO (dlsym-presence only via h2) + RISK:
- cosl_codec_decode/encode/get_decoded_size/get_id/map/unmap/model_create/model_destroy/
  model_save_codec/model_update (10): no LZMESH path (context-mixing family, 03 6.2;
  no id evidence). LOW.
- cosmix_* (same 10): same. LOW.
- touchpadCodecCreate/DecodeImage/Destroy/EncodeImage, touchpadGetInfoWithCompressedBuffer
  (5): image domain, no buffer-id route. LOW.
- yzip_codec_create/destroy, yzip_image_create/create_with_payload/decode/destroy/encode/
  get_descriptor/get_max_payload_size/get_plane_descriptor/set_data/set_identifier/
  set_plane_data (13): image domain. LOW.
- zero_coder_decode/encode (2): helper shape (no _buffer suffix), no id route. LOW.

## (f) Coverage verdict + missed-feature list

| function | status | evidence |
|---|---|---|
| buffer encode/decode all levels | COVERED | h1/h3/h5, 4 E-levels + 561 others |
| scratch-size fns, all ids | COVERED | h3 65536 + h5 wide |
| scratch-param variants | COVERED | h5 sup/null/tiny |
| stream API vs LZMESH | COVERED (absent) | 129 cells + dispatcher sets |
| edge semantics | COVERED | h5 0B/1B/trunc/NULL |
| export census | COVERED | 54 + dlsym verify |
| cosl/cosmix/touchpad/yzip/zero behavior | MISSED-LOW | presence only |

Missed (each: severity + close design):
- M1 cosl/cosmix behavior. LOW. Close: dis-derived signatures + model_create/update
  round-trip probe, fork-guarded (~2h). Trigger: none (no id link).
- M2 touchpad/yzip behavior. LOW. Close: trivial-descriptor smoke calls (~2h).
- M3 zero_coder behavior. LOW. Close: fork-guarded zero-buffer calls (~1h).
- M4 identify arity (buf) vs (buf,len). LOW, verdict unaffected (no msh arm).
  Close: dis one per-codec identify (~15min).
- M5 0205/0900 one-shot bytes unidentified. LOW (non-LZMESH framing).
  Close: stream-vs-oneshot byte compare for 0205/0900 (~30min).
- M6 decode-scratch floor (100B ok; minimum?). LOW. Close: size bisection fork-guarded.
- M7 encode-scratch floor (64B SIGSEGV; exact min?). LOW. Close: bisect 64..ess forked.
- M8 threads/reentrancy. OUT OF SCOPE (stateless API, no surface).
- M9 0407 decode-only identity. LOW (non-LZMESH). Close: feed foreign bytes, observe.
- M10 B-family scratchless mechanics. LOW (non-LZMESH). Close: none needed.
Zero MEDIUM/HIGH misses. No LZMESH functionality unprobed.

## Unresolved (honest list)

U1 M4 arity. U2 M5 framing. U3 M6/M7 floors (brackets known). U4 M9/M10 non-LZMESH
identity. U5 nm/otool unusable on this OS (worked around, zero loss). U6 is_valid(NULL)
return (garbage-w0, invalid input, negligible).

## Inventory (this dir)

CKPT-01..06, APISWEEP.md(this), h1_linkcheck.c/h1.log, h2_dlsym.c/h2.log,
h3_sweep.c/sweep-{0,16384,32768,49152}.log+err, responding.csv, E0x.csv,
h4_stream.c (SEGV, superseded), h4b_sigprobe.c/h4b.log, h4c_matrix.c/h4c.log,
h4d_verdict.c/h4d.log, h4e_final.c/h4e.log, h5_edges.c/h5.log, lldb-census.log,
lldb-images.log, lldb-symtab.log, lldb-dis-stream.log, lldb-dis-stream2.log,
lldb-dis-codecinit.log, nm-*.txt/err, otool-*.txt, census-env.txt, exports-*.txt,
msh-hits.txt, pal-hits.txt, stream-hits.txt, compress-exports.txt, lzbitmap-names.txt.
Binaries h1,h2,h3,h4b,h4c,h4d,h4e,h5 (rebuilt from source; build logs kept).
Inputs consulted: KICKOFF, 03 full, 02 lines 1-1001, 10 lines 133-298 (1 window).
No commits. No writes outside this dir (TMPDIR pinned; cc-tmp removed).
