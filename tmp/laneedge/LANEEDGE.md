# LANEEDGE — lane-index extremes (S3.3) probe results

Scope: S3.3.a–f hypotheses ONLY. Clean-room black-box vs live host codec.
Harness: `laneedge.c` + `brute.c` + `dumptiny.c` + `forge0.c` (this dir).
Framing/index walk: own implementation from 02 S2+S3.3 (allowed lines 1–1001).
No binary reads. No port-track contact. Tags: MEASURED / INFERRED+chain.

## 0. Framing + lane-index walk verification (must-read-first)

- 162 WALKS sweep1: 162/162 walk_ok=1, 162/162 match=1 [MEASURED]
- 359 COMP blocks sweep1: 330 region>0, 29 region=0; all starts≤pay, sum+lane7=pay [MEASURED]
- 2776 COMP brute0 + 1348 brute1 + 82 (8 MB text): all walk_ok, all match [MEASURED]
- 8 MB text: 82 blocks, sum=8388608, term@1719770=enc-1, enc=1719771 [MEASURED]
- dec_scratch=65536, enc_scratch=1388428 [MEASURED]
- Verdict: own framing + LSB-first 7-field + implicit-lane7 walk CORRECT. Proceed.

## 1. index_bits range hunt

Observed (non-empty regions, ~4450 blocks total):
- sweep1: 330 blocks: 1:11, 4:10, 5:16, 6:15, 7:13, 8:6, 9:13, 10:28, 11:26, 12:191, 13:1 [MEASURED]
- brute0 (3000 small): 2719 non-empty: 1:944, 2:12, 4:3, 5:69, 6:25, 7:99, 8:304, 9:706, 10:424, 11:133 [MEASURED]
- brute1 (600 large): 1348 blocks: 5:4, 6:122, 7:61, 8:77, 9:18, 10:316, 11:300, 12:300, 13:150 [MEASURED]
- Combined min=1, max=13. Missing: 0, 3, 14–31 (zero hits) [MEASURED]

Min producers (ib=1):
- kind8 ascending n512 seed956: enc285 dec512 region5 isz4 pay1 max1 modes0101 lanes[1,0,0,0,0,0,0] lane7=0 [MEASURED]
- kind7 lowent n512 seed1067: enc187 region6 pay2 lanes[0,0,0,1,0,0,1] lane7=0 [MEASURED]
- 10/11 sweep1 ib1 from kind8; 1/11 kind7; brute0 944 ib1 mostly small/ascending [MEASURED]
- All ib1: zero HUFFMAN modes, suffix-only payload 1–2 B (see §2) [MEASURED]

ib=2 producer (first non-1 tiny):
- kind5 n6000 L128 D5000 seed11128: enc5159 region6 isz4 pay2 max2 modes0001 counts t8 l19 lit5105 d1 lanes[2,0,0,0,0,0,0] [MEASURED]
- D=5000 → v=5007 → sb=9 bits → 2 B lane0. Single new distance, REPEAT symbol [INFERRED: S3.11 arithmetic + counts]
- brute0: 12 more ib2. ib2 VALID, decoder-accepted, encoder-rare [MEASURED]

ib=3: 0 hits in 4450+ non-empty (sweep1+brute0+brute1+8 MB) [MEASURED]
- Forged ib1→3 (same isz4/pay/lanes): MATCH (see §3). Decoder ACCEPTS 3 [MEASURED]
- Gap explanation: Huffman ⇒ lane0≥9 (65-bit header) ⇒ max≥9 ⇒ ib≥4; suffix-only with max 4–7 needs ≥9 distances (2/lane, 25+ bits) + all-RAW counts≤10 + large history — small-count/large-suffix window structurally absent (small blocks small history, large blocks HUFFMAN) [INFERRED: header 33+32=65 bits + sb≤21/dist + S5.5 n≤10 RAW rule]
- Status: OPEN (encoder-side gap, not decoder rejection).

Max producer (ib=13):
- brute1 kind3 n100000 alpha64 seed1000262 blk2: dec52698 region39881 isz12 pay39869 max5018 modes2222 counts t483 l607 lit51250 d469 lanes[5018,4982,4977,4980,4980,4974,4977] lane7=4981 [MEASURED]
- sweep1 kind3 n100000 alpha64 seed100333: dec52291 region39561 max4972 ib13 [MEASURED]
- brute1: 150× ib13, all alpha64/large. No ib≥14 anywhere [MEASURED]

ib=4 smallest Huffman:
- kind3 n64 alpha2 seed1064: region21 pay16 max9 modes2010 (lit HUFFMAN) lanes[9,1,1,1,1,1,1] lane7=1 [MEASURED]
- Lane0 9 B = Huffman header floor. All Huffman blocks ib≥4 [MEASURED+INFERRED]

Multi-MB (task clause "multi-MB lanes → large ib"):
- 8 MB text: 82 blocks, maxib=12, maxlane=2743, maxreg=21670 [MEASURED]
- 4 MB alpha16 (sweep1): 109 blocks, maxib=12, maxreg≈23600 [MEASURED]
- Lanes NEVER multi-MB. Per-block u16 cap (footer≤65535, region≤65526) + round-robin /8 balance + count caps bound lanes to ~5k observed [MEASURED+INFERRED]
- Verdict: multi-MB input ⇒ MORE blocks, NOT larger lanes/ib. Clause REFUTED as stated [INFERRED]

OF-04 upper bound 23:
- Encoder needs max_lane≥2^22=4M for ib23. Block ceiling 65526 B ⇒ impossible [INFERRED: S2.4 C7 u16 + S3.3.e]
- Balanced lanes ⇒ max≈pay/8. ib14 needs max≥8192 ⇒ pay≥65464 (with 9 B header) ⇒ region 65477–65526 (49-B window) [INFERRED: arithmetic]
- Observed max region 39881, far below. Count caps (token/len<0x4000) cap region ~40k (16k+16k+… symbols × ~6 bits) [INFERRED: S5.4.c + max-block counts]
- ib14 ceiling: theoretically narrow-possible, practically UNOBSERVED in 4450+. ib15+ (pay≥131k) IMPOSSIBLE under u16 [INFERRED]
- Decoder forged 24–31: all REJECT (see §3), but 11–23 also REJECT (lane mismatch) — 23/24 boundary NOT isolated [MEASURED]
- Status: OPEN with data. Encoder-side 23 UNREACHABLE (strong). Decoder-side 23-vs-24 check UNPROVEN.

S3.3.e (ib = floor(log2(max))+1):
- 0 mismatches in 330 (sweep1) + 2719 (brute0) + 1348 (brute1) + 82 (8 MB) = 4479 blocks [MEASURED]
- Includes ib1 (max1→1), ib2 (max2→2), ib13 (max5018→13) [MEASURED]
- Verdict: HOLDS. Strongest S3.3 clause.

## 2. Degenerate lanes

Natural zeros (sweep1 359 COMP):
- 40 with ≥1 zero among fields 0..6; 29 all-zero-07 (empty regions, pay0); 11 lane7=0 with pay>0 [MEASURED]
- Non-empty with zeros: ib1/ib2 suffix-only. e.g. [1,0,0,0,0,0,0]+lane70 (6 zeros + lane7 empty = 7/8 empty) [MEASURED]
- Huffman blocks: zero zeros (all lanes ~700–5000, balanced) [MEASURED]
- Verdict: field=0 ACCEPTED naturally. Zero-length lane 0..6 OCCURS (suffix-only) [MEASURED]

All-empty-but-one: OCCURS naturally [MEASURED]
- ib1 pay1: 1 B in lane0, 7 lanes empty. ib1 pay2: 1 B lanes 3+6, 6 empty. ib2 pay2: 2 B lane0, 7 empty [MEASURED]

Lane7 empty with pay>0: OCCURS (11 blocks, all suffix-only, s7=pay) [MEASURED]

Empty region (29 sweep1 + 57 brute0): runA/period3 small ONLY [MEASURED]
- runA200: counts t1 l1 lit1 d0, modes1110, region0 [MEASURED]
- period200: counts t1 l1 lit3 d1, modes0111, region0 with d1 (distance sb=0, e.g. d3 → v10 → sb0, no suffix bits) [MEASURED+INFERRED S3.11]
- Rule: region empty ⟺ no HUFFMAN AND (d=0 OR all sb=0). Non-empty without HUFFMAN ⟺ suffix bits needed (see below) [INFERRED: 86 empties + 957 suffix-only]

Suffix-only mechanism (explains tiny payloads):
- Distance suffix ALWAYS from lanes, even when symbols RAW/REPEAT (S3.6/S3.11.d unconditional) [INFERRED: no-HUFFMAN blocks with d>0+sb>0 have region>0; d1/sb0 has region0]
- Payload bytes non-zero stale/suffix: 0x20 (1 B), 0x0c 0x02 (2 B) — lane3 0x0c, lane6 0x02 [MEASURED hex dump]
- Lane assignment matches: 1 distance → lane0 (1–2 B); 8 distances → lanes 3+6 (2 with sb>0, 6 with sb0) [INFERRED: i-mod-8 + counts]

Forged Huffman base (ib10 pay5662 lanes~700):
- Zero any one of 0..6: 7/7 REJECT (s7 4231–4258 ≤pay, S3.3.d HOLDS, fail = data misalignment) [MEASURED]
- All-zero-07 (s7=0, lane7=5662): REJECT [MEASURED]
- One-max (1023): 7/7 REJECT (s7 5254–5281 ≤pay, data) [MEASURED]
- All-max (1023×7, s7=7161>5662): REJECT (S3.3.d violated + data) [MEASURED]

Forged tiny base (ib1 pay1 lanes[1,0..], s7=1):
- Zero lane0 → all-zero (s7=0, lane7=1): MATCH (!). Lane0 empty still reads same byte (start0=0, refill from pay, only start matters, length unenforced except via starts) [MEASURED]
- Zero lanes1–6 (no-ops): 6/6 MATCH [MEASURED]
- All-zero: MATCH [MEASURED]
- One-max lane0 (1, no change): MATCH. One-max lanes1–6 (s7=2>pay1): 6/6 REJECT — lanes UNREAD (suffix only lane0), so rejection ISOLATES S3.3.d structural check (starts>pay) [MEASURED]
- All-max (s7=7>1): REJECT [MEASURED]
- Verdict: S3.3.d (every start ≤pay) ENFORCED, isolated via unread-lane mutation [MEASURED]. Per-lane end NOT enforced (empty lane readable via start) [INFERRED: zero-lane0 MATCH]

## 3. Forged index_bits 0 / 24+

Huffman base (ib0=10, region5672, orig_last 0x50):
- fib 0–9, 11–31: 31/31 REJECT (return 0). fib10: MATCH (50000) [MEASURED]
- fib0 REJECT consistent with S3.3.a lower bound, but 1–9/11–23 also REJECT (lane reinterpretation) — range check NOT isolated [MEASURED]
- fib24–31 REJECT consistent with upper bound, same caveat [MEASURED]

Tiny base (ib0=1, region5, orig_last 0x08):
- fib0 REJECT; fib1 MATCH; fib2 MATCH; fib3 MATCH; fib4–31 REJECT [MEASURED]
- fib2/3 MATCH: isz stays 4, pay stays 1, fields still [1,0..] (values fit wider width) — decoder ACCEPTS 2,3 as in-range [MEASURED]
- fib4+ REJECT: isz5+ > region5 ⇒ pay≤0 ⇒ S3.3.b (region>isz) violated [MEASURED+INFERRED]
- fib0 REJECT: same isz/pay as ib1 but lanes [0..] vs [1,0..] (lane0 empty) — range vs lane-mismatch NOT isolated (no natural all-zero found in 5000-search for same-partition test) [MEASURED]

Low-3 spare bits (index payload, not ib):
- Mutate final-byte low3 to 0–7 (keep ib): 8/8 MATCH both bases [MEASURED]
- Confirms S3.3.e spare: isz*8−7ib ≥5; low3 of final byte UNUSED (fields end bit69 of 80 for ib10; bit7 of 32 for ib1) [MEASURED+INFERRED]
- Index self-describing with spare: HOLDS [MEASURED]

Verdicts: 0 REJECTS (31+1 trials), 24+ REJECTS (8+28 trials), but isolation OPEN. 2,3 ACCEPTED (tiny MATCH). S3.3.a range 1..23 CONSISTENT, not separately PROVEN [MEASURED + OPEN].

## 4. u32le 4-byte field load (S3.3.f)

Theory (isz=max(4,(7ib+12)/8), maxoff=floor(6ib/8), need=off+4):
- fit_idx (off+4≤isz): TRUE only ib 0,1,17–31. FALSE ib 2–16 [MEASURED arithmetic]
- Table: ib2 off1 need5>4; ib5 off3 need7>5; ib10 off7 need11>10; ib13 off9 need13>12; ib16 off12 need16>15; ib17 off12 need16≤16 first TRUE above 1 [MEASURED]
- Spare bits isz*8−7ib: min 5 (ib5,13,21,29), max 32 (ib0). S3.3.e "≥5 spare" HOLDS all 0–31 [MEASURED]

Live:
- Valid ib10 block (fit_idx=0 for i6, load reads 1 footer byte): DECODES (match=1). 4000+ blocks ib2–16 with fit_idx=0 all decode [MEASURED]
- Verdict: "4 bytes available" CANNOT mean within-index. Means within BUFFER (footer 10 + ≥1 trailing per C7 ⇒ ≥11 B after region; maxoff<isz ⇒ load always in-buffer) [INFERRED: C7 + maxoff<isz proof]
- S3.3.f as index-level MUST: REFUTED. As buffer-level safety: HOLDS trivially given C7, no independent rejection observed [MEASURED+INFERRED]
- TINYREG (Huffman base, forge boff→foff−k, k0–8, region0–8): 9/9 REJECT. k0 = S3.2.c (HUFFMAN needs non-empty). k1–8: region≤isz (isz10) ⇒ S3.3.b [MEASURED]
- TRUNC (first-block end ±): 15/15 cuts REJECT (return 0). Consistent with S4.5 truncated→0; 8-byte lookahead (S3.4.a) vs walk/END NOT isolated [MEASURED + OPEN noted, out-of-scope]

## Verdicts (S3.3.a–f)

- S3.3.a range 1..23, upper 23 TBC OF-04: encoder 1..13 observed (1,2,4–13; 0,3,14+ zero hits ~4450 blocks). 0/24+ forged REJECT but unisolated. 23 encoder-UNREACHABLE (4M-lane vs 65k-block). Decoder 23/24 boundary UNPROVEN. OPEN with data [MEASURED + INFERRED chains above].
- S3.3.b region>isz: HOLDS all valid; forged pay≤0 REJECT (tiny fib4+, TINYREG). SETTLED-measured [MEASURED].
- S3.3.c 7 LSB-first fields + implicit lane7: walker parses 4479/4479 (starts monotonic, sum+lane7=pay, exp matches); low3-spare MATCH. SETTLED-measured [MEASURED].
- S3.3.d starts≤pay: natural all satisfy; forged s7>pay on UNREAD lanes REJECT (isolation). SETTLED-measured [MEASURED]. Corollary: per-lane end unenforced (empty-lane MATCH) [INFERRED].
- S3.3.e ib=floor(log2(max))+1 + ≥5 spare: 0/4479 mismatches; spare 5–32 computed; low3 MATCH. SETTLED-measured [MEASURED].
- S3.3.f u32le 4B load: index-level reading REFUTED (valid fit_idx=0 decode); buffer-level HOLDS via C7; independent check OPEN (likely implementation detail, not separate gate) [MEASURED + INFERRED].

## Unresolved (OPEN with data acceptable)

1. ib=3 encoder gap: 0/4450 natural, decoder ACCEPTS (forged MATCH). Structural small-count/large-suffix window theory. Needs targeted 9–10-distance construction or acceptance as encoder-never-emits.
2. ib 0/24+ range-check isolation: same-partition test impossible (0 always all-zero; 24+ always grows isz). Black-box cannot separate range gate from lane-mismatch failure. Both REJECT.
3. OF-04 (23): encoder-side UNREACHABLE proven arithmetically; decoder-side 23-vs-24 gate unproven. Recommend spec keep 1..23 MUST-reject-outside as INFERRED (encoder bound + forgery consistency), not MEASURED gate.
4. S3.3.f precise gate: no input found where 4B-load fails but C7 passes (maxoff<isz ⇒ C7 implies buffer-fit). Treat as implementation note, not conformance gate.
5. ib14 narrow window (region 65477–65526, 49 B): unobserved, likely blocked by count caps (~40k region max). Deeper hunt (exhaustive alpha/size/seed near cap) could close, low value.
6. S3.4.a 8B-lookahead vs C7: truncation REJECTS but via walk, not isolated. Out of laneedge scope; flag for block-edge lane.

## Evidence files (this dir)

- laneedge.c (harness), brute.c, dumptiny.c, forge0.c + binaries
- sweep1.txt (162 WALKS, 359 COMP), brute0.txt (2776 COMP), brute1.txt (1348 COMP)
- hunt23a.txt (ib2 discovery), hunt3.txt, forge_ib_huff.txt, forge_ib_tiny.txt
- forge_lane_zero.txt, forge_lane_big.txt, shortidx.txt
- dumptiny hex: region `20 01 00 00 08` (ib1 pay `20`), `0c 02 48 00 00 08` (pay `0c 02`)

Provenance: all inputs self-generated (xorshift64, ascending, wordlist); all outs Apple `compression_encode/decode_buffer` 0xE05 live host; no LZMESH-repo reads beyond allowlist (KICKOFF-CLEANROOM, 03 full, 02 §1–1001, 10 §133–298); no writes outside this dir.
