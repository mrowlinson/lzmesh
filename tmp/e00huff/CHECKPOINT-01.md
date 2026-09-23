# CKPT-01: reads done, probe start
- READ: KICKOFF full; 03 full (1-1200); 02 1-1001 (501+501); 10 133-298 ONE window; E00STORE full
- FORBID contact: zero. No search/grep on LZMESH docs. No e00store files beyond E00STORE.md. No docs/10 re-read.
- PLAN: own dlopen harness + own block parser; 3-block anatomy; 8-input overhead; 0xC0 variants; E00HUFF.md
- TARGET: /usr/lib/libcompression.dylib (from E00STORE.md)
- NEXT: write harness C + parser + gen, compile, run
