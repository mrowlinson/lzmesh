# W3 PRED — TRACE-A (26 traces, 8 sessions + mapping). Committed pre-run.
Method: lldb batch on own dec/enc (host arm64e). TEXT dis + regs + scratch/out mem only. No const dumps.
No CR context available (clean-room): each session INDEPENDENTLY re-derives its site via behavioral breakpoint (watch/read-PC), then samples. Site-not-found => OPEN with spent transcript (not a failure).

## S0 mapping (2 traces, prerequisite all)
- S0a: br compression_decode_buffer, run K01, si-over out of dispatcher => impl-entry PC + (export+off). Pred: single indirect branch via table; 0xE05->1 PC stable across runs (ASLR slid, file-off stable).
- S0b: same with T08last (big) => same impl PC (file-off). Pred: identical.

## S3a x23/T1-T3 index hists (4 traces: ib 1,4,8,12 legs)
- Method: read-watch on bitstream last byte (ib site) with Q00.b2(ib1), K01(ib4), R02(ib8), T08.b3(ib12). Capture hit PC + x23/x1-x3 (T1-T3 guess = x1-x3; record x0-x8 all, label post-hoc).
- Pred: 1-2 distinct read PCs (index parse + lane7-impl?). x23 stable per ib? values recorded; hist posted. Site-not-found (no watch hitstrapped? read-watch on file bytes always hits if read) => if 0 hits: index not read?? (impossible) => OPEN.

## S3b dead-4B trio (3 traces)
- Method: pattern-fill scratch (0xAA via patched dec? use dec2-style preload — PRED NOTE: dec.c calloc only; add env PATTERN to dec? Instead: separate preload harness dec3? CHEAPER: lldb `memory write` scratch with pattern after entry br, continue, post-diff for untouched 4B runs, pick 3 candidates (slack tails), re-run with write-watch on each => 0 hits predicted (dead)).
- Pred: 3 dead-4B verified 0-hits (slack/align). If all written => OPEN (no dead-4B in this shape).

## S3c Msh-clz-51 (3 traces)
- Method: dis impl entry +4KB (TEXT), grep own transcript for `clz`. Br each clz (max 3), log x_in/x_out on K01/R02/T08last.
- Pred: >=1 clz found near entry (index_bits/log2 path). values: in= lane bytes-ish, out=63-log2. If 0 clz => OPEN (compiler used other seq).

## S3d spill-slot (1 trace + likely OPEN)
- Method: dis impl entry +800B, count SP-relative str/ldr pairs (own grep). Report count + top candidate (most reused offset). Watch that slot during K01: hits?
- Pred: >=1 hot spill slot (consumer hits>0). Producer/consumer PCs recorded if found else OPEN (CR-284 context unavailable).

## S3e guard-page + C7/lookahead (4 traces)
- Method: mmap-scratch+PROT_NONE-guard harness (dec4? or lldb-allocated? SIMPLEST: python mmap? need C. Write decg.c: scratch=mmap guard after; run K01 (ok), T08last (ok), C7-edge ACCEPT (foff+10==remaining-1), C7-edge REJECT (foff+10==remaining, pred ret0 no crash)).
- Pred: no SIGBUS/SIGSEGV anywhere (decoder checks before overread); C7-edge pair splits ACCEPT/REJECT. Crash=>finding (record PC).
- Needs 2 new forges (C7 edges from K01 base: pad/truncate input tail). Gen in-session.

## S3f 9x-u32 init (2 traces)
- Method: pattern scratch (lldb mem write), br impl entry, watch table-region base (from W2: buf_end B; K01 B=96 => watch [96,96+36)), continue => first-hit PC = init writer. Log 9 u32 values + writer PC. Repeat R02.
- Pred: writer PC found, 9 ascending/zero-ish u32 (base/offset init?). Else OPEN.

## S3g fast-16 / copy-loop census (3 traces: K01, D6-pattern, R02)
- Method: 03 S7.5 output watchpoints: write-watch dst[0], dst+4096 (R02), log hit PCs (bt 1). Count distinct sites. D6-pattern: 1KB 0xD6 encode L5 (enc) then trace.
- Pred: 2-5 distinct copy sites (lit/match loops); >=1 16B-store site (stp pair near site). 8-site claim (x8): enumerate up to 8; record actual.

## S3h reject-PC per check (6 traces: C6, C7, Kraft-main, C13, C17, count0-RAW-new)
- Method: per failing forge (craft from K01 base: C6 N<=foff; C7 tail-trunc; Kraft K05; C13 dist>written (new forge: rep d ok but... C13 needs dist>written: new-dist d=256 at written<256: forge D13 (1 token new-dist d256 early)); C17 ds+1 (K01 base N+1? forged-ds: G1.FORGED-SIZE true+1 returns true+1 (not 0!) => use ds-1 (pred 0)); count0-RAW: D04), br impl entry, Python si-driver to return, record last-20 PCs + return. Pred: 6 distinct fail PCs (or shared epilogue + distinct branches — record branch PCs).
- si-driver cost: cap 50K steps/trace. Timeout 120s each.
Total 2+4+3+3+1+4+2+3+6=28 traces.
