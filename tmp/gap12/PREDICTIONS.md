# GAP-12 PREDICTIONS DECK — committed BEFORE probes run
Style: terse fragments. Lane: LZMESH-cleanroom/tmp/gap12. Single-leg host only (/usr/lib/libcompression.dylib via dlopen). No Pal/x86 legs (out-of-scope, see A3/unresolved).
Timestamp: 2026-09-16 (predeck commit; probes run after).
Harness spec (to be built post-deck, pre-run): gap12_probe.c, one cell per process invocation (crash isolation), dlopen/dlsym compression_{en,de}code_buffer + scratch_size fns, fixtures synthetic-only (no repo reads), guard-page/canary/errno/thread/overlap support, transcript stdout per cell.
Selectors: E00=0xE00 E01=0xE01 E05=0xE05 E09=0xE09. Default E05 unless cell says E09/E00/E01.
Fixtures: F_EMPTY len0; F_ONE "A"; F_TWO "AB"; F_RUN1K 'A'x1024; F_PAT4K "ABCD"x1024; F_PRNG16K fixed-seed xorshift len16384; F_TEXT32K synthetic english-ish (wordlist repeat, deterministic); valid streams via live Apple encode (except S2.7 degenerates hardcoded from spec: empty->ff, "A"->00 01.., "AB"->00 02..).
Return convention: size_t; success=len>0 (encode: enclen; decode: declen or cap on trunc-cap); error=0. SIZE_MAX=underflow/-1 sentinel watch.
Crash: SIGSEGV/SIGBUS/SIGABRT/abort/trap. Each crash-prob cell: N child runs, record n_crash/N.
Bytes: dst[0..cap) prefilled 0xA5 (or 0x5A alt), src prefilled known, canaries 0xCC/0xDD 64B redzones + optional PROT_NONE guard page. Post-call: dump ret, errno, dst prefix hash, canary status, OOB extent.
Errno: captured pre/post, pre-set to 0x5EED marker to detect untouched vs zeroed vs set.

## A1 crash/zeroing census (A1-01..A1-40)

### A1-W0 baseline controls (must all pass, no crash)
- A1-01 base-enc-E05: enc F_ONE cap64 scratchNULL E05. pred_crash=no. pred_ret=7. pred_bytes=`00 01 00 00 00 41 ff` exact. pred_errno=untouched. mech: S2.7 degenerate control.
- A1-02 base-dec-E05: dec S2.7 "A" stream (7B) cap64 scratchNULL E05. pred_crash=no. pred_ret=1. pred_bytes=dst[0]=0x41, dst[1..]=0xA5 untouched. mech: control.
- A1-03 base-enc-E09-1K: enc F_RUN1K cap8K scratchNULL E09. pred_crash=no. pred_ret in 20..60 (run compresses tiny). pred_bytes=tag 0x01 at dst[0] (compressed, n>=22 rule). mech: E09 sane baseline before onebyte census.
- A1-04 base-scratch-equiv: enc F_PAT4K cap8K twice: scratchNULL vs explicit(malloc enc_scratch(E05)). pred_crash=no. pred_ret equal both, bytes byte-identical. mech: CR-307 NULL≡explicit.

### A1-W1 E09-onebyte crash census (each N=100 child runs, fresh ASLR each exec; heap-shape alt via pre-malloc 0/1K/1M)
- A1-10 E09-onebyte-NULLscratch: enc F_ONE cap64 scratchNULL E09 x100. pred_crash=p in 0.01..0.50 (crash-prob fires, ASLR/heap dependent). pred_ret_nocrash=7 same bytes as A1-01 (selector-independent degenerate? or E09 same 7B). pred_bytes_crash=n/a (signal). mech: NULL-alloc path race/overflow at L9 (CR-309).
- A1-11 E09-onebyte-explicit: enc F_ONE cap64 explicit-scratch E09 x100. pred_crash=p=0. pred_ret=7 same bytes. mech: explicit scratch bypasses NULL-alloc crash path.
- A1-12 E05-onebyte-NULLscratch: enc F_ONE cap64 scratchNULL E05 x100. pred_crash=p=0. pred_ret=7. mech: crash-prob E09-specific, E05 control.
- A1-13 E09-onebyte-smallcap: enc F_ONE cap7 scratchNULL E09 x100 (cap==needed). pred_crash=p in 0.01..0.50 same as A1-10. pred_ret_nocrash=7. mech: cap==needed still enters alloc path.
- A1-14 E09-onebyte-zerocap: enc F_ONE cap0 dstNONNULL scratchNULL E09 x100. pred_crash=p=0. pred_ret=0. pred_bytes=dst untouched (no deref, early exit). mech: zero-cap early-out before alloc.
- A1-15 E09-onebyte-heapshape: enc F_ONE cap64 scratchNULL E09 x100 with 1M pre-malloc + free-half (fragmented heap). pred_crash=p higher than A1-10 (heap-shape modulates, delta >=2x or +0.05 abs). mech: heap-shape dependence.
- A1-16 E09-empty-NULLscratch: enc F_EMPTY cap64 scratchNULL E09 x100. pred_crash=p=0. pred_ret=1 bytes `ff`. mech: empty path skips match finder/alloc (S5.3 step1).
- A1-17 E01-onebyte-NULLscratch: enc F_ONE cap64 scratchNULL E01 x100. pred_crash=p=0. pred_ret=7. mech: L1 control, crash E09-only.

### A1-W2 NULL-matrix crash census (each N=20 child runs unless noted; cap64 or len-appropriate; scratchNULL unless noted)
- A1-20 enc-dstNULL-cap64: enc F_ONE dstNULL cap64 srcOK len1 scratchNULL E05. pred_crash=yes p=1.0 (SIGSEGV). pred_ret_nocrash=n/a. mech: NULL dst deref, no NULL check.
- A1-21 enc-dstNULL-cap0: enc F_ONE dstNULL cap0 srcOK scratchNULL E05 x20. pred_crash=no p=0. pred_ret=0. mech: cap0 early-out before deref (paradox low-cap arm).
- A1-22 enc-srcNULL-len1: enc srcNULL len1 dstOK cap64 scratchNULL E05. pred_crash=yes p=1.0. pred_ret=n/a. mech: NULL src deref.
- A1-23 enc-srcNULL-len0: enc srcNULL len0 dstOK cap64 scratchNULL E05. pred_crash=no. pred_ret=1 bytes `ff`. mech: len0 skips src deref, emits END.
- A1-24 enc-bothNULL-len0cap64: enc dstNULL cap64 srcNULL len0 scratchNULL E05. pred_crash=yes p=1.0 (dst deref for `ff` write). pred_ret=n/a. mech: empty still writes 1B to dst.
- A1-25 enc-bothNULL-len0cap0: enc dstNULL cap0 srcNULL len0 scratchNULL E05. pred_crash=no. pred_ret=0. mech: nothing to read/write, early 0.
- A1-26 dec-dstNULL-cap64: dec valid 7B "A" stream dstNULL cap64 srcOK scratchNULL E05. pred_crash=yes p=1.0. mech: NULL dst deref on first-byte rule.
- A1-27 dec-dstNULL-cap0: dec valid 7B dstNULL cap0 srcOK scratchNULL E05. pred_crash=no. pred_ret=0. mech: cap0 early-out (written==cap==0? S4.8 → returns 0, ambiguous but no crash).
- A1-28 dec-srcNULL-len7: dec srcNULL len7 dstOK cap64 scratchNULL E05. pred_crash=yes p=1.0. mech: NULL src deref on tag read.
- A1-29 dec-srcNULL-len0: dec srcNULL len0 dstOK cap64 scratchNULL E05. pred_crash=no. pred_ret=0. pred_bytes=dst untouched. mech: len0 → no END → written(0)!=cap → 0, no deref.
- A1-30 dec-bothNULL: dec dstNULL cap64 srcNULL len7 scratchNULL E05. pred_crash=yes p=1.0. mech: src deref first (tag) before dst; signal either way.
- A1-31 enc-scratchNULL-vs-explicit-crashdiff: enc F_PRNG16K cap20K scratchNULL vs explicit E09 x20 each. pred_crash both no (large input stable path, crash only onebyte edge). pred_ret equal, bytes identical. mech: NULL-alloc stable except tiny edge.
- A1-32 dec-scratchNULL-vs-explicit: dec E05(F_PAT4K) cap4K scratchNULL vs explicit. pred_crash=no both. pred_ret=4096 both, bytes identical input. mech: decode NULL≡explicit.
- A1-33 enc-dstNULL-cap1-len0: enc srcNULL len0 dstNULL cap1 scratchNULL E05. pred_crash=yes p=1.0 (1B `ff` write to NULL). mech: minimal NULL-dst write still crashes.
- A1-34 dec-srcNULL-len0-cap0: dec srcNULL len0 dstNULL cap0 scratchNULL E05. pred_crash=no. pred_ret=0. mech: fully degenerate, early 0.
- A1-35 enc-srcNULL-len0-cap0-dstOK: enc srcNULL len0 dstOK cap0 scratchNULL E05. pred_crash=no. pred_ret=0. pred_bytes=dst untouched. mech: no room for `ff`, ret 0.

### A1-W3 clobber/zeroing anatomy (canary 64B + guard page variants; single run + 5 repeats for seq stability)
- A1-40 clobber-enc-undersize-dst: enc F_PAT4K (enclen E via control) with cap=E-10 dst+canary+guard E05 scratchNULL. pred_crash=no. pred_ret=E? or 0? pred: ret=0 (encode undersize fails, no partial; vs decode trunc-cap rule). pred_bytes=dst[0..cap) prefix of valid stream? or untouched? pred: prefix present (streaming writes before size check) + canary intact + guard untouched. mech: encode checks fit before commit? or streams? guess streams prefix, no OOB.
- A1-41 clobber-dec-undersize-dst-safe: dec E05(F_PAT4K) (declen 4096) with cap=100 dst+canary+guard scratchNULL. pred_crash=no. pred_ret=100. pred_bytes=dst[0..100)=input prefix correct, canary intact, guard untouched. mech: S4.5 PARTIAL-NOSIG safe trunc.
- A1-42 zeroing-src-watch: enc F_RUN1K cap8K scratchNULL E05 with src canary before/after + src hash pre/post. pred_crash=no. pred_ret small. pred_bytes=src hash unchanged (no src clobber on success). mech: zeroing only on NULL/overflow paths, not success.
- A1-43 zeroing-NULLdst-src: enc F_ONE dstNULL cap64 src-guarded (canary+hash) scratchNULL E05 (expect crash; run child, inspect src via shared file? actually crash loses in-proc; use fork+shared mmap to recover src post-crash). pred_crash=yes. pred_bytes=src unchanged (crash before src zeroing) OR src[0] zeroed? pred: src unchanged (zeroing-mech is dst-side, not src). mech: discriminates src-zeroing hypothesis.
- A1-44 clobber-scratch-undersize: dec E05(F_PAT4K) cap4K with scratch malloc(1024) (undersize vs 65536) + canary after scratch E05. pred_crash=yes-or-corrupt (p>=0.5 crash SIGSEGV/SIGABRT, else ret 4096 with wrong bytes or ret 0). pred_bytes_if_nocrash=canary clobbered and/or dst wrong. mech: CR-308 unsafe-undersize scratch OOB.
- A1-45 write-seq-order: dec crafted 2-block stream (raw "AB" + comp block) into dst with per-16B canary tags (distinct values), trigger trunc in 2nd block (expect ret 0). pred_crash=no. pred_ret=0. pred_bytes=dst[0..2)="AB" prefix present (streaming), later canaries intact (stop-and-reject, no further writes). mech: write-seq forward, stop on error.

### A1-W4 heap-damage / overflow-seq (guard page + 8KB redzone dumps)
- A1-50 heap-damage-8K: enc F_PRNG16K with dst cap=enclen-100 + 8KB 0xCC redzone + guard, scratchNULL E05. pred_crash=no. pred_ret=0. pred_bytes=redzone intact (no overflow past cap on encode-fail). mech: encode respects dst cap (no heap damage on this path).
- A1-51 overflow-seq-scratchOOB: dec large HUFFMAN stream (F_TEXT32K encoded) with scratch 8K (undersize) + 8KB redzone+guard. pred_crash=yes (guard hit) p>=0.5. pred_bytes=OOB extent 0..8K redzone clobber pattern = substream bytes (forward seq). mech: scratch overflow forward.
- A1-52 overflow-dec-dst-guard: dec E05(F_PAT4K) cap4096 exact + guard immediately after dst (no redzone). pred_crash=no. pred_ret=4096. pred_bytes=guard untouched (exact-cap safe, no 8B lookahead write past dst; lookahead is src-side per S3.4.a). mech: dst exact safe.
- A1-53 overflow-src-lookahead: dec crafted comp block ending <8B before src end (C7 edge: footer+10==remaining exactly, violates strict <) with guard after src. pred_crash=no (rejected before lookahead?) or SIGSEGV (lookahead reads guard)? pred: ret=0 no crash (C7 check before refill). pred_bytes=dst untouched. mech: C7 guards lookahead.

### A1-W5 NULL-paradox cap sweep (ENC29-U1: crash iff cap>=needed; needed for F_ONE E05 =7; E09 same? verify via control; each N=20)
- A1-60 paradox-cap0-NULLdst: enc F_ONE dstNULL cap0 scratchNULL E05. pred_crash=no. pred_ret=0. (same as A1-21, paradox anchor low)
- A1-61 paradox-cap1-NULLdst: enc F_ONE dstNULL cap1 scratchNULL E05. pred_crash=no? or yes? pred: no crash (cap<needed early-out), ret=0. mech: paradox predicts no crash below needed.
- A1-62 paradox-cap6-NULLdst: enc F_ONE dstNULL cap6 scratchNULL E05. pred_crash=no. pred_ret=0. mech: still below needed 7.
- A1-63 paradox-cap7-NULLdst: enc F_ONE dstNULL cap7 scratchNULL E05. pred_crash=yes p=1.0. mech: cap==needed enters write path → NULL deref.
- A1-64 paradox-cap64-NULLdst: enc F_ONE dstNULL cap64 scratchNULL E05. pred_crash=yes p=1.0. (same as A1-20, paradox anchor high)
- A1-65 paradox-dec-cap sweep: dec 7B "A" stream dstNULL cap0/1/64 (3 subcells in one transcript). pred: cap0→no crash ret0; cap1→crash (needed=1, cap>=needed); cap64→crash. mech: decode paradox same shape, needed=declen.

### A1-W6 NULL-alloc / zeroing-mech mechanism (lldb + store-trace intent; harness approximates via mallinfo/canary + optional lldb batch)
- A1-70 NULL-alloc-trace: enc F_PAT4K cap8K scratchNULL E05 with MALLOC_LOG?/interpose? Simpler: time + maxrss + explicit-vs-NULL byte-compare + scratch-size query (enc_scratch(E05) expect 1388428 per 03). pred_crash=no. pred_ret equal explicit. pred_bytes=enc_scratch(E05)==1388428, dec_scratch(E05)==65536. mech: NULL-alloc sizes match queries.
- A1-71 zeroing-mech-store: dec E05(F_ONE) with dst prefilled 0xA5 cap64, force error via trunc src (cut last byte, drop END). pred_crash=no. pred_ret=0. pred_bytes=dst[0..1)? pred: dst[0]=0x41 partial? or untouched 0xA5? pred: untouched 0xA5 (raw path validates before write? or staged?). mech: discriminates staged vs streaming on raw-trunc.
- A1-72 E09-scratch-size: query enc_scratch(E09) vs E05, dec_scratch(E09) vs E05. pred: dec_scratch same 65536 all selectors; enc_scratch E09 > E05 (bigger hash 2^21 vs 2^18). pred_bytes=numeric sizes. mech: L9 bigger alloc explains crash-prob (large malloc edge).
- A1-73 ASLR-off-repeat: enc F_ONE cap64 scratchNULL E09 x20 with ASLR disabled? (lldb disable-aslr run) vs normal. pred: crash p differs (ASLR-off p collapses to 0 or 1, deterministic). mech: ASLR dependence proof. If disabler unavailable, record + mark unresolved.

## A2 contract forges (A2-01..A2-45)

### A2-W1 A3/A4 order + isolation (forged headers; dst canary prefilled; ret + dst prefix + lldb PC optional)
- A2-01 A3-vs-pre-replay-isolation: forge comp block with tag 0x01 + ds=16 + bitstream_off=9 + footer_off=9 + footer(token_count=0 violates C8) + valid END. dec cap64. pred_crash=no. pred_ret=0. pred_bytes=dst untouched (header/count validation before replay). mech: A3/pre distinction = header-vs-replay.
- A2-02 A4-C3-vs-C17-order: forge comp block ds=0x7FFFFFFF+1? Actually C3 viol ds>MAX (0x80000000) with short payload that would also fail C17 (written!=ds). dec cap64. pred_crash=no. pred_ret=0. pred_bytes=dst untouched (C3 fires at header, before any replay writes). mech: C3 precedes C17.
- A2-03 C3-ok-C17-viol: forge comp block ds=16 valid header but payload that decodes to 5 bytes then END? Actually need C17 viol: bytes_written != ds at block end. Craft raw block ds=16 with only 5 payload bytes + END (trunc). dec cap64. pred_crash=no. pred_ret=0. pred_bytes=dst[0..5)? pred: prefix "?????" present? or untouched? pred: untouched (raw validates remaining before copy). mech: raw C17-equivalent pre-check.
- A2-04 exhaustion-precedence setup: forge comp block HUFFMAN? No, use RAW-mode comp block (flags 0, counts small) with length_count exhausted before distance? Actually A2-04: token requires new_dist but distance_count=0 (C14) AND literal copy would exceed (C15) simultaneously. pred_crash=no. pred_ret=0. pred_bytes=dst partial up to failing token (streaming). mech: precedence observable via dst prefix len (record only, order TBD by prefix).
- A2-05 reserved-mode-reject: forge comp block flags mode=3 (reserved) for literals, counts small, valid framing. dec cap64. pred_crash=no. pred_ret=0. pred_bytes=dst untouched (mode check before substream decode). mech: S2.5.b reject reserved.
- A2-06 reserved-flag-highbits: forge comp block flags highbits 0xF000 set, modes valid RAW, counts valid. dec cap64. pred_crash=no. pred_ret=declen (ignored, per ref impl) OR 0 (strict)? pred: ret=declen (ignored). pred_bytes=correct decode. mech: OF-03 probe, ref ignores.

### A2-W2 empty-src + beyond-ds + tag00 + staged-write (10 cells)
- A2-10 empty-src-dec-cap64: dec src_len0 srcNONNULL dstOK cap64 scratchNULL E05. pred_crash=no. pred_ret=0. pred_bytes=dst untouched. mech: empty-src row base.
- A2-11 empty-src-dec-cap0: dec src_len0 dstOK cap0. pred_crash=no. pred_ret=0. pred_bytes=n/a. mech: degenerate.
- A2-12 empty-src-enc-cap64: enc src_len0 srcNONNULL dstOK cap64 scratchNULL E05. pred_crash=no. pred_ret=1 bytes `ff`. mech: S5.3 step1.
- A2-13 empty-src-enc-cap0: enc src_len0 dstOK cap0. pred_crash=no. pred_ret=0. pred_bytes=dst untouched. mech: no room for END.
- A2-14 beyond-ds-untouched: dec "A" 7B stream into cap64 prefilled 0xA5. pred_crash=no. pred_ret=1. pred_bytes=dst[0]=0x41, dst[1..63]=0xA5 intact. mech: beyond-declen untouched.
- A2-15 beyond-ds-large: dec E05(F_PAT4K) into cap8192 prefilled. pred_crash=no. pred_ret=4096. pred_bytes=dst[4096..8191] untouched. mech: same at scale.
- A2-16 tag00-ds0: forge `00 00 00 00 00 ff` (raw ds0 + END). dec cap64. pred_crash=no. pred_ret=0. pred_bytes=dst untouched. mech: C2 ds!=0.
- A2-17 tag00-ok: forge `00 02 00 00 00 41 42 ff` (same as S2.7 "AB"). dec cap64. pred_crash=no. pred_ret=2 bytes "AB". mech: tag00 control.
- A2-18 tag00-trunc: forge `00 02 00 00 00 41` (missing 1 payload byte + END). dec cap64. pred_crash=no. pred_ret=0. pred_bytes=dst untouched (pre-check) or dst[0]=0x41 partial? pred: untouched. mech: staged-write on raw-trunc (links A1-71).
- A2-19 staged-write-2block: forge block1 raw "AB" (8B incl header, no END) + block2 badtag 0x02 + END? Actually badtag terminates: stream = rawAB + 0x02 + ff? dec cap64. pred_crash=no. pred_ret=0. pred_bytes=dst[0..2)="AB" prefix present (streaming across blocks before error). mech: staged-write = streaming, not atomic.

### A2-W3 encode-NULL + errno + errcodes (8 cells)
- A2-20 encode-NULLdst-rule: enc F_PAT4K dstNULL cap8K scratchNULL E05 (N=5). pred_crash=yes. mech: encode-NULL rule = crash, not size-query.
- A2-21 encode-NULLsrc-len0-rule: enc srcNULL len0 dstOK cap64 scratchNULL E05. pred_crash=no. pred_ret=1 `ff`. mech: NULL src iff len0 legal.
- A2-22 encode-NULLscratch-rule: enc F_PAT4K dstOK cap8K scratchNULL vs explicit. pred: both same ret/bytes, no crash. mech: NULL scratch legal.
- A2-23 errno-success: enc/dec success paths with errno pre=marker. pred: errno untouched (still marker). mech: codec never touches errno.
- A2-24 errno-error: dec badtag/trunc/forged with errno pre=marker. pred: errno untouched. mech: errors signaled by 0 only, no errno.
- A2-25 errno-crashfree-NULL: enc dstNULL cap0 (no-crash NULL path) with errno marker. pred: errno untouched, ret 0. mech: even NULL early-out doesn't set errno.
- A2-26 errcode-census-forges: run 12 forges (badtag, trunc@8pts, foreign, ds0, C3viol, C6viol, C7viol, reserved-mode, empty-src, undersize-scratch-nocrash-arm?) record ret set. pred: all ret 0, never SIZE_MAX/never other. mech: 0-only errcodes.
- A2-27 errcode-encode-undersize: enc F_PAT4K with cap=1..10 sweep (10 subcells). pred: all ret 0 (encode undersize = 0, not cap). mech: encode has no trunc-cap rule (vs decode).

### A2-W4 overlap + thread + garbage + R4101 (12 cells)
- A2-30 overlap-inplace-raw-dec: dec "AB" 8B stream in-place (dst==src, cap8) scratchNULL. pred_crash=no. pred_ret=2. pred_bytes=dst[0..2)="AB" (in-place works, raw memmove or safe order). mech: in-place raw.
- A2-31 overlap-plus1-dec: dec E05(F_PAT4K) (enclen E) with dst=src+1 (overlap, cap4096) in large arena. pred_crash=no. pred_ret=4096 or 0 or corrupt? pred: ret 4096 but bytes corrupt (memcpy-UB) OR ret 0? pred: corrupt (not crash). mech: near-overlap UB.
- A2-32 overlap-far-dec: dec with dst=src+1MB (far, non-overlapping in practice? actually far-overlap means large offset but still overlapping due to large sizes? use 2MB arena, src at 0 len E~2K, dst at 1MB cap4K → non-overlapping). pred: ret 4096 correct. mech: far = safe (control). True far-overlap: dst=src+2048 with sizes forcing overlap tail? pred safe correct (distance > block working set).
- A2-33 overlap-enc-inplace: enc F_PAT4K in-place (dst==src, cap8K, src len4K) scratchNULL E05. pred_crash=no. pred_ret=enclen (same as non-overlap?) or corrupt? pred: corrupt or 0 (encode reads src while writing dst same addr → clobber). pred_bytes != control. mech: encode in-place unsafe.
- A2-34 overlap-enc-far: enc with dst=src+8K (non-overlap). pred: same ret/bytes as control. mech: far safe.
- A2-35 thread-hammer-enc: 8 threads x 50 encodes each F_PAT4K E05 same dst? No, per-thread dst (no sharing) + shared src read-only. pred_crash=no. pred_ret all equal, bytes identical across threads. mech: thread-safe (no shared mutable).
- A2-36 thread-hammer-dec-shared-src: 8 threads x 50 decodes same src buffer to per-thread dst. pred_crash=no. pred_ret all 4096 identical. mech: decode thread-safe, src read-only.
- A2-37 thread-hammer-shared-dst-race (negative control): 8 threads decode to SAME dst concurrently (data race by design). pred_crash=no (no crash, but bytes may tear? all write same bytes so still correct). pred_ret all 4096, final dst correct (idempotent writes). mech: even racy same-value writes safe-ish; record.
- A2-38 garbage100-census: dec 120 garbage inputs (fixed-seed PRNG lengths 1..2000, plus all-00, all-FF, ASCII) cap4K each. pred_crash=no all. pred_ret=0 all (0-only, no false-accept). pred_bytes=dst untouched or garbage? pred: untouched on early-reject (badtag), partial garbage on late-reject? record dst[0] status per input class. mech: garbage>100 census.
- A2-39 R4101-cap4101: dec E05(F_PAT4K) (declen4096) with cap4101 prefilled. pred_crash=no. pred_ret=4096. pred_bytes=dst[4096..4100] untouched (5 residue bytes intact). mech: R-4101 residue = beyond-ds intact at 4101.
- A2-40 R4101-src4101: enc 4101-byte input (F_PRNG truncated? or synthetic 4101B) cap8K E05. pred_crash=no. pred_ret in plausible range (record). pred_bytes=block walk valid, sum ds==4101. mech: 4101 as input size, no special case.
- A2-41 R4101-forge4101: forge raw block ds=4101 with exact payload + END (4101+6=4107B stream). dec cap5000. pred_crash=no. pred_ret=4101. pred_bytes=payload exact. mech: 4101 as decoded_size, no ceiling.

### A2-W5 tiny-threshold bisection 16K..64K (8 cells; inputs synthetic compressible (text-ish) + incompressible (PRNG) arms)
- A2-50 tiny-16K: enc 16384B text-ish + PRNG arms cap128K E05. pred: text enclen <<16K (compressed blocks), PRNG enclen ==16390 (single raw +6). pred_bytes=tag walk: text starts 0x01, PRNG starts 0x00. mech: threshold baseline low.
- A2-51 tiny-24K: same at 24576B. pred: same pattern, no step yet.
- A2-52 tiny-32K: same at 32768B. pred: possible step (block count 1→2? or budget cap?). record enclen, block count/tags, ds list.
- A2-53 tiny-40K: same at 40960B. pred: record.
- A2-54 tiny-48K: same at 49152B. pred: record.
- A2-55 tiny-56K: same at 57344B. pred: record.
- A2-56 tiny-64K: same at 65536B. pred: record; PRNG still single raw? or multi-raw? (raw block ds u32, no 64K limit on raw? C6/C7 only comp; raw total len 5+ds, ds<=MAX, so single raw up to 2G ok). pred: PRNG single raw still.
- A2-57 tiny-bisect-refine: refine around largest step found in A2-50..56 (bisect ±4K, 5 subcells). pred: step location TBD by data (record-only prediction: step exists in 16K..64K per CR-132; exact point measured, not predicted). mech: threshold isolation.

## A3 record-only (NO PROBE)
- A3-ds0: dst[0]-on-error unobservable (fundamental: cannot isolate dst[0] write on error paths without perturbing call). NO probe. Spec NOTE: ports MUST treat ret-0 dst as garbage (already CR-132). Record here as open-by-design, not as failure.
- Out-of-scope single-leg notes (unresolved by design): Pal-26.5-API (needs sim leg), SIGBUS-x86 (needs x86 hw), second-build breadth (GAP-03), E00HUFFE-U7/E01BE (GAP-03), lldb PC-attribution for C-order (optional enhancement if time; harness records dst-prefix proxy instead).

## Predictions summary counts
- A1 cells: 4+8+16+6+4+6+4 = 48? Count actual IDs: A1-01..04 (4), A1-10..17 (8), A1-20..35 (16), A1-40..45 (6), A1-50..53 (4), A1-60..65 (6: 60,61,62,63,64,65), A1-70..73 (4) = 48 total A1.
- A2 cells: A2-01..06 (6), A2-10..19 (10), A2-20..27 (8), A2-30..41 (12), A2-50..57 (8) = 44 total A2.
- Grand total: 92 cells (>=60 satisfied). Waves: A1-W0 → A1-W1 → A1-W2 → A1-W5 (paradox, crash-heavy, child-isolated) → A1-W3/W4 (canary/guard) → A1-W6 → A2-W1 → A2-W2 → A2-W3 → A2-W4 → A2-W5.
- Per-cell crash/code/bytes preds above. Every claim in GAP12.md will carry pred=meas + bytes + transcript ref.
