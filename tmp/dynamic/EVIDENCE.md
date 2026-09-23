# Stage 3 dynamic structure — evidence (03 §7.4-7.7)

Tags: MEASURED = own bytes from Apple codec; SYMBOL = Apple binary name/addr.
Host: macOS 27.0 26A428 arm64, Xcode 27.0 27A266a, lldb-2103.0.34.103.
Host lib: /usr/lib/libcompression.dylib, cache UUID C25CA2C2-...-0DAF50,
__TEXT base(runtime, this boot) 0x196303000, slide 0x4BBC000.
__text [0x1963037c0,0x196368b8c) size 414668; __const size 487057; __cstring 748 B.
Own harness: dyn_probe.c + dyn_probe (this dir), rebuilt xcrun clang -g -O0.
Repro: A64k enc=27, rand64k enc=65542, pat4k enc=36, alpha4 enc=19909; all match=1.

## §7.4 DISPATCH (MEASURED+SYMBOL)

- 0xE05 decode → msh_decode_buffer. File 0x191751be0 = __text+42016, size 0xE48.
  Runtime 0x19630dbe0 (slide 0x4BBC000). Called from compression_decode_buffer+520
  (bl), returns +524. Breakpoint hit confirmed, x5=0x05 (low byte of 0xE05).
- 0xE05 encode → msh_encode_buffer. File 0x191752b40 = __text+45952, size 0x1F5C.
  Runtime 0x19630eb40. Called from compression_encode_buffer+584. x5=0x05.
- Dispatcher decode: sub #0xe00; 1<<idx & 0x223; bits 0,1,5,9 → E00,E01,E05,E09 live.
  Encode dispatcher: same 0xe00/0x223 test. Matches R3.38 black-box (INDEPENDENT confirm).
- Host symtab: 740 entries (idx 0..739); msh/Msh lines 11 (7 code + 4 const).
  Code: msh_decode_scratch_size(+42008,8B), msh_decode_buffer(+42016),
  MshDecoderFetchStream(+45672,0xE4), msh_encode_scratch_size(+45900,0x34),
  msh_encode_buffer(+45952), MshEncoderFlush(+53980,0x9A4),
  MshEncoderAppendStream(+56448,0xC0).
  Const: rep_distance(+44f,0x10), rep_distance4(+60,0x10), rep_distance8(+76,0x48),
  maxDistance(+148,0x1C) [f = __const-relative; __const file base 0x1917ACB90].
- pal_/Pal: 0 hits (symtab dump; positive control 11 msh lines). mesh: 0 (prior art).
- compression_decode_buffer: file 0x19174d5a4 = __text+24036; runtime 0x1963095a4.
  compression_encode_buffer: file 0x1917989d8 = __text+332312.

## §7.5 OUTPUT cursor — COPYLOOPS=9 sites / 10 stop-pcs (MEASURED)

Write WP -s 4 at dst+{0,4096,32768} (64K modes) / +{0,1024,3072} (pat4k). 12 runs.
Stop-pc → store at pc-4. f1 return addrs: 3 distinct
(dispatcher+524=0x1963097b0; msh+612=0x19630de44; msh+2976=0x19630e780).

| # | stop (file off) | instr @-4 | kind | fires |
|---|---|---|---|---|
| 1 | msh+2448 (0x191752970) | strb w9,[x17] | 1B literal | A64k/alpha4/pat4k @off0 ×1 ea |
| 2 | msh+3108 | str x15,[x11] | 8B short-match head | A64k@0 ×1 |
| 3 | msh+3144 | strb [x11,#1] | byte tail | A64k@0 ×1 |
| 4 | msh+3152 | strb [x11,#2] | byte tail | A64k@0 ×1 (+ byte-3 cell ×1) |
| 5 | msh+3336 | str q0,[x11],#0x20 | 32B vector loop | A64k@4K/32K ×2 ea; pat4k@1K/3K ×1 ea |
| 6 | msh+2696 | str q0,[x0],#0x10 | 16B vector loop | alpha4@0 ×1; @4K/32K ×3 ea |
| 7 | msh+2884 | str q0,[x10] | 16B vector store | alpha4@4K/32K ×3 ea |
| 8 | msh+612 (via memmove+80/+92) | bl memmove @+608 | stored copy | rand64k all offs ×1 ea |
| 9 | msh+2976 (via memmove+452) | bl memmove @+2972 | match copy | pat4k@0 ×3 |

All inline sites inside msh_decode_buffer (size 0xE48=3656; max site +3336).
MshDecoderFetchStream: 0 output hits in 12 runs (not on output path).
Note: +3152 stop on byte-3-targeted cell = mask effect of unaligned -s 1 watch
(byte-2 store traps); +3156 strb writes out[4], outside @off0 cell — no anomaly.

## §7.5 INPUT cursor — FORWARD (MEASURED, 5 legs)

1. Two-cell first-hit order: wp1(src+0) BEFORE wp2(src+4096) on alpha4 AND rand64k.
   alpha4 order: msh+188, msh+216 (header: ldrb tag cmp #0xff; ldur [x26,#1]) →
   HuffmanBufferDecodeWithLengths+1108 ×7 (via DecodeIO+452 ← FetchStream+216
   ← msh+900) → late msh+2404 ×1 (ldur [x26,#1], same-cursor header re-read).
   A64k (enc=27): 3 hits, all wp1 (+188,+216,+2404), 0 Huffman, 0 mid-stream.
   rand64k: +188,+216, then memmove+100 ← msh+612 (stored fwd copy). 0 Huffman.
2. Huffman bulk-load trace (+1104 ldr x20,[x23,x20], addr=x23+x20, alpha4):
   n=520, all in src[+4001..+19360], steps inc=509 eq=10 dec=0,
   monotonic non-decreasing TRUE, sorted-violations 0. Steps +1..+4 + two block
   jumps (+9782,+4275, still forward). ANS tell (decrement) NOT fired.
3. Static: 0 non-frame negative-immediate memops in msh_decode_buffer (58 all x29
   except 1 = FetchStream+4 stack push), 0 in Huffman (9 all x29), 0 writeback
   decrements. Header cursor x26 = x2+w30 forward; streaming ldrb [x8],#0x1 post-inc.
4. msh+2436 ldrb: fires ×1 (w25 guard), x8 = scratch+13324 → literal/phase-2 input
   comes from SCRATCH (Huffman-staged), input stream consumed only by header loads,
   Huffman bulk reader, stored memmove — all forward.

## §7.6 SCRATCH (MEASURED)

scratch-pre.bin/scratch-post.bin = alpha4 pair, 65536 B each (this dir).
Also pre/post_{A64k,rand64k}.bin. Pre = 65536/65536 0xA5 all modes.
scratch_size(0xE05) = 65536 via in-process call. Dumps: entry vs first-output
(first-output site: msh+2448 alpha4/A64k; memmove+80 rand64k).
- alpha4: nchanged=17900, extent [12..19003] (18992 B), 26 runs; effectively one
  block [12..17451] + tail [18492..19003], gap [17452..18491] untouched (1040 B).
  Bytes [0..11] untouched; [20480..65536) 100% poison (45K unused at first-output).
- A64k: nchanged=7: [12..16]=ff f6 ff 00 00, [44]=0x41, [76]=0x07 (stream-byte echo).
- rand64k: nchanged=0 (stored path touches no scratch before first output).
§6 sweeps over post_alpha4.bin:
- LUT (sym<<4)|len u16: 0 fires (n=2048:0/3841, 4096:0/3585, 8192:0/3073, step16).
  u16 run structure [12..17451]: 8604 runs, maxlen 13 (poison remnant), 8510× len1.
  Low-nibble-0 frac 33%, u16 zeros 30% → NO packed fast-decode LUT in scratch.
- Buckets: w4 0, w2 0, w1 3 (off 18756 e35 39→79; 18812 e14 8→23; 18836 e168
  88→255 consecutive — unit sequences, not base/extraBits; NOT LZ tables).
- FSE freq-sum: 0 (k=64/128/256/512). CDF ending 4096/65536: none (longest mono run
  23266 = poison tail constancy). Range-1024: count 1, maxrun 1 → NO.
  Stretch: best 1/2048 → NO. Kraft: N/A (no isolated lengths array).
- Permutations: 11; one complete 0..23 permutation (len 24) at +18812 (candidate
  alphabet order, OPEN); cluster +10639..10743 len 8..15 (decoded-symbol bytes).
- Controls post_A64k/post_rand64k: every sweep 0 fires (LUT 0/10599 ea).
Shapes: post[12..] u32 head = 6,7,23,28,15,18,31,11,26,21,76,60,...;
[12288..16384): 93 distinct bytes, top 35(967)/37(657)/36(299)/101/33/38....

## §7.7 SIM OFFSET MAP (SYMBOL+MEASURED)

Sim: iOS 27.0.simruntime (cryptexd mount), cache dyld_sim_shared_cache_arm64,
arm64, iOsSimulator OS27, 1826 imgs, UUID 5827BB56-...-6563.
Primary 2043297792 B + .01 1786019840 B, Sep 3. No .symbols file; no on-disk
libcompression.dylib (cache-only). In-place ipsw 3.1.666 reads, 0 extractions.
Sim __text base 0x25d29f640 (size 395204); __const 0x25d300310 (size 487217);
__cstring 311 B. Sim syms: 622 lines (good-route count); msh/Msh 11 (7+4, same
names as host); pal 0 (raw); mesh 0.
Anchor _compression_decode_buffer VERIFIED both sides:
host file 0x19174d5a4 = __text+24036; sim 0x25d2e9024 = __text+301540.
TEXT offsets differ per symbol (layout NOT stable host arm64e ↔ sim arm64):
host_off → sim_off: anchor 24036→301540; enc_buffer 332312→299004;
msh_dec 42016→2412; Fetch 45672→6024; msh_enc 45952→6300; Flush 53980→14208;
Append 56448→16552; HuffIO 62516→22324; HuffLens 63040→22840.
Sim code sizes (sorted-diff) vs host: 8=8; 3612/3656; 224/228; 52=52;
7908/8028; 2344/2468; 184/192 (sim smaller: no PAC).
CONST offsets IDENTICAL (delta 0): rep_distance 44, rep_distance4 60,
rep_distance8 76, maxDistance 148; sizes 16/16/72/28 both. Tables map 1:1.
Method verdict (INFERRED, strong): text requires per-symbol map; const maps by
section offset. §7.7 approach-1 only; no simctl device created; Simulator.app
never launched.
