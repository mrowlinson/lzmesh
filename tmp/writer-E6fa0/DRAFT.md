### Apisweep evidence (APISWE)

Source: tmp/apisweep/APISWEEP.md + dir ls (77 entries). Host Darwin 27.0.0 arm64, lib base 0x196303000 (lldb module 82). Wall: KICKOFF + 03(full) + 02(1-1001) + 10(133-298, 1 window). No compression.h. Sibling evidence dirs unread.

#### CR-1028 — census method: nm/otool dead, lldb-symtab + dlsym substitute (APISWE)
- nm/otool DEAD: /usr/lib/libcompression.dylib absent on disk (nm-all/exports.err+txt, otool-L.txt). Substitute: lldb symtab of loaded image, 740 rows (lldb-symtab.log, lldb-images.log module 82).
- True exports 54: flags 0x000f0000, X-marked, 0 Undefined (true-exports-full.txt, exports-X.txt, exports-names.txt). dlsym matrix h2: 54/54 resolve, 31/31 local-negatives NULL, bad=0 (h2_dlsym.c, h2.log).
- Split: 14 compression_* (4 buffer + 10 stream; no stream_finish/end, no other compression_*) + 40 other: cosl 10, cosmix 10, touchpad 5, yzip 13, zero_coder 2 (true-exports.txt).
- LZMESH locals all NON-exported, dlsym-NULL: msh_decode_buffer 0x19630dbe0/0xe48, msh_encode_buffer 0x19630eb40/0x1f5c, msh_decode_scratch_size /0x8, msh_encode_scratch_size /0x34, MshDecoderFetchStream /0xe4, MshEncoderAppendStream /0xc0, MshEncoderFlush /0x9a4; rep_distance 16B @0x196368bbc, rep_distance4 16B, rep_distance8 72B, maxDistance 28B. 4th rep table = RavCopyMatchUnsafe (shared w/ sibling codec).
- Zero hits: msh_stream_*, MshStream*, Pal/pal_*, mesh/LZMESH symbols, msh identify hook (msh-hits.txt, pal-hits.txt, stream-hits.txt, compress-exports.txt). Per-codec stream trios ONLY lz4/lzfse/lzma/lzvn/zlib/brotli (all local); rav 6 (no stream trio), lzbitmap 22 locals (identify only).
- Part A verdict: CONFIRM S1 buffer-API-only shape (no exported stream_finish; msh stream helpers local-only); 03 R3.4 needle rule holds (mesh-zero expected, Msh-hit).

#### CR-1029 — export coverage: 14 exercised YES, 40 presence-only NO (APISWE)
- YES buffer 4: compression_encode_buffer 0x1963549d8 (h1/h3/h5: 65k+ encodes, all levels, scratch variants, edges); compression_decode_buffer 0x1963095a4 (round-trips, trunc, tiny-dst, edges); compression_encode/decode_scratch_buffer_size 0x1963547b4/0x1963093d0 (h1/h3 full-range + h5 wide ids).
- YES stream 10 (h4b-h4e 129 cells: E05-reject + 0801 byte-identical control): stream_init 0x1963037c0, stream_process 0x196303f80, stream_destroy 0x196306f8c, stream_reinit 0x19630a080, stream_init_with_state_buffer 0x196330dac, stream_get_state_size 0x196330e94, stream_get_encode_state_size 0x196330ee4, stream_get_decode_state_size 0x196330f34, stream_identify_algorithm 0x196330dec, stream_is_state_valid 0x196330f84.
- Allowed-doc corroboration: 03 S7.3 mesh_probe (4 buffer fns), 02 Part A buffer behavior + 64K scratch, KICKOFF encode_buffer/decode_scratch/buffer-only.
- NO (dlsym-presence only, all LOW): cosl 10 (codec_decode/encode/get_decoded_size/get_id/map/unmap/model_create/model_destroy/model_save_codec/model_update; context-mixing family per 03 S6.2, no id link); cosmix 10 (same); touchpad 5 (image domain, no buffer-id route); yzip 13 (image domain); zero_coder 2 (helper shape, no _buffer suffix, no id route).
- Part A verdict: CONFIRM S1/S4-S5 buffer limbs exercisable via 4 buffer fns alone; 40 NO-group fns carry no LZMESH path (consistent w/ 03 R3.23 confine-to-Msh).

#### CR-1030 — algorithm-id sweep: 4 LZMESH ids, 561 others OUT (APISWE)
- h3 full-range 0x0000-0xFFFF: 65536 rows, 0 crashes, 565 responders, max 0x0E09, above none, match failures 0 (h3_sweep.c, sweep-{0,16384,32768,49152}.log+err, responding.csv).
- LZMESH bytes (01 40..) from exactly 4 ids: E00/E01/E05/E09. Families OUT: 01 (other codec), 02 (270336/131072), 03 (0306 XZ-magic), 04 (0407 decode-only, M9), 05 (zlib-hdr), 06, 07 (5A424D), 08 (bvxn stream-ref), 09, 0A (ess-only + enc 0A01-0A1F), 0B (scratchless, M10), 0C (sparse), 0D (all 256: 10907568/35424 identical 60B, sibling low-byte-ignored).
- Wide ids h5 12 cells ALL zero (-1, -256, 0x10000, 0x1E05, 0x10E05, 0x100E05, 0x80000E05, 0x7FFFFFFF, 0x80000000, 0xF05, 0x1E00, 0xE000): full-int match, no masking (h5_edges.c, h5.log).
- Part A verdict: CONFIRM S5.7.a 4-selector set {E00,E01,E05,E09} + S5.7.b level-invisible grammar (decode takes no selector per KICKOFF); 03 R3.38 selector-sweep limb satisfied independently (E00-E0F probed, nonzero set recorded).

#### CR-1031 — scratch-size APIs per level + edge semantics (APISWE)
- E00-E0F exact (E0x.csv + h3): E00 323468/65536/23B; E01 1372044/65536/23B; E05 1388428/65536/23B; E09 8728460/65536/23B. E02-E04,E06-E08,E0A-E0F: 0/0/rejected.
- NULL vs supplied-ess scratch byte-identical all levels (h5 cells 13-16; 4KB goldens E00 2564B, E01/E05/E09 69B). Undersized ENC 64B: SIGSEGV (cell 17). Undersized DEC 100B: full 4096 decode tolerated (cell 22). Tiny dst: silent prefix (cell 23).
- Edges (cells 24-31): enc0 = 1B `ff`; dec0 = 0; enc1 = 7B `000100000041FF`; trunc = 0; NULL bufs = SIGSEGV.
- Part A verdict: CONFIRM S1.6 DECODE_SCRATCH 65536 + S2.7 degenerates (ff / 00 01 00 00 00 41 ff) + S4.5 trunc-0/partial-nosig + S5.1 determinism (NULL==supplied bytes).

#### CR-1032 — zero-gap verdict: streaming CANNOT carry LZMESH, residuals all LOW (APISWE)
- Stream sigs black-box + narrow dis (h4b 11 + h4c 45 + h4d 31 + h4e 42 = 129 cells; dis scope = stream-API conventions + dispatcher id sets only): (stream,op,alg) op{0 enc,1 dec}, struct {dst,ndst,src,nsrc,state@32}, init zeroes 32B, status 0/1/-1 (h4b_sigprobe.c/h4c_matrix.c/h4d_verdict.c/h4e_final.c + logs, lldb-dis-stream/stream2/codecinit.log).
- Dispatcher accepts EXACTLY {0100,0205,0306,0801,0802,0891,0900,0901,0B02} (h4e cells 11-19 + dis agree); reinit minus {0306,0B02}. LZMESH: init -1 both ops all 4 levels (h4d 8-23, h4e 23), sib -1 (h4d 27), reinit -1 (h4e 42), ges=gds=0 (h4c 25-34), identify(E05bytes) -1 (h4e 38) + NO msh arm in identify dis, init_with_state_buffer -1. Control: 0801 stream==one-shot bytes both dirs, is_valid=1, gss(live)=2257368=ges(0801). ges=0 alone NOT decisive (0205/0306/0B02 ges=0 yet init works); init -1 is.
- Coverage: buffer all levels COVERED; scratch all ids COVERED; scratch variants COVERED; stream-vs-LZMESH COVERED-absent; edges COVERED; census COVERED. MISSED-LOW only: M1 cosl/cosmix behav, M2 touchpad/yzip behav, M3 zero_coder behav, M4 identify arity (verdict unaffected), M5 0205/0900 framing, M6/M7 scratch floors (brackets known), M9 0407 decode-only, M10 B-family scratchless; M8 threads OUT-OF-SCOPE. Unresolved U1-U6 honest-list. Zero MEDIUM/HIGH. No LZMESH functionality unprobed.
- Part A verdict: CONFIRM S1 no-streaming-path + S4.7.b do-not-sniff (identify -1 on E05 bytes, no msh arm).

#### CR-1033 — port-harness MUSTs + files (APISWE)
- MUST drive LZMESH via 4 buffer fns only; MUST NOT route via stream API (init -1 all levels both ops). MUST accept exactly {E00,E01,E05,E09} buffer-side; MUST reject E02-E04,E06-E08,E0A-E0F + wide ids (full-int match, no masking).
- MUST size decode scratch 65536 (100B tolerated but 65536 canonical); encode scratch per level E00 323468 / E01 1372044 / E05 1388428 / E09 8728460. MUST NOT undersize encode scratch (64B SIGSEGV). MUST treat NULL scratch == supplied (determinism gate).
- MUST reproduce edges byte-exact: enc0 `ff`; enc1 `000100000041FF`; trunc->0; tiny-dst silent prefix; 4KB goldens E00 2564B / E01,E05,E09 69B. MUST NOT sniff LZMESH via identify (returns -1; no msh arm).
- MUST ignore (presence-only, no probes needed): cosl/cosmix/touchpad/yzip/zero_coder exports. Reopen triggers: none for M1-M3/M9-M10 (no id link); M6/M7 floors via fork-guarded bisection only if harness sizes below canonical.
- Files (all under tmp/apisweep/, 77 entries): APISWEEP.md, CKPT-01..06, h1_linkcheck.c/log, h2_dlsym.c/log, h3_sweep.c/sweep-*.log+err/responding.csv/E0x.csv, h4_stream.c (SEGV superseded), h4b_sigprobe.c/log, h4c_matrix.c/log, h4d_verdict.c/log, h4e_final.c/log, h5_edges.c/log, lldb-census/images/symtab/dis-stream/dis-stream2/dis-codecinit/help-symtab.log, nm-*/otool-*/census-env/exports-*/msh-hits/pal-hits/stream-hits/compress-exports/lzbitmap-names.txt, binaries h1-h5 + build logs.
- Part A verdict: CONFIRM S1/S2.7/S4.5/S5.1/S5.7 enforceable limbs as port MUSTs; stream-absence + selector-set + scratch-table + edges CLOSE APISWE with zero MEDIUM/HIGH gaps.
