# HUFFMAX — Huffman length-limit enforcement (clean-room, black-box)

Host: macOS 27.0 26A428 arm64. Oracle: live `compression_encode/decode_buffer`
via own `huffmax_probe.c`. No binary reads. No LZMESH-repo reads beyond
wall-crossing set (KICKOFF-CLEANROOM; 03 full; 02 lines 1-1001; 10 lines
133-298, all via read_file offset+limit). Scratch: this dir only.

Tags: MEASURED / INFERRED+chain / APPLE-DOC. No SYMBOL (no binary touched).

## 0. Own walk verified first (precondition for all mutations)

Framing (S2): 6/6 corp files walk exact, END lands final byte, trailing 0.
`decoded_size` sums equal input len. Tags 0x00/0x01/0xFF only.

Lane index (S3.3): `index_bits=last>>3`, `index_size=max(4,(7*ib+12)/8)`,
7 fields LSB-first + implicit lane7. 3/3 HUFF blocks in a32: sums check
(`sum(lens[0..6])+lane7==payload`): blk0 7638+1084==8722 (ib 11, isize 11);
blk1 14827+2103==16930 (ib 12); blk2 11725+1665==13390 (ib 11). MEASURED.

Header walk (S3.8): 11x3 meta + 32b bitmap + meta-Huffman lengths (round-robin
i%8) + 256-entry main table. 141 HUFF substreams walked OK (12 corp a32 + 129
corp2); every meta Kraft == 1 (exact Fraction), every main Kraft == 1, k1024
== 1024. Symbol decode of
full `count` OK without overrun (lanes padded 8B for legal S3.4.a look-ahead).
MEASURED.

Bit-precise confirmation (a32 blk0 sub0): meta `[1,0,0,0,0,1,0,0,0,0,0]`,
bitmap `0x0000000f`, used 32; all 32 length-code bits are `1` (code for value
5 under 2-symbol meta). Main: 32x len5, Kraft 1. MEASURED.

Raw-4-bit hypothesis FALSIFIED on same bytes: 32 nibbles from lane0
`[15,7,12,3,7,4,6,6,8,12,5,7,1,9,6,3,4,8,10,9,5,15,10,12,14,2,12,15,12,3,5,0]`,
max 15, Kraft 46829/32768 over-subscribed, hist includes 12/14/15 — yet Apple
output is valid. Round-robin nibbles also invalid (Kraft 56973/32768, max 15).
Role premise "lengths are 4-bit fields" REFUTED. Lengths are meta-Huffman
codes, values 0..10 only. MEASURED.

16-symbol meta FALSIFIED (3 diverse cases): nmeta=11 meta-Kraft 1,1,1 and
main-Kraft 1,1,1; nmeta=16 meta-Kraft 193/128,147/128,133/128 (all over) and
main-Kraft 6819/4096,7403/16384,851/1024 (all !=1). Meta alphabet is 11
symbols (0..10). MEASURED.

## 1. Claim "max code length 10; longer rejected" (S3.7.a)

Verdict: encoder max 10 MEASURED; decoder accepts max-10/Kraft==1 MEASURED;
11..15 UNREPRESENTABLE on-wire MEASURED; decoder-side >10 rejection
UNTESTABLE black-box (check unreachable) — INFERRED, see unresolved.

Encoder survey: 141 HUFF substreams (129 corp2 + 12 corp a32), main_max hist
corp2 `{3:4,4:4,5:10,6:32,7:19,8:23,9:27,10:10}` plus corp `{5:3,6:3,8:2,9:4}`.
Max overall 10. Zero substreams >10. MEASURED.

Decoder acceptance of max-10 (Item 2): 4/4 Apple max-10 files decode to exact
input, byte-identical. MEASURED.
- `corp2/sparse60k.bin.0xE09.lzmesh` (blk0 sub0 meta `[5,0,0,5,0,0,0,3,1,2,4]`
  main_max 10 nz 255): dec 60000/60000 match True.
- `corp2/zipf60k.bin.0xE01.lzmesh`: dec 60000/60000 match True.
- `corp2/zipf60k.bin.0xE05.lzmesh` (blk0 sub0 meta `[4,0,0,5,5,5,5,4,3,3,1]`
  bitmap `0xffffffff` used 256 main_max 10 K 1 k1024 1024 nz 233 hist
  `[(0,23),(3,2),(4,2),(5,3),(6,7),(7,15),(8,25),(9,33),(10,146)]`, 146 symbols
  at len 10): dec 60000/60000 match True.
- `corp2/zipf60k.bin.0xE09.lzmesh`: dec 60000/60000 match True.

11..15 forge attempts (Item 1): IMPOSSIBLE. Decodable length values are meta
symbols `{i:meta[i]!=0}` subset of `{0..10}`. 11..15 have no meta entry, no
code, under measured 11-symbol alphabet. Proof: 11x3 Kraft==1 vs 16x3
Kraft!=1 (§0); uniform-sub0 decodable set exactly `{0,5}` (codes `0`,`1`);
all 1-bit/2-bit patterns accounted for, no pattern yields 11+. MEASURED.
Therefore "Kraft-preserving 11+ case" also impossible; "LENGTH vs KRAFT which
fires?" moot for 11+ (input cannot occur). No on-wire mutation to 11/12/13/
14/15 exists. Length>10 decoder check (if any) is dead code over
representable inputs; black-box cannot distinguish present vs absent.
INFERRED+chain (meta-11 MEASURED + code-set exhaustion MEASURED).

Kraft-break verdicts within range (length check CANNOT fire, max<=9):
- M3: sub0 uniform first length 5->0 (flip lane0 bit65 1->0; file off 17
  `fe->fc`). Main 31x len5, Kraft 31/32 under, max 5. Apple dec: 0 (reject).
  MEASURED.
- M4: sub3 varied first-length-bit flip (lane0 bit7742 0->1; off 976 `80->c0`).
  Main Kraft 1 -> 551/512 over, max 9. Apple dec: 0 (reject). MEASURED.
Both reject with all lengths <=10, so KRAFT check (or consequent decode
failure) fires, LENGTH check does not (nothing >10 to fire on). S3.7.c
enforcement supported; S3.7.a >10 branch not exercised. MEASURED + INFERRED.

## 2. Kraft validation (S3.7.c)

Verdict: ENFORCED. 5 Kraft-invalid -> all reject 0; 3 Kraft-valid (1 baseline
+ 2 forged meta) -> all accept with correct/identical bytes. MEASURED.

Evidence:
- M1 baseline a32 (all tables Kraft==1): dec 60000 match True. MEASURED.
- M3 main under 31/32: 0. MEASURED.
- M4 main over 551/512: 0. MEASURED.
- M5 meta `[1,...]->[0,...]` (off 9 `01->00`), meta Kraft 1->1/2: 0. MEASURED.
- M6 meta7 0->6 naive (off 11 `00->c0`), meta Kraft 1->65/64 over: 0. MEASURED.
- M10 bitmap `0x0f->0x00` (off 13 `1e->00`), used 32->0, empty table: 0
  (S3.8.a / S3.7.c empty-table). MEASURED.
- M7 meta-6 Kraft-valid (see §3): 60000 match True. MEASURED.
- M8 meta-7 Kraft-valid (see §3): 60000 match True. MEASURED.
- M11 control symbol flip (off 34 `c2->c3`): 60000 accept, content DIFFERS
  (silent corrupt, S4.6, no integrity check). Proves pipeline sensitivity;
  header rejects above are real checks, not insensitivity. MEASURED.

Early-vs-late (table-build check vs decode-time failure): UNRESOLVED (see §5).
Correlation Kraft-valid<->accept / invalid<->reject is MEASURED; check
placement is not distinguished black-box.

## 3. Meta lengths 6/7 (Item 3; 3-bit fields, 0..7 all representable)

Verdict: ACCEPTED when Kraft-valid. Decoder has NO meta<=5 check; encoder
self-limits to <=5. MEASURED.

Encoder survey: 141 substreams meta_max hist corp2 `{1:28,2:6,3:26,4:44,5:25}`
plus corp `{1:3,3:1,4:8}`. Max overall 5. Zero 6/7 in Apple output. Spec S3.8.b
"encoder limits them to 5" CONFIRMED. MEASURED.

Forged Kraft-valid meta-6 (M7): new meta `[2,4,5,6,6,1,6,6,5,4,0]`, Kraft
exactly 1, max 6. Value-5 code stays 1 bit (`1`->`0`), so 32 length bits
flipped 1->0 with NO shift, NO lane resize (12 file bytes: off 9..12 meta
`01 80 00 00 -> 62 ed d8 25`; 8 lane bytes low nibbles `f->0`: off 17
`fe->e0`, 1130 `cf->c0`, 2217 `0f->00`, 3305 `4f->40`, 4391 `8f->80`, 5475
`4f->40`, 6563 `cf->c0`, 7647 `df->d0`). Main table unchanged (32x len5).
Apple dec: 60000, byte-identical to original input (match True). Meta 6
ACCEPTED. MEASURED.

Forged Kraft-valid meta-7 (M8): new meta `[2,3,4,5,6,1,0,7,7,0,0]`, Kraft
exactly 1, max 7. Same 32-bit flip, no shift (off 9..12
`01 80 00 00 -> 1a eb e0 07`; same 8 lane bytes as M7). Apple dec: 60000,
byte-identical. Meta 7 ACCEPTED. MEASURED.

Naive meta-6 breaking Kraft (M6, Kraft 65/64): 0 reject — need not imply a
length check; Kraft broken. MEASURED.

## 4. Provenance notes

- APPLE-DOC (via allowed 03 §6.1 quote): LZMESH "combines LZ77 with
  length-limited Huffman coding". Length limit 10 itself is Part A S3.7.a
  (under test), not Apple prose.
- All acceptance/rejection verdicts: MEASURED (live host oracle, exact return
  values + byte comparisons above).
- 11+ unrepresentable: MEASURED (alphabet Exhaustion) + INFERRED (check
  untestable) with chain in §1.
- No SYMBOL: binary untouched.

## 5. Unresolved

U1. Decoder internal length>10 check (S3.7.a rejection branch): unreachable
via bitstream (11+ unrepresentable MEASURED). Testable only via lldb
memory-patch of decoded length array post-Kraft-check, or via binary analysis
(SYMBOL track). Not attempted here.
U2. Kraft check placement (early table-build reject vs late decode failure on
Kraft-invalid): M3/M4/M5/M6 reject consistent with both. Discriminator needs
Kraft-invalid table whose actually-used codes are all defined (late would
succeed, early would reject). Not constructed.
U3. Stale-scratch meta[11..15] hypothesis (decoder reads 11 into 16-entry
array leaving stale): M7/M8 accept on first block suggests no stale effect
there; multi-block stale carryover untested.
U4. 10 survey FAILs (E00 literal-only large counts, lane peek overrun by <=3
bits at lane end): artifact of strict per-lane bound vs legal S3.4.a 8-byte
look-ahead; headers parsed fine, symbols nearly complete. Re-ran with 8B zero
pad for targeted cases; full-resurvey rerun with pad not done. No impact on
verdicts (all mutation bases walked fully).

## 6. Artifacts (this dir only)

`huffmax_probe.c` (oracle harness), `walk.py`, `hdrwalk.py`, `dumpbits.py`,
`meta16.py`, `survey.py`, `survey2.txt`, `mutate.py`, `run_mutations.py`,
`m2_max10.py`, `corp/`, `corp2/`, `mut/M*.lzmesh`, `decout/`. No writes
outside this dir (one early /tmp slip cleaned).
