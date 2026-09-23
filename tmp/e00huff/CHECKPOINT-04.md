# CKPT-04: DONE, all cells closed
- (a) 3-block anatomy: REPEAT/no-tables (zeros) + 2x HUFFMAN Kraft-1024 (period8/text), bit traces, hexdumps
- (b) overhead: 8-input exact rule (0->1, incomp->n+6 single raw, else budget blocks), both fallbacks proven, 255-boundary
- (c) 0xC0: terminator-0-fit; 30+ variants; match skip+clamp; C15=round32(litc) 4-point fit; silent-corrupt ACCEPT
- (d) verdict HUFFMAN-LITERALS-ONLY + 6 MUSTs; unresolved listed (7)
- ARTIFACTS: E00HUFF.md + 6 scripts + 17 logs + inputs/outputs/variants
- WALL: clean, zero forbidden contact, no commits
