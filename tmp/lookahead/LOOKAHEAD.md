# LOOKAHEAD — bit-reader 8B look-ahead probe [MEASURED + INFERRED]

Scope: S3.4.a / S2.4-C7 as UNPROVEN. Tests 8B-within-remaining-buffer claim + C7-strictness rationale.
Host: macOS 27 live codec, COMPRESSION_LZMESH 0xE05. dec_scratch=65536 enc_scratch=1388428 [MEASURED].
Own C harness + scripts only, in this dir. No LZMESH-doc search. No web.

## 0. Own framing walk verified first [MEASURED]

36 cases: 6 patterns x 6 sizes (22,100,1000,10000,60000,200000).
Walk: 0x00→5+u32le, 0x01→u16le(+7)+10, 0xFF→end.
36/36 exact: endpos+1==elen, sum(dec)==n. [MEASURED]
walk_probe.c + output (head): all `exact=1`.
HUFFMAN exemplars: az-random n=10000 e=6326 bo=9 fo=6315 rs=6306 ib=10 isz=10 payload=6296 flags=0x0492 all-HUFFMAN [MEASURED].
HUFFMAN 3-block: n=60000 e=37899 lastblk@22619 blen=15279 fo=15269 [MEASURED].
REPEAT-empty-BS: 'A'x10000 e=27 bo=16 fo=16 rs=0 flags=0x0009 [MEASURED].
RAW: random n=10000 e=10006 single raw blen=10005 [MEASURED].

## 1. Exp1 — trailing N after ff, 0..12 (ext 0..32) [MEASURED]

Streams: HUFF-1BLK (e=6326), HUFF-3BLK (e=37899), REPEAT-EMPTY (e=27), RAW (e=10006).
N=0..12 x pat {00,AA} + N=8 x 4 rand: 4x(13x2+4)=120 decodes.
Result: 120/120 ACCEPT, ret==n, match==1. Zero rejects. No threshold. [MEASURED]
Ext: HUFF-1BLK N=0..32 zeros: 33/33 ACCEPT match==1. [MEASURED]
TRAILFF N=1..4 (extra 0xFF): 4/4 ACCEPT match==1. [MEASURED]
APPEND2 (valid stream + valid stream): ret==n1 match==1, tail ignored. [MEASURED]
TRAIL-BIG (dst=n+100, N=0,8, pat 00/FF/AA/55): ret==n match==1. [MEASURED]
EMPTY (ff alone) + N=0..4 trail: ret==0 (0-byte output). [MEASURED]
Verdict: ff need NOT remain final. Trailing ignored unconditionally. No 0..12 threshold exists. [INFERRED ← 120+33+4+1+6 ACCEPT, chain: stop-at-first-ff + capacity-exit]
Look-ahead past ff: no observable effect. Output byte-identical across 00/AA/rand/FF trail content, exact + oversized dst. [MEASURED]
→ "look-ahead reaches past ff" = FALSE observably. If loads touch trail bytes, low (consumed) bits unaffected. [INFERRED ← content-insensitivity 16/16 match]

## 2. Exp2 — last-block-near-end, k sweeps [MEASURED]

Defs (last COMP block, block_start=B): k_blk=elen-(B+fo+10); k_bs=elen-(B+fo); k_pay=elen-(B+bo+payload).
Baseline Ntrail=0: k_blk=1, k_bs=11, k_pay=21 (HUFF1: bo=9 fo=6315 payload=6296 e=6326). [MEASURED]
Same baselines HUFF-3BLK last, REPEAT-empty: k_blk=1 k_bs=11. [MEASURED]

2a. TRAIL k-sweep (valid footer+ff, N trailing): k_blk=1+N, k_bs=11+N, k_pay=21+N, N=0..12 (ext 32).
All ACCEPT match==1. [MEASURED]
→ "reject iff k<8" FALSE for k_blk: k_blk=1 accepts (baseline + 120 cases). [INFERRED]
→ No upper threshold either: k_blk up to 33 accepts. [MEASURED]

2b. CUTBK k-sweep (strip J bytes off block tail, re-append ff; keeps ff, corrupts footer/bitstream):
J=0..12 → k_bs=11-J (11..-1), k_pay=21-J (21..9), k_blk=1.
HUFF1: J=0 ACCEPT; J=1..12 all REJECT0. [MEASURED]
Values: J=1 k_bs=10 k_pay=20 REJECT; J=2 9/19 REJECT; J=3 8/18 REJECT; J=4 7/17 REJECT; ... J=11 0/10 REJECT; J=12 -1/9 REJECT. [MEASURED]
Same pattern HUFF-3BLK, REPEAT-empty: J=0 ACCEPT, J>=1 REJECT0. [MEASURED]
→ "reject iff k<8" FALSE: k_bs=10,9,8 (≥8) reject; k_pay=20..9 (all ≥8) reject. [INFERRED]
→ Rejects explained by footer/index corruption, not look-ahead bound. k<8 inseparable from invalid footer here: min valid k_bs=11 (footer 10 + ff 1). k=0..10 with valid footer+ff unconstructible. [INFERRED ← fo+10+1 arithmetic + J≥1 footer damage]
→ S3.4.a "block whose bitstream ends <8B before input end MUST be rejected" vacuous as stated: no valid block has k_bs<11. [INFERRED]

2c. TRUNC (cut T off end, ff removed for T≥1):
HUFF-1BLK/3BLK, REPEAT-empty: T=0 ACCEPT; T=1..12 all REJECT0. [MEASURED]
RAW: T=0 ACCEPT; T=1 ACCEPT iff dst==n (exact ret=10000 match=1, big dst ret=0); T≥2 REJECT0. [MEASURED]
TRUNC-DC HUFF T=1: exact/big/small dst all 0. [MEASURED]
→ C7 boundary holds for COMP: remaining==blen (no trailing) rejects; remaining==blen+1 (ff) accepts. [MEASURED]
→ C7 rationale "so look-ahead lands somewhere" UNPROVEN/unneeded: 1 trailing byte suffices observably; 8B need never binds (k_bs≥11 always when footer present). [INFERRED ← 1B-accept + 11B-min arithmetic]
→ COMP requires ff/C7 even when output would fill; RAW does not (S4.8 capacity-exit only for RAW). [INFERRED ← HUFF T=1 exact→0 vs RAW T=1 exact→n]

2d. Multi-block framing (n=60000, blen1=7740 ds1=12220):
First-block-only no-ff (dst=ds1): ret=0 REJECT. [MEASURED]
First-block + ff: ret=12220 match_prefix==1; full dst ret==12220. [MEASURED]
→ Non-last COMP block also subject to C7/terminator when truncated to end. Consistent with 2c. [INFERRED]

2e. Guard page (input ends at PROT_NONE boundary; any over-read faults):
Valid HUFF e=6326 at boundary: ret=10000 match=1 fault=0. [MEASURED]
Valid HUFF +8 trail within page: ret=10000 match=1 fault=0. [MEASURED]
Valid RAW e=10006 at boundary: ret=10000 match=1 fault=0. [MEASURED]
Valid REPEAT e=27 at boundary: ret=10000 match=1 fault=0. [MEASURED]
Trunc-noff (e-1) at boundary: ret=0 fault=0 CLEAN-REJECT. [MEASURED]
CUTBK J=5 +ff at boundary: ret=0 fault=0 CLEAN-REJECT. [MEASURED]
→ No observable read past input end on valid or invalid COMP/RAW. 8B loads stay within remaining buffer when present; missing bytes → clean 0, not fault. [INFERRED ← 6/6 no-fault]

## 3. Exp3 — RAW/REPEAT-only exempt? [MEASURED]

TRAIL N=0..12: REPEAT-empty 30/30 ACCEPT; RAW 30/30 ACCEPT. Same as HUFF. No exemption difference. [MEASURED]
TRUNC T=1: REPEAT-empty REJECT0 (like HUFF); RAW ACCEPT iff dst filled (unlike HUFF). [MEASURED]
CUTBK-RAW J=0 ACCEPT; J=1 LENOK-DIFF (ret==n, match==0, last byte replaced by ff → correct len, wrong content); J≥2 REJECT0. [MEASURED]
Guard: RAW + REPEAT valid at boundary no-fault. [MEASURED]
Verdicts:
- REPEAT-empty-BS COMP (no bitstream, rs=0) NOT exempt from C7/ff: requires trailing like HUFF. [INFERRED ← T=1 reject]
- RAW (tag 0x00) exempt from C7/ff iff output fills dst: T=1 exact accepts. Different rule (no C7 for raw; capacity-exit applies). [INFERRED ← T=1 exact/big split]
- No evidence of bitstream-dependent look-ahead reject: REPEAT (no lanes) and HUFF (lanes) share identical TRAIL/TRUNC/CUTBK accept patterns except where footer size differs. [INFERRED]
- RAW J=1 LENOK-DIFF confirms no integrity check on raw payload (ff-for-last-byte still returns n). [MEASURED; cf S4.6]

## 4. Gap controls (before-ff vs after-ff) [MEASURED]

GAPZERO (block + G zeros + ff), exact dst (n): G=1..8 all ret==n (gap unparsed; loop exits on capacity). [MEASURED]
Same, big dst (n+100): G=1..8 all ret==0 REJECT (gap parsed as invalid raw). [MEASURED]
GAP content sensitivity (exact dst, pat 00/FF/AA/55, G=1,8): 8/8 ret==n match==1. Gap bytes in remaining buffer do not alter first-block output. [MEASURED]
GAP-VALIDRAW (block + 6B raw('Z') + ff, big dst): ret==n+1 pref_ok==1. Decoder continues when dst allows. [MEASURED]
→ After-ff bytes never parsed (even big dst). Before-ff bytes parsed iff dst not yet filled. [INFERRED]
→ Look-ahead may physically load gap/trail bytes into high window bits, but consumed output invariant. [INFERRED ← 8/8 + 16/16 content-insensitivity]

## 5. Verdicts on Part A hypotheses

- S3.4.a "refill MUST have 8 readable bytes within whole remaining source buffer": UNPROVEN as observable reject rule. No 8B threshold found. Valid k_blk=1 accepts; valid k_bs≥11 always; invalid k_bs≥8 still rejects (footer cause). Guard shows no over-read fault, clean rejects only. [INFERRED ← §1+§2+§4]
  Narrower reading "port MUST bounds-check 8B loads against remaining (not block)" remains sane engineering advice, but not a measured Apple reject behavior. Recommend reword to port-guidance, not conformance MUST, unless a discriminating case (k_bs<8 with intact footer) is constructed — arithmetically impossible with 10B footer + 1B ff. [INFERRED]
- S2.4-C7 strict `<` (footer+10 < remaining): HOLDS as framing [MEASURED: COMP T=1 reject / +ff accept; MB-FIRST-NOFF reject / +ff accept]. Rationale "guarantees look-ahead landing" UNPROVEN; 1B trailing suffices observably. Simpler rationale: ensures terminator/next-block presence. Recommend keep C7, drop or weaken look-ahead justification. [INFERRED]
- "RAW/REPEAT exempt from look-ahead": No bitstream-conditioned exemption observed. REPEAT-COMP follows HUFF rule (needs ff). RAW follows capacity-exit rule (needs ff only if dst not filled). [MEASURED + INFERRED]

## 6. Evidence lines (all values)

- walk 36/36 exact. [MEASURED]
- TRAIL 120/120 ACCEPT (4 streams x 13 N x 2 pat + 16 rand). Ext 33/33 N=0..32. TRAILFF 4/4. APPEND2 1/1 ignores-tail. TRAIL-BIG 6/6. [MEASURED]
- TRUNC COMP: T=0 A, T=1..12 R0 (3 streams). RAW: T=0 A, T=1 A-iff-exact (exact 10000/1, big 0), T=2..12 R0. [MEASURED]
- CUTBK COMP: J=0 A (k_bs=11 k_pay=21), J=1..12 R0 (k_bs 10..-1, k_pay 20..9). CUTBK-RAW: J=0 A, J=1 LENOK-DIFF, J≥2 R0. [MEASURED]
- GAPZERO exact 8/8 A (ret==n), big 8/8 R0. GAP-PAT 8/8 match==1. TRAIL-PAT-BIG 4/4 match==1. GAP-VALIDRAW 10001/1. [MEASURED]
- GUARD 6/6 no-fault: HUFF-valid A, HUFF+8 A, RAW-valid A, REPEAT-valid A, TRUNC-noff R0-clean, CUTBK5 R0-clean. [MEASURED]
- MB-FIRST-NOFF R0, MB-FIRST-FF A-prefix-1. [MEASURED]
- EMPTY+N trail ret==0. [MEASURED]

## 7. Unresolved

- U1: No construction yields k_bs in 0..7 with intact footer+ff (min 11). Direct test of "reject iff k_bs<8" isolated from footer damage impossible by arithmetic. Need spec-side ruling: drop clause or restate as port guidance.
- U2: Physical 8B load addresses unobserved (no SYMBOL/instrumentation here). Guard proves no cross-page fault, not load positions. Lane-level tracing (lldb watchpoints per 03 §7.5) could show actual load offsets, but clean-room role here is black-box only.
- U3: S4.8 capacity-exit vs C7 ordering: HUFF T=1 exact-dst rejects while RAW T=1 exact-dst accepts. Exact check order (C7-before-decode vs capacity-exit-after) inferred, not symbol-confirmed.
- U4: Single Apple build only (host macOS 27). Second-build validation (03 R3.41) not done in this probe.
- U5: TRAIL with N>32 not swept (stopped at 32). No reason to expect threshold, but unbounded claim not proven.

## 8. Artifacts (this dir only)

walk_probe.c, trail_probe.c + trail_out.txt (236 lines), edge_probe.c + edge_out.txt, k_probe.c + k_out.txt, gap_probe.c, sens_probe.c. Binaries walk_probe/trail_probe/edge_probe/k_probe/gap_probe/sens_probe rebuilt from source here.
