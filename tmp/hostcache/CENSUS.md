# Host dyld-cache census — read-only triage (03 §2.3 + §4 F3)

- Date: 2026-09-16. Host: macOS 27 arm64e, SIP disabled.
- ipsw 3.1.666 (fc3a83c6) at /opt/homebrew/bin/ipsw. [MEASURED]
- DSC: /System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld/dyld_shared_cache_arm64e
- Cache UUID EA2C265E-297C-39C2-8646-7D8A2DFF648A. Magic "dyld_v1 arm64e". Platform macOS / alt macCatalyst. OS 27. Format NewFormatTLVs. [MEASURED: ipsw-dyld-info-V.txt]
- R3.7: read-only. No --extract, no split, no bytes copied out of cache. Identity via sha+size+path+UUID only.

## 1. Directory census [MEASURED]

- ENTRIES 82 = 1 primary + 79 numbered slots + .map + .atlas. Matches 03: 80 cache files + .map + .atlas.
- Slots .01–.79 contiguous, missing []. 72 plain + 7 suffixed. [slot-check.txt]
- Suffixed (7): .25.dylddata .26.dyldreadonly .56.dylddata .57.dyldreadonly .77.dylddata .78.dyldreadonly .79.dyldlinkedit. All three suffix kinds present.
- SYMBOLS_FILES 0. `grep -i symbols` over ls-1: empty, exit 1. [census-step1.txt]
- du -sh: 2.3G. [MEASURED]
- Largest: .79.dyldlinkedit 1,674,788,864 B; .25.dylddata 222,396,416; .56.dylddata 198,918,144; .26.dyldreadonly 178,257,920; .77.dylddata 166,019,072. .atlas 2.6M, .map 1.4M. [ls-l.txt]
- Primary sha256 ecea077e03f3e2828ff4a62b3b1203e295a020bb51e79b239dfc8d74dadcd9c0. [sha-primary.txt]
- /System/Library/dyld: absent. /System/Cryptexes/OS/.../dyld: present (equiv path OK).
- Pattern nit: 03 §4.3 `grep -c 'dyld_shared_cache_arm64e\.'` returns 81 here (79 slots + .map + .atlas), not 79. Anchored `^...\.(\d{2})(\.[a-z]+)?$` returns 79. [MEASURED]

## 2. ipsw dyld info [MEASURED]

- Num Images 4088. Num SubCaches 79. '> Cache' entries 80 (primary + 79). On-disk slots 79. F3: complete set, no holes.
- `grep -ci symbol` over info-V: 0. No SymbolFileUUID line. No .symbols subcache referenced. Consistent with 03 §2.3 (macOS ships none).
- Shared region 0x180000000–0x339B10000. .79 LINKEDIT 0x2d60fc000–0x339b0c000 (1.7 GB).

## 3. Image locate [MEASURED]

- `ipsw dyld image DSC | grep -i libcompression`: 0 hits. Cause: `image` lists executables/apps only (6304 lines), not dylibs. Tool behavior, not absence. [ipsw-dyld-image.txt, 0-byte grep file]
- Correct locator: `ipsw dyld info --dylibs` (4935 lines): `188: (212.0.1.0.0) /usr/lib/libcompression.dylib`.
- `ipsw dyld image DSC libcompression` (bare name): exit 1, usage. Full path `/usr/lib/libcompression.dylib`: exit 0. Closure: VM size 0xa83c5000, ref index 187 (0-based; --dylibs shows 1-based 188), ExportsTrie off 0x0f4afad0 sz 0x4c8, dependents liblzma.5 + libSystem.B. ExportsTrie matches LC_DYLD_EXPORTS_TRIE in --loads exactly.
- Closure regions rows 1–5 match the 5 --loads segments (file off/sz). Rows 6–10 garbage (e.g. VM 0xbc04236c347964, perm ---): ipsw parser artifact, uninterpreted. See §7.2.
- `ipsw dyld search DSC --load-dylib X` (03 §3.1): no such flag on 3.1.666, exit 1. Valid flags: --import/--load-command/--mte/--section/--uuid. [ipsw-search-help.txt]
- Equivalent: `search DSC --uuid C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50` → libcompression.dylib. UUID matches LC_UUID in --loads. [ipsw-search-uuid.txt]

## 4. Symbols / starts / exports (INSPECT, no extract) [SYMBOL + MEASURED]

- LC_SYMTAB Num Syms 733. LC_DYSYMTAB: Local 627 + External 54 + Undefined 52 = 733. Authoritative. [ipsw-macho-loads.txt]
- Local split: 351 non-external (was private external) + 276 private = 627.
- EXPORTS 54 defined: 14 compression_* + 10 cosl_* + 10 cosmix_* + 5 touchpad* + 13 yzip_* + 2 zero_coder_* = 54. Matches F1 bad-route number. [symbols-external.txt]
- Undefined 52: 46 libSystem.B + 6 liblzma.5 (auto_decoder, code, easy_buffer_encode, easy_encoder, end, stream_buffer_decode).
- Positive control (R3.5): _compression_decode_buffer ×1 @0x19174d5a4, external. PASS.
- Msh ×7, all private (3 __text funcs + 4 __const tables):
  - _MshDecoderFetchStream @0x191752a28; _MshEncoderFlush @0x191754a9c; _MshEncoderAppendStream @0x191755440.
  - __ZL14MshCopyFirst16Phj.rep_distance @0x1917acbbc; .rep_distance4 @0x1917acbcc; .rep_distance8 @0x1917acbdc; __ZL14MshFilterMatchjj.maxDistance @0x1917acc24.
- msh_ ×4, all non-external (was private external), __text:
  - _msh_decode_scratch_size @0x191751bd8; _msh_decode_buffer @0x191751be0; _msh_encode_scratch_size @0x191752b0c; _msh_encode_buffer @0x191752b40.
- Pal/pal_ bounded: 0. mesh/lzmesh: 0. R3.4 trap confirmed live: mesh-needle blind on codec-carrying binary.
- No Msh/msh_ among the 54 defined externals. LZMESH privately linked, publicly dispatched. Consistent with 03 §4.2.
- Starts: 552 addrs, 0x1917477C0–0x1917ACAE4, spans __text exactly (loads __text 0x1917477C0–0x1917ACB8C). LC_FUNCTION_STARTS size 0x390. [ipsw-macho-starts.txt]
- Key nuance [INFERRED+chain]: in-cache symtab retains locals (627 incl. 11 Msh/msh_). F1's "~54" signature therefore describes the EXTRACTED file's `nm -a`, not in-cache `--symbols` (733). Chain: DYSYMTAB counts + Msh present in-cache + 03 predicts extraction drops locals. Extraction itself NOT performed here (forbidden), so the 54-after-extract figure is consistent-but-unconfirmed. See §7.1.
- macho stderr caveat (all three runs): "objc optimization header version 4 is newer than supported (max 2); parsing may be incomplete". Counts above from symtab/starts/loads parsers, unaffected on their face; objc output untrusted.

## 5. Segment map vs 03 §4.2 host map [MEASURED, all match to the address]

| Seg | Measured (ipsw --loads) | 03 §4.2 | Verdict |
|---|---|---|---|
| __TEXT | 0x191747000–0x191824860 (sz 0xdd860 = 907,360 B) | 0x191747000–0x191824860 | addrs match; byte figure differs, see §7.5 |
| __DATA_CONST | 0x1e0d04648–0x1e0d048c8 (0x280) | same | match |
| __AUTH_CONST | 0x1e8fe6530–0x1e8fe7790 (0x1260 = 4,704 B) | same | match; 4,704 = the parenthetical (belongs to AUTH_CONST, not LINKEDIT) |
| __DATA | 0x1e4758f00–0x1e475a600 (0x1700; __data 0x480 + __common 0x1200 zerofill) | same | match |
| __LINKEDIT | 0x2d60fc000–0x339b0c000 (0x63a10000, 1.7 GB) | same | match; cache-wide shared (== .79 mapping), not per-image |

- Sections: __text 0x653cc = 414,668; __const 0x76e91 = 487,057; __cstring 0x2ec = 748. All equal 03 §6.3 macOS-host figures. [MEASURED]
- Mach-O: DYLIB, ARM64e USR00, 17 cmds, flags NoUndefs/DyldLink/TwoLevel/NoReexportedDylibs/AppExtensionSafe/DylibInCache. LC_UUID C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50. LC_SOURCE_VERSION 212.0.1.0.0. LC_BUILD_VERSION macOS min-11 sdk-27 + macCatalyst-27, ld 27037.1. Indirect symtab 100. LC_DATA_IN_CODE 0 entries.
- Segment→subcache placement sane: __TEXT in .05 range (0x190400000–0x1980e8000); DATA_CONST/DATA/AUTH_CONST in .25.dylddata ranges. [INFERRED+chain: addr containment vs info-V mappings]

## 6. F1/F2/F3 verdicts

- F3 PASS: 82 entries, 79/79 slots, Num SubCaches 79, 80 '> Cache' blocks, 2.3G. Set complete.
- F1 N/A-by-design: host cache is not the analysis target (R3.7). In-cache defined-external count 54 reproduces the F1 bad-route number; confirms host route would be the bad one. No extraction performed to double-confirm.
- F2 N/A (no extraction): in-cache __AUTH_CONST present, 4,704 B, addrs per §5. Nothing to rebase (inspect-only).

## 7. Unresolved

1. Extraction-yields-~54 never directly verified (extraction forbidden this task). Supporting: DYSYMTAB External Syms 54. Status: consistent, unconfirmed.
2. Closure regions rows 6–10 garbage. ipsw artifact or misread struct. Uninterpreted; rows 1–5 corroborate --loads.
3. `image DSC <bare-name>` exit 1; full path required. Minor tool behavior; documented, no impact.
4. 03 §4.3 grep pattern overcounts (81 incl. .map/.atlas). Use anchored slot pattern (yields 79).
5. 03 §4.2 "__TEXT 886,880 b" vs measured extent 0xdd860 = 907,360 B (delta 20,480 = 0x5000). Addrs agree; size figure disagrees. Flagged, not resolved.
6. 03 §4.2 "(4,704 b of PAC-signed pointers)" sits on the LINKEDIT line; measured 4,704 B = __AUTH_CONST extent. Placement ambiguous in 03; attribution resolved here.
7. `dyld_info --help` unsupported (unknown option). Not needed; ipsw covered all queries. No follow-up.

## 8. Raw inventory (all under tmp/re/hostcache/)

ls-la.txt, ls-1.txt, ls-l.txt, census-step1.txt, slot-check.txt, map-atlas-ls.txt, sha-primary.txt,
ipsw-which.txt, ipsw-version.txt, ipsw-dyld-info-V.txt/.err, ipsw-dyld-info.txt/.err,
info-V-subcache-grep.txt, info-V-cache-count.txt,
ipsw-dyld-image.txt/.err, ipsw-dyld-image-libcompression.txt (0 B: executables-only list),
ipsw-dyld-info-dylibs.txt/.err, ipsw-dylibs-libcompression.txt,
ipsw-dyld-image-libcomp-closure.txt (0 B, bare-name exit 1)/.err,
ipsw-image-closure-fullpath.txt/.err, ipsw-dyld-macho-help.txt,
ipsw-macho-symbols.txt (raw ANSI)/.err, ipsw-macho-symbols-clean.txt,
ipsw-macho-starts.txt/.err, ipsw-macho-loads.txt/.err,
symbols-external.txt (106 = 54 defined + 52 undefined), symbols-Msh.txt, symbols-msh_.txt,
ipsw-search-libcomp.txt (0 B, bad flag)/.err, ipsw-search-help.txt, ipsw-search-uuid.txt/.err.
