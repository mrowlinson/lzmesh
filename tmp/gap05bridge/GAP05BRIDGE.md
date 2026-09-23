# GAP05BRIDGE — P3 GAP-05 static-dynamic bridge battery report
128 runs (127 valid + 1 void D04c; W1 28 + W2 36 + W3 34 + W4 30). Host27 only (sim/Pal legs OPEN, GAP-03).
Harnesses: forge.py/w1_gen.py (forges), dec/enc/dec2/decg/deco.c (decode/encode/scratch/guard/overlap), parse.py (lane/Huffman parser, replay-verified), s0/s3x/s4x/s6x.py (lldb drivers). lldb Apple TEXT + regs + scratch/out mem only. No const dumps. No commits.

## Per-item verdicts (gap-table order)

### =10 2-level Kraft forge — CLOSED
- K01/K08/K09/M02/M03 ACCEPT+MOK (meta[10]!=0 + main max10 + Kraft1024 both levels). K08 len10 codes decode. K09 extra-zero-group ok. M02 meta-max7 ok. Pred 5/5.
- Kraft rejects CLOSED: K03 (meta-missing-10 substitution) / K04 (meta 512) / K05 (main 1536) / K06 (main 768) all ret0. Pred 4/4.
- K00 control + K07 max9 ACCEPT+MOK. Footprint: max10 vs max2 scratch nz 2319 vs 271, ndiff 2134B, K01==M03 (determ). Part-A candidate: =10 ACCEPT rule.

### Degenerate HUFFMAN-forced — CLOSED
- D00/D01/D02/D03/D05/D06/D07 ACCEPT+MOK (all 4 substreams single-val + buddy tables + sb>0 suffix D07). Pred 7/7.
- NEW RULE (D04 pred-miss -> forges D04b/D04c2/D04d/D04e/D04f): count==0 REQUIRES mode RAW; HUFFMAN/REPEAT + count0 => ret0 (D04/D04b/D04c2/D04f reject; D04e PASS control). D04c VOID (C6-confound). Part-A candidate.

### lldb battery
- x23/T1-T3 index hists — CLOSED. PCs +660 (x1=endoff) + +768x7 loop (x8=lane-start[i] verified: K01 L2-L6 12,14,15,16,17; R02 L4-L6 464,577,687; Q00 0,1x6; T08 15355; x1=-1, x2=endptr, x3=lit_count). x23=N/cap except T08b3 x23=47 (OPEN-note). Far +22092/+22132 = Huffman+1068/+1108.
- dead-4B trio — CLOSED. Pattern harmless (ret42). Slack map: len/lit/tok 32B tails + 16B table-hole @2144 (table [96..2144) 2048B max10, tail [2160..2672) 512B). Trio (4,40,2144) 0-hits.
- Msh-clz-51 — CLOSED values + OPINION 51. 8 clz +1072..+1408 (suffix-pass refill only): HOT iff dist_count>0 (R02 5ea outs 2..13; T03 in-1/out0; D07/D03 out1; K01/D02/S3CBIG-100syms COLD). Symbol refills use Huffman-helper clz (P6b). 51 = sentinel@51 <=> out12 (unobserved; range 0-13) OPINION.
- spill-slot — CLOSED. [sp,#0x30]: producer +968 (x19=42=N), consumers +2392/+2996/+3348 (+3504/28/20 TEXT). Post-return 0x185 hits = stack reuse (excluded).
- guard-page — CLOSED. decg 4/4 no-crash (S3CBIG139, T08last-0, C7REJ-0, C7TAIL-42). C7 behavioral split closed.
- 9x-u32 — CLOSED. First-write PC Huffman+660 both inputs. K01 [1,0..]->[1,1,0..](memmove+452)->[1020001,1,0..]; R02 word0 5020001 (content-dependent).
- fast-16 — CLOSED. Sites: 2448 byte, 2692/2696 NEON16 loop, 2880/2884 NEON16 (cmp17), 3104/3108 8B (cmp w23,7), 3140-3176 short unroll, memmove x2. Census K01 8 / D6 7 / T08steady {2448,2696x3,2884x2}. d6-pattern dst verified.
- reject-PC — CLOSED. 6 distinct branches: C6 +312 (93), C7 +284 (86), Kraft +868 post-Fetch#1 (3886), C13 +3028 (4882), C17 +2900s->3556 (5780), count0 +964 post-Fetch#4 (8144). Epilogue 3552/3556/3560->3616.
- PADDING-trigger — facts CLOSED, mechanism OPINION. Single-memmove lane concat (1 hit/byte, _platform_memmove+184, R02+L0 same PC) => pads fixed pre-concat in scratch. Trigger OPINION: (i) test4-speculation (proven possible) + (ii) multi-HUFFMAN residue (mechanism OPEN).
- static-routine — CLOSED as identification. msh_decode_buffer (E+42016, >3880B) + MshDecoderFetchStream (60B: RAW-memmove/REPEAT-memset/HUFFMAN-IO dispatch; x4=mode,x3=count) x4 straight-line + HuffmanBufferDecodeIO (Kraft path E+27652=IO+496) + HuffmanBufferDecodeWithLengths (572B: tables+symbols). msh_encode_buffer EE+45952.
- ib/maxlen/batch — CLOSED. ib: +660/+768 loop (1,4,8,12 sampled). maxlen: rbit w10 0..10 (K01), 2 codes (M00); tables 2^maxlen (W2). batch: msh-clz 208=26x8 (S3.5.b); huff-clz 264=33x8, 33=packed7+sym26 (S3.5.a incl packed).
- watchpoint-silence + host-L0 — CLOSED. Silence = pre-run br -a non-binding (B1 reproduced; post-launch fires B2). host-L0 := memmove TEXT (defined, CR-guess). B3: H+552 doubling-fill (4..40 x2 tables) + IO+168.
- rbit base/w10 full-22 — CLOSED. Decoder H+648 x22 (R02x10/K01x6/T08x6): w26=MSB-base, w10=len, w13=reversed; shared prefix, content tail. Encoder 22 sites: E05 6 hot / 16 cold; E00 ALL cold (match-tied; L0-Huffman rbit-less/static OPINION). 0 rbit in msh_decode_buffer.
- orr-PCs — CLOSED host (sim leg OPEN/GAP-03). 8 sentinel-orrs 1 hit each (D07), topbit=1. +1060 w10 one-fire (190->198). x10-ladder +1500..+2204 noted unsampled.
- A1-x3 — CLOSED as import census (A1-guess flagged). No memcpy anywhere: decoder memmove (+608 RAW x2=ds; +2972 literals x2=Lr incl 0-len; table replication) + memset (REPEAT; D6 dst,d6,1) ; encoder memmove + bzero. Overlap: RAW PASS / COMP-0 / control PASS (GAP-06 handoff).
- V1/V2/V3 — CLOSED as table-base u32[0,1,2] (defined, CR-guess). 15-hit writer census (H+660 + memmove), convergent values logged.

### S5.5-test-4 + rollback — CLOSED facts + OPINION mechanism
- test4 CONFIRMED behaviorally (Q00 lit 3544/256-distinct RAW; T03 16/16 RAW). Rollback residue PROVEN in output pads (Q00 lane0 0x20 pad001; T03; R02 5/8; determ R02=R09=R10). L0-shape clean (48 lanes/6 sizes) => masked flush; dirt = scratch stale. Single-concat (P3) => stale pre-concat. (ii) source OPEN (see trigger). S5.5.b clause: counts-restored/bytes-kept + MUST-reproduce-pads (vectors Q00/R02/T05/Q04).

### Q-DC2-1 asymmetry — OPEN (bounds recorded)
- 391/446 NOT observed. D-sweep (20K base, 100B copy): 19973/19945/20006/19945 (D=256/1K/4K/16K); D=4096 NOT taken (pure RAW) vs others taken — non-monotonic finder note (GAP-13). AB/BA: 1391/1397 (d6), 1377/1381 (d4) — asymmetric as pred, wrong magnitudes. Search bounds closed; construction open.

### Symbol-stale survey (P2-first) — CLOSED
- Lane pads: nonzero widespread (see above) + zero-shape (L0) + determ. Decoder scratch: layout EXACT (buffers 32B-rounded + 2576 tables; K01 B=96, D04e B=64, T08last B=61952; order u32dist,dsyms,len,lit,tok CONFIRMED via FetchStream x2); lifetime whole-stream (dec2: 2064 stale survive reuse); reject-still-writes-tables (T08last ndiff 0). Port MUST reproduce pads; MAY ignore scratch stale (decoder-internal) except byte-identity n/a (scratch unobservable externally).

### WHY records — 4 OPINION (W4-LOG full text)
- WHY-16: no single root (vector-16 + batch-16 + align-16 instances). WHY-3-checks: favored 3 epilogue entries (measured) vs phases. guard: unreachable-by-construction. trigger: (i)+(ii) above.

## Bonus findings (handoff)
- Terminator-truncate: token sums can exceed ds by 2 (R02 4098 vs 4096); decoder clamps per-block (replay proof 7/7 MATCH). GAP-06 (C17/C21 refinement).
- C7 tail: trailing garbage after END ignored (C7TAIL PASS). S4.8 note.
- count0-RAW rule (above). S3.2.b enforcement.
- S4.2.e layout+order verified byte-exact. S5.5/S5.6.b refinements (pads). G1.FORGED-SIZE true+1 anomaly reconfirmed shape (ds-1 clamps? C17-shortfall rejects; true+1 special — GAP-06).
- lldb method notes: pre-run -a silence; StepOut-at-call corruption (P4 void); ASLR-off stability; dis -n truncation (fn bigger).

## Unresolved (OPEN, ordered)
1. Q-DC2-1 construction (391/446 inputs). Needs tree/enclen differential design (F-DC2-2 owner lane?).
2. Pad-residue source (ii) micro-sequence (multi-HUFFMAN dirt w/o test4). Needs enc scratch-lane layout + watchpoints (port-lane).
3. x23=47 (T08b3 late-stream role). Needs x23 trace across blocks.
4. clz-51 exact referent (OPINION stands). Needs CR-283 context or out12 observation.
5. E-x10-ladder +1500..+2204 role (unsampled). Needs 2-3 bruns.
6. +3652/8040-stub target (cold, likely unreachable). Needs exotic-path hunt or static accept.
7. D2-w10 (190->198) role; V/A1/WHY CR-meaning pins (defined-guesses flagged throughout).
8. Sim/Pal second legs (GAP-03 XBLD3): orr-PCs-sim, Pal-65407, build2 holds. No 2nd build here.
9. fn true size + full epilogue map (dis truncated; tail 3840..3880 seen).

## Artifact index
- waves/WAVEPLAN.md, W1-PRED/LOG (28), W2-PRED/LOG (36), W3-PRED/LOG (34), W4-PRED/LOG (30), msh_dis/huff_dis/fetch_dis/enc_dis.txt.
- cells/w1 (28 forges + scr), cells/w2 (30 + L0sweep + X), cells/w3 (S3CBIG/C6/C7x2/C17/D13).
- forge.py/parse.py/dec/enc/dec2/decg/deco.c, s0/s0e/s3x/s4x/s6x.py.
- Pred-match: W1 21/22 (1 miss->new rule); W2 preds mostly confirmed (Q magnitudes open); W3/W4 structural preds confirmed (voids: P4-first, B3-first, P5-args).
