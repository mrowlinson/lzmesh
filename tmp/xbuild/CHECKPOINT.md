# xbuild checkpoints
- C0 wall reads: KICKOFF ok; 03 full 1200L ok; 02 1-1001 ok; 10 133-298 ONE window ok; 8 CONSISTENCY heads x80L ok. No more doc reads.
- Builds: sim26.5 (23F77) + sim27.0 (24A434) both installed. Host baseline from heads only.
- C1 ACQ-OK 265: src .../iOS 26.5.simruntime/.../RuntimeRoot/usr/lib/libcompression.dylib, 961088B, sha5b66dd28..f7d54e, arm64, nm621, pal_decode/encode YES, Msh 0, control 1.
- C1 ACQ-OK 270: src dyld_sim_shared_cache_arm64 (no standalone in 27.0 root) via ipsw3.1.666 extract, 6377472B, sha010fdddf..75ae3, arm64, nm654, msh_decode/encode YES, Msh tables 33c/34c/35c/3a4, control 1.
- C2 ROUTE-OK: sim-platform harness + DYLD_ROOT_PATH + dlopen explicit path. 265: tmp copy (sha==orig, UUID FB37CBA8, proves bytes). 270: /usr/lib/libcompression.dylib under 27.0 root (UUID C189795A, sim-cache bytes; ipsw-extracted file NOT loadable: __DATA_CONST SG_READ_ONLY). Deps resolve inside each root (DYLD_PRINT_LIBRARIES). Host cache never touched.
- C2 SMOKE: A*100 E05 -> 23B 6f123198.. both builds, byte-ident host baseline vector.
- C3 FORGE-OK: 10 vectors + c_text100. All ACCEPT vectors pass own replay (C13/C17-C20). Kraft trio geometry bo11/fo32/ib4/lanes9,1x7.
- C4 BATTERY 68/68 SAME, 0 DIFF. Logs 40+40 RESULT. XBUILD.md + RESULTS.txt written. Done, no commits.
