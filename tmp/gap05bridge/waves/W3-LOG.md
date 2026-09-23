# W3 LOG — TRACE-A (34 traces). Flushed post-run.
Base: E=msh_decode_buffer=__TEXT.__text+42016 (stable, ASLR-off). Offs = pc-E.
Impl TEXT: dis-n 916 instrs to +3652 BUT execution reaches +3880 => fn bigger (dis truncated). Frame 0x1f0.

## S0 mapping (2)
- S0a K01: entry x5=0xe05 -> +36 helper compression_decode_scratch_buffer_size(x0=0xe05) -> stepout -> +61 impl E. At E: x1=0x2a(dst_size N=42) x3=0x2e(src46) x5=0x5(level/lowbyte) x23=0x2a. lr=dispatcher+? (0x...97b0).
- S0b T08last: same E (file-off stable). x3=0x5012 x5=0x5. CLOSED.

## S3a index (4: K01/ib4, Q00/ib1, R02/ib8, T08b3/ib12)
- Read PCs: +660 (x1=endoff: K01 0x23=35=foff; R02 0x3a4=932; Q00 0x4dfa=19962; T08 0x8fb0=36784) + +768 x7 loop (x1=-1 mask, x2=endptr, x3=lit_count: 3/3544/121/1588, x8=lane-start[i]).
- x8 hists: K01 {12,14,15,16,17}=L2-L6 starts; R02 {464,577,687}=L4-L6; Q00 {0,1x6}=L0-L6; T08b3 {15355}=L6-ish. (subset whose u32 index-load covers ib byte.)
- x23: 42/20000/4096 (=cap/N) BUT T08b3 x23=0x2f=47. OPEN-note.
- Far: K01 hits +22092/+22132 = HuffmanBufferDecodeWithLengths+1068/+1108 (x1-x6 table-ish). CLOSED.

## S3b dead-4B (find + 3 verify)
- Pattern 0xAA harmless (ret42). Untouched: [1+31][35+29][65+31] (buffer slack: len/lit/tok 32B tails; written: b0=len30, b32-34=lits, b64=tok87) + [2144+16] (table-hole: table [96..2144)=2048B max10, hole, tail [2160..2672)=512B) + [2672+62864].
- Trio watch (write-4B): off 4/40/2144 => 0 hits each. CLOSED.

## S3c clz (8: R02x3sitesx5 + T03 + D02 + D07 + D03 + S3CBIG)
- 8 clz +1072..+1408 (x4,x3,x2,x1,x0,x17,x16,x15) + 8 orr-sentinel #0x8000....
- R02 samples: +1072 {(0x20ef0af1d0a002,10),(0x808eef0af1d0a00,4),(0x235a3bbc2bc74280,2),(0x106b47778578e85,7),(0x46735a3bbc2bc74,5)}; +1120 outs {13,4,7,8,3}; +1168 outs {13,3,6,5,4}.
- Gating: HOT iff dist_count>0 (suffix-pass refill). R02 hot5ea; T03 hot1ea in=-1/out=0; D07 hot1ea out=1 (in~0x40..); D03 hot1ea out=1 (0 suffix BITS, pass runs); K01/D02/S3CBIG(100syms/3batches) COLD. Symbol batches never clz. CLOSED.
- 51: OPINION (sentinel@51 <=> out12; outs seen 0-13, 12 unobserved).

## S3d spill (1)
- Slot [sp,#0x30] hottest (7 refs). Producer +968 str x19 (val 42=N). Consumers +2392/+2996/+3348 (x5=42) + TEXT +3504/+3528/+3620. Post-return 0x185... hits = stack-reuse noise (excluded). CLOSED.

## S3e guard (4, decg mmap+PROT_NONE)
- S3CBIG ret139 exit0; T08last ret0(C13) exit0; C7REJ ret0 exit0; C7TAIL ret42 exit0. No overread past src/scratch. C7 behavioral split CLOSED (C7REJ vs K01-accept-edge vs C7TAIL-trailing-ok).

## S3f 9xu32 (2: K01 B=96, R02 B=2688)
- First-write PC both = HuffmanBufferDecodeWithLengths+660. K01 seq: [1,0..] -> [1,1,0..] (via _platform_memmove+452!) -> [0x1020001,1,0..]. R02: -> [0x5020001,1,0..]. Table-base u32s, content-dependent word0. CLOSED.

## S3g copy loops (4: K01, D6, R02, T08+100000)
- Sites: 2448 (after strb+2444 byte/first) / 2692 str-q-postinc+2696 cmp (NEON16 loop) / 2880 str-q +2884 cmp w19,0x11 (NEON16 len>=17?) / 3104 str-x8B +3108 cmp w23,7 (match>7 wide) / 3140-3176 short unroll (strb/ldr + 4B@3172) / _platform_memmove x2 (bulk).
- Census: K01 8 distinct (6 impl + 2 mm); D6 7 (6+1); R02-prologue 4; T08-steady {2448x1,2696x3,2884x2} (no mm mid-stream). fast-16 = +2692/+2880. CLOSED.

## S3h reject-PC (6 si-driver)
- Branches: C6 +312 (93 steps); C7 +284 (86); Kraft +868 post-Fetch#1 (3886, via HuffmanEXT E+27652 + 3872..3848); C13 +3028 (4882); C17 +2900s->3556 (5780); count0 +964 post-Fetch#4 (8144). Epilogue entries 3552/3556/3560 -> 3616 -> lr. All ret0. 6 distinct. CLOSED.
- saw2972 only D13/C17b (replay-phase); saw608 none (RAW-path, see below).

## Resolves (bonus traces)
- Stubs 0x19cca8180/40 = auth-PLT -> _platform_memmove. +2972 = per-token literal memmove (x2=Lr: K01 2, D13 0 incl zero-len call). +608 = RAW-block memmove (x2=ds: Q00 16385, R00 1024). +3652 cold on R02 (unreachable stub). CLOSED except +3652-target (OPEN, cold).
- NOTE: br-set -a pre-run does NOT bind (stale-silence artifact); file-off br post-launch works.

## W3 OPENs
- x23=47 on T08b3 (role varies?).
- clz-51 exact meaning (OPINION recorded).
- E+27652 routine symbol (Kraft/table path; lookup pending W4).
- +3652 stub target (cold; probably unreachable).
- Fn true size (>3880).
