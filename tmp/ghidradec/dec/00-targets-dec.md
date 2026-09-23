# 00-targets-dec — checkpoint 1
- role: ghidra-dec, terse fragments
- date: 2026-09-17
- wall: LZMESH reads = KICKOFF + 03 full + 02 lines1-1001 + 10 offset133/limit166 one window. No search on LZMESH docs. Sibling read = GHIDRAVERIFY.md only. Writes = tmp/ghidradec/ only. No commits.

## targets (Apple binaries only)
- B27: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ghidraverify/out/libcompression.dylib
  - sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
  - 6377472 B, arm64 non-PAC, nm 654, posctl _compression_decode_buffer=1
  - __text 396484 __const 486961 __cstring 311
- B265: /Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/.../RuntimeRoot/usr/lib/libcompression.dylib
  - sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e
  - 961088 B (ls; size total 966656 incl zerofill), arm64 non-PAC, nm 621
  - __text 371132 __const 485569 __cstring 311

## decoder nm bounds (next-symbol distance, independent derivation)
- 27.0: _msh_decode_scratch_size 0x25d29ffa4 +8; _msh_decode_buffer 0x25d29ffac +3612 (0xe1c); _MshDecoderFetchStream 0x25d2a0dc8 +224 (0xe0)
- 26.5: _pal_decode_scratch_size 0x1ac48 +8; _pal_decode_buffer 0x1ac50 +3584 (0xe00); _PalDecoderFetchStream 0x1ba50 +224 (0xe0)
- decode_buffer delta 27.0-26.5 = +28 B
- encoder-side (context only): 27.0 enc_scratch +52 @25d2a0ea8, enc_buffer +7908 @25d2a0edc, flush +2344 @25d2a2dc0, append +184 @25d2a36e8

## tables (SYMBOL anchors)
- 27.0: rep_distance 0x25d30033c, rep_distance4 0x25d30034c, rep_distance8 0x25d30035c, maxDistance 0x25d3003a4
- 26.5: rep_distance 0x7b46c, rep_distance4 0x7b47c, rep_distance8 0x7b48c, maxDistance 0x7b4c0

## transcripts
- dec/00-sha27.txt, 00-sha265.txt, 00-sizes.txt, 00-file.txt, 01-nmcount*.txt, 01-nm-msh27.txt, 01-nm-pal265.txt, 01-posctl.txt, 01-size*.txt
