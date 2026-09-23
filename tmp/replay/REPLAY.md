# REPLAY.md — decoder replay + first-byte probing (clean-room black-box)

Host: macOS 27.0 arm64, Xcode clang 21. Oracle: live `compression_encode/decode_buffer`,
`COMPRESSION_LZMESH=0xE05` from SDK header. No binary read, no symbols, no web.
Substrates: Apple-produced bytes only, mutated in place (framing offsets repaired where
noted, every mutant re-walked). Splice = Apple comp-block bytes verbatim after hand-made
1-byte raw block (degenerate raw synthesis, validated by walk + decode).
Harness: `mesh_replay.c` (enc/dec/cap), `walk.py` (own framing walk), `mut.py` (patch+decode).
Patch ops: `b<off>=hex`, `w16/w32<off>=int`, `ins/del`. `ret` = decode return, cap 67108864 unless noted.

## 0. Controls (all MEASURED)

- dec_scratch=65536, enc_scratch=1388428. Determinism: re-encode run100 byte-identical.
- Own framing walk exact on 21 streams (14 small + lorem1m/text1m/mix1m/rand1m +
  halfrand/randtext/sandwich): sum(decoded)==input len, END at final byte, trailing 0.
- Roundtrip byte-exact 19/19 incl 16-block lorem1m, 7-block mixed streams. Empty: `ff`→ret 0 (0 bytes, correct).
- Degenerate hex: empty `ff`; "A" `00 01 00 00 00 41 ff`; "AB" `00 02 00 00 00 41 42 ff`.
- Bad tag 0x02→ret 0. Truncation (23→10B)→ret 0.
- Substrate structures (field model S3.9/S3.11 used for predictions; every prediction confirmed):
  - run100 (`A`*100, 23B): `01 64 00 00 00 0c 00 0c 00 41 07 5a | 49 00 01 00 01 00 01 00 00 00 | ff`.
    tok=1 len=1 lit=1 dist=0 modes REPEAT/REPEAT/REPEAT/RAW. tok 0x07: run 0, rep0, escape→extra 90→match 99 @d1. 1+99=100.
  - abab (`AB`*500, 29B): lit `41 42`, tok `7f`, len `ff c5 03 00 00`, dist `01`.
    tok=1 len=5 lit=2 dist=1 modes RAW/REPEAT/RAW/REPEAT. tok 0x7f: run 1, new_dist, escape→965→match 998 @d2. 1+1+998=1000.
  - period3: lit `XYZ`, tok `bf` (run 2, new_dist, escape→964→997 @d3), dist `02`. 1+2+997=1000.

## 1. First-byte rule (S4.1.*)

### S4.1.a literals[0] emitted before tokens — CONFIRMED MEASURED
- run100 `b9=42`: ret=100, out=`B`*100 exact. (Token run=0, so literal cannot come from replay.)
- abab `b9=43`: ret=1000, out=`CB`*500 exact. (output[0]=C, run takes lit[1]=B, match @d2 replicates.)
- period3 `b9=41`: ret=1000, out=`AYZAYZ...` (first 12 `41595a41595a41595a41595a`).

### S4.1.b first-block comp + literal_count==0 → reject — CONFIRMED MEASURED
- abab clean (lit already RAW): `w1624=0,del9:2,w165=16,w167=16` → ret=0, walk ok 27B.
- abab naive `w1624=0` → ret=0. run100 naive `w1618=0` → ret=0.
- run100 clean with lit mode→RAW: `w1612=0x48,w1618=0,del9:1,w165=11,w167=11` → ret=0, walk ok 22B.

### S4.1.c fires once per stream (global offset 0), not per block — CONFIRMED MEASURED
Splice = `00 01 00 00 00 42` + Apple comp block + `ff`, all walk-ok:
- rawB+run100 / +abab / +run22 unchanged → ret=0 (3/3).
- decoded+1 variants (101/1001/23; refire predicts accept) → ret=0 (3/3). Refire hypothesis dead.
- No-refire-adjusted accepts, exact bytes:
  - rawB+run100[lit RAW,litc=0,decoded=99] → ret=100, out=`B`*100 exact.
  - rawB+abab[litc=1 (deleted `41`,kept `42`),decoded=999] → ret=1000, out=`B`*1000 exact.
- Control: single-block run100 len 90→91 + decoded 101 → ret=101 all-`A` (decoder can accept these shapes).

## 2. Per-token checks (S4.3 C13–C16)

### C13 distance==0 or distance>written — CONFIRMED (half), other half UNREACHABLE
- abab (written=2 at token): dist `01`→`00` (d=1): ret=1000, out=`AB`+`B`*998 exact.
- dist→`02` (d=3>2): ret=0. dist→`07` (d=8>2): ret=0. dist→`08` (sb=1, suffix read, empty bitstream): ret=0.
- abab run=0 variant (written=1): d=2>1 → ret=0; d=1 → ret=999 `A`*999 exact.
- distance==0: INFERRED+chain unrepresentable — symbol formula min = (8<<0)+0+0−7 = 1 for all
  bit patterns; rep path yields 1 at stream start (run100 rep0 accepted). No mutation can produce 0. Untestable black-box.

### C14 new_dist + distances exhausted — CONFIRMED MEASURED
- abab clean: `w1618=0x8(dist→RAW),w1626=0,del17:1,w165=17,w167=17` → ret=0, walk ok 28B.
- run100 token `07`→`27` (new_dist, distc=0) → ret=0.

### C15 literal copy exceeds literal_count — CONFIRMED MEASURED
- abab `w1624=1,del10:1,w165=17,w167=17` (run needs 2, has 1) → ret=0, walk ok 28B.
- Control: +`b11=3f`(run 0)+`b16=00`(d=1)+decoded 999 → ret=999 `A`*999 exact.

### C16 length cursor overrun — CONFIRMED MEASURED
- abab naive `w1622=1` (escape `ff` needs 4 more, has 0) → ret=0.
- run100 clean: `w1612=0x9(len→RAW),w1616=0,del11:1,w165=11,w167=11` → ret=0, walk ok 22B.

## 3. End-of-block (S4.3 C17–C21)

### C18/C19/C20 leftover counts → reject — CONFIRMED MEASURED (6/6 ret=0, all walk-ok)
- run100 `w1618=2` (REPEAT lit leftover) → 0. `w1616=2` (REPEAT len leftover) → 0.
- abab `w1626=2` (REPEAT dist leftover) → 0.
- abab `w1622=6,ins17=00,w165=19,w167=19` (RAW len leftover) → 0, 30B.
- abab `w1624=3,ins11=00,w165=19,w167=19` (RAW lit leftover) → 0, 30B.

### C21 tokens remain after fill → reject — CONFIRMED behavior, mechanism INFERRED-ambiguous
- run100 `w1614=2` (tokc 2, token 1 fills exactly) → ret=0.
- run100 decoded=1 (pre-emit fills block, token never starts, tokc 1 remains) → ret=0. Supports C21.
- Ambiguity: every token writes ≥2B, so "tokens remain" always coincides with "next token would
  overflow" — C21 vs per-copy overflow check inseparable black-box.
- Truncation carve-out CONFIRMED: tokc=2 mutant with cap=50 → ret=50, `A`*50 exact (checks skipped).

### C17 bytes_written==decoded — REFUTED as equality; REFINED MEASURED (clamp down, reject under)
- Over-write CLAMPED to decoded_size + accepted, byte-exact prefix:
  - run100 dec 99/50/15/16/17/18/20/24/32/40/48/49 → ret==dec, out=`A`*dec exact (12/12).
  - abab dec 999 → ret=999 exact prefix. text dec 8999 → ret=8999 exact prefix.
- Under-write rejected: run100 dec 101/200 → 0; abab dec 1001 → 0; lorem1m blk0 17631→17632 → 0.
- S4.5 FORGED-SIZE "true+1 returns true+1" NOT reproduced: true+1 → 0 on 3 streams.
- Floor confound resolved: run100 dec ≤12 rejects are framing C6 (ffo=12 < decoded fails), not replay.
  Bisect: dec=12→0, dec=15→15-exact. C6+C17 jointly forbid tiny comp blocks (INFERRED+chain).

## 4. Match copy (S4.4)

### S4.4.a forward overlapping copy; d=1 × len 100 → 100 identical — CONFIRMED MEASURED
- run100 `b11=5b(len91),w321=101`: ret=101, out=`A`*101 exact. Single seed byte replicated 100×.
- run100 `b9=42,b11=5b,w321=101`: ret=101, out=`B`*101 exact. Seed identity tracked.
- run100 Q1a flip: 1 seed `B` → 100 `B`s. Non-overlap copy (memcpy-style) would not replicate; refuted.

### distance<length general — CONFIRMED MEASURED
- abab d2×998: roundtrip `AB`*500; lit→`CD` mutant → `CD`*500 exact; dist→d1 → `AB`+`B`*998 exact.
- period3 d3×997: roundtrip `XYZ`*333+`X`; lit0→`A` → `AYZ...` exact.
- text (2 tokens, distc=2) roundtrips.

### S4.4.b literal+match clamp to capacity, correct prefix — CONFIRMED MEASURED (30 probes)
- run100 caps 1,2,3,4,5,16,50,99,100,101: ret=min(cap,100), byte-exact prefix (10/10).
- abab caps 1..5,999,1000,1001: ret=min(cap,1000), exact (8/8).
- text caps 1,10,8999,9000,9001: exact (5/5). lorem1m caps 1,17631,17632,100000,999999,1000000,1000001: exact (7/7).
- No error signal on truncation (ret==cap). No minimum-match on capacity clamps (cap=1,2 fine).

## 5. Adjacent bonus findings (all MEASURED, walk-ok mutants)

- REPEAT mode + count==0 → reject (new check, not in S4.3/C8–C12): run100 dist→REPEAT
  (`w1612=0x249`, distc=0) → 0; control flags-rewrite-same → 100. Lit REPEAT litc=0 splice → 0
  while lit RAW litc=0 splice → 100 exact. (S3.2.b's "empty=RAW" is enforced, not convention.)
- HUFFMAN + empty bitstream → reject even with count==0: lit→HUFFMAN litc=1 → 0; litc=0 → 0.
- Reserved mode 3 → reject: lit mode 3 → 0.
- Rep distances survive raw blocks: sandwich middle comp block starts with rep0 token (0xc7) and
  round-trips; splice second-block rep0 token accepted (`B`*100). No per-block recent reset.
- Every comp block needs litc≥1 is FALSE: second-block litc=0 (RAW) accepted. Only first-block
  (global offset 0) requires litc≥1 — consistent with pre-emit being the sole consumer.

## 6. Unresolved / limits

- C21 mechanism (dedicated tokens-remaining check vs next-token overflow): behavior confirmed, mechanism ambiguous.
- distance==0 half of C13: unreachable via any bit pattern; implement defensively, untestable.
- Clamped-match minimum via decoded_size: untestable below C6 floor (ffo < decoded required);
  capacity clamps show no minimum (cap=1 ok), decoded clamps ≥15 show none either.
- HUFFMAN-mode substreams not mutated (opaque without table decode); all replay checks tested on
  RAW/REPEAT substrates. Token-grammar field model corroborated by ~40 confirmed predictions, not proven.
- Multi-token cursor sharing (2nd token consumes 2nd escape/literal) lightly covered (text roundtrip only).
- S4.5 forged-size +1 discrepancy vs prior measurement unexplained (3/3 ret=0 here; maybe raw-block or
  older-build context there).
- Single Apple build (macOS 27 host). No second-build validation.
