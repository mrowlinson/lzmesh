# REPMTF-A2 — level-contrast + MTF-order micro probe
Style: terse fragments. Black-box Apple encoder only. No disasm. No commits.
TARGET_DYLIB: /usr/lib/libcompression.dylib (host macOS 27, dyld cache; dlopen OK despite no /usr/lib file). L1=0xE01 L5=0xE05 L9=0xE09.
Harness: probe.c (dlopen+dlsym encode/decode/scratch, NULL scratch, block-walk 10+f2, fnv1a, roundtrip). Build: TMPDIR=$PWD/cctmp xcrun clang -g -O0 -o probe probe.c -ldl.
Inputs: gen.py deterministic (random seeds). All single comp block + FF term, rawsum OK, match=1.

## VERDICT
- Tie rep0-vs-rep1: level-identical YES. Both tie inputs byte-identical across L1/L5/L9 (cmp clean, same enc/f1/f2/fnv). Same winner+tokens per level. Winner ID unresolved (likely rep0: L1 rep0-only per REP3SRC + identical outputs => L5/L9 also rep0; hash-win at all levels not excluded).
- MTF-order: slot3 cost == slot2 cost (+2 vs slot0 in both pairs). Hint: 4-slot searched (rep3 hit, same cost as rep2) OR small-D miss cost coincides with rep2 cost. Cannot separate with D0=256. Need large-D0 test (e.g. 1M: new >> rep).
- Level-identical overall: NO. tieA/tieB/mtf3/far identical; mtf4 L5 smaller by 45 (f1 diff, char 6). Far-miss ruled out (far2048 L1==L5). Cause unresolved (hash depth/lazy/params, not distance limit).

## CELLS (evidence lines, all values)
- C1 tieA L1: src3096 enc3052 raw3096 f1=3036 f2=3041 term@3051 blocks1 OK dec3096 match1 fnv cc878bfef4d1f0d7 enc_scratch1372044. TieA: D0=1000 D1=2000 L32 len3096 (pre3000 +S1(D1) +S0(D0) +tie end; plants 1064/2064, occ3).
- C2 tieA L5: src3096 enc3052 f1=3036 f2=3041 fnv cc878bfef4d1f0d7 enc_scratch1388428. cmp C1==C2.
- C3 tieA L9: src3096 enc3052 f1=3036 f2=3041 fnv cc878bfef4d1f0d7 enc_scratch8728460. cmp C2==C3.
- C4 tieB L5: src2572 enc2561 raw2572 f1=2544 f2=2550 term@2560 blocks1 OK match1 fnv a38a8c57a3691841. TieB: D0=512 D1=1536 L24 len2572 (pre2500 +S1+S0 +tie; plants 1012/2036, occ3).
- C13 tieB L1: src2572 enc2561 f1=2544 f2=2550 fnv a38a8c57a3691841. cmp C4==C13.
- C14 tieB L9: src2572 enc2561 f1=2544 f2=2550 fnv a38a8c57a3691841. cmp C4==C14.
- C5 mtf4-oldest L5: src2660 enc2564 f1=2544 f2=2553 term@2563 OK match1 fnv 10d3c34ebe059670. MTF4: pre2500 +D256,512,1024,2048 (L32 x4) +test D256(slot3) len2660.
- C9 mtf4-oldest L1: src2660 enc2609 f1=2591 f2=2598 term@2608 OK match1 fnv 10fb3629a2273205. Diff vs C5: +45 (L1 larger). cmp differs char6 (f1).
- C7 mtf4-recent L5: src2660 enc2562 f1=2543 f2=2551 fnv bdc876adfa47fa6b. Same setups +test D2048(slot0). Vs C5: -2 (recent smaller). f1-1 f2-2.
- C6 mtf3-oldest L5: src2660 enc2602 f1=2584 f2=2591 term@2601 OK match1 fnv 33a4f8776c4cf566. MTF3: pre2532 +D256,512,1024 (L32 x3) +test D256(slot2) len2660.
- C10 mtf3-oldest L1: src2660 enc2602 f1=2584 f2=2591 fnv 33a4f8776c4cf566. cmp C6==C10 identical.
- C8 mtf3-recent L5: src2660 enc2600 f1=2583 f2=2589 fnv 19ca77aecd89155f. Same setups +test D1024(slot0). Vs C6: -2. f1-1 f2-2.
- C11 far2048 L1: src2532 enc2532 f1=2516 f2=2521 term@2531 OK match1 fnv 235299a14d823f3a. Single D2048 L32 (pre2500 +1 match).
- C12 far2048 L5: src2532 enc2532 f1=2516 f2=2521 fnv 235299a14d823f3a. cmp C11==C12 identical. Far-miss hypothesis dead.
- All: dec_scratch65536. Single block. Head16/tail in run.log. cmp table in run.log.

## MTF LAW HINT (detail)
- Oldest-vs-recent: mtf4 (slot3 vs slot0) +2; mtf3 (slot2 vs slot0) +2. Same delta. f1+1 f2+2 both.
- If slot3 miss (new) vs slot2 hit (rep2): expect miss delta > rep2 delta. Observed equal. Favors slot3 hit.
- Counter: D0=256 small; new-256 cost may equal rep2 cost by coincidence. Small-D cannot separate. Large-D0 needed.
- REP3SRC tension: static+dynamic says slots0-2 only, slot3 never selected. Black-box here suggests slot3 hit (same cost as slot2). Possible reconciliations: (a) slot3 hit exists but rare path missed in 29 updates + load scan? (b) miss cost == rep2 cost for D256 (coincidence); (c) test D0 not in slot3 at test time (MTF state assumption wrong: setups may be rep not new, or extra match at 2064/plant shifts order). (c) is live: tie plants create extra match at 2064 (D0) before setups; MTF order at P still [D0,D1] after S1/S0, but mtf4/mtf3 have no plants (append-only, clean). For mtf4/mtf3, MTF assumption clean (all new in order). So (c) unlikely for MTF pair.
- L1 vs L5: mtf3 identical (slot2 hit at both? or miss at both? L1 rep0-only predicts miss at L1, hit at L5 => should differ, but identical). So either L1 not rep0-only for this shape, or test taken as new at both (both miss), or rep2 vs new same size (coincidence). Live contradiction with REP3SRC L1-rep0-only. Needs follow-up: L1 slot2-hit test with large-D to force rep/new separation.

## UNRESOLVED
- U1 winner ID: rep0 vs rep1 vs hash at tie. All levels same, but which? Need follow-up probe: after tie, request D0 at L1 (rep0-only): hit => rep0 won (D0 still slot0); miss => rep1 won (D0 now slot1). Not run (MICRO limit).
- U2 slot3 hit vs miss: small-D ambiguous. Need large-D0 (e.g. D0=1M, D1=512, D2=1024, D3=2048; pre 1.1M; test D0): new-1M >> rep. If oldest==recent (+2): hit. If oldest >> recent (+10+): miss. Not run.
- U3 mtf4 L1 vs L5 +45: not far limit (far2048 identical). f1 differs (2591 vs 2544). Cause: hash depth / lazy / param switch on 4-dist chain? Needs isolated S3+test pair (D3 then D0, no D0/D1/D2 before) L1 vs L5.
- U4 mtf3 L1==L5 identical vs L1-rep0-only: predicts L1 miss / L5 hit (should differ). Observed same. Either L1 hits slot2 (contradicts REP3SRC) or both new (both miss slot2? contradicts L5 rep0-2) or cost coincidence. Needs large-D slot2 test L1 vs L5.
- U5 tokens: no token parse (Part B forbidden, no spec). f1/f2/enc/fnv only. Winner/tokens inferred from sizes, not decoded.
- U6 levels: only L1/L5/L9 (tie) + L1/L5 (mtf/far). L0 (0xE00) not probed. L9 mtf not probed (tie only).

## PROVENANCE (inputs consulted, exhaustive)
- READ: LZMESH/KICKOFF-CLEANROOM.md (full, offset1 limit500); docs/03-clean-room-re.md (full, 3 windows 1/501/1001); docs/10-provenance-and-licensing.md ONE window offset133 limit166 ONLY (no second); LZMESH-cleanroom/tmp/rep3src/REP3SRC.md (full, offset1 limit500). docs/02 NOT read. No search/grep/rg on LZMESH docs. No TARGETS-own, no rep3src inputs, no other files. Own files created in tmp/repmtfA2/ only. No commits.
- Black-box only: compression_encode_buffer via dlopen host lib. No disasm, no decompiler, no Apple binary bytes redistributed (hashes/sizes only in log).

## FILES (all under tmp/repmtfA2/)
probe.c, probe, gen.py, *.bin (tieA/tieB/mtf4/mtf4r/mtf3/mtf3r/far2048), *.lz (per-cell outputs), run.log (per-cell checkpointed), REPMTF_A2.md (this), cctmp/ (compiler temp).
