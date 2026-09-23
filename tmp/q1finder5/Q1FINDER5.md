# Q1FINDER5 — final-closer (Q1FINDER4 3 STILL-OPENs + hash verification)

Style: terse fragments. Numbers first. addr+bytes+transcript+cells per claim.
Scope: Apple codec only. Own harness qh5.c + q5lib.py (reimpl, no copy).
Targets: 26.5 sim Pal (file addrs) + host 27.0 Msh (runtime; text 0x1963037c0 this boot; file=rt-0x4EBC000).
Artifacts: tmp/q1finder5/ (qh5.c, q5lib.py, q5verify*.py, q5cal.py, q5head.py, q5sites.py, q5sweep.py, q5mb.py, inputs/, out/, logs/).
Wall: no fetches (sim27/ramdisk untouched), no impl reads, lldb own-harness only. 12 lldb sessions, transcripts saved.

## Provenance

- Harness qh5.c (dlopen+linked fallback, dlsym, no Apple headers). xcrun clang -O2 -lcompression.
- Smoke byte-exact: empty->ff; A->00 01 00 00 00 41 ff; AB->00 02 00 00 00 41 42 ff. det=1 match=1 all.
- dec_scratch(E05)=65536, enc_scratch(E05)=1388428.
- Sim26.5: sha 5b66dd28...f7d54e, 621 syms, __text@0x640.
- Host: msh_encode_buffer rt 0x19630eb40 (text+45952); hash site +1072 = 0x19630ef70, 24B exact match Q1FINDER4.
- Cells: own builders (xorshift64* filler, unique per-site guards, islands). ~200 cells. Solver: full S2/S3/S4 incl HUFFMAN.

## 0. Hash-const VERIFICATION — VERIFIED (consts earn trust)

- Consts (from Q1FINDER4): C1=0x995d97cb4c1db100 C2=0x97cb4c1db1000000 C3=0x3779b100; h1=(w*C1)>>(64-hb) h2=(w*C2)>>(64-hb) h3=(w32*C3)>>20; hb=min(cap,floor(log2(N+1))+5).
- Direct: word 0x244932249 hb17 -> h1=120850 h2=34378 EXACT (lldb x13/x14 recompute).
- Fresh-word exact: 3044/3044 (cal) + all later probes (d01/d03/h01/s00/t02/p02/s04/a16/sites) 0 mismatch. x28=pos confirmed 0 mismatch (word bytes match).
- Stride fit (lldb): step=1+((p-1)>>8) (lits=p-1, off-by-one vs naive). EXACT 1034/1034 visits (T02, S00); prefix-exact to island match (D01 idx692, cal idx523, P02 idx481). Insert-at-visited single-head confirmed (heads match sim).
- Ext: j=1..7, max 7. D01: ext7 from 2007 (head 1943 ml57) EXACT lldb==model. P02: ext7 from 811 reaches 804 not 800 -> SKIP EXACT.
- Blind take/skip round5 (strict rule: consts+stride+membership+heads+ext, frozen before): 13/13 observable of 20 fresh (TAKE 10/10 incl T09 S(d64,L64); SKIP 3/3; 7 RAW all pred-SKIP, S04 probed MISS-empty 1172/1177/1182 heads 0).
- Post-hoc r3 strict: 15/15. D00 residual (pred TAKE, RAW) unprobed.
- Logs: q5-predict5.log (blind preds) q5-verify5.log q5-cal.log q5-{d01,d03,h01,s00,t02,p02,s04,a16}.log.

## 1. U5-absolute — CLOSED (negative: no absolute effect)

- (a) Spend site CLOSED both builds. Pal file addrs (sp-frame, encode_buffer emit path):
  lit: 0x1d308-31c ([0x104]-=w24=lit_run, [0x110]+=w24 lit_pos); 5new: 0x1d384-38c (sub #5, after dist-sym emit 0x1d330-380 = S3.11.a inverse sb/low3); len-esc: 0x1d39c-3cc + 0x1d420-434 ([0x104]-=1 each); u32-esc: 0x1d44c-460 ([0x88]+=4,[0x104]-=4); token: 0x1d488-4b4 ([0x104]-=1; stop=[0x110]+[0x104] iff max(tok,len)<0x4000 else +0).
  Total/token = lit+lenbytes+1+5new = S5.8/S5.4.b EXACT. Flush Pal: reject (0x50+0x40+0x60+5*0x70)/16>0xf40 @0x1db3c-58; double+cap 0xf3f0 @0x1dc48-5c; stop=budget+w20 @0x1dc70-78.
  Host (file addrs): sub#5 @+5012 (0x191753ed4, same sp-offsets 0x104/0xa8/0x80/0x88, len_limit 31/7 follows); 0x4000 gates @+1840/+5316/+7636. Second sub#5 @+1536 (rep/alt emit path).
- (b) N-absolute (hb) CLOSED-NEGATIVE: N8000 hb17 vs N9000 hb18 same prefix -> identical S(d64,L64) (logs neff). Flip search 0/460 cells (collisions too rare at <=1K inserts; hb capped 18/21 above). Mechanism nil.
- (c) Prefix sweep 123 cells (L=0..20K step500 x rand/zeros/period4, island suffix): zeros 41/41 TAKE S(d64,L64) P=1000..21000 (outcome constant, P varies 21x); period4 41/41 TAKE; rand mostly RAWFB (single island can't save random) + 2 multi-block (splits=[0,16385]: L=15500 brel115 TAKE / L=18500 brel3115 LIT). nb=1 in 121/123. Log q5-sweep.log.
- (d) Multi-block pairs (alpha16 N=18K..60K, nb 2-3): 12/12 TAKE S(d64,L64) P=14K..56K bi1-2 brel4K..27K. HIT-64@14000 probed (heads 13936 x3, dense visits) and taken. Early "LIT" was HUFF-mask detector bug (q5mb.py overwrote det=HUFF) — corrected by full Huffman decode.
- Verdict: no absolute-P mechanism exists (static: parse keyed on content-hash, stride on lits, budget block-relative; C13 d<=written is stream-start bound, not finder effect). P-variation fully explained by relative state (table content + block-rel). Predictor with NO absolute term: 13/13 blind. "Opposite" cell unconstructable (absolute==block-rel at bi0; table-state confounds at bi1) — separation via zeros sweep + enumeration instead.
- Port impact: N/A (negative result; nothing to port).

## 2. U8-lane — CLOSED (all four sub-blocks)

- (a) Bit-reader/header impl CLOSED: S3.3 index + S3.4 bit-offset model + S3.5 batching (40/16) + S3.8 two-level headers + S3.7 canonical tables (~150 lines q5lib.py).
- (b) Byte-exact HUFFMAN verify CLOSED: 250/250 corpus files (RAW/REPEAT/HUFFMAN, single+multi-block incl alpha16 HUFFMAN-only). C17-C20 ok. Log q5verifyall (via q5verifyall.py).
- CORRECTION (new rule): suffix lane slot i advances over ALL distances (sb=0 advances, reads nothing). Proof: a16 blk0 (pay 5688B ib10, dc2119 sum-sb13316): lane7 ends 43838, needs 1661 -> total 45499 <= 45504 (5 spare). skip0 variant overflows by 10. Both assignments tested, all-slots fits exactly.
- (c) LUT-shape CLOSED. Static Pal DecodeWithLengths (file 0x1fa7c): u16 entries (sym<<8)|len (0x1fc8c strh) = my model exactly; rbit index (0x1fc90); Kraft accumulator ==65536 in 2^16 space (0x1fcd4); lengths<=10 by meta-alphabet construction (no explicit check); memcpy-doubling replication (0x1fcb8); 8x sentinel refill (0x1fd6c+). DecodeIO (0x1f878): sentinel 0x80..0 loads, 11x3 meta loop (#0xb), 32-bit bitmap + cbz-fail, popcount cnt/addv, used=8xpop, scatter-memcpy bit-scan, scratch +0x810/+0x910 (2576=0xA10 total).
  "64 distinct, no pow2 runs" EXPLAINED: full M=6 table (all codes len 6, stride 64 = table size, zero replication). Reproduced: uni64 blk0 literals M=6 distinct=64 lenhist{0:192,6:64}. Runs appear iff short codes exist (a16 M=6 tables: distinct 11-20).
- (d) Steady-state sites CLOSED: {msh_decode_buffer +2696 (text+44712 rt 0x19630e668), +2884 (text+44900 rt 0x19630e724)}, BOTH active at BOTH depths (wp1=+4096: 7+6 hits; wp2=+32768: 7+6 hits; 26 total, decode of 60KB alpha16). Prologue set {+2448,+2696,+2776,+2812} vs steady {+2696,+2884}: +2696 shared, +2884 steady-only. Logs q5-sites.log q5-sites2.log.
- Forward reader corroborated (forward-only model verifies 250/250).

## 3. U11 — TERMINAL-OPEN (wall honored; sub-item closed)

- NO FETCHES performed (sim27/ramdisk untouched, verified by absence). Cross-build re-runs (G1a/G3a/G2a/U4c1/U6long/U7rep grids) + table-inventory diff per R3.41/Stage5 REMAIN other-lane work. Do not attempt in finder lane.
- Sub-item CLOSED: host 27.0 rep bytes (live read ok=True): rep @0x196368bbc, rep4 @0x196368bcc, rep8 @0x196368bdc — all 3x16B BYTE-EXACT vs Pal (00 11 12.../00 05 06.../00 09 0a...). Layout around differs (9x u32-1 arrays flank: 0x196368b98..bbc + second run +0x78..a0 — Q1FINDER4 9x arrays now located BOTH builds). Filter host 0x196368c24 (Q1FINDER4) stands. Log q5-repbytes.log.
- Pal==Msh now: hash consts/muls/shift/filter table+code/budget/cap/fetch-modes/scratch/spend-site/rep-triple — all identical modulo regs/addrs.
- Port impact: MUST port guess? NO — safe default EXISTS: Pal(26.5) tables == Msh(27.0) tables everywhere compared (10+ sites); treat format tables as stable, gate sim27/ramdisk diff as VALIDATION (other lane) not blocker. Decoder ports: unaffected (grammar verified 250/250 on host). Byte-identity encoder ports: use host-verified consts; risk isolated to undiscovered Pal->Msh behavioral deltas (none found).

## Sub-item verdicts (Q1FINDER4 unresolved list)

- U10-formula closed-form: CLOSED as NOTE (predictor = constrained encoder sim over stride+heads+ext; exact pre-match, 13/13 blind; full closed form = full parse sim incl lazy-cost — not needed).
- U4-otherP (periodic-exact): STILL-OPEN -> UPGRADED EVIDENCE but TERMINAL-OPEN here (time). period4 sweep 41/41 TAKE (no otherP anomaly in TAKE-structure); periodic builder exists (q5lib.periodic_cell) but dedicated lldb not run. Port impact: safe default = same mechanisms (hash/ext/skip proven); MUST-port-guess: NO (decoder unaffected; encoder byte-identity needs same code paths, already ported logic).
- U6-short cost-path (+8, cost regs): TERMINAL-OPEN (time). Static +4/4x confirmed (Q1FINDER4); +8 site not isolated; needs non-ext len<=39 cell + lldb (recipe: K~20 island with unique guards s.t. P unvisited but P+1 HIT short, force lazy-cost branch; break emit path, read cost regs). Port impact: byte-identity encoders MUST port guess (+8 penalty value + comparison direction) — flag as DIVERGENCE RISK; decoder unaffected.
- 9x u32 1 arrays: LOCATED both builds (Pal 0x7b448/0x7b49c; host 0x196368b98+/+0x78r), purpose TERMINAL-OPEN (needs init-code trace; ldp q loads at encode/decode). Port impact: safe default = ignore (constant data, likely init/mask; no behavioral link found); MUST-port-guess: NO.
- Far-steal exact Q1F cell (d500): TERMINAL (mechanism=coverage/hidden-near, same as far44-972; exact filler bytes unknowable from finder lane). Port impact: none (explained mechanism, decoder unaffected).

## Evidence lines (values)

- SCRATCH: esz1388428 dsz65536. Smoke ff / 00 01 00 00 00 41 ff / 00 02 00 00 00 41 42 ff.
- HASH: 3044/3044 exact; stride 1034/1034 x2; blind 13/13 of 20 fresh (TAKE 10/10, SKIP 3/3, 7 RAW pred-SKIP).
- D01: ext7 j=7 head1943 ml57 (lldb==model). P02: 811->804 ext-cap SKIP (heads 747 ml53 at 811; 799/803/807 heads 0). T02: 594 visited heads 0 (530 skipped) MISS->RAW.
- U5: spend Pal 0x1d308/0x1d384/0x1d488-4b4, Flush 0x1db3c/0x1dc48; host +5012/+1840/+5316/+7636. Sweep 123 (zeros 41/41 TAKE, period4 41/41 TAKE, rand 2 mb). hb flips 0/460. alpha16 12/12 TAKE.
- U8: 250/250 byte-exact; suffix all-slots (lane7 45499/45504); uni64 M=6 distinct=64; sites +2696/+2884 both depths (7+6/7+6 of 26).
- U11: host rep 0x196368bbc/bcc/bdc exact; NO FETCHES.
- lldb: 12 sessions (cal/d01/d03/h01/s00/t02/p02/s04/a16/sites/sites2/rep + host dis).

## Files

- qh5.c qh5, q5lib.py (builders/hash/solver/huffman/verify), q5verify.py q5verify2.py q5verify3.py q5verify4.py q5verify5.py, q5cal.py q5head.py q5sites.py q5repdump.py, q5sweep.py q5mb.py q5verifyall.py
- inputs/*.bin (v4/v5/u70/h40/sw/mb/uni64/a16...), out/*.lz (250), logs/ (predict/verify/cal/head/sweep/multiblock/sites/repbytes/sim-text.dis 93262 lines/host-enc-dis/CHECKPOINT-HASH.md)
- No commits. Wall intact.

## Unresolved (terminal)

- U11 cross-build (other lane). U4-otherP lldb (same-mechanism default). U6-short +8/cost (divergence-risk guess). 9x-u32 purpose (ignore-safe). Far-steal-exact (unknowable bytes).
