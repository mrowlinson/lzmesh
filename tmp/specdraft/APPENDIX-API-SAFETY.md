# APPENDIX-API-SAFETY — NULL / overlap / scratch / thread / errno

## NULL matrix (verbatim behavior, host + 3-build sweep)
- Encode: NULL safe iff the corresponding size is 0; EXCEPT dst==NULL && dstcap>0 crashes EVEN with srclen 0. [CR-129, CR-335, CR-1084]
- Decode: NULL+zero-size safe; NULL+nonzero SEGV (dst-page, then src-page); scratch-NULL≡scratch-explicit. [CR-782, CR-784]
- NULL active CALL≡explicit CALL (byte + dst MEM-identical, incl NULL-scratch): 195/195 (R1C2), single-sha. [CR-1086, CR-1088]
- Cell matrix: N0 enc(_P,_0,Q,_c) ok; N1 enc(_P,_0,Q,_0) 0; N5/N9 dst-null-crash; N6–N8 src/scratch-null fine. Dec: N13–N16 zero-safe, N17–N20 nonzero-crash. [CR-776, CR-777, CR-778]
- Decode NULL-scratch MUST be treated as supplied-size-equivalent, never as a distinct path. [CR-782]

## Overlap / in-place
- Encode tolerates overlap (4/4) incl full in-place even with enc>srclen bound; decode overlap fails 0 (4/4) + writes precheck-flip (2/2). [CR-131, CR-132]
- In-place safe iff unread framing bytes (all-fo/footer/END/u32/lookup) lie outside dst[0:written]; lit-clobber of later-src safe post-read; E5 mechanics + read-order rules. [CR-1100]
- Raw copy: host _platform_memmove vs sim _memcpy — DIVERGE on overlap, disjoint-equivalent. [CR-329]
- Port MUST stage or guard encode in-place per E5; MUST fail decode-overlap loudly (0). [CR-1100, CR-131]
- OPEN: nonzero suffix + non-pow2 d; d>2^24 copy shape; in-place framing hazard cells (U8). [CR-471, CR-329]

## Scratch
- Queries: dec 65536 all levels; enc E00 323468 / E01 1372044 / E05 1388428 / E09 8728460; unknown → 0,0. [CR-306, CR-1031]
- Undersized encode scratch: SIGSEGV (0/1/4095), silent heap smash (4096), silent dst zeroing (correct−1), always nonzero ret. MUST allocate ≥ query. [CR-308, CR-309, CR-310]
- Decode needs ~zero scratch on success-path shapes (R1C2 NULL≡explicit 195/195). [CR-1086]
- Selector sweep: exactly {E00,E01,E05,E09}; neighbors/aliases/shorts/highs → 0; full-int match no masking; streaming init −1 both ops. [CR-1030, CR-1041, CR-1042]
- Port MUST use buffer-only API; MUST NOT route LZMESH via streaming. [CR-1044]

## dst/partial writes
- Undersized dst: enc staged (chg0 ≤8, tag00 9–25, valid-prefix at want−1, ok at want); dec fails 0 (D≤4) / silent prefix (D≥5); success-prefixes ⊆ full. [CR-780, CR-781, CR-785]
- Clamp rets: R6C10 short {0,cap} set-exact; full-MUST per-battery. [CR-1150]
- Forged size: comp returns ⊆ {0,min(cap,true)}; raw returns {0}∪[1..min]; raw1G prefix-exact. [CR-1188, CR-1151]
- Flip-sense: silent57 {ret0 30, ret>0 content-mismatch 27}; untouched-on-precheck vs partial-on-replay per substream. [CR-783, CR-782]
- Error taxonomy: E-SRC (ret0 untouched / partial / silent-prefix); E-CAP (valid-prefix + full-decode-impossible on 0). [CR-781]
- ds0 ret0 ambiguity: VALID-EMPTY == reject observables; MUST NOT separate. [CR-776]
- Invalid-tag09 + trunc + tokflip + toomany + oversize: enumerated rejects; MUST assert exact. [CR-780]

## Edges / goldens
- enc0=`ff` enc1=7B enc257=263B; capped-dec deterministic {4B→0,7B→1,13B→6,263B→257}; dec/enc of garbage-FF ff/00/01 tails. [CR-1031, CR-1152]
- 4KB goldens E00 2564B / E01,E05,E09 69B; identify(E05 bytes) = −1 no msh arm. [CR-1033, CR-1032]
- Malformed decode: 676/676 ret0 + 41/41 full-input-deps (single-byte flip). [CR-1042]

## Thread / reentrancy
- Thread-safety is OPEN (M8 OUT-OF-SCOPE): no verdict chain. [CR-1032, CR-132]
- Rerun determinism incl msb-garbage ignored bits + cross-instance parity proven (single-threaded). [CR-792, CR-1086]
- A port MUST NOT claim thread-safety; SHOULD isolate scratch per call until a verdict chain exists. (Policy; no CR claims it.)

## errno / signals / allocator
- errno NEVER touched (169/169 all ops incl N1/arrange/infos/interleave/stray). [CR-779, CR-1032]
- Signals observed: SEGV only (NULL+nonzero; undersize-encode). No traps on valid/malformed inputs. [CR-782, CR-308]
- 0 allocs/1 call for 2B (memcpy-dominated). [CR-411(i-IDXH)]
- Port MUST NOT set errno; SHOULD surface all failures via return value only. [CR-779]
