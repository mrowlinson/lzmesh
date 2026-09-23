# errcodes checkpoint 1
- reads done: KICKOFF, 03 full (1200 lines), 02 lines 1-1001, 10 offset133 limit166
- no search on LZMESH docs, no second window on docs/10
- host: Darwin 27.0 arm64, clang 21, COMPRESSION_LZMESH=0xE05 in SDK
- /usr/lib/libcompression.dylib absent (dyld cache), sim 26.5 dylib exists (Pal predecessor, not target)
- plan: host codec via -lcompression + dlopen(NULL/RTLD_DEFAULT), grid a-e, fork for NULL tests
