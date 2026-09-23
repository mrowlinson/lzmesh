== boot 2026-09-16T23:30:02Z ==
reads: KICKOFF ok; 03 1-1200 ok +1201 eof; 02 1-1001 ok; 10 133-298 once ok; CONS heads A,B,B1a,B1b,B2a-d ok
blackbox: B0 16384 B1 32768 Bmax 62448; S1=tok+lenc+lit+5dist; E00 spend-B +6 ds-B 0 b0+1
== target gate 2026-09-16T23:30:55Z ==
path: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage0/libcompression-ios270-sim.dylib
010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3  /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage0/libcompression-ios270-sim.dylib
-rwxr-xr-x  1 mrowlinson  staff  6377472 Sep 16 11:41 /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage0/libcompression-ios270-sim.dylib
/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage0/libcompression-ios270-sim.dylib: Mach-O 64-bit dynamically linked shared library arm64
     654
1
000000025d29ffa4 t _msh_decode_scratch_size
000000025d29ffac t _msh_decode_buffer
000000025d2a0dc8 t _MshDecoderFetchStream
000000025d2a0ea8 t _msh_encode_scratch_size
000000025d2a0edc t _msh_encode_buffer
000000025d2a2dc0 t _MshEncoderFlush
000000025d2a36e8 t _MshEncoderAppendStream
== triage1 ==
sites binary-wide: 58; Msh-attrib: 10 (9 in enc-span + scratch_size).
NO 0x8000 literal in Msh span: B1=32768 arises by doubling, not literal. single 0xF3F0 @0x25d2a35b4 (Flush).
struct map (Flush x19 == enc sp+0x38): +0xc8=[sp,0x100] budget; +0xcc=[sp,0x104] remaining; +0xd0=[sp,0x108] blockstart?; +0xd4=[sp,0x10c] stop; +0xd8=[sp,0x110] litpos.
init: budget=remaining=0x4000 (movi2s+str d0 @0x100c/0x1010); stop=0x4000 (str @0x1004); litpos=1 (str @0x10ec).
emit-path predicate x3 (0x15c8/0x1aa0/0x2820): max(tok[0x98],lenc[0x88])<0x4000 ? stop=litpos+remaining : stop=litpos(freeze).
exit predicate (0x2c9c+ccmp): remaining>39 AND max<0x4000 ? w1=litpos+remaining : litpos; then bl Flush.
flush predicate (0x2e9c): same max<0x4000 stop update (terminator path).
budget update (0x35b4): w8=min(2*[0xc8],0xF3F0); zero 4 counts; [0xc8,0xcc]=w8; [0xd0]=pos; [0xd4]=w8+pos,[0xd8]=pos.
bonus: scratch-mirror cmp #0xF40 @0x2ed4 (5x dist weight: add w9,w9,lsl#2); scratch_size +0x4000 lvl>1 @0xea8.
calls: enc->Flush x2 (0x2cbc w1=stop?, 0x2ce4 x1=len); Flush->AppendStream x4; Flush->HuffEncIO x1.
== triage2 ==
alt-constructions: none (no movn/tbz14-15/NOT-forms in enc span). 0xF40 single @0x2ed4.
decomp TOP-1 msh_encode_buffer (r2 pdg, 1604 lines): predicates as `0x3fff < max` x3 (emit) + `remaining<0x28 || 0x3fff<max` (exit). init budget=remaining=stop=0x4000, litpos=1.
scratch_size fully explains E00/E01/E05/E09 enc scratch (323468/1372044/1388428/8728460): base 0x4EF8C + lvl1:0x100000 + lvl9:0x800000 + lvl>1:0x4000.
hash_bits = min(clamp18/21, 36-clz(size+1)) confirmed @0x1014-0x1038. ground truth validated.
== dynamic1 (ONE confirm, host macOS27 arm64e, own harness E00 250K zeros) ==
blocks: ds 16385/32768/62448x3/13503, enc=157, 6 COMP + END. enc_scratch E00=323468.
pattern 08 7e 9e 52 unique in host __TEXT (414668B): SITE host 0x196311388 == sim 0x25d2a35b4 shape (mov/ldr/lsl/cmp/csel/str).
bp csel+16: 6 hits, x19=0x16fdfe938 const, w8=0xF3F0 all hits.
hit1: [c8]=0x4000 w9=0x8000 -> new 32768 (double, no cap). caller enc+7744.
hit2: [c8]=0x8000 w9=0x10000 -> new 62448 (CAP). caller enc+7744.
hit3-5: [c8]=0xF3F0 w9=0x1E7E0 -> 62448. caller enc+7744.
hit6: [c8]=0xF3F0 w9=0x1E7E0 -> 62448. caller enc+7808 (2nd Flush call site, input-exhausted path).
bt: MshEncoderFlush+2300 <- msh_encode_buffer+7744/+7808. lldb resolved Msh names on host (note: unexpected vs 54-export expectation).
chain old(N+1)==new(N) confirms stores. overshoot: ds-B = +1/0/0/0/0 (partial last).
