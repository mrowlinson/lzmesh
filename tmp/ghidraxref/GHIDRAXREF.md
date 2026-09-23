# GHIDRAXREF.md — call-graph / xref / data-ref audit of the 7 LZMESH funcs

- status: LIVE. all analyzeHeadless calls RC=0, no hang/prompt (timeout_run.py 300s; macOS no timeout(1)).
- verdict: **GHIDRA-XREF NONE-CONFIRMED** — MISSED-CODE list empty. every r2-attributed value reproduced;
  r2 attributes strictly MORE use-sites than Ghidra (lea adds), all inside the 7 funcs.

## 1. Targets (re-derived, shas match brief)
- 27.0: ghidraverify/out/libcompression.dylib 6377472B sha010fdddf…75ae3 nm654 arm64 PAC0
- 26.5: inputs/libcompression-265.dylib (iOS 26.5 sim RuntimeRoot copy) 961088B sha5b66dd28…f7d54e nm621
- nm bounds 27.0: 8/3612/224/52/7908/2344/184 = 14332B span 25d29ffa4..25d2a379f (01-bounds-27.txt)
- nm bounds 26.5: 8/3584/224/56/7900/2184/184 = 14140B span 1ac48..1e383 (01-bounds-265.txt)
- Ghidra bodies exact vs nm both builds (20-xref-*.txt FUNC lines). prev sym 27.0 _zcfree; next
  _HuffmanBufferEncodeIO@25d2a37a0 then _CountsCreateWithBuffer@25d2a3b08 _HuffmanCreateTreeWithCounts@25d2a3c88.

## 2. Call graph (task b) — full graph: 23-callgraph.txt
- shape both builds: 4 entries <- compression_* dispatchers (1 caller each); decode->FetchStream;
  encode->Flush->AppendStream. each func exactly 1 caller. zero FUN_/unnamed callees (L2-UNNAMED 0 lines).
- shared helpers reached: _HuffmanBufferDecodeIO (FetchStream only), _HuffmanBufferEncodeIO
  (AppendStream only). _HuffmanCreateTreeWithCounts + _CountsCreateWithBuffer: ZERO refs from span
  (grep -c 0 across 20/21 logs both builds) — adjacent in TEXT, not called by LZMESH.
- libc: memcpy x11 sites (decode2 fetch1 encode4 flush3 append1), memmove x1 (flush@25d2a34d8 /
  1e104), memset x1 (fetch), bzero x2 (encode), stack_chk_fail x2 (decode, flush). all via __stubs
  thunks, direct bl. r2 bl census: 29 sites/build, target multiset identical (18-r2-*.clean.log).
- MshCopyFirst16 / MshFilterMatch: NO function symbols in nm (either build). no calls. table-only:
  rep_distance* used by decode_buffer (ldrb x6 sites 27.0: 2a0a14/0a20/0a40/0b80/0b8c/0bac),
  maxDistance by encode_buffer (ldr x6 sites: 2a18b8/1b58/2638/28d8/2afc/2bdc). inlined, no helper.

## 3. Xref audit (task c) — EVERY xref into LZMESH TEXT
- 27.0 XREF-SUMMARY ext=11 int=472; 26.5 ext=11 int=476 (20-xref-*.txt).
- ext = 4 UNCONDITIONAL_CALL dispatcher bl (27.0 @25d2e8a08/25d2e9230/25d2e8b98/25d2e8e88 bytes
  67ddfe97/5fdbfe97/c4e0fe97/15e0fe97; 26.5 @44e1c/45578/44f64/45208 bytes 8b57ff97/b655ff97/
  f35aff97/585aff97) + 7 LC_FUNCTION_STARTS metadata DATA refs (27.0 from 26b1ca4d7..4e0 =
  funcstarts fileoff+15..24; 26.5 from de278..282). ULEB decode proves all 7 entries members
  (17-funcstarts.txt + retest). NOT callers; r2 agrees (axt shows only the 4+internal calls).
- r2 axt == Ghidra caller sets exactly; r2 enumerates internal call SITES too (FetchStream<-4,
  Flush<-2, AppendStream<-4, same pattern both builds). no caller missed by r2; none missed by Ghidra.
- indirect: INDIRECT total=0 noflow=0 both builds (Ghidra flow census). cross: r2 pdf grep blr/br/
  braa/blraa/retab = 0 (both); otool -tv oracle 3583 in-span insns, 0 indirect (40 elsewhere in lib).

## 4. Data-ref audit (task d) — every data/bss/const ref from span (21-datarefs-*.txt)
- named tables: rep_distance@25d30033c rep4@34c rep8@35c maxDist@3a4 (26.5: 7b46c/47c/48c/4c0).
  users ONLY in-span (decode<-rep*, encode<-maxDist). ZERO out-of-span users. bytes in logs.
- unnamed consts (no nm owner; all users proven in-span; r2 axt agrees + shows lea adds):
  - decode all-1 32B: 27.0 @25d300318/328 (ldp@25d2a0010; first consts in section, prev sym TEXT
    cold@25d300268); 26.5 @7b448/458 (ldp@1acb4). bytes 8x u32-1 + pad word (xxd probe).
  - encode all-1 32B: 27.0 @25d300380/390 (ldp@25d2a0fe8); 26.5 @7b49c/4ac (ldp@1bc60). inside
    rep8 nm-span but distinct: rep8=16B +pad+ flush? +encode32 fits nm spans exactly (27.0 72B,
    26.5 52B — 26.5 LACKS flush const; genuine layout diff, both fully attributed).
  - flush 0,1,2,3 16B: 27.0 @25d300370 ONLY (ldr q2@25d2a3040; bytes 00..01..02..03). SHARED with
    _lzbitmap_process_block@25d2ceee4 (ldr q1) — shared const, not Msh-private. absent in 26.5.
  - maxDist+24: 27.0 @25d3003bc bytes 00000080 00000000 01000000 02000000; 26.5 @7b4d8 tail bytes
    differ (3a92cb7f 48bf9d3f) — table content diff, both in-span users only.
- stack-guard load: 27.0 adrp@25d29ffcc(c8310290)+ldr@25d29ffd0(087d45f9) -> DAT_2618d7af8 =
  unmapped gap addr (TEXT ends 25d37c000, DATACONST starts 26453f340): ipsw-extraction slide
  artifact; r2 computes identical target (both tools agree). 26.5 resolves same insn to
  __got PTR____stack_chk_guard_000d4040 + EXTERNAL ___stack_chk_guard. no hidden ref.
- no __data/__bss/__got refs from span (const+stubs+stack only). no table/const r2 missed:
  r2 names tables fully demangled; r2 shows 6 lea adds Ghidra omits (27.0 rep8/maxDist adds;
  26.5 rep8 FOUR adds @1b02c/1b50c/1b7ac/1b934 bytes c6301291, Ghidra models 2). r2 superset.
- out-of-scope note: RavCopyFirst16 rep_distance@25d31f180 exists 27.0 only (RavDecodeBlock users).

## 5. Dead-code census (task e) — 22-deadcode-*.txt
- in-span: INSPAN-COUNT 7/7, UNCLAIMED-BYTES 0, contiguous, both builds. no splits/thunks/extras.
- scoped zero-callers: only 3 bogus 1-byte MshCopyFirst16/PalCopyFirst16 on table labels (__const
  addrs 25d30033c/34c/35c, 7b46c/47c/48c) — analysis noise, both builds.
- program totals: Ghidra 567 funcs / 88 zero-caller-non-ext (27.0); 539/78 (26.5). r2 afl 526
  (27.0) / 508 (26.5). program-level deltas outside span, unexplored per scope.
- note: my Ghidra program total 567 vs ghidraverify 537 (their count; same binary) — methodology
  (externals?) — outside Msh span either way; Msh-span values identical. not chased.

## 6. Verdict (task f)
- GHIDRA-XREF: NONE-CONFIRMED. MISSED-CODE: none — no unnamed helpers, no extra in-span funcs,
  no unclaimed bytes, no missed callers (4 dispatcher bl + func-starts metadata = all 11 ext),
  no indirect targets (0/0/0 three-way), no out-of-span table users, no CreateTree/Counts edge.
- graph: 23-callgraph.txt. every claim above carries addr+bytes+transcript file.

## 7. Transcripts (all under tmp/ghidraxref/)
- 00-targets.md 00-liveness.log 01-nm-27/265.txt 01-bounds-*.txt bounds.py timeout_run.py
- 10-import-27/265.log (RC=0, 28s/24s) 11-xref-27.log 12-datarefs-27.log 13-deadcode-27.log
  14/15/16-*-265.log 17-otool-l-27.txt 17-funcstarts.txt
- 18-r2cmds-*.txt 18-r2-*.log 18-r2-*.clean.log (aaa ~14s; afl 526/508)
- 19-otool-27.log (3.5MB -tv oracle) 20-xref-*.txt 21-datarefs-*.txt 22-deadcode-*.txt
- 23-callgraph.txt scripts/{XrefCallGraph,DataRefs,DeadCode}.java inputs/libcompression-265.dylib
- proj27/ proj26/ (Ghidra projects; no decompiler output anywhere — refs/graphs/listings only)

## 8. Unresolved / notes
- lldb dynamic cross-check not run: static evidence conclusive (all calls direct bl w/ bytes;
  zero indirect targets to resolve dynamically). no open question needs a debugger.
- 27.0 GOT slide artifact (guard load -> gap addr) is extraction-inherent; code/const/symbols clean.
- Jython postScripts unusable headless (known); Java scripts used. -i r2 scripts refused (r2 6.2.2
  "Not running text files"); -c path used instead. compile notes: getReferencesTo->Iterator,
  getReferencesFrom->array (mixed API, fixed in scripts).
