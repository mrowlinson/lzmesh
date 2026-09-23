# ERRCODES — LZMESH decode/encode API edges (host Apple codec)

- target: host dyld cache via -lcompression, RTLD_DEFAULT. enc=0x1963549d8 dec=0x1963095a4 (run01, ASLR varies)
- dec_scratch 65536, enc_scratch 1388428. ALG 0xE05. errno preset 0 unless noted. pat AA decode / BB encode.
- hash: FNV1a64 full dst. untouched refs: AA*4096=d7bd89f187f5a325, AA*10000=5afa0faeb86a22a5, AA*50000=0dcb5434e40210a5.
- valid: B in10000x41 enc27=`01 10 27 00 00 10 00 10 00 41 07 ff 06 27 00 00 09 00 01 00 05 00 01 00 00 00 ff`. T in50000 text enc79 (see run02). 1B `00 01 00 00 00 41 ff`.
- files: errprobe.c/errprobe2.c/errprobe3.c + bins, run-host-01/02/03.log. build `xcrun clang -g -O0 -o errprobe errprobe.c -lcompression`.

## (a) decode REJECT taxonomy dst4096 AA

- A1 badtag `02` len1: ret0 errno0 chg0/4096 hash d7bd89f187f5a325 head AA*16. verdict REJECT untouched.
- A2 trunc-hdr `00 01 00` len3: ret0 errno0 chg0 hash d7bd89f187f5a325. verdict REJECT untouched (C1).
- A3 kraft-bad HUFFMAN meta-all-zero len33 `01 1e...05 00 00 18 02 00...ff` (S3.8, 11x3b zero, no non-zero): ret0 errno0 chg0 hash d7bd89f187f5a325. verdict REJECT untouched. cause consistent Kraft-meta (C1-C12 pass by construction), not isolated vs other pre-replay checks.
- A4 R>ceiling ds=0x80000000 len22 `01 00 00 00 80 0b 00 0b 00 41 00...ff`: ret0 errno0 chg0 hash d7bd89f187f5a325. verdict REJECT untouched (C3). note C17 would also fail, C3 first.
- A5 C13 d=8@written1 len23 `01 14 00 00 00 0c 00 0c 00 41 31 07 00 00 01 00 00 00 01 00 01 00 ff`: ret0 errno0 chg1 hash a1880100983bc3ce head `41 AA...`. verdict REJECT partial-1 (first-byte emitted, then C13). only (a) cell with dst touched.
- A5-CTRL d=1 same/-07->00: ret20 errno0 chg20 hash 07084647e576f569 head 41*16. verdict VALID 20x41. crafting confirmed, A5 isolates C13.
- A6 trunc-mid validB[0:13]/27: ret0 errno0 chg0 hash d7bd89f187f5a325. verdict REJECT untouched.
- A6b trunc-noEND validB[0:26]/27: ret0 errno0 chg0 hash d7bd89f187f5a325. verdict REJECT untouched (C7, not partial).
- A7 empty srclen0: ret0 errno0 chg0 hash d7bd89f187f5a325. verdict REJECT (no END) untouched. indist from A8 via ret/errno/dst.
- A8 1B-ff END-only (valid empty ds0): ret0 errno0 chg0 hash d7bd89f187f5a325. verdict VALID-EMPTY. indist from reject. ret0 ambiguous for ds0.
- A9-X foreign `78 9c 03 00`: ret0 errno0 chg0. verdict REJECT untouched.

cuts x8 (run02): CUT-B len1/5/9/10/13/16/22/26 ret0 chg0 hash 5afa0faeb86a22a5 all. CUT-T len8/17/26/35/43/52/61/70 ret0 chg0 hash 0dcb5434e40210a5 all. verdict trunc-compressed always untouched (C1/C7 pre-replay).
NOEND-B dst10000/20000/4096 srclen26: all ret0 chg0. verdict missing-END compressed untouched even dst==ds (C7 fails before replay).
header edges: H1 00-len1, H2 00-len5-nodata, H3 raw-ds0, H4 FE, H5 01-len1, H6 01-len8: all ret0 chg0. verdict REJECT untouched.

## (b) oversize-dst pat AA

- B1 validB ds10000 cap20000: ret10000 errno0 chg_total10000 chg_beyond0 prefix_ok1 hash 7fc9e374b19ceef5. verdict OK, beyond-ds untouched.
- B2 validT ds50000 cap100000: ret50000 errno0 chg_total50000 beyond0 prefix1 hash 81c5bdea164c8c20. verdict OK, beyond untouched.
- A8 doubles as oversize-empty: ds0 cap4096 ret0 beyond0. verdict VALID-EMPTY untouched.

## (c) undersize-dst pat AA

- C1 validB cap9999: ret9999 errno0 chg9999 prefix1 hash c2f5370dd5aee076. verdict TRUNC-OK, no error signal.
- C2 validT cap49999: ret49999 errno0 chg49999 prefix1 hash a80f741ae4bd2db1. verdict TRUNC-OK, silent.
- C3 cap1 validB: ret1 errno0 byte0 41 expect1. verdict TRUNC-OK 1B prefix.
- FLIP-T1/T3/T4 side-case: ds LSB flip makes ds>cap, ret50000==cap prefix1. verdict same TRUNC-OK mechanism (C17 skipped when truncated).

## (d) NULL / zero decode

- D1 dst_size0 src validB: ret0 errno0 chg0/0 hash 0. verdict ret0, safe.
- D2 srclen0 dst4096: ret0 errno0 chg0 hash d7bd89f187f5a325. verdict same A7.
- D3 NULL-dst cap10000 src valid: CRASH sig11 SEGV. verdict crash.
- D4 NULL-src len27 dst4096: CRASH sig11. verdict crash.
- D5 NULL-both: CRASH sig11. verdict crash.
- D6 NULL-dst size0 src valid: child ret0 errno0, parent exit0. verdict safe ret0.
- D7 NULL-src len0 dst4096: child ret0 errno0 chg0 hash d7bd89f187f5a325, exit0. verdict safe ret0 untouched.
- DEC-NULLSRC-0 (16B): ret0 chg0. DEC-NULLBOTH-0: ret0. ENC-NULLDST-0 analogue safe (see e). verdict NULL+zero always safe, NULL+nonzero always SEGV.
- errno-preset9999: DEC-REJECT after9999, DEC-OK after9999, ENC-OK after9999. verdict codec never touches errno.

## (e) encode-side pat BB

- E1 dst want-1 (26/27): ret0 errno0 chg26 hash a89d3a597dd563b1 head `01 10 27...00 00` (==valid[0:26]). is_prefix1. verdict FAIL with full-prefix write.
- E1b dst want (27): ret27 byte_ident1. verdict OK.
- E2 dst_size0: ret0 errno0. verdict ret0.
- E3 empty srclen0 cap16: ret1 bytes `ff` expect1. verdict OK empty->ff.
- E4 NULL-dst cap11024 src valid: CRASH sig11. verdict crash.
- E5 NULL-src len10000: CRASH sig11. verdict crash.
- E6 NULL-src len0 cap11024: child ret1 chg1 hash c71b4b64cf4bf191 (ff + BB*). verdict OK empty, NULL src allowed when len0.
- ENC-SWEEP cap0..28 (want27): 0-8 chg0 untouched (even cap5 fits raw-hdr, still nothing). 9 chg9 `00 10 27 00 00 10 00 10 00` tag00. 10 chg10 +41. 11 chg11 +07. 12-15 stuck11 tail BB. 16 chg16 hdr+byteregion `...41 07 ff 06 27 00 00` tag00. 17-25 stuck16 tail BB. 26 chg26 tag01 valid-prefix. 27 ret27 ok. 28 ret27 chg27 tail BB untouched. verdict staged writes (hdr -> byte-reg -> footer -> END), tag00 until footer fits then 01, tail untouched, ret0 always when short. only want-1 is valid-prefix; smaller caps NOT valid-prefix (tag00).
- ENC-EMPTY cap0 nulldst: ret0. cap1: ret1 byte ff. verdict need 1B for empty.
- ENC-NULLDST-0 src valid: child ret0, exit0. verdict safe ret0.

## trailing / END behavior

- TRAIL1 validB+00 len28 dst==ds10000: ret10000 match1. T-OVER1 same dst20000: ret10000 match1. verdict trailing after END always ignored.
- TRAIL2 END->00 len27 dst==ds: ret10000 (loop exits, END unread). T-OVER2 dst20000: ret0 chg10000 (full-write-then-reject). verdict S4.8.a confirmed: dst==ds hides missing-END, dst>ds exposes it.
- T-OVER3 END->FE dst20000: ret0 chg10000. verdict same, bad-tag-after-block full-write reject.
- T-OVER4 valid+ff len28 dst20000: ret10000. verdict extra END ignored.
- TRAIL3 ff-ff, TRAIL4 ff-00 len2 dst16: ret0 chg0. verdict ambiguous (VALID-EMPTY vs reject, same observables).
- FLIP-T78 END ff->fe dst==ds: ret50000 match1 (END unread when capped). verdict same S4.8.a; oversize would reject (per T-OVER3 pattern).

## flip sweep VALID-T 79B LSB each (dst==ds50000)

- summary reject24 ok10 silent45. silent 57%, no checksum.
- T0 tag01->00: ret0 chg74 (raw-trunc partial: 74B copied then fail). verdict raw-trunc partial vs compressed-trunc untouched.
- T1/T3/T4 ds flips: ret50000 match1 (ds>cap, TRUNC-OK). verdict hidden by cap.
- T5-T8 offset flips: ret0 chg0. verdict header pre-check untouched.
- T9-T50 byte-region literals (42B): ret50000 match0 chg50000 all. verdict silent-corrupt full-len wrong-content.
- T51 ret0 chg48, T52 ret0 chg77, T53 ret0 chg50000 (full-write reject), T54 ret0 chg48, T55 ret0 chg333. verdict token/len flips -> reject with partial/full (post-checks C15-C21).
- T56 match1, T58/59 match1 (byte-region flips, output unchanged). verdict ok (inert bits, possibly rep-equiv or unused).
- T57 ret0 chg49757, T61 ret0 chg48, T62 ret0 chg33, T63 ret0 chg48. verdict reject partial.
- T60/T64 silent match0. T65-T67 match1 (bitstream tail, likely lane padding ignored). verdict padding inert.
- T68 flags flip: ret0 chg17. T69-71 counts: ret0 chg0 (C8-C12 pre-check untouched). T72: ret0 chg48 (passes C8-C12, fails later). T73-77: ret0 chg0. verdict footer-count pre-check untouched, others partial.
- full per-byte lines in run-host-02.log FLIP-T0..78.

## raw vs compressed trunc

- RAW-NOEND len6 (hdr+1B data, no END) dst16: ret0 chg1 b0 41. verdict raw-noEND partial-1 (no C7, decodes then S4.8.a fail).
- RAW-NODATA len5: ret0 chg0. verdict nothing to copy.
- COMPRESSED-NOEND: ret0 chg0 always (C7 pre-check). verdict untouched.
- rule: header/footer/count violations -> untouched. replay/post (C13-C21, raw-copy) -> partial/full-then-reject.

## unresolved

- A3 Kraft cause not isolated to S3.7.c vs other pre-replay; needs valid-table control (complex Huffman build). ret/errno/dst solid.
- A4 C3 vs C17 order assumed C3-first; both fail, no single-fault craft with huge ds + matching output (needs 2GB output). ret solid.
- TRAIL3/4 + A7/A8 ambiguity fundamental: ds0 success == reject observables (ret0 errno0 untouched). no API signal separates.
- FLIP-T56/58/59/65-67 inert-bit mechanism (rep-equiv vs padding) inferred, not proven via lane dump.
- ENC tag00->01 patch point inferred at footer-commit; byte-exact stage boundaries measured, internal trigger not traced.
- 26.5 Pal sim dylib (on disk) not probed; host-only per brief. cross-build diff open.
- errno only tested preset 0/9999, success/reject. no signal-handler/thread tests.
