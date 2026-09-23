# STREAMSWEEP — streaming vs LZMESH: ABSENT

Host: Darwin 27.0.0 arm64. Lib base 0x196303000 (s1 addrs match APISWEEP exact).
Wall: KICKOFF(1-151 2win) + 03(full 1-1200 3win) + 02(1-1001 2win) + 10(133+166 1win). APISWEEP.md(1-170 1win). No search. No compression.h. No apisweep src/logs read.
Tools: own dlopen /usr/lib/libcompression.dylib + lldb TEXT wrappers only. No codec dis.
Verdict: STREAMING-ABSENT. 66 stream cells + 22 buffer cells. Zero LZMESH streaming entry points.

## (a) entry points — 0 LZMESH-capable

s1_dlsym (s1.log): handle 0x3642cd048. c14 14/14.
- compression_encode_buffer 0x1963549d8 / decode_buffer 0x1963095a4 / encode_scratch 0x1963547b4 / decode_scratch 0x1963093d0 — one-shot, LZMESH ok (s2).
- compression_stream_init 0x1963037c0 / process 0x196303f80 / destroy 0x196306f8c / reinit 0x19630a080 / init_with_state_buffer 0x196330dac / get_state_size 0x196330e94 / get_encode_state_size 0x196330ee4 / get_decode_state_size 0x196330f34 / identify_algorithm 0x196330dec / is_state_valid 0x196330f84 — generic streaming, 10/10 present, all reject E05 (s3/s4 + dis).
- nofinish 3/3 NULL: finish/end/flush absent. No mid-stream flush export exists.
- neg 15/15 NULL: msh_decode_buffer, msh_encode_buffer, msh_decode/encode_scratch_size, MshDecoderFetchStream, MshEncoderAppendStream, MshEncoderFlush, msh_stream_init/process, MshStreamInit, pal_decode/encode_buffer, PalDecoderFetchStream, mesh/lzmesh_decode_buffer. Locals incl Fetch/Append/Flush non-exported, unreachable.
- spot 5/5 present: cosl_codec_decode 0x196364f3c, cosmix_codec_decode 0x196345370, touchpadCodecCreate 0x19635bb9c, yzip_codec_create 0x196354564, zero_coder_decode 0x19630d238. Other families exist, no LZMESH path.

54 classification (s1 + APISWEEP.md 54 true, dlsym 54/54):
- 4 buffer one-shot: COVERED, LZMESH works all levels (s2: E00 323468/65536, E01 1372044/65536, E05 1388428/65536, E09 8728460/65536; A64 23B head 01400000 mok1; M4K 4102/353/325/325 mok1; edges enc0 1 ff, enc1 7 000100000041ff, trunc 23->19 dec0, tiny cap8 ret8).
- 10 generic streaming: PRESENT but NON-LZMESH. init -1 all E0x both ops (s3 01-16), ges/gds 0/0 all E0x (s3 43-46), reinit -1 (s3 53,55), initbuf -1 (s3 56), identify -1 on E05 bytes (s4 58). Dis: init 9 ids, reinit 7, ges/gds 7, gss 5, identify 7 arms — zero msh/E05 arms (lldb-dis-*.log).
- 40 others: cosl 10, cosmix 10, touchpad 5, yzip 13, zero 2 — presence only (s1 spot + APISWEEP). No id route, no LZMESH link. LOW, same as APISWEEP M1-M3.

Docs corroboration (allowed only):
- KICKOFF L73-74: "Buffer API only — there is no streaming path." [APPLE-DOC]
- 02 S1.1 L37-39: "through the libcompression *buffer* API only. There is no streaming form" [Part A]
- 03 7.3 L872-894: mesh_probe uses 4 buffer fns only, no stream calls. 03 Appx L1196-1197: dec_scratch 65536, enc_scratch 1388428 (match s2 E05 exact).
- APISWEEP.md (d) 129 cells: init -1 both ops all 4 levels, dispatcher 9 ids, no msh arm, ges=gds=0. Independent agree.

STOP condition met: NONE LZMESH-capable exist. (b)-(e) as negative proof, 66 cells, N/A where 0 bytes.

## (b) 66 cells (s3.log 01-57 + s4.log 58-66)

LZMESH init fail (s3.log:1-16):
01 init op0 E00 -1 NULL / 02 destroy -1 / 03 init op1 E00 -1 NULL / 04 destroy -1 / 05 op0 E01 -1 / 06 -1 / 07 op1 E01 -1 / 08 -1 / 09 op0 E05 -1 / 10 -1 / 11 op1 E05 -1 / 12 -1 / 13 op0 E09 -1 / 14 -1 / 15 op1 E09 -1 / 16 -1. 8/8 init -1, 8/8 destroy -1.

Dispatcher positive controls enc (s3.log:17-34):
17 0100 init0 st0x75d6800000 gss295228 valid1 / 18 destroy0 / 19 0205 init0 st0x10444d220 gss136 valid1 / 20 0 / 21 0306 init0 st0x10444d220 gss0 valid1 / 22 0 / 23 0801 init0 st0x71e2c10000 gss2257368 valid1 / 24 0 / 25 0802 init0 st0x75d6400000 gss1637848 valid1 / 26 0 / 27 0891 init0 st0x71e2c10000 gss2157368 valid1 / 28 0 / 29 0900 init0 st0x75d6400000 gss0 valid1 / 30 0 / 31 0901 init0 gss0 valid1 / 32 0 / 33 0B02 init0 st0x10444d3d0 gss0 valid0 / 34 0. 9/9 init0, 9/9 destroy0. gss2257368=ges(0801) (cell49).

Dec controls (s3.log:35-37): 35 0100 dec0 / 36 0801 dec0 / 37 0900 dec0.

Rejects (s3.log:38-42): 38 E02 -1 / 39 D05 -1 / 40 0000 -1 / 41 FFFF -1 / 42 E05 -1. 5/5 -1.

ges/gds (s3.log:43-52): 43 E00 0/0 / 44 E01 0/0 / 45 E05 0/0 / 46 E09 0/0 / 47 0100 295228/295228 / 48 0205 0/459080 / 49 0801 2257368/1620288 / 50 0900 1048832/524544 / 51 0306 0/0 / 52 0B02 0/0. Note ges=0 not decisive (0205-enc,0306,0B02 init0 despite 0); init -1 is.

reinit/initbuf (s3.log:53-57): 53 reinit fresh E05 -1 / 54 reinit fresh 0801 0 st0x71e2c10000 / 55 live 0801->E05 init0 reinit-1 st unchanged 0x71e2c10000 / 56 initbuf E05 (1MB buf) -1 / 57 initbuf 0801 need2257368 ret0 st0x104320000 (caller buf; destroy skipped — frees caller buf, crashed s3 tail).

identify/valid/MOK (s4.log:1-10):
58 E05bytes len23 dec64 mok1 id-1 (0xffffffff) / 59 0801bytes len32 dec64 mok1 id2049 (0x801) / 60 random id-1 / 61 is_valid NULL 0 / 62 zero 0 / 63 M4K E00 4102/4096 mok1 / 64 E01 353 mok1 / 65 E05 325 mok1 / 66 E09 325 mok1.

Chunk splits / flush mid-block / T1-T5 boundaries: N/A — init -1 yields 0 bytes, no lane/cursor exists to split. Tiny/error covered one-shot: s2 tinydst cap8 ret8 prefix, trunc dec0 (S4.5).

## (c) byte-identity streaming-vs-one-shot: N/A (0 bytes)

- LZMESH streaming produces 0 bytes every cell (init -1, state NULL, process unreachable — process dis NULL->-1, lldb-dis-process.log:8-9). No comparison possible.
- Positive controls show harness can detect identity: 0801 one-shot 32B mok1 identify 0x801 (s4 cell59); 0801 gss 2257368 (s3 cell23) matches ges (cell49). Streaming path works generically, carries zero LZMESH.
- One-shot determinism (byte-identity across runs): M4K E05 325B in s2.log and s4.log identical; A64 23B head 01400000 all levels both runs.

## (d) state-machine rules (dis + behavior)

- Struct 40B: dst@0, ndst@8, src@16, nsrc@24, state@32 (process ldr x8,[x0,#0x20], ldr x21,[x0,#0x10], ldr x22,[x0]; destroy same; gss same).
- Init (stream,op,alg), op0 enc op1 dec, alg w2 (dis cmp w2). Zeroes 32B (initbuf stp q0,q0,[x0]; APISWEEP fields-after-init). Fail: ret-1 state NULL (s3 01-16). Ok: ret0 state non-NULL malloc'd (s3 17-37).
- Process (stream,flags): NULL state -> -1 (dis cbz). Unreachable for LZMESH. Dispatcher reads alg@state+4, same 9 ids.
- Destroy (stream): NULL -> -1 (s3 02,04,... + dis). Live -> 0, frees malloc'd state (s3 18,20,...). Must NOT call on initbuf-provided buf (s3 crash evidence).
- Reinit (stream,op,alg): 7 ids {100,205,801,802,891,900,901}, minus 306/B02 (dis + s3 53-55). Fresh E05 -1, fresh 0801 0, live 0801->E05 -1 state unchanged.
- ges/gds(alg): 7 ids, else 0 (dis + s3 43-52). E05 0/0. gss(stream): 5 ids {100,205,801,802,891} else 0; NULL 0 (dis + s3 17-33).
- identify(buf): 1 arg (x0 only, dis mov x19,x0, 7 bl x0). Arms: lzfse->801, zlib->205, lzma->306, zlib->D05, lz4->100, lzvn->900, lzbitmap->702 else -1. No msh/E05 arm (lldb-dis-rest.log). E05bytes -1 (s4 58), 0801bytes 0x801 (s4 59).
- is_valid(state): [state]==0/1 and [state+8]==0xABCD0005 ->1 else 0; NULL ->0 safe (dis cbz ret; s4 61 0, s3 33 B02 valid0 anomaly).
- What survives across calls? LZMESH: nothing — no live state ever created (all init -1 NULL). Controls: state ptr + magic + alg+size survive init->gss/valid/destroy; reinit E05 leaves prior 0801 state untouched (s3 55 st0==st1).

## (e) decode+MOK every cell

- Streaming cells 01-57: 0 bytes, decode N/A (init -1). MOK vacuously true (nothing to decode).
- s4 58: E05 23B dec64 mok1. s4 59: 0801 32B dec64 mok1. s4 63-66: M4K all levels mok1 (4102/353/325/325).
- s2: A64 4/4 mok1, M4K 4/4 mok1, edges enc0 ff, enc1 000100000041ff, trunc0, tiny prefix. One-shot MOK 100%.

## Unresolved (honest)

U1 process flags/value semantics for controls (did not run process loop; not needed — LZMESH unreachable). U2 B02 valid0 despite init0/destroy0 (scratchless family quirk, non-LZMESH). U3 initbuf destroy ownership (caller vs callee free; crashed once, skipped). U4 0205 ges0 yet init0, 0306/B02 ges/gds0 yet init0 (matches APISWEEP note; non-LZMESH). U5 other-40 behavior (presence only, LOW). Zero blockers for verdict.

## Inventory (this dir)

STREAMSWEEP.md(this), CKPT-01-plan, CKPT-02-s1, CKPT-03-s2, CKPT-04-lldb, CKPT-05-s3, s1_dlsym.c/log/build, s2_buffer.c/log/build, s3_stream.c/log/build (57 cells, tail crash documented), s4_tail.c/log/build (58-66), lldb-lookup/run/list.log, lldb-dis-init/process/destroy-reinit/gss/rest.log. Binaries s1,s2,s3,s4 (rebuilt from source). TMPDIR pinned to tmp/lldb only.
Inputs: KICKOFF, 03 full, 02 1-1001, 10 133-298 once, APISWEEP.md 1-170. No commits. No writes outside this dir.
