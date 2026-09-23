# VERDICT3 — Stage-3 firming (03 §7 exit artifacts)

Role: cleanroom-re, independent re-run + log audit. Tags: MEASURED/SYMBOL/INFERRED+chain/APPLE-DOC.
Wall: reads per brief only; no forbidden material contacted. Same boot as sibling (slide 0x4BBC000, runtime addrs identical).
Own artifacts (this dir): dynverify_probe.c + dynverify_probe, v_cursor_alpha4.lldb/.log, v_scratch_alpha4.lldb/.log, v_pre/post_alpha4.bin, v_sigrun.py/.log, v_controls.log.

## Repro baseline (MEASURED, own probe)
A64k enc=27, rand64k enc=65542, pat4k enc=36, alpha4 enc=19909; all match=1; dec_scratch=65536 enc_scratch=1388428. All 4 match sibling exactly.

## DISPATCH — CONFIRM (SYMBOL+MEASURED, log audit; slide re-observed)
- 0xE05 decode → msh_decode_buffer, file 0x191751BE0 = __text+42016, size 0xE48 (next sym +45672; 45672-42016=3656 ✓). Runtime 0x19630DBE0. Call: compression_decode_buffer+520 bl, ret +524 (frame #1 +524, x5=0x05 ✓ s74i).
- 0xE05 encode → msh_encode_buffer, file 0x191752B40 = __text+45952, size 0x1F5C (53980-45952=8028 ✓). Ret +588 (bl +584 ✓), x5=0x05.
- Dispatcher: sub w8,w26,#0xE00; cmp #0x9; 1<<idx & 0x223 (bits 0,1,5,9 → E00,E01,E05,E09 ✓); encode side same 0xE00/0x223 test ✓ (s74g/s74n).
- Host symtab 740 entries ✓ (s74m num_symbols=740); msh/Msh 11 = 7 code + 4 const ✓; code sizes 8/0xE48/0xE4/0x34/0x1F5C/0x9A4 ✓ via sorted-diff; const __const-rel 44/60/76/148 sizes 0x10/0x10/0x48/0x1C ✓ (s74m Data rows).
- pal_: 0 ✓; mesh: 0 in symtab content (raw log grep=5, all path chrome `/LZMESH/…`, zero symbol rows) ✓ substantively.
- compression_decode_buffer file 0x19174D5A4=__text+24036 ✓; encode 0x1917989D8=__text+332312 ✓.

## COPYLOOPS — CONFIRM 9 sites / 10 stop-pcs (MEASURED, log audit)
- w-vs-x hit counts match 12/12 runs (4,2,2 / 2,6,6 / 4,1,1 / 1,1,1) ✓.
- Stops (file off = msh+): 2448 (A64k/alpha4/pat4k @0 ×1) ← +2444 strb w9,[x17] ✓; 3108 ← +3104 str x15,[x11] ✓; 3144 ← +3140 strb [x11,#1] ✓; 3152 ← +3148 strb [x11,#2] ✓; 3336 (A64k@4K/32K ×2, pat4k@1K/3K ×1) ← +3332 str q0,[x11],#0x20 ✓; 2696 (alpha4 @0 ×1, @4K/32K ×3) ← +2692 str q0,[x0],#0x10 ✓; 2884 (alpha4 @4K/32K ×3) ← +2880 str q0,[x10] ✓; memmove+80 (@0)/+92 (@4K/@32K) via msh+612 ← +608 bl ✓ (rand64k ×1 ea); memmove+452 ×3 via msh+2976 ← +2972 bl ✓ (pat4k@0).
- f1 return addrs 3 distinct (disp+524, msh+612, msh+2976) ✓; max inline site +3336 < 0xE48 ✓; FetchStream 0 output hits in 12+1 runs ✓.
- CORRECT (minor, mechanism note only): b3 +3152 fire is NOT a "mask effect of unaligned -s1 watch". Proof: +3108 cmp w23,#7 fall-through (stops fired) + +3128 cmp w23,#3 fall-through ⇒ +3156 strb [x11,#3] executed; its non-fire @off0 cell dst[0..3] forces x11=dst+1 ⇒ +3148 writes dst[3] exactly. Exact hit; site count/kind unchanged. Sibling's "+3156 writes out[4]" ✓ correct.

## CURSOR — CONFIRM FORWARD (MEASURED)
- Leg 1 RE-RAN independently (own probe, v_cursor_alpha4.log): wp1(src+0) msh+188,+216 BEFORE wp2(src+4096) Huffman+1108 ×7 (via DecodeIO+452 ← FetchStream+216 ← msh+900), then late wp1 msh+2404 ×1. Order, PCs, ×7 count identical to sibling. Same-boot slide (0x19630…) re-observed.
- Leg 2 recomputed from s75log_huff.log: n=520, range src[+4001..+19360], inc=509 eq=10 dec=0, violations 0, jumps +9782/+4275 ✓ exact. Nit: steps also +5 ×4, +6 ×1 (sibling wrote "+1..+4"); monotonic verdict unaffected. +1104 = ldr x20,[x23,x20] ✓ (s75huff).
- Leg 3 static redone over s75dis.log+s75huff.log: msh_decode 58 negative memops, 57 [x29,#-x] + 1 FetchStream+4 stp [sp,#-0x20]! ✓ exact; Huffman 9, all x29 ✓; writeback decrements 0 ✓; non-frame negatives 0 ✓.
- Leg 4: msh+2436 ldrb w9,[x8],#1, x8-scratch=0x340C=13324 ✓ (s75log_msh2436).
- Header-load PCs: +188←+184 ldrb [x26]/cmp #0xFF; +216←+212 ldur [x26,#1]; +2404←+2400 ldur [x26,#1]; msh+896 bl FetchStream ✓ (s75dis).

## SCRATCH_EXTENT — CONFIRM (MEASURED, recompute + independent re-run)
- Recompute from sibling bins: alpha4 nchanged=17900 extent [12..19003] (18992B) 26 runs ✓; block ends 17451, tail [18492..19003], gap [17452..18491]=1040B ✓; [0..11] untouched; [20480..) 100% poison ✓. A64k 7B: [12..16]=fff6ff0000 [44]=0x41 [76]=0x07 ✓. rand64k 0 ✓. Pre md5 ee85…=64K×0xA5 ✓ all.
- RE-RAN (v_pre/post_alpha4.bin): pre md5 ee85… ✓; post md5 3cfad19c… = sibling's byte-identical ✓; first-output site msh+2448 ✓; post u32 head 6,7,23,28,15,18,31,11 ✓.
- Note: post dump lands after 2nd +2448 stop (script lacks auto-continue; both runs same) — "after first output / tables built" still true.
- Gap bytes read 0xA5: ambiguous untouched vs written-A5; "26 runs / effectively one block" interpretive, extent firm.

## POST_SHAPES — CONFIRM + CORRECT (MEASURED own bins, sigs.py detectors)
- LUT (sigs.lut_runs, step16): n=2048/4096/8192 tested=3841/3585/3073 FIRES=0 ✓ (tested counts match sibling exactly). R3.30 histogram [12..17451]: 1:8510 2:83 3:9 4:1 13:1 ✓; nibble-0 33.2% zeros 30.5% ✓. NO packed LUT stands. Note: pow2-only alone fires on most windows (3228/2716/1885 raw) since len-1 runs are trivially pow2 — the lens⊆1..15 + nruns>4 gates do the work.
- Buckets STRICT (sigs.bucket_scan, non-decreasing deltas; sibling sigscan.py lacks that check): w=4:0 w=2:0 w=1:4 (0x4944 e13 39→53; 0x4954 e19 61→79; 0x4981 e9 15→23; 0x4994 e168 88→255) vs sibling w=1:3 (first hit unsplit). Adjudicated: both correct under their predicate; verdict same — unit-step byte sequences, NOT LZ base/extraBits. [18836..19003] verified exact 88..255 ramp (168B ✓).
- FSE: k=64/128/256/512 FIRES=0 ✓ (cumsum full-range + actual sigs.fse_freq_scan spots 0). CDF: 9 runs len≥8, longest 23266 ✓, is_cdf FIRES=0 ✓. Range-1024: count=1 run=1 ✓. Stretch (sigs.is_stretch step512): 0 ✓. bl_order_scan: [] (new; sibling didn't run).
- Perms (sigs.find_permutations): 11, offsets/lens/values identical incl. complete 0..23 @18812 ✓ and len-13 @18791 [24..31,34..38] ✓.
- CORRECT sibling "Kraft: N/A (no isolated lengths array)": ISOLATED 256-entry lengths array post+[18492..18748): values 0..9 (0:170 5:6 6:37 7:21 8:14 9:8; 86 nonzero), Kraft EXACTLY 1 (Fraction), maxlen 9 ≤15, sliding step-1 uniqueness: exactly 1 Kraft-exact len-256 window in 64KB (@18492; len-248 likewise unique @18492). INFERRED (strong: exact-Kraft + unique + maxlen + abutting perms/ramps): canonical-Huffman code-length array — Signature A FIRES in scratch (R3.28 dynamic corroboration).
- Tail block [18492..19003]=512B: lengths(256) + ramp bytes + 0..23 perm @18812 + 80..87 ramp + 88..255 ramp.
- Controls (own sigs.py run): post_A64k + post_rand64k all sweeps 0 (LUT 0/10599 ea ✓, buckets 0, perms 0, bl_order []) ✓.

## Per-artifact verdicts
DISPATCH CONFIRM · COPYLOOPS CONFIRM (+1 minor mechanism correction, no value change) · CURSOR CONFIRM · SCRATCH_EXTENT CONFIRM · POST_SHAPES CONFIRM + CORRECT (lengths array isolated, Kraft=1 fire).

## Unresolved / OPEN
1. Lengths-array symbol coverage: 86 nonzero lengths vs 4-symbol alpha4 input — joint literal/match/dist alphabet? Needs second-corpus lengths isolation (Stage 4 differential).
2. Gap-byte ambiguity (0xA5 written vs untouched) — unresolvable from pre/post diff alone; needs store-tracing or second poison value.
3. A64k "stream-byte echo" ([44]=0x41 [76]=0x07): values firm, interpretation INFERRED-weak/OPEN.
4. EVIDENCE §7.7 sim-offset map: NOT audited (outside brief artifact list).
5. Copy-loop inventory audited from logs only (brief required re-run of cursor + scratch pair only); no mismatch found, but sites not independently re-fired.
