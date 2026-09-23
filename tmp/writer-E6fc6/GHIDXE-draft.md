### GhidraXref evidence (GHIDXE)
CR-1295 [analysis base 27.0 GHIDXE] import + bounds + bodies.
- target 27.0: ghidraverify/out/libcompression.dylib 6377472B sha010fdddf…75ae3 nm654 arm64 PAC0 (00-targets.md 27.0 leg).
- import RC=0 28s (10-import-27.log); no hang/prompt (timeout_run.py 300s); r2 afl 526 (18-r2-27.clean.log).
- nm bounds 27.0: 8/3612/224/52/7908/2344/184 = 14332B span 25d29ffa4..25d2a379f (01-bounds-27.txt).
- Ghidra bodies exact vs nm (20-xref-libcompression.dylib.txt FUNC lines).
- prev sym _zcfree; next _HuffmanBufferEncodeIO@25d2a37a0 _CountsCreateWithBuffer@25d2a3b08 _HuffmanCreateTreeWithCounts@25d2a3c88.
- Part A verdict: base CLOSED 27.0; import + bounds + bodies clause-ready.
CR-1296 [call-graph 27.0 GHIDXE] entries + chains + 1-caller.
- 4 entries <- compression_* dispatchers, 1 caller each; decode->FetchStream; encode->Flush->AppendStream; each func exactly 1 caller (23-callgraph.txt 27.0 leg).
- zero FUN_/unnamed callees (L2-UNNAMED 0 lines).
- helpers: _HuffmanBufferDecodeIO (FetchStream only); _HuffmanBufferEncodeIO (AppendStream only).
- CreateTree/Counts ZERO refs from span (grep -c 0); adjacent TEXT, not LZMESH-called.
- libc direct bl via __stubs: memcpy x11 (decode2/fetch1/encode4/flush3/append1), memmove x1 flush@25d2a34d8, memset x1 fetch, bzero x2 encode, stack_chk_fail x2 decode+flush; r2 bl census 29 sites (18-r2-27.clean.log).
- MshCopyFirst16/MshFilterMatch NO nm function symbols, no calls; table-only inlined: rep* ldrb x6 decode @2a0a14/0a20/0a40/0b80/0b8c/0bac; maxDist ldr x6 encode @2a18b8/1b58/2638/28d8/2afc/2bdc.
- Part A verdict: graph CLOSED 27.0; chains + 1-caller clause-ready.
CR-1297 [xref audit 27.0 GHIDXE] callers + indirect.
- XREF-SUMMARY ext=11 int=472 (20-xref-libcompression.dylib.txt).
- ext = 4 UNCONDITIONAL_CALL dispatcher bl @25d2e8a08/25d2e9230/25d2e8b98/25d2e8e88 bytes 67ddfe97/5fdbfe97/c4e0fe97/15e0fe97 + 7 LC_FUNCTION_STARTS metadata DATA refs (funcstarts fileoff+15..24).
- ULEB proves all 7 members (17-funcstarts.txt 27.0 leg); NOT callers; r2 axt agrees (4+internal only).
- r2 axt == Ghidra caller sets; internal sites FetchStream<-4 Flush<-2 AppendStream<-4; none missed either tool.
- indirect INDIRECT total=0 noflow=0; r2 blr/br/braa/blraa/retab 0; otool -tv 3583 in-span insns 0 indirect (40 elsewhere lib) (19-otool-27.log).
- Part A verdict: xrefs CLOSED 27.0; no missed callers, zero indirect.
CR-1298 [data-ref audit 27.0 GHIDXE] tables + consts.
- named 27.0: rep_distance@25d30033c rep4@34c rep8@35c maxDist@3a4; users ONLY in-span (decode<-rep*, encode<-maxDist); ZERO out-of-span (21-datarefs-libcompression.dylib.txt).
- decode all-1 32B @25d300318/328 ldp@25d2a0010 (prev TEXT cold@25d300268); bytes 8x u32-1 + pad.
- encode all-1 32B @25d300380/390 ldp@25d2a0fe8; rep8-span distinct (16B +pad+ flush16 +encode32 = 72B exact).
- flush 0,1,2,3 16B @25d300370 ldr q2@25d2a3040; SHARED _lzbitmap_process_block@25d2ceee4 (ldr q1); not Msh-private.
- maxDist+24 @25d3003bc bytes 00000080 00000000 01000000 02000000.
- guard-load adrp@25d29ffcc(c8310290)+ldr@25d29ffd0(087d45f9) -> DAT_2618d7af8 gap (TEXT ends 25d37c000, DATACONST 26453f340); slide artifact; r2 agrees.
- no __data/__bss/__got refs (const+stubs+stack only); r2 superset (lea adds Ghidra omits; rep8/maxDist).
- Part A verdict: data-refs CLOSED 27.0; tables + consts clause-ready.
CR-1299 [dead-code census 27.0 GHIDXE] span claimed.
- in-span INSPAN-COUNT 7/7 UNCLAIMED-BYTES 0 contiguous; no splits/thunks/extras (22-deadcode-libcompression.dylib.txt).
- scoped zero-callers: 3 bogus 1B MshCopyFirst16 on table labels @25d30033c/34c/35c; analysis noise.
- program totals 27.0: Ghidra 567 funcs / 88 zero-caller-non-ext; r2 afl 526; deltas outside span unexplored.
- Ghidra 567 vs ghidraverify 537 methodology (externals?); Msh-span identical; not chased.
- Part A verdict: dead-code CLOSED 27.0; span fully claimed.
CR-1300 [NONE-CONFIRMED 27.0 GHIDXE] MISSED-CODE empty.
- GHIDRA-XREF NONE-CONFIRMED 27.0.
- MISSED-CODE none: no unnamed helpers, no extra in-span funcs, no unclaimed bytes, no missed callers (4 bl + 7 metadata = 11 ext), no indirect targets (0/0/0 Ghidra/r2/otool), no out-of-span table users, no CreateTree/Counts edge.
- r2 superset: strictly MORE use-sites than Ghidra (lea adds), all inside 7 funcs; every r2 value reproduced.
- graph 23-callgraph.txt 27.0 leg; every claim addr+bytes+transcript.
- Part A verdict: NONE-CONFIRMED RECORDED 27.0.
CR-1301 [26.5-DISCARDED GHIDXE] per-scope 27-only.
- DISCARDED-per-scope: B265 identity (961088B sha5b66dd28…f7d54e nm621).
- DISCARDED-per-scope: 26.5 bounds 8/3584/224/56/7900/2184/184 = 14140B span 1ac48..1e383 + bodies-exact leg.
- DISCARDED-per-scope: 26.5 import 24s; r2 afl 508; program totals Ghidra 539/78.
- DISCARDED-per-scope: 26.5 XREF ext=11 int=476; dispatcher bl @44e1c/45578/44f64/45208 bytes 8b57ff97/b655ff97/f35aff97/585aff97; funcstarts de278..282.
- DISCARDED-per-scope: 26.5 tables (rep 7b46c/47c/48c maxDist 4c0) + bogus 1B funcs same addrs.
- DISCARDED-per-scope: 26.5 consts (decode all-1 @7b448/458 ldp@1acb4; encode all-1 @7b49c/4ac ldp@1bc60; NO flush const; maxDist+24 tail 3a92cb7f 48bf9d3f; rep8-span 52B).
- DISCARDED-per-scope: 26.5 memmove @1e104; guard-load __got resolution; rep8 FOUR lea adds @1b02c/1b50c/1b7ac/1b934 (c6301291; 6-total mixed).
- DISCARDED-per-scope: 26.5 in-span 7/7 + UNCLAIMED 0 leg; 26.5 zero-legs (L2-UNNAMED 0, INDIRECT 0/0, out-of-span 0, CreateTree/Counts 0, blr/br 0, Pal-helper-absence, no-data/bss/got).
- DISCARDED-per-scope: 26.5 r2==Ghidra agreement + internal-site counts (4/2/4) legs.
- DISCARDED-per-scope: both-builds sameness comparisons (graph shape, bl-census/target-multiset identical, sites same-pattern, Rav-'only', layout-diff; 27.0 absolutes CR-1295..1300).
- DISCARDED-per-scope: 26.5 legs of mixed files (00-targets.md, 00-liveness.log, 17-funcstarts.txt, 23-callgraph.txt).
- DISCARDED-per-scope: 26.5 transcripts (01-nm-265, 01-bounds-265, 10-import-265, 14-xref-265, 15-datarefs-265, 16-deadcode-265, 18-r2-265*, 20/21/22-*-265, inputs/libcompression-265.dylib, proj26/).
- Part A verdict: 26.5 legs excluded; 27.0 record untainted.
CR-1302 [ruled-out 27.0 GHIDXE] kill-map.
- R-CreateTree: adjacent TEXT ZERO refs; LZMESH-call DEAD.
- R-indirect: 0/0/0 three-way; indirect-dispatch DEAD.
- R-missed-caller: 11 ext fully attributed (4 bl + 7 metadata); 5th-caller DEAD.
- R-outspan: ZERO out-of-span table users; exfil DEAD (flush shared, disclosed).
- R-helper: MshCopyFirst16/FilterMatch NO symbols + no calls; helper-function DEAD, table-only.
- R-Rav: Rav rep_distance@25d31f180 RavDecodeBlock users; Msh-ownership DEAD.
- R-unnamed: L2-UNNAMED 0, zero FUN_ callees; hidden-helper DEAD.
- R-unclaimed: UNCLAIMED-BYTES 0; unclaimed-code DEAD.
- R-hidden-ref: guard gap addr = slide artifact (r2 agrees); hidden-ref DEAD.
- R-dynamic: lldb not needed (0 indirect targets); open-dynamic DEAD.
- Part A verdict: kill-map recorded 27.0.
CR-1303 [port-harness MUSTs GHIDXE] enforceable limbs.
- port MUST PM-GX1 entries: exactly 4 entries <- dispatchers; decode->FetchStream, encode->Flush->AppendStream; 1 caller each; no other callers.
- port MUST PM-GX2 helpers: FetchStream MAY call _HuffmanBufferDecodeIO; AppendStream MAY call _HuffmanBufferEncodeIO; MUST NOT call CreateTree/Counts.
- port MUST PM-GX3 tables: rep_distance* decode-only, maxDist encode-only; ZERO out-of-span users; flush const shared NOT Msh-private.
- port MUST PM-GX4 direct: all calls direct bl; MUST NOT implement indirect dispatch (0 targets).
- port MUST PM-GX5 no-helpers: MshCopyFirst16/FilterMatch NOT functions; MUST inline table use (6 loads each).
- harness MUST assert xref agreement (Ghidra==r2 caller sets; ext=11 int=472; INDIRECT 0/0; UNCLAIMED 0).
- harness MUST gate CR-1301 26.5-exclusion; MUST NOT use 26.5 addrs/counts.
- harness MUST NOT transcribe decompiled code (refs/graphs/listings only; proj27/ no decompiler output).
- Part A verdict: enforceable limbs above; GHIDXE section complete.
