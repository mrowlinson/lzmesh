### Deployfloor evidence (DEPLOYE)
CR-1322 [DEPLOYE runtime inventory] floor scope.
- host mac27-26A428 Xcode27-27A266a; SDKs macosx27.0 iphonesimulator27.0.
- sim27-24A434 cryptex: libcompression NOT on-disk; inside dyld_sim_shared_cache_arm64 (+.01/.atlas/.map).
- sim26.5-23F77 on-disk RuntimeRoot usr/lib/libcompression.dylib arm64 961088B sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e UUID FB37CBA8-EE5B-3937-91D0-6CB3112F7D7F build-version platform7 minos26.5 sdk26.5.
- tvOS27-24J360 cryptex same no-on-disk shape; OUT-OF-SCOPE (iOS floor).
- no runtime <26.5 on disk; single older target 26.5.
- Part A verdict: inventory recorded DEPLOYE.
CR-1323 [DEPLOYE 26.5 symbol census] zeros hold.
- nm-a 621 (431t/101s/54T); POS _compression_decode_buffer=1.
- Msh 0 msh_ 0 mesh 0 MESH 0 lzmesh 0 LZMESH 0 raven 0 RAVEN 0; naming claim HOLDS (no LZMESH naming in 26.5).
- Pal 7 (3 code t + 4 data s incl rep_distance{,4,8} maxDistance) + pal_ 4 (pal_{en,de}code_buffer pal_{en,de}code_scratch_size); ALL local-only, nm-g 0.
- exports 54T: compression_* x14 zero_coder touchpad* yzip_* cosmix_* x10 cosl_* x11.
- PAC 0; __text 371132 __const 485569 __cstring 311; strings-check unnecessary (311B, no name strings possible).
- census is symbol-fact only; decode facts CR-1324..1325 coexist (zero symbols, working decode).
- Part A verdict: zeros recorded DEPLOYE.
CR-1324 [DEPLOYE battery core] REJECT FALSIFIED x6+sibs.
- vectors host-0xE05: V1 0->1B V2 1->7B V3 4096->95B V4 65536->27B V5 4096->4102B V6 4096->29B; V1=ff V2=00 01 00 00 00 41 ff.
- A1..A6 deccmp(0xE05) V1..V6 on 26.5: rc 0/1/4096/65536/4096/4096 ALL MATCH byte-exact.
- B deccmp(0xE00,0xE01,0xE09) V4: ALL MATCH (selector-insensitive decode).
- D1/D2 scr 0xE05: 65536/1388428 identical 27.0 host; D3/D4 POS held (131216/30080).
- contrast 27.0 P1..P6: ALL MATCH; scr identical; msh/pal dlsym NULL both gens (internal-only).
- pred-REJECT -> meas-MATCH on every decode cell; falsification recorded, not prediction.
- Part A verdict: decode-present 26.5 CLOSED DEPLOYE.
CR-1325 [DEPLOYE battery aux + score] hazards/census/tally.
- C1/C2 enc(0xE05) raw-V3/V4: rc 95/27 accepted; NO byte-diff taken (encoder comparison out-of-brief; U4 OPEN).
- E1..E4 dlsym pal_*/msh_*: ALL NULL held; E5 POS PRESENT held.
- F1..F6 fork-guarded pal_decode_buffer @fbase+0x1ac50: rc 0/1/4096/65536/4096/4096 exit0 no-signal heads ok; AVAILABILITY probe only, NO Pal-vs-LZMESH analysis.
- G1..G4 foreign on V3: ZLIB rc=90 false-accept garbage (host hazard cf), LZMA/LZFSE/LZ4 rc=0.
- H1 cap=10 rc=10 silent partial (same as 27 host); H2 bogus 0xFFFF rc=0.
- S census ZLIB/LZFSE/LZMA/LZ4/BROTLI supported (enc rc 90/223/156/242/86; sdec0=no-scratch not absent); X1 0xD05 sdec0+enc0 UNSUPPORTED 26.5 vs SUPPORTED 27.0 (sdec35424 enc148) = true 27-gate.
- score: REJECT-predicted FAIL 21 (A6 B4 C2 D2 F6 H1); HELD E4 E5 D3 D4 G3of4 H2 S5 X1-recorded P6.
- Part A verdict: aux+score recorded DEPLOYE.
CR-1326 [DEPLOYE verdict] deploy floor.
- oldest TESTED iOS decoding 27.0-LZMESH streams: 26.5 via APPLE public API byte-exact all selectors scr-identical; NO port needed AT 26.5 for decode.
- decode-may-exist (measured present 26.5) vs encode-needs-port (accepted but byte-identity U4 OPEN; port carries encode for <26.5 + non-Apple).
- oldest usable OUR standalone binary: whatever minos stamped (device 12.0 stamps clean; sim clamps 14.0).
- what-ships-with-port: arm64 slice(s) + manual 0xE05 define (test harnesses only) + block-walk sizer.
- untestable gap: no runtime <26.5 on disk; Apple-API floor below 26.5 UNKNOWN; port covers by construction (libc-only).
- recommend: acquire 26.4/26.0/25.x sim runtime iff Apple-API floor must push lower; port unaffected.
- Part A verdict: floor 26.5 CLOSED DEPLOYE.
CR-1327 [DEPLOYE port-constraint table] shippable shape.
- libc-ONLY: demo decode stub (iphoneos minos15.0 arm64) ZERO nm-u; MUST NOT link libcompression (else floor=26.5 max, <26.5 untestable).
- arch: sim arm64; device arm64 (toolchain DEFAULT iphoneos); arm64e compilable NOT required userland; ship arm64 (+arm64-sim same slice via xcframework if needed); NO x86_64 (no Rosetta sim slice).
- minos: stamps honored sim 26.5/18.0/15.0, 12.0 CLAMPED 14.0 (sim floor ~14.0); device 18.0/15.0/12.0 honored platform2; practical floor = LC_BUILD_VERSION stamp, no loader blockers above (libc-only).
- SDK headers BOTH 27.0: COMPRESSION_LZMESH UNDEF compile-time; runtime-only const; define 0xE05 manually iff touching Apple API (port does not); NO SDK-27 build dep.
- sim-vs-device: sim RuntimeRoot/dyld_sim vs device shared cache; libc-only static indifferent.
- H1 hazard ANY gen ANY caller via Apple API: size via block walk (sum decoded_size to 0xFF), NEVER trust rc==cap; NO magic sniff (none); alg id out-of-band.
- Part A verdict: constraints recorded DEPLOYE.
CR-1328 [DEPLOYE ruled-out] kill-map.
- R-265-reject: 26.5 REJECTs 0xE05 DEAD (MATCH x6 + sibs byte-exact).
- R-symbols-needed: decode needs Msh symbols DEAD (0 symbols, working decode).
- R-scr-drift: scr differs by gen DEAD (65536/1388428 identical).
- R-27only-decode: decode gated 27 DEAD (26.5 decodes; 0xD05 is true 27-gate).
- R-libcomp-link: port must link libcompression DEAD (libc-only zero-u).
- R-arm64e-required: arm64e required DEAD (arm64 default shippable).
- R-sdk27-required: SDK-27 build dep DEAD (const undef, runtime-only, port untouched).
- R-magic-sniff: magic sniff DEAD (none; alg id out-of-band).
- R-rc-trust: trust rc DEAD (H1 silent partial rc=cap both gens).
- Part A verdict: kill-map recorded DEPLOYE.
CR-1329 [DEPLOYE port-harness MUSTs] enforceable limbs.
- port MUST PM-DE-1 libc-only: ZERO nm-u; MUST NOT link libcompression; MUST NOT import COMPRESSION_LZMESH (manual 0xE05 harness-only).
- port MUST PM-DE-2 shape: arm64 (+sim slice); minos stamp = declared floor; NO arm64e requirement; NO x86_64.
- port MUST PM-DE-3 sizer: block-walk sum to 0xFF; MUST NOT trust rc==cap (H1 both gens).
- harness MUST assert battery core on 26.5 (A6+B4 MATCH, D scr-identical) + contrast 27.0 P6 + X1 gate (0xD05 UNSUPP 26.5 / SUPP 27.0).
- harness MUST gate scope: DEPLOYE values are FLOOR-FACTS only; MUST NOT cite as 27.0 evidence; CR-1312/CR-1319 27-only exclusions STAND untouched.
- harness MUST NOT assert Pal==LZMESH as codecs (decode facts only; U4 encoder-identity OPEN).
- harness MUST NOT transcribe decompiled code (addrs/bytes/graphs/listings only).
- Part A verdict: enforceable limbs above; DEPLOYE section complete.
