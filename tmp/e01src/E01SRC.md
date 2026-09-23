# E01SRC — E00/E01 chooser source-find (static + dynamic)

probe: Apple host `libcompression.dylib` (27.0 26A428, uuid
`C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50`, `__text` size `0x653cc`) via own
`e01src_probe.c` + lldb bps; static ref = iOS 26.5 sim `Pal` build (621 syms,
sha256 `5b66dd28…f7d54e`, arm64, `__text` 371132) via otool/xxd/nm only.
wall: LZMESH docs via allowed windows only (KICKOFF; 03 full; 02 lines 1-1001;
10 w133/166 ONCE, never re-read; E01BOUNDS.md). no doc search. no commits.
all addrs below = symbol+offset (ASLR-proof); bytes = one-run instances.

## headline — no E00-vs-E01 score exists; 2 size gates decide shape

- E00-vs-E01 output shape decided by caller level + plain `cmp w5` dispatch.
  no cost/score. L0 = litonly jump-to-end; L1 = per-token match loop.
- crisp ±1 boundaries come from 2 size gates, both `COMP-vs-INPUT` (never
  COMP-vs-RAW):
  - TIER-1 per-block (`MshEncoderFlush+2180`): COMP block iff `D > fo`
    (`decoded_size > footer_offset`, = C6). binds mid-stream (tails).
  - TIER-2 whole-input (`msh_encode_buffer+7828`): keep COMP stream iff
    `outpos_total <= n` (block bytes excl `ff` vs input size). decides ALL
    12 fresh single-block boundaries; tier-1 said COMP in all 12.
- E2 anomalies resolved: tail-13-COMP (12<13 tier-1, sizes never compared);
  fresh-21-RAW (outpos 22>21 tier-2 veto, tier-1 said COMP); n22 kept with
  total>input (tier-2 compares pre-`ff` outpos: 22<=22 keep, `ff` makes 23).

## (a) sites — addr + bytes + function + disasm

### S0 level dispatch — `msh_encode_buffer+580` (host; sim `pal+0x1bd8c`)
bytes `bf100071 cc000054 65010034 bf040071 ee1340f9 61e60054 e8050014
bf140071 40010054 bf240071 e49741a9 a1e50054`:
```
+580: cmp w5,#4 | +584: b.gt +608 | +588: cbz w5 -> +632 (L0)
+592: cmp w5,#1 | +600: b.ne -> +7972 (fail w0=0)
+604: b -> +6652 (L1) | +608: cmp w5,#5 | +612: b.eq -> +652 (L5)
+616: cmp w5,#9 | +624: b.ne -> +7972 | (fall) b -> +4136 (L9)
```
routes: 0->L0, 1->L1, 5->L5, 9->L9, else fail. sim identical modulo 2 regs
(`ldr x15` vs `x14`, `ldp x2,x4` vs `x4,x5`) — see `site_bytes.log`.

### S0a L0 head — `msh_encode_buffer+632`, bytes `e81341b9 e90741b9 3c01080b 89270011 dd060014`
```
+632: ldr w8,[sp,#0x110] (litpos) | +636: ldr w9,[sp,#0x104] (budget)
+640: add w28,w9,w8 (pos = litpos+budget) | +644: add w9,w28,#9
+648: b +7676 (loop-tail check)
```
no match finding: one jump-to-end. DISP hits exactly 1x (all E00 cells).

### S0b L1 head — `msh_encode_buffer+6652`, bytes `e8cb40b9 8903084b e8031c2a 8a4a7c78 ...`
```
+6652: ldr w8,[sp,#0xc8] (recent0) | +6656: sub w9,w28,w8
+6660: mov w8,w28 | +6664: ldrh w10,[x20,w28] | +6668: ldrh w11,[x20,w9]
(rep-slot-0 2-byte check; per-token loop, back-edge +7672 b.ls -> +6652)
```
DISP/L1 hits = token iterations (zeros 1x, br2 19x, text 45x).

### S1 TIER-1 chooser — `MshEncoderFlush+2172..2180` (sim `0x1e200..208`)
bytes `6c1340b8 9f212a6b 0dc8ff54` (host; sim `ac1240b8 9f212b6b 8dcfff54`,
regs x21/w11 vs x27/w10):
```
+2172: ldur w12,[x27,#1] (D = u32 at block+1)
+2176: cmp w12,w10,uxth (D vs fo; w10 set +2132, stored +2140)
+2180: b.le -> +388 (RAW pad)
+2184 (fall): write footer, save recents, return 0 (COMP kept)
```
+388 RAW pad bytes `6042ca3c 6142cb3c 600604ad` = recent-restore
(`ldur q0,[x19,#0xa4]; ldur q1,[x19,#0xb4]; stp q0,q1,[x19,#0x80]`), then
tag `0x00` (+412 `strb wzr`), memcpy raw, budget double (cap `0xf3f0`).

### S2 TIER-2 veto — `msh_encode_buffer+7824..7828` (sim `0x1d97c..980`)
bytes `1f01036b 49030054 68140011` (host; sim identical `1f01036b 49030054`):
```
+7816: ldr w8,[sp,#0x50] (total outpos, pre-ff)
+7820: tbnz w9,#0 -> +7832 (flush returned -1)
+7824: cmp w8,w3 (outpos vs n)
+7828: b.ls -> +7932 (keep COMP iff outpos <= n)
+7832: raw fallback (w8=n+5; tag 0x00; memcpy; -> +7932 appends ff)
+7932: cap check, append ff, return w8
```

### S3 pre-check (dead) — `MshEncoderFlush+380`: `cmp w10,#0x100; b.hs`
w10 = `[state,#0x30]` = `0x2156c` const (prologue; no writer anywhere) ->
always hs -> Huffman always attempted. confirmed w10=`0x2156c` all 14 cells.

## (b) 1:1 decompile (own pseudocode from TEXT above)

```
// dispatch (msh_encode_buffer loop top): level = w5 (from selector low byte)
if level > 4: { if level==5 goto PARSE_L5; if level!=9 fail(0); goto PARSE_L9; }
if level==0 goto PARSE_L0;
if level!=1 fail(0); goto PARSE_L1;
// PARSE_L0: pos = litpos + budget; goto tailcheck   (all bytes literal)
// PARSE_L1: loop { rep0-2B-check; hash lookup; emit tok; } (no lazy)

// tier-1 (MshEncoderFlush, per block, AFTER Huffman attempt + lane flush):
fo = outpos - blockstart; outpos += bitstream; write fo @blk+7;
if outpos+10 > capadr or dst==NULL -> RAW_PAD;
D = u32(blk+1);
if D <= (u16)fo -> RAW_PAD;          // <-- THE block-kind branch
write footer(flags, tokN, lenN, litN, distN); save recents; budget=min(2b,0xf3f0); return 0;
RAW_PAD: restore recents; blk[0]=0x00; memcpy(dst+op+5, src+bstart, D);
  op+=5+D (or -1 if over cap); budget=min(2b,0xf3f0); return 0/-1;

// tier-2 (msh_encode_buffer tail, whole input):
Flush(state, n); outpos=[sp,#0x50];
if flush<0 or outpos > n: outpos=n+5; dst[0]=0; u32(dst+1)=n; memcpy(dst+5,src,n);
if outpos >= cap: fail(0);
dst[outpos]=0xff; return outpos+1;
```

## (c) lldb confirm — 14 cells, regs + observed taken/not-taken

bps (auto-continue): DISP Enc+580 (w5), L0 Enc+632, L1 Enc+6652,
F-pre100 Flush+380 (w10), T1-cmp Flush+2176 (w12=D w10=fo),
T1-COMP Flush+2184, T1-RAW Flush+388, F-neg1 Flush+448,
T2-cmp Enc+7824 (w8=outpos w3=n), T2-RAW Enc+7832, T2-keep Enc+7932.
taken/not-taken OBSERVED via landing-pad hits (never computed).

fresh single-block (tier-1 COMP all; tier-2 decides all):
| cell | w5/path | T1 D,fo->hit | T2 outpos,n->hit | out |
|---|---|---|---|---|
| E00 z21 | 0/L0x1 | 21,12->COMP | 22,21->RAW | R27 |
| E00 z22 | 0/L0x1 | 22,12->COMP | 22,22->keep | C23 |
| E01 z21 | 1/L1x1 | 21,12->COMP | 22,21->RAW | R27 |
| E01 z22 | 1/L1x1 | 22,12->COMP | 22,22->keep | C23 |
| E00 t110 | 0/L0x1 | 110,101->COMP | 111,110->RAW | R116 |
| E00 t111 | 0/L0x1 | 111,100->COMP | 110,111->keep | C111 |
| E01 t74 | 1/L1x45 | 74,65->COMP | 75,74->RAW | R80 |
| E01 t75 | 1/L1x45 | 75,65->COMP | 75,75->keep | C76 |
| E00 b41 | 0/L0x1 | 41,32->COMP | 42,41->RAW | R47 |
| E00 b42 | 0/L0x1 | 42,32->COMP | 42,42->keep | C43 |
| E01 b52 | 1/L1x19 | 52,43->COMP | 53,52->RAW | R58 |
| E01 b53 | 1/L1x19 | 53,43->COMP | 53,53->keep | C54 |

tails (tier-1 binds mid-stream; tier-2 keep totals):
| n16394 | flush1 D16385 fo16->COMP(26B); flush2 D9 fo12->RAW(14B);
  outpos40<=16394 keep; total41. T1RAW x1. |
| n16398 | flush1 D16385 fo16->COMP(26B); flush2 D13 fo12->COMP(22B);
  outpos48<=16398 keep; total49. E2 replicated: 22B COMP kept over 18B RAW. |

invariants: pre100 w10=`0x2156c` x14; F-neg1 x0 everywhere; single-block
outpos=fo+10 (22,75,42,53,110/111...); all dec match=1 (probe round-trip).
transcripts: `lldb_cell_*.log` (14), summary `cell_summary.log`.

## (d) verdict + port-harness MUSTs

rule identity:
- E00-vs-E01 shape = level dispatch (S0), parse-path only. E00 L0 litonly
  (tok `0xC0`, litc==D, extra=D-4); E01 L1 match-driven. no score.
- block kind = tier-1 `D>fo -> COMP else RAW` (mid-stream binding).
- fresh R/C = tier-2 `outpos<=n -> keep else whole-raw` (outpos excl ff).
- corollary: single-block fresh flip ⟺ fo<=n-10 (tier-1 implied, never binds).
  E1 flicker = outpos(n) non-monotonic vs n-line (parse-dependent); E4 jitter
  = fo shift (t110 fo101 -> t111 fo100 observed).
- S5.3-step-3-as-stated ("COMP not strictly smaller -> RAW") wrong unit:
  code compares fo-vs-D, never sizes. step-4-as-stated wrong too: compares
  pre-ff outpos vs n (<= keeps), not total vs input, not COMP vs RAW-form.

MUSTs (port-harness):
- MUST route level by low byte (0/1/5/9, else fail-0) to separate parses.
- MUST implement tier-1 EXACT (`D<=fo -> RAW`, u16 fo, strict): tail-13-COMP
  (emit 22B over 18B RAW) + tail-9/12-RAW + restore-recents-on-RAW.
- MUST implement tier-2 EXACT (`outpos>n -> whole-input raw`, pre-ff, `<=`
  keeps): fresh-21-RAW + n22-kept-despite-total>input + flicker-shape.
- MUST double budget per block cap `0xf3f0`, reset counts, on BOTH paths.
- MUST test boundary PAIRS (21/22, 110/111, 74/75, 41/42, 52/53, tails
  D9/D13) incl cross-check T1-vs-T2 hits, not just output bytes.
- MUST NOT compare COMP-vs-RAW sizes anywhere (no such branch exists).

## unresolved
- L1/L5/L9 parse bodies (only entries/exits mapped; lazy-cost site seen on
  sim `0x1d874..89c` = `distbits+(len<<2)+4` but host not mapped/tested).
- `[state,#0x30]` purpose (`0x2156c`; pre-check dead on all cells; later-block
  mutation unseen — single writer search covered sim only).
- E00 `0xC0` token + `extra=D-4` derived on sim statically; host byte-shape
  assumed same (fo math matches: fo12@[D<=258], fo16@D16385).
- 2nd Apple build (host + 26.5-sim only); inputs>1M; E05/E09 paths unprobed.
- S5.5-test-4 (`huffbits>=8c->RAW`) + rollback: inside Counts/Huffman helpers,
  not disassembled (mode outcomes observed only via fo).

## files (this dir)
E01SRC.md(this) CHECKPOINT-00.md e01src_probe(.c) cc_check(.c) lldb_*.py
sweep_*.log fine_*.log enc shapes via probe stdout; lldb_cell_*.log x14;
cell_summary.log host_flush.dis host_encbuf.dis full_text.dis pal_*.dis
site_bytes.log host_site_bytes.log sim_*.log lldb_*.log.
