# RESBITS — reserved-bits + validity-constraint verdicts
Dir: /Users/mrowlinson/Projects/LZMESH/tmp/re/resbits/
Host: macOS 27.0 26A428 arm64. Codec: live Apple libcompression, 0xE05.
Scratch: dec 65536, enc 1388428 [MEASURED task-all.log L1].
Method: own C harness + scripts, source in this dir. No forbidden reads.
Tags: [MEASURED]=black-box bytes; [APPLE-DOC]=Apple prose/SDK; [INFERRED]+chain.

## 0. Walk — tag/offset self-verified [MEASURED]
18 streams, 18 PASS. Rule used:
tag 00 -> 5+u32le@1; tag 01 -> u16le@7+10; tag FF -> end, must be last byte.
Sum(decoded_size)==input_len, terminator on final byte, 0 trailing. All PASS.
- task-all.log: 8/8 PASS (I1,I2,I3,I4,I5,I0,I6,I7 WALK-RESULT lines).
- task-follow.log: 10/10 WALK-PASS (F-lorem10K/50K,alpha4/16/64,textmix,period3,zeros,seq64K,abcd).
- Stored/compressed threshold reproduced: 21xA->RAW, 22xA->COMP [MEASURED].
  I6-21A: 00 15..(raw); I7-22A: 01 16..(comp). Matches 03 prediction, independently measured.
- Tag sweep: 02,03,7F,80,FE all REJECT(0) [MEASURED task-clean.log TAG-SWEEP].
- Baseline B0: all ACCEPT-EXACT. Negative control TAG02: all REJECT. Batch valid.

Footer locator hypothesis H-FOOTER (10B at u16le@7: flags,c0..c3):
consistent with all walks (footer@f2 inside block, block len f2+10 exact).
Footer existence + reserved flag bits [APPLE-DOC KICKOFF/03: "footer recording
encoding parameters...reserve flag bits"]. Internal layout below TESTED, not cited.

Baseline flags observed [MEASURED]:
I1/I7 0049 (1,1,1,0); I2 0009 (1,1,0,0); I3/I4 0208 (0,1,0,1);
F-lorem 0002 (2,0,0,0 HUFFMAN); F-alpha4 0412 (2,2,0,2); F-alpha16 0492 (2,2,2,2);
F-alpha64 0012 (2,2,0,0); F-textmix 0412. Hi nibble always 0 in Apple output (18/18).
Bitstream empty (f1==f2) on run/period blocks; non-empty on Huffman/text.
Byte-region empty (f1==9) on F-alpha16 both blocks (bytelen 0).

## 1. Task1 — footer reserved bits + reserved modes
Mutate FIRST compressed block footer. dstcap==input_len exact.

### 1a. Flags high bits 12..15 — IGNORED, 80/80 ACCEPT-EXACT [MEASURED]
Matrix (A=ACCEPT-EXACT, R=REJECT(0)):

| mut | I1 | I2 | I3 | I4 | I7 | F-lorem10K | F-lorem50K | F-a4 | F-a16 | F-a64 | F-mix | F-p3 | F-zero | F-seq | F-abcd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M-F12 (^0x1000) | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| M-F13 (^0x2000) | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| M-F14 (^0x4000) | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| M-F15 (^0x8000) | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| M-FALL-OR (\|=0xF000) | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| M-FALL-XOR (^0xF000) | A | A | A | A | A | - | - | - | - | - | - | - | - | - | - |

Counts: task-all 5x6=30 ACCEPT; task-follow 10x5=50 ACCEPT. Total 80 ACCEPT, 0 REJECT.
Holds for RAW/REPEAT-only blocks AND Huffman blocks (F-lorem/a4/a16/a64/mix).
Evidence e.g.:
VERDICT I2-1000A M-F12 ret=1000 match=1 ACCEPT-EXACT flags 0009->1009 [task-all.log]
VERDICT F-alpha16-20K M-F15 ret=20000 match=1 ACCEPT flags 0492->8492 [task-follow.log]
Verdict: decoder never reads flags[15:12]. [INFERRED chain: 80/80 exact-match
accept across modes/counts/bitstream-empty+nonempty => bits ignored, not validated.]

### 1b. Mode fields 3..7 — REJECTED, 180/180 REJECT(0) [MEASURED]
Layout assumed for mutation: bits 2:0 mlit, 5:3 mtok, 8:6 mlen, 11:9 mdst.
Each set to 3,4,5,6,7 preserving other bits.

task-all full 20/input (5 inputs x20=100 REJECT, 0 ACCEPT):
| mut | I1 I2 I3 I4 I7 |
| M-MLIT-3..7 | RRRRR x5 |
| M-MTOK-3..7 | RRRRR x5 |
| M-MLEN-3..7 | RRRRR x5 |
| M-MDST-3..7 | RRRRR x5 |
task-follow subset sh0/3/6/9 x v3,v7 (10 inputs x8=80 REJECT, 0 ACCEPT): all R.

Evidence e.g.:
VERDICT I1-64A M-MLIT-3 ret=0 REJECT flags 0049->004b [task-all.log]
VERDICT F-lorem-10K M-sh9-v7 ret=0 REJECT 0002->0e02 [task-follow.log]
Verdict: values 3..7 rejected in every field, every baseline mode (0,1,2),
empty+nonempty bitstream, single+multi-token. [INFERRED chain: 180/180 reject
=> explicit range check 0..2, not content accident. Single-bit minimal change
(e.g. 0002->0003) rejects => validated before content parse.]

Unresolved T1: mode value 2 forced onto RAW/REPEAT block (valid value, wrong
content) not probed — out of scope (reserved only). Empty-substream mode
semantics not probed.

## 2. Task2 — constraint probes [MEASURED]
First compressed block unless noted. dstcap==input_len exact unless stated.

### C-DEC0 (decoded_size=0): REJECT 6/6 + 10/10 [MEASURED]
task-all: I1,I2,I3,I4,I7 all ret=0. task-clean F-alpha16 DEC0 ret=0.
task-c6 F-zeros DEC-0 ret=0. Total 0 ACCEPT.
Evidence: VERDICT I2-1000A C-DEC0 ret=0 REJECT [task-all.log].

### C-DEC>input (P1,P1K,MAX): DSTCAP-DEPENDENT, not simple ACCEPT [MEASURED]
Single-block, dstcap==exact (clamped): ACCEPT-EXACT.
 task-all: I1,I2,I3,I4,I7 x P1,P1K,MAX =15/15 ACCEPT-EXACT ret==true.
 e.g. VERDICT I2 C-DEC-MAX ret=1000 match=1 ACCEPT-EXACT [task-all.log].
Single-block, dstcap==big (true+4096): REJECT.
 task-follow: F-lorem10K/50K,period3,zeros,seq64K,abcd,textmix P1+MAX big-dst
 all REJECT(0). e.g. F-zeros DEC-P1-dstbig ret=0 REJECT [task-follow.log].
 Exception: F-textmix DEC-P1-dstbig ret=30001 ACCEPT-OTHER (1 extra byte,
 fd=-1? actually fd=-1 means prefix match, extra byte appended). Only P1-big
 ACCEPT; MAX-big REJECT. See unresolved.
Multi-block, first-blk P1/MAX: mostly REJECT even dstcap==exact.
 F-alpha4 DEC-P1 exact ret=0; F-alpha16 DEC-P1 exact ret=0 [task-follow.log].
 Exception: F-alpha64 DEC-P1 exact ret=20000 ACCEPT-OTHER fd=16212 (shifted);
 big ret=20001 ACCEPT-OTHER. MAX exact/big REJECT.
[INFERRED chain: decoder writes min(tokens_out, decoded_size, dstcap);
 checks bytes_written==decoded_size unless truncated by dstcap (C17-like);
 larger dec with big dst exposes mismatch => REJECT; exact dst clamps => ACCEPT.
 Multi-block adds count-consumption checks => usually REJECT. Part A C17/C18-C20
 consistent but derived here independently; NOT cited.]

### C-DEC<small (follow-up, single-block F-zeros f2=16) [MEASURED task-clean+c6]
DEC 0..16 REJECT; 17,18,100,1000,5000,9999 ACCEPT-TRUNC ret==dec prefix exact.
Boundary exactly f2<dec: 15,16 REJECT (16<16 false); 17 ACCEPT (16<17 true).
task-c6.log: DEC-15 R, DEC-16 R, DEC-17 ret=17 A, DEC-18 ret=18 A, DEC-100 ret=100 A.
[INFERRED chain: strict f2<decoded_size enforced (C6-like). 5/5 boundary
 behaviour matches, two blocks (F-zeros f2=16 clean; F-alpha16 f2=5716:
 5715,5716 REJECT consistent, 5717,5718 REJECT due to count checks — see below).]
Multi-block small-dec: F-alpha16 DEC-5717/5718 REJECT despite f2<dec true
[task-c6.log] => additional count-consumption gate (unconsumed literals/tokens
 when truncated far). DEC-M1 (9899, true-1) ACCEPTS ret=19999 fd=9899
 (last match clamped by 1, counts consumed) [task-follow.log].

### C-BO (F1): all muts REJECT; clean boundaries MEASURED
task-all: BO-0,1,8,EQ9,GT1,GT10,FFFF all REJECT on I1,I2,I3,I4,I7 (7x5=35 R).
Clean:
- F1==9 block (F-alpha16 true 9,5716): F1=9 ACCEPT-EXACT (no-op); 8,10,0,1,7
  all REJECT [task-clean.log]. Boundary 9|8: 9 ACCEPT, 8 REJECT.
- F1==F2 block (I2 true 16,16): F1=16 ACCEPT; 17 (F2+1) REJECT; 15,9,8 REJECT
  [task-clean.log]. Boundary ==|+1: equal ACCEPT, +1 REJECT.
[INFERRED chain: F1>=9 and F1<=F2 enforced. F1=8 (min violation of >=9) and
 F1=F2+1 (min violation of <=) both REJECT with 1-byte minimal content shift;
 no-op boundaries ACCEPT. F1=10 on F-alpha16 (valid range, content shift)
 also REJECTS => content sensitivity confirmed, so 8/17 REJECTs consistent
 with constraint but 1-byte shift confound noted (minimal).]
F2 shifts +-1,+-2 on F-alpha16: all REJECT [task-clean.log]. Footer pos strict.

### C-FO+10>=remaining + truncated footers: REJECT 100% [MEASURED]
C-FO-EXACT (cut to f2+10, no terminator): 5/5 REJECT [task-all].
C-FO-TR1/TR5/TR0: 15/15 REJECT. C-FO-BIG (F2=remaining-5): 5/5 REJECT.
C-TR-F0..F10 full sweep (11 cuts x5 inputs=55): 55/55 REJECT [task-all].
task-follow multi-block truncations not run (single-block sweep sufficient).
Evidence: VERDICT I2 C-FO-EXACT srclen=26 ret=0 REJECT [task-all.log].
[INFERRED chain: footer must fit + at least 1 byte follows (terminator).
 EXACT (fits, 0 follow) REJECTS; B0 (fits, 1 follow) ACCEPTS => strict <.]

### C-TOK0: REJECT 15/15 [MEASURED]
task-all: 5/5 REJECT (I1..I7). task-follow: 10/10 REJECT (tok 18,2716,2124,
38,2482,1... all ->0 REJECT). C-TOK1 no-op (true==1) ACCEPTS; true!=1 ->1
 REJECTS (F-lorem 18->1 R, F-alpha4 2716->1 R) [task-follow.log].
TOK-P1/M1 (±1): all REJECT incl single-token 1->2 R [task-follow+clean].
Evidence: VERDICT F-lorem-10K TOK0(18->0) ret=0 REJECT [task-follow.log].
Verdict: token_count exact-match enforced, 0 forbidden.

## 3. Task3 — decoded_size bit31 [MEASURED]
Compressed (clean: block len =f2+10, dec does not move footer):
R31-OR (true|0x80000000), R31-VAL1 (0x80000001), R31-ZERO (0x80000000):
 all REJECT at dstcap==exact, ==big, ==1M.
 task-all: 5 inputs x7 =35/35 REJECT.
 e.g. VERDICT I2 R31-OR-C-dst1000 ret=0 REJECT dec 1000->0x800003e8 [task-all].
 Contrast: DEC-MAX 0x7FFFFFFF same blocks dstcap==exact ACCEPTS (15/15).
 => bit31 is discriminator, not size. Clean evidence of bit31/max-size guard.
Raw (confounded by framing: block len =5+dec, huge dec overruns buffer):
R31-OR/VAL1/ZERO on I5 (512B random raw), I0 (1B raw), I6 (21B raw):
 all REJECT (3 inputs x6 =18/18) [task-all.log].
 BUT raw DEC-MAX 0x7FFFFFFF also REJECTS (I5,I0) [task-clean.log], and raw
 DEC 511/513 (±1) REJECT while only exact ACCEPTS [task-clean.log].
 => raw REJECT consistent with BOTH bit31-check AND framing-overrun/misalign.
 Isolation impossible without 2GB payload. Reported as MEASURED REJECT,
 cause UNRESOLVED (see below).
Evidence raw: VERDICT I5 RAW-DEC-0x80000200 ret=0 REJECT; VERDICT I5
 RAW-DEC-0x7fffffff ret=0 REJECT [task-clean.log].

## Unresolved / confounds
U1. Raw bit31 cause: overrun vs explicit check indistinguishable. Need 2GB
 raw payload to isolate — not attempted. MEASURED REJECT, mechanism OPEN.
U2. F1=8 / F1=F2+1 REJECTs carry 1-byte content shift (minimal). No zero-shift
 violation exists (any F1 change moves bytes). Boundary ACCEPT (9, ==) + min-
 violation REJECT is strongest attainable; explicit-check inference strong
 but content confound noted.
U3. F-textmix DEC-P1-dstbig ACCEPT-OTHER ret=30001 (extra byte) vs all other
 P1-big REJECT. Single anomaly. Extra byte value not dumped. OPEN.
U4. F-alpha64 DEC-P1 ACCEPT-OTHER (shifted) vs F-alpha4/16 DEC-P1 REJECT.
 Multi-block truncation tolerance varies by block (counts? literal-heavy?).
 Rule: far-truncate REJECTS (unconsumed counts), near-truncate (±1) ACCEPTS —
 but F-alpha64 P1 (+1) ACCEPTS while F-alpha4 P1 (+1) REJECTS. OPEN.
U5. F2 (footer_offset) upper bound / C6 vs MAX_SIZE interplay beyond f2<dec:
 not probed (u16le max 65535, dec up to 2^31-1). OPEN.
U6. Count fields Clen/Clit/Cdist mutations (beyond Ctok) not in scope; spot
 checks absent. OPEN (DEPTH: T2 required Ctok only).
U7. Second-build validation absent (single host 26A428). Cross-build per 03
 R3.41 not done in this probe. OPEN.

## Files (this dir only)
PREREG.md (pre-reg), resbits.c/resbits (Task1/2/3 main), resbits2.c/resbits2
 (Huffman/multi-token/oversize), resbits3.c/resbits3 (clean boundaries),
 c6check.c/c6check (f2<dec), task-all.log (349 VERDICT), task-follow.log
 (290), task-clean.log (53), task-c6.log (11), encode-*.bin (18 streams).
Total VERDICT-class lines ~700. Walk 18/18 PASS.
